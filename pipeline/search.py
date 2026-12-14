"""Identification: run the protocol's ADS queries for one publication year.

Writes corpus/years/<Y>/ads_results.json (every hit with its title, metadata and
the queries that returned it), corpus/years/<Y>/abstracts.json (gitignored:
abstracts are publisher text) and corpus/years/<Y>/query.md (exact query
strings, run date, hit counts). The result list is the audit record: ADS's
index changes, so the same string run later can return different hits.

Phase 1 of the protocol: the class query Q1 only. No star list is an input;
name queries (Q2) run in phase 2, for every discovered star alike. Queries and
their version live in pipeline/queries.json (docs/protocol.md).
Re-running a year overwrites its identification files only with --force,
because screening decisions refer to them.

Phase 2 (--phase 2): Q2 for every star in pipeline/stars.json over the years of
`Q2_years`, with the names the name rule gives (q2_names; hand-kept decisions in
pipeline/q2_names.json). Each name's hit count is taken on its own. The
per-star record (names, names searched only with a class term, names left out
and why, hit counts, exact strings) goes to corpus/phase2/q2.json and
query.md. Hits are added to their year's files: a new hit with `phase: 2`, a
phase-1 hit gains `Q2` in its queries and keeps its decisions. Nothing already
in a year is removed or changed otherwise, so screening resumes on the new hits.

Re-running Q1 after a query change (--update, protocol v11) merges instead of
overwriting: a new hit is added with `phase: 1` and the query version that
found it, a hit already there keeps its queries, phase and decisions (Q2 hits
included), and the run is appended to the year's `updates` and query.md.
Known papers (--known, Other sources in the protocol) are added the same way
with `queries: ["known"]` and where they came from; they are screened like any
other hit and still count as misses in the recall check.

Usage:
    python pipeline/search.py --year 2025 [--force]
    python pipeline/search.py --year 2025 --update
    python pipeline/search.py --phase 2 [--force]
    python pipeline/search.py --known BIBCODE [BIBCODE ...] --source "..."
"""

import argparse
import datetime as dt
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from progress import log

ROOT = Path(__file__).resolve().parent.parent
YEARS = ROOT / "corpus" / "years"
QUERIES = ROOT / "pipeline" / "queries.json"
STARS = ROOT / "pipeline" / "stars.json"
NAME_RULES = ROOT / "pipeline" / "q2_names.json"
PHASE2 = ROOT / "corpus" / "phase2"
FIELDS = "bibcode,title,abstract,year,doi,identifier,author,pub,volume,page,doctype,citation_count"


def token() -> str:
    import os
    return os.environ.get("ADS_DEV_KEY") or (Path.home() / ".ads" / "dev_key").read_text().strip()


def get(url: str) -> dict:
    """One ADS API response, retried with backoff on server errors and timeouts."""
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token()}"})
    for wait in (5, 15, 45, 120, None):
        try:
            return json.load(urllib.request.urlopen(req, timeout=60))["response"]
        except (urllib.error.URLError, TimeoutError) as e:
            if wait is None or (isinstance(e, urllib.error.HTTPError) and e.code < 500 and e.code != 429):
                raise
            log("search", f"ADS: {e}; retrying in {wait} s")
            time.sleep(wait)


def ads(query: str) -> list[dict]:
    docs, start = [], 0
    while True:
        url = "https://api.adsabs.harvard.edu/v1/search/query?" + urllib.parse.urlencode(
            {"q": query, "fl": FIELDS, "rows": 200, "start": start, "sort": "bibcode asc"})
        resp = get(url)
        docs += resp["docs"]
        start += len(resp["docs"])
        if not resp["docs"] or start >= resp["numFound"]:
            return docs


