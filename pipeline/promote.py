"""Promote included papers into the corpus, resolving their targets to stars.

Reads extractions/<bibcode>.json and, for every paper whose full-text
extraction decided `include`, looks up each target name in SIMBAD (Sesame for
position, type and main identifier; the SIMBAD TAP service for aliases). Names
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
and are copied into the star's entry.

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


def fetch(url: str, timeout: int) -> bytes:
    """A CDS request, retried on network errors (timeouts, DNS). If every attempt fails the run stops: a name
    left unresolved by an outage would get an id made from the name, not the one SIMBAD would give it."""
    for wait in (*RETRY_WAITS, None):
        try:
            return urllib.request.urlopen(url, timeout=timeout).read()
        except OSError as e:
            if wait is None:
                raise SystemExit(f"promote: CDS unreachable after {len(RETRY_WAITS) + 1} attempts ({e}); "
                                 "nothing written, re-run later") from e
            log("promote", f"CDS request failed ({e}); retrying in {wait} s")
            time.sleep(wait)


def sesame(name: str) -> dict | None:
    url = "https://cds.unistra.fr/cgi-bin/nph-sesame/-oxp/S?" + urllib.parse.quote(name)
    root = ET.fromstring(fetch(url, timeout=30))
    r = root.find(".//Resolver")
    if r is None or r.find("oname") is None:
        return None
    return {"main_id": r.findtext("oname"), "otype": r.findtext("otype"), "jpos": r.findtext("jpos"),
            "ra_deg": float(r.findtext("jradeg")), "dec_deg": float(r.findtext("jdedeg"))}


def aliases(main_id: str) -> list[str]:
    q = ("SELECT i2.id FROM ident AS i1 JOIN ident AS i2 ON i2.oidref = i1.oidref "
         f"WHERE i1.id = '{main_id.replace(chr(39), chr(39) * 2)}'")
    url = "https://simbad.cds.unistra.fr/simbad/sim-tap/sync?" + urllib.parse.urlencode(
        {"request": "doQuery", "lang": "adql", "format": "json", "query": q})
    return sorted(row[0] for row in json.load(urllib.request.urlopen(url, timeout=60))["data"])


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9+]+", "-", " ".join(CAT_PREFIX.sub("", name).split()).lower()).strip("-")


def resolve(name: str) -> dict:
    for pre in PREFIXES:
        hit = sesame(pre + name)
        time.sleep(0.3)
        if hit:
            return {**hit, "resolved_by": pre + name}
    return {}


def main() -> None:
    overrides = json.loads(OVERRIDES.read_text()) if OVERRIDES.exists() else {}
    included: dict[str, dict] = {}
    for f in sorted((ROOT / "extractions").glob("*.json")):
        d = json.loads(f.read_text())
        ext = d.get("extraction") or {}
        if d.get("ok") and ext.get("eligibility", {}).get("decision") == "include":
            included[d["bibcode"]] = {"targets": ext["targets"], "year": d.get("year")}

    stars = {s["id"]: s for s in json.loads(STARS.read_text())}
    by_name = {n: s["id"] for s in stars.values() for n in s.get("names_seen", [])}
    paper_stars: dict[str, list[str]] = {}
    target_ids: dict[str, dict[str, str]] = {}
    for bib, r in sorted(included.items()):
        ids = []
        for name in r["targets"]:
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
                    try:
                        star["aliases"] = [" ".join(CAT_PREFIX.sub("", a).split()) for a in aliases(hit["main_id"])][:15]
                    except OSError:
                        star["aliases"] = []
                elif not hit:
                    star.setdefault("resolved", False)
                    star.setdefault("name", name)
                    star.setdefault("type", ov.get("type") or "Evolved massive star")
                    star.setdefault("aliases", [])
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
        log("promote", f"{bib}: {', '.join(f'{n} -> {i}' for n, i in zip(r['targets'], ids)) or 'no targets'}")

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
