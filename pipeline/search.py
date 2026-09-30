"""Identification: run the protocol's ADS queries for one publication year.

Writes corpus/years/<Y>/ads_results.json (every hit with its title, metadata and
the queries that returned it), corpus/years/<Y>/abstracts.json (gitignored:
abstracts are publisher text) and corpus/years/<Y>/query.md (exact query
strings, run date, hit counts). The result list is the audit record: ADS's
index changes, so the same string run later can return different hits.

Queries and their version live in pipeline/queries.json (docs/protocol.md).
Re-running a year overwrites its identification files only with --force,
because screening decisions refer to them.

Usage:
    python pipeline/search.py --year 2025 [--force]
"""

import argparse
import datetime as dt
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEARS = ROOT / "corpus" / "years"
QUERIES = ROOT / "pipeline" / "queries.json"
STARS = ROOT / "pipeline" / "stars.json"
FIELDS = "bibcode,title,abstract,year,doi,identifier,author,pub,volume,page,doctype,citation_count"


def token() -> str:
    import os
    return os.environ.get("ADS_DEV_KEY") or (Path.home() / ".ads" / "dev_key").read_text().strip()


def ads(query: str) -> list[dict]:
    docs, start = [], 0
    while True:
        url = "https://api.adsabs.harvard.edu/v1/search/query?" + urllib.parse.urlencode(
            {"q": query, "fl": FIELDS, "rows": 200, "start": start, "sort": "bibcode asc"})
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token()}"})
        resp = json.load(urllib.request.urlopen(req))["response"]
        docs += resp["docs"]
        start += len(resp["docs"])
        if not resp["docs"] or start >= resp["numFound"]:
            return docs


def names_clause(star: dict) -> str:
    names = dict.fromkeys([star["ascii"], star["name"], *star.get("aliases", [])])  # ordered, unique
    return " OR ".join(f'"{n}"' for n in names)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    out = YEARS / str(args.year)
    if (out / "ads_results.json").exists() and not args.force:
        sys.exit(f"{out}/ads_results.json exists; screening refers to it. Use --force to re-run identification.")
    out.mkdir(parents=True, exist_ok=True)
    Q = json.loads(QUERIES.read_text())
    flt = Q["filter"].format(year=args.year)
    queries = {"Q1": f"{flt} {Q['Q1']}"}
    for s in json.loads(STARS.read_text()):
        queries[f"Q2:{s['id']}"] = f"{flt} {Q['Q2'].replace('{names}', names_clause(s))}"

    run = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    hits: dict[str, dict] = {}
    counts = {}
    for qid, q in queries.items():
        docs = ads(q)
        counts[qid] = len(docs)
        for d in docs:
            h = hits.setdefault(d["bibcode"], {
                "bibcode": d["bibcode"], "title": (d.get("title") or [""])[0],
                "abstract": d.get("abstract", ""), "year": int(d["year"]),
                "authors": d.get("author", [])[:3], "n_authors": len(d.get("author", [])),
                "pub": d.get("pub"), "volume": d.get("volume"), "page": (d.get("page") or [None])[0],
                "doi": (d.get("doi") or [None])[0], "doctype": d.get("doctype"),
                "arxiv": next((i.split(":", 1)[1] for i in d.get("identifier", []) if i.lower().startswith("arxiv:")), None),
                "queries": [],
            })
            h["queries"].append(qid)
        print(f"{qid}: {len(docs)}", flush=True)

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
    print(f"{len(hits)} unique hits -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