def hit_record(d: dict, phase: int) -> dict:
    """A hit as stored in ads_results.json, with its abstract (moved to abstracts.json before writing)."""
    return {
        "bibcode": d["bibcode"], "title": (d.get("title") or [""])[0],
        "abstract": d.get("abstract", ""), "year": int(d["year"]),
        "authors": d.get("author", [])[:3], "n_authors": len(d.get("author", [])),
        "pub": d.get("pub"), "volume": d.get("volume"), "page": (d.get("page") or [None])[0],
        "doi": (d.get("doi") or [None])[0], "doctype": d.get("doctype"),
        "arxiv": next((i.split(":", 1)[1] for i in d.get("identifier", []) if i.lower().startswith("arxiv:")), None),
        "queries": [], "phase": phase,
    }


# ---------- phase 2: name queries ----------

def q2_names(star: dict, rules: dict) -> dict:
    """The name rule (docs/protocol.md, v9): {"names": [...], "context": [...], "left_out": {name: reason}}.
    `context` names are searched only together with a class term; `names` holds the others."""
    simbad = {star.get("simbad_id") or ""} | {a for a in star.get("aliases", []) if a.split()[0] in rules["catalogues"]}
    raw = set(star.get("names_seen", [])) | {star.get("name") or ""} | simbad
    clean = {re.sub(r"\s+", " ", re.sub(r"^(NAME|V\*|\*\*|\*)\s+", "", n)).strip() for n in raw}
    clean.discard("")
    left_out = {n: rules["left_out"][n] for n in clean if n in rules["left_out"]}
    keep = sorted(clean - set(left_out))
    context = [n for n in keep if context_reason(n, rules)]
    return {"names": [n for n in keep if n not in context], "context": context, "left_out": left_out,
            "context_reasons": {n: context_reason(n, rules) for n in context}}


def context_reason(name: str, rules: dict) -> str | None:
    """Why ADS cannot search `name` as a phrase on its own, or None."""
    if name in rules["context"]:
        return rules["context"][name]
    words = name.split()
    if re.fullmatch(r"[A-Za-z]\s?\d+[A-Za-z]?", name):
        return "one letter and a number"
    if len(words) > 1 and len(words[0]) == 1 and words[0].isascii() and words[0].isalpha():
        return "led by a single Latin letter"
    if len(words) > 1 and words[0].lower() in rules["stopwords"]:
        return "led by an ADS stopword (matched exactly)"
    return None


def name_clause(names: list[str], rules: dict) -> str:
    """title/abs phrases; a name led by a stopword is matched exactly, so the stopword is kept."""
    exact = [n for n in names if n.split()[0].lower() in rules["stopwords"] and len(n.split()) > 1]
    plain = " OR ".join('"' + n.replace('"', "") + '"' for n in names if n not in exact)
    parts = ([f"title:({plain}) OR abs:({plain})"] if plain else []) + [f'=title:"{n}" OR =abs:"{n}"' for n in exact]
    return " OR ".join(parts)


def q2_query(Q: dict, names: list[str], context: list[str], rules: dict) -> str | None:
    """Q2 for one star over Q["Q2_years"]; None when the star has no name to search."""
    parts = ([name_clause(names, rules)] if names else []) + \
            ([f"(({name_clause(context, rules)}) {Q['Q2_class']})"] if context else [])
    if not parts:
        return None
    flt = Q["filter"].format(year=Q["Q2_years"])
    return f"{flt} {Q['Q2_filter']} ({' OR '.join(parts)}) {Q['Q2_topic']}"


def merge_hits(results: dict, abstracts: dict, docs: list[dict], qid: str, phase, version: int, **extra) -> int:
    """Add the hits of query `qid` to one year's results in place; returns the number of new hits. A new hit
    records its phase and the query version that found it (and `extra`); a hit already there keeps its own."""
    have = {h["bibcode"]: h for h in results["hits"]}
    new = 0
    for d in docs:
        h = have.get(d["bibcode"])
        if h is None:
            h = hit_record(d, phase) | {"query_version": version} | extra
            abstracts[h["bibcode"]] = h.pop("abstract")
            results["hits"].append(h)
            have[h["bibcode"]] = h
            new += 1
        if qid not in h.setdefault("queries", []):
            h["queries"].append(qid)
    results["hits"].sort(key=lambda h: h["bibcode"])
    results["counts"][qid] = sum(1 for h in results["hits"] if qid in h.get("queries", []))
    return new


