"""Exhaustive check of Category F: star classes vs paper text & SIMBAD, duplicates, aliases, doubtful stars."""

import json
import re
from common import ROOT, load_atlas, load_extractions, load_overrides, load_stars_json

TEXT_DIR = ROOT / "corpus" / "text"


def get_pages(bib: str) -> dict[int, str]:
    for ext in (".md", ".layout.txt", ".txt"):
        p = TEXT_DIR / f"{bib}{ext}"
        if p.exists():
            txt = p.read_text(errors="replace")
            parts = re.split(r"\n?=== PAGE (\d+) ===\n?", txt)
            return {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
    return {}


def main():
    atlas = load_atlas()
    exts = load_extractions()
    overrides = load_overrides()
    stars_json = load_stars_json()

    print("=== 1. Queued / 0-record stars in stars.json and atlas.js ===")
    rec_counts = {}
    for r in atlas["records"]:
        rec_counts[r["star"]] = rec_counts.get(r["star"], 0) + 1
    for s in atlas["stars"]:
        if rec_counts.get(s["id"], 0) == 0 or s.get("status") != "curated":
            print(f"  ZERO_RECS: id={s['id']} name={s['name']!r} status={s.get('status')} found_in={s.get('found_in')} names_seen={s.get('names_seen')}")

    print("\n=== 2. Check ALL stars with type in ('Blue supergiant', 'Yellow supergiant', 'Emission-line star', 'B[e] star', 'LBV candidate', 'Evolved massive star') ===")
    for s in atlas["stars"]:
        if s["type"] in ("Blue supergiant", "Yellow supergiant", "Emission-line star", "B[e] star", "LBV candidate", "Evolved massive star"):
            print(f"\n  >> {s['id']} ({s['name']!r}): type={s['type']!r} src={s.get('type_source')} otype={s.get('otype')!r} simbad_type={s.get('simbad_type')!r}")
            print(f"     names_seen={s.get('names_seen')} found_in={s.get('found_in')}")
            for bib in s.get("found_in", []):
                ext = exts.get(bib, {}).get("extraction", {})
                print(f"     [{bib}] notes={ext.get('paper_notes', '')[:220]!r}")
                pages = get_pages(bib)
                for pno, ptxt in sorted(pages.items()):
                    for nm in s.get("names_seen", []) + [s["name"]]:
                        if nm in ptxt:
                            for line in ptxt.splitlines():
                                if nm in line and any(w in line.lower() for w in ("lbv", "b[e]", "hypergiant", "yhg", "supergiant", "rsg", "doradus", "wolf", "wr", "peculiar", "symbiotic", "herbig", "region", "stellar", "table")):
                                    print(f"       p.{pno}: {line.strip()[:220]}")
                            break

    print("\n=== 3. Check ALL stars without override where simbad_type != type ===")
    for s in atlas["stars"]:
        has_ov = any("type" in overrides.get(n, {}) for n in s.get("names_seen", []))
        if not has_ov and s.get("simbad_type") != s["type"]:
            print(f"  DIFF_NO_OV: {s['id']:26s} name={s['name']!r:22s} type={s['type']!r:22s} simbad_type={s.get('simbad_type')!r:22s} otype={s.get('otype')!r:5s} src={s.get('type_source')}")


if __name__ == "__main__":
    main()
