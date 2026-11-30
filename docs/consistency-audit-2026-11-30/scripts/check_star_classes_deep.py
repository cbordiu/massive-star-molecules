"""Deep audit of star classes (`type`) vs papers' own words, SIMBAD types, and doubtful massive-star status."""

import re
from common import ROOT, load_atlas, load_extractions, load_overrides

TEXT_DIR = ROOT / "corpus" / "text"


def read_paper_pages(bibcode: str) -> dict[int, str]:
    for ext in (".md", ".layout.txt", ".txt"):
        p = TEXT_DIR / f"{bibcode}{ext}"
        if p.exists():
            txt = p.read_text(errors="replace")
            parts = re.split(r"\n?=== PAGE (\d+) ===\n?", txt)
            pages = {}
            for i in range(1, len(parts) - 1, 2):
                pages[int(parts[i])] = parts[i + 1]
            return pages
    return {}


def main():
    atlas = load_atlas()
    exts = load_extractions()
    overrides = load_overrides()

    print("=== 1. All stars grouped by `type` and `type_source.from` ===")
    by_type = {}
    for s in atlas["stars"]:
        by_type.setdefault(s["type"], []).append(s)
    for t, lst in sorted(by_type.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        print(f"  {t:28s}: {len(lst)}")

    print("\n=== 2. Inspect EVERY star whose type is NOT Red supergiant / Wolf-Rayet star, OR lacks override when SIMBAD disagrees ===")
    for s in atlas["stars"]:
        sid = s["id"]
        tp = s["type"]
        src = s.get("type_source", {})
        otype = s.get("otype")
        sim_tp = s.get("simbad_type")
        has_ov = any("type" in overrides.get(n, {}) for n in s.get("names_seen", []))
        sptypes = [(p.get("bibcode"), p.get("value"), p.get("note", "")) for p in s.get("params", []) if p.get("param") == "spectral_type"]
        if (
            tp in ("Blue supergiant", "Yellow supergiant", "Emission-line star", "B[e] star", "Evolved massive star", "Luminous red nova remnant", "Red supergiant candidate")
            or (not has_ov and sim_tp and sim_tp != tp and sim_tp != "Evolved massive star")
            or otype in ("AB*", "Mi*", "C*", "S*", "PN", "pA*", "Y*O", "Or*", "Ae*", "HXB", "CV*", "Sy*", "OH*", "**")
        ):
            print(f"  STAR {sid:26s} | name={s['name']!r:22s} | type={tp!r:26s} | src={src} | otype={otype!r:5s} sim_tp={sim_tp!r:22s} | ov={has_ov} | found_in={s.get('found_in')} | sptypes={sptypes[:6]}")

    print("\n=== 3. Check 2013A&A...558A..17O Table 1 vs atlas star classes ===")
    pages = read_paper_pages("2013A&A...558A..17O")
    for pno, ptxt in sorted(pages.items()):
        if "Table 1" in ptxt or "LHA 120-S 59" in ptxt or "LHA 120-S 137" in ptxt:
            print(f"--- 2013A&A...558A..17O Page {pno} ---")
            for line in ptxt.splitlines():
                if "|" in line or "Table 1" in line or "B[e]" in line or "YHG" in line or "LBV" in line or "RSG" in line:
                    print("  ", line[:160])


if __name__ == "__main__":
    main()