def merge_phase2(results: dict, abstracts: dict, docs: list[dict], stars_of: dict[str, list[str]],
                 version: int | None = None) -> int:
    """Add Q2 hits to one year's results in place; returns the number of new hits."""
    have = {h["bibcode"]: h for h in results["hits"]}
    new = 0
    for d in docs:
        h = have.get(d["bibcode"])
        if h is None:
            h = hit_record(d, 2) | ({"query_version": version} if version is not None else {})
            abstracts[h["bibcode"]] = h.pop("abstract")
            results["hits"].append(h)
            have[h["bibcode"]] = h
            new += 1
        if "Q2" not in h.setdefault("queries", []):
            h["queries"].append("Q2")
        h["q2_stars"] = sorted(set(h.get("q2_stars", [])) | set(stars_of[d["bibcode"]]))
    results["hits"].sort(key=lambda h: h["bibcode"])
    results["counts"]["Q2"] = sum(1 for h in results["hits"] if "Q2" in h["queries"])
    return new


def phase2(force: bool) -> None:
    Q = json.loads(QUERIES.read_text())
    rules = json.loads(NAME_RULES.read_text())
    record = PHASE2 / "q2.json"
    if record.exists() and not force:
        log("search", f"phase 2 already run ({record.relative_to(ROOT)}); use --force to run it again "
                      "(hits already added stay, decisions are kept)")
        return
    PHASE2.mkdir(parents=True, exist_ok=True)
    run = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    stars = json.loads(STARS.read_text())
    out = {"query_version": Q["version"], "protocol": Q["protocol"], "run": run, "years": Q["Q2_years"], "stars": {}}
    docs_by_bib, stars_of = {}, {}
    for i, s in enumerate(stars, 1):
        n = q2_names(s, rules)
        q = q2_query(Q, n["names"], n["context"], rules)
        name_hits = {}
        for name in n["names"] + n["context"]:
            alone = q2_query(Q, [name] if name in n["names"] else [], [name] if name in n["context"] else [], rules)
            name_hits[name] = count(alone)
        docs = ads(q) if q else []
        for d in docs:
            docs_by_bib[d["bibcode"]] = d
            stars_of.setdefault(d["bibcode"], []).append(s["id"])
        out["stars"][s["id"]] = {**n, "name_hits": name_hits, "hits": len(docs), "query": q}
        log("search", f"Q2 {i}/{len(stars)} {s['id']}: {len(docs)} hits")

    by_year: dict[int, list[dict]] = {}
    for d in docs_by_bib.values():
        by_year.setdefault(int(d["year"]), []).append(d)
    total_new = 0
    for year, docs in sorted(by_year.items()):
        ydir = YEARS / str(year)
        if not (ydir / "ads_results.json").exists():
            raise SystemExit(f"{year}: Q2 returned hits for a year phase 1 has not searched")
        results = json.loads((ydir / "ads_results.json").read_text())
        abstracts = json.loads((ydir / "abstracts.json").read_text()) if (ydir / "abstracts.json").exists() else {}
        new = merge_phase2(results, abstracts, docs, stars_of, Q["version"])
        results["phase2"] = {"query_version": Q["version"], "protocol": Q["protocol"], "run": run,
                             "record": "corpus/phase2/q2.json"}
        (ydir / "abstracts.json").write_text(json.dumps(abstracts, indent=1, ensure_ascii=False))
        (ydir / "ads_results.json").write_text(json.dumps(results, indent=1, ensure_ascii=False))
        with (ydir / "query.md").open("a") as f:
            f.write(f"\n## Phase 2\n\nQ2 run {run}, query version {Q['version']} (per-star strings and names: "
                    f"`corpus/phase2/q2.json`). Hits in {year}: {len(docs)}, of which {new} new.\n")
        total_new += new
        log("search", f"{year}: {len(docs)} Q2 hits, {new} new")

    out["unique_hits"], out["new_hits"] = len(docs_by_bib), total_new
    record.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    lines = [f"# Phase 2: name queries (Q2)", "",
             f"Run {run} (NASA ADS API). Query version {Q['version']}; protocol: {Q['protocol']}. Years {Q['Q2_years']}.", "",
             f"Stars: {len(stars)}. Unique hits: **{len(docs_by_bib)}**, of which **{total_new}** not returned by phase 1.", "",
             "Template (names split by the name rule; a part with no names is left out):", "", "```",
             Q["filter"].format(year=Q["Q2_years"]) + " " + Q["Q2"], "```", "",
             "| Star | Hits | Names | Searched with a class term | Left out |", "|---|---:|---|---|---|"]
    for sid, r in out["stars"].items():
        with_hits = lambda names: ", ".join(f"{n} ({r['name_hits'][n]})" for n in names)
        lines.append(f"| {sid} | {r['hits']} | {with_hits(r['names'])} | {with_hits(r['context'])} | {', '.join(r['left_out'])} |")
    (PHASE2 / "query.md").write_text("\n".join(lines) + "\n")
    log("search", f"phase 2: {len(docs_by_bib)} unique hits, {total_new} new -> {PHASE2.relative_to(ROOT)}")


