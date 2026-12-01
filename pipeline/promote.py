"""Promote included papers into the corpus, resolving their targets to stars.

Reads extractions/<bibcode>.json and, for every paper whose full-text
extraction decided `include`, looks up each target name in SIMBAD (Sesame for
position, type and main identifier; the SIMBAD TAP service for aliases), falling
back to a mirror (CfA for Sesame) when CDS does not answer. Names
of the same object become one star. The lookup is deterministic, and each star
records which string resolved it and which papers named it.

Writes (all generated, never edited by hand):
  pipeline/stars.json   the discovered stars (site display list and phase-2 input)
  corpus/papers.json    ADS metadata of the included papers, with their star ids
                        and the star each target name resolved to (`target_ids`)
  corpus/bibcodes.txt   one line per included paper: bibcode, star ids, title

A name SIMBAD does not know is tried with catalogue prefixes (LGGS, 2MASS);
if none resolves it, the star is kept with `resolved: false` and an id made
from the name. Hand fixes (the SIMBAD query string for a name, or a class more
specific than SIMBAD's) go in `pipeline/star_overrides.json`, each with a reason,
and are copied into the star's entry. A `drop` override takes a target out of the
atlas (its paper stays included for its other targets).

Usage:
    python pipeline/promote.py
"""

import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import fetch_corpus
from progress import log

ROOT = Path(__file__).resolve().parent.parent
YEARS = ROOT / "corpus" / "years"
STARS = ROOT / "pipeline" / "stars.json"
OVERRIDES = ROOT / "pipeline" / "star_overrides.json"
PREFIXES = ["", "LGGS ", "2MASS ", "[MPH2006] "]
OTYPES = {  # SIMBAD object type -> the class wording the site uses
    "s*r": "Red supergiant", "RSG": "Red supergiant", "s*y": "Yellow hypergiant", "YSG": "Yellow hypergiant",
    "s*b": "Blue supergiant", "BSG": "Blue supergiant", "LBV": "LBV", "LB?": "LBV candidate",
    "WR*": "Wolf-Rayet star", "WR?": "Wolf-Rayet candidate", "Be*": "B[e] star", "Em*": "Emission-line star",
}
CAT_PREFIX = re.compile(r"^(?:V\*|\*|NAME|EM\*|Cl\*|\*\*)\s+")


RETRY_WAITS = (5, 20, 60)  # seconds between attempts at a CDS request
# Mirrors of the same service, tried in order within each attempt; the one that last answered is tried first.
SESAME = ["https://cds.unistra.fr/cgi-bin/nph-sesame/-oxp/S?",
          "https://vizier.cfa.harvard.edu/viz-bin/nph-sesame/-oxp/S?"]
SESAME_CDS = urllib.parse.urlsplit(SESAME[0]).netloc  # fixed here: fetch() reorders SESAME during the run
SIMBAD_TAP = ["https://simbad.cds.unistra.fr/simbad/sim-tap/sync?",
              "https://simbad.u-strasbg.fr/simbad/sim-tap/sync?",
              "https://simbad.harvard.edu/simbad/sim-tap/sync?"]


def fetch(mirrors: list[str], query: str, timeout: int) -> tuple[bytes, str]:
    """A CDS request (mirror base + query), retried on network errors (timeouts, DNS); returns the answer and the
    mirror that gave it. If every mirror fails on every attempt the run stops: a name left unresolved by an outage
    would get an id made from the name, not the one SIMBAD would give it."""
    for wait in (*RETRY_WAITS, None):
        for base in list(mirrors):
            try:
                data = urllib.request.urlopen(base + query, timeout=timeout).read()
            except OSError as e:
                err = e
                log("promote", f"CDS request to {urllib.parse.urlsplit(base).netloc} failed ({e})")
                continue
            mirrors.remove(base)
            mirrors.insert(0, base)
            return data, base
        if wait is None:
            raise SystemExit(f"promote: CDS unreachable after {len(RETRY_WAITS) + 1} attempts on "
                             f"{len(mirrors)} mirror(s) ({err}); nothing written, re-run later") from err
        log("promote", f"retrying in {wait} s")
        time.sleep(wait)