def read_year(year: int) -> tuple[Path, dict, dict]:
    ydir = YEARS / str(year)
    if not (ydir / "ads_results.json").exists():
        raise SystemExit(f"{year}: not identified yet; run search.py --year {year} first")
    abstracts = json.loads((ydir / "abstracts.json").read_text()) if (ydir / "abstracts.json").exists() else {}
    return ydir, json.loads((ydir / "ads_results.json").read_text()), abstracts


def write_year(ydir: Path, results: dict, abstracts: dict, note: str) -> None:
    (ydir / "abstracts.json").write_text(json.dumps(abstracts, indent=1, ensure_ascii=False))
    (ydir / "ads_results.json").write_text(json.dumps(results, indent=1, ensure_ascii=False))
    with (ydir / "query.md").open("a") as f:
        f.write("\n" + note)


def update_phase1(year: int) -> None:
    """Re-run the phase-1 queries for `year` under the current query version and merge (protocol v11)."""
    Q = json.loads(QUERIES.read_text())
    ydir, results, abstracts = read_year(year)
    run = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    flt = Q["filter"].format(year=year)
    entry = {"query_version": Q["version"], "protocol": Q["protocol"], "run": run, "counts": {}, "new": {}}
    for qid in Q["phase1"]:
        docs = ads(f"{flt} {Q[qid]}")
        entry["counts"][qid] = len(docs)
        entry["new"][qid] = merge_hits(results, abstracts, docs, qid, 1, Q["version"])
    results.setdefault("updates", []).append(entry)
    lines = [f"## Phase 1 again, query version {Q['version']}", "",
             f"Run {run}; protocol: {Q['protocol']}. Hits merged into the earlier run's: a hit already here keeps "
             "its decisions.", "", "| Query | Hits | New |", "|---|---:|---:|",
             *[f"| {qid} | {entry['counts'][qid]} | {entry['new'][qid]} |" for qid in Q["phase1"]], "", "Exact strings:", ""]
    for qid in Q["phase1"]:
        lines += ["```", f"{flt} {Q[qid]}", "```", ""]
    write_year(ydir, results, abstracts, "\n".join(lines))
    log("search", f"{year}: Q1 version {Q['version']}: {entry['counts']} hits, {entry['new']} new")