def sesame(name: str) -> dict | None:
    data, base = fetch(SESAME, urllib.parse.quote(name), timeout=30)
    r = ET.fromstring(data).find(".//Resolver")
    if r is None or r.find("oname") is None:
        return None
    return {"main_id": r.findtext("oname"), "otype": r.findtext("otype"), "jpos": r.findtext("jpos"),
            "ra_deg": float(r.findtext("jradeg")), "dec_deg": float(r.findtext("jdedeg")),
            "sesame": urllib.parse.urlsplit(base).netloc}


def aliases(main_id: str) -> list[str]:
    q = ("SELECT i2.id FROM ident AS i1 JOIN ident AS i2 ON i2.oidref = i1.oidref "
         f"WHERE i1.id = '{main_id.replace(chr(39), chr(39) * 2)}'")
    data, _ = fetch(SIMBAD_TAP, urllib.parse.urlencode(
        {"request": "doQuery", "lang": "adql", "format": "json", "query": q}), timeout=60)
    return sorted(row[0] for row in json.loads(data)["data"])


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9+]+", "-", " ".join(CAT_PREFIX.sub("", name).split()).lower()).strip("-")


def resolve(name: str) -> dict:
    for pre in PREFIXES:
        hit = sesame(pre + name)
        time.sleep(0.3)
        if hit:
            return {**hit, "resolved_by": pre + name}
    return {}


def prune_unreferenced(stars: dict[str, dict], included: set[str]) -> list[str]:
    """Keep in each star's `found_in` only included papers, and remove the stars left with none (e.g. the targets
    of a paper amended to an exclusion since the last run). Returns the removed ids."""
    for star in stars.values():
        star["found_in"] = sorted(set(star.get("found_in", [])) & included)
    gone = sorted(sid for sid, star in stars.items() if not star["found_in"])
    for sid in gone:
        del stars[sid]
    return gone