def add_known(bibcodes: list[str], source: str) -> None:
    """Other sources, *known*: papers neither query found, added to their year to be screened like any hit."""
    Q = json.loads(QUERIES.read_text())
    run = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    for b in bibcodes:
        docs = ads(f'bibcode:"{b}"')
        if len(docs) != 1:
            raise SystemExit(f"{b}: ADS returned {len(docs)} records")
        ydir, results, abstracts = read_year(int(docs[0]["year"]))
        new = merge_hits(results, abstracts, docs, "known", "known", Q["version"], source=source, added=run)
        write_year(ydir, results, abstracts, f"## Other sources: known\n\n{b} added {run}" +
                   (f" ({source})" if new else " (already a hit; marked known)") + ".\n")
        log("search", f"{b}: {'added as known' if new else 'already a hit, marked known'} ({ydir.name})")


def count(q: str | None) -> int:
    if not q:
        return 0
    url = "https://api.adsabs.harvard.edu/v1/search/query?" + urllib.parse.urlencode({"q": q, "fl": "bibcode", "rows": 0})
    return get(url)["numFound"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int)
    ap.add_argument("--phase", type=int, choices=[1, 2], default=1)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--update", action="store_true", help="re-run Q1 and merge into the year (keeps every hit)")
    ap.add_argument("--known", nargs="+", metavar="BIBCODE", help="add papers found by neither query (Other sources)")
    ap.add_argument("--source", help="where the --known papers come from")
    args = ap.parse_args()
    if args.known:
        if not args.source:
            ap.error("--known needs --source")
        return add_known(args.known, args.source)
    if args.phase == 2:
        return phase2(args.force)
    if args.update:
        if args.year is None:
            ap.error("--update needs --year")
        return update_phase1(args.year)
    if args.year is None:
        ap.error("--year is required for phase 1")

    out = YEARS / str(args.year)
    if (out / "ads_results.json").exists() and not args.force:
        log("search", f"{args.year} already identified ({out.relative_to(ROOT)}/ads_results.json); screening refers to it. "
              "Use --force to re-run identification.")
        return
    out.mkdir(parents=True, exist_ok=True)
    Q = json.loads(QUERIES.read_text())
    flt = Q["filter"].format(year=args.year)
    queries = {qid: f"{flt} {Q[qid]}" for qid in Q["phase1"]}

    run = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    hits: dict[str, dict] = {}
    counts = {}
    for qid, q in queries.items():
        log("search", f"{qid}: querying ADS")
        docs = ads(q)
        counts[qid] = len(docs)
        for d in docs:
            h = hits.setdefault(d["bibcode"], hit_record(d, 1))
            h["queries"].append(qid)
        log("search", f"{qid}: {len(docs)} hits")

    results = {"year": args.year, "query_version": Q["version"], "protocol": Q["protocol"], "run": run,
               "counts": counts, "hits": sorted(hits.values(), key=lambda h: h["bibcode"])}
    # abstracts are publisher text: kept locally (gitignored), like the full texts
    abstracts = {h["bibcode"]: h.pop("abstract") for h in results["hits"]}
    (out / "abstracts.json").write_text(json.dumps(abstracts, indent=1, ensure_ascii=False))
    (out / "ads_results.json").write_text(json.dumps(results, indent=1, ensure_ascii=False))
    lines = [f"# Identification, {args.year}", "",
             f"Run {run} (NASA ADS API). Query version {Q['version']}; protocol: {Q['protocol']}.", "",
             f"Unique hits: **{len(hits)}**.", "", "| Query | Hits |", "|---|---:|",
             *[f"| {qid} | {n} |" for qid, n in counts.items()], "", "## Exact strings", ""]
    for qid, q in queries.items():
        lines += [f"**{qid}**", "", "```", q, "```", ""]
    (out / "query.md").write_text("\n".join(lines))
    log("search", f"{len(hits)} unique hits -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