def main() -> None:
    overrides = json.loads(OVERRIDES.read_text()) if OVERRIDES.exists() else {}
    included: dict[str, dict] = {}
    for f in sorted((ROOT / "extractions").glob("*.json")):
        d = json.loads(f.read_text())
        ext = d.get("extraction") or {}
        if d.get("ok") and ext.get("eligibility", {}).get("decision") == "include":
            included[d["bibcode"]] = {"targets": ext["targets"], "year": d.get("year")}

    stars = {s["id"]: s for s in json.loads(STARS.read_text())}
    # A `drop` override takes a target out of the atlas (e.g. a paper's RSG that is an AGB star): the name maps to
    # no star, so its records are not shown, and a star already known under it is removed. The paper stays
    # included for its other targets. Key the override by every name a paper writes for the star.
    dropped = {n for n, ov in overrides.items() if isinstance(ov, dict) and ov.get("drop")}
    for sid in [sid for sid, s in stars.items() if dropped & set(s.get("names_seen", []))]:
        other = sorted(set(stars[sid]["names_seen"]) - dropped)
        log("promote", f"{sid}: dropped by override" + (f"; also seen as {other}, which need one too" if other else ""))
        del stars[sid]
    by_name = {n: s["id"] for s in stars.values() for n in s.get("names_seen", [])}
    paper_stars: dict[str, list[str]] = {}
    target_ids: dict[str, dict[str, str]] = {}
    for bib, r in sorted(included.items()):
        ids = []
        for name in r["targets"]:
            if name in dropped:
                continue
            sid = by_name.get(name)
            if sid is None:
                ov = overrides.get(name, {})
                hit = resolve(ov.get("simbad_query", name))
                sid = slug(hit["main_id"]) if hit.get("main_id") else slug(name)
                star = stars.setdefault(sid, {
                    "id": sid, "status": "queued", "names_seen": [], "found_in": [],
                    "summary": "", "distance_kpc": None,
                })
                if hit.get("main_id") and "simbad_id" not in star:
                    ra, dec = (hit["jpos"].split(" ", 1) + [""])[:2] if hit.get("jpos") else ("", "")
                    star |= {"resolved": True, "simbad_id": hit["main_id"], "resolved_by": hit["resolved_by"],
                             "name": " ".join(CAT_PREFIX.sub("", hit["main_id"]).split()), "otype": hit.get("otype"),
                             "type": ov.get("type") or OTYPES.get(hit.get("otype"), "Evolved massive star"),
                             "ra": ra.replace(":", " "), "dec": dec.replace(":", " "),
                             "simbad": "https://simbad.cds.unistra.fr/simbad/sim-id?Ident="
                                       + urllib.parse.quote(hit["main_id"])}
                    if hit["sesame"] != SESAME_CDS:
                        star["sesame"] = hit["sesame"]  # resolved on a mirror, which may lag CDS
                    star["aliases"] = [" ".join(CAT_PREFIX.sub("", a).split()) for a in aliases(hit["main_id"])][:15]
                elif not hit:
                    star.setdefault("resolved", False)
                    star.setdefault("name", name)
                    star.setdefault("type", ov.get("type") or "Evolved massive star")
                    star.setdefault("aliases", [])
                    if urllib.parse.urlsplit(SESAME[0]).netloc != SESAME_CDS:
                        star["sesame"] = urllib.parse.urlsplit(SESAME[0]).netloc  # not found on a mirror: CDS may know it
                if ov:
                    star.setdefault("overrides", {})[name] = ov
                star["names_seen"] = sorted(set(star["names_seen"]) | {name})
                by_name[name] = sid
            star = stars[sid]
            star["found_in"] = sorted(set(star["found_in"]) | {bib})
            star["ascii"] = star["name"]
            target_ids.setdefault(bib, {})[name] = sid
            if sid not in ids:
                ids.append(sid)
        paper_stars[bib] = ids
        log("promote", f"{bib}: {', '.join(f'{n} -> {target_ids.get(bib, {}).get(n, "dropped")}' for n in r['targets']) or 'no targets'}")

    # A type or name override applies on every run, under any name a star was seen by, not only to the name that
    # created it. Without a name override a resolved star shows SIMBAD's main identifier.
    for star in stars.values():
        if star.get("simbad_id"):
            star["name"] = " ".join(CAT_PREFIX.sub("", star["simbad_id"]).split())
        for field in ("type", "name"):
            given = {n: overrides[n] for n in sorted(star["names_seen"]) if field in overrides.get(n, {})}
            if given:
                values = sorted({ov[field] for ov in given.values()})
                if len(values) > 1:
                    log("promote", f"{star['id']}: conflicting {field} overrides {values}; "
                                   f"using {next(iter(given.values()))[field]}")
                star[field] = next(iter(given.values()))[field]
                star.setdefault("overrides", {}).update(given)
        star["ascii"] = star["name"]

    for sid in prune_unreferenced(stars, set(included)):
        log("promote", f"{sid}: no included paper names it any more; removed")
    STARS.write_text(json.dumps(sorted(stars.values(), key=lambda s: s["id"]), indent=1, ensure_ascii=False) + "\n")
    log("promote", f"ADS metadata for {len(paper_stars)} paper(s)")
    papers = fetch_corpus.fetch_metadata(sorted(paper_stars)) if paper_stars else []
    for p in papers:
        p |= {"stars": paper_stars[p["bibcode"]], "target_ids": target_ids.get(p["bibcode"], {}),
              "search_year": included[p["bibcode"]]["year"], "control": False}
    (ROOT / "corpus" / "papers.json").write_text(json.dumps(papers, indent=1, ensure_ascii=False))
    lines = ["# Generated by pipeline/promote.py from the included papers of the search (docs/protocol.md). Do not edit."]
    lines += [f"{p['bibcode']:20} {','.join(p['stars']):40} # {p['title'][:70]}" for p in papers]
    (ROOT / "corpus" / "bibcodes.txt").write_text("\n".join(lines) + "\n")
    unresolved = [s["id"] for s in stars.values() if not s.get("resolved")]
    log("promote", f"{len(papers)} papers, {len(stars)} stars" + (f"; unresolved in SIMBAD: {unresolved}" if unresolved else ""))


if __name__ == "__main__":
    main()
