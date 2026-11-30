"""Exhaustive deep scan of Category B (`search_coverage` / `coverage_ghz` / `lines_ghz` / `letter_bands_ghz`) across all 761 unique searches."""

import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, load_atlas


def main() -> None:
    sys.path.insert(0, str(ROOT / "pipeline"))
    import build_site

    atlas = load_atlas()

    unique_obs = defaultdict(list)
    for p in atlas["papers"]:
        bib = p["bibcode"]
        for star, bdata in p.get("by_star", {}).items():
            for idx, o in enumerate(bdata.get("observations", [])):
                key = (bib, o.get("facility", ""), o.get("spectral_coverage", ""), tuple(tuple(x) for x in o.get("ghz", [])), o.get("ghz_from", ""))
                unique_obs[key].append((star, idx))

    print("=== B-Deep 1: Check EVERY search where `pending` in coverage_ghz grouped >=2 tokens into one unit, or comma/space anomalies ===")
    for (bib, fac, cov, ghz, ghz_from), uses in sorted(unique_obs.items()):
        # Check for:
        # a) comma used as decimal separator (e.g. '22,235 GHz' -> 22235 GHz!)
        if re.search(r"\d,\d{3}\s*GHz", cov, re.I):
            print(f"  DECIMAL_COMMA_GHZ: {bib} {uses[:3]} | fac={fac!r} | cov={cov!r} | ghz={list(ghz)}")
        # b) space inside number (e.g. '22.235 079 GHz', '83 15Å')
        if re.search(r"\d\.\d+\s+\d+\s*(?:GHz|MHz|THz|µm|μm|um|Å|nm)|\d{2,}\s+\d{1,2}\s*(?:Å|nm|GHz|MHz)", cov, re.I):
            print(f"  SPLIT_NUMBER_SPACE: {bib} {uses[:3]} | fac={fac!r} | cov={cov!r} | ghz={list(ghz)}")
        # c) bare wavelength band like '1 mm', '2 mm', '3 mm', '7 mm', '1.3 cm' converted via c/lambda to exact 299.792, 149.896, 99.931 GHz point!
        for a, b in ghz:
            if a == b and a in (299.792, 149.896, 99.931, 230.61, 42.827, 23.061, 22.207, 16.655, 299792.458):
                print(f"  NOMINAL_WAVELENGTH_POINT: {bib} {uses[:3]} | fac={fac!r} | cov={cov!r} | point={a} in ghz={list(ghz)} (from={ghz_from!r})")
                break
        # d) wavenumber cm-1 in coverage where cm-1 was ignored or misread
        if re.search(r"cm\s*(?:\^|-|⁻)\s*1", cov, re.I):
            print(f"  WAVENUMBER_COV: {bib} {uses[:3]} | fac={fac!r} | cov={cov!r} | ghz={list(ghz)} (from={ghz_from!r})")
        # e) OCR-corrupted unit or range separator (e.g. 'pm' for 'µm', '8' for 'Å', 'Â', '˚A', 'SYNm', '', etc.)
        if re.search(r"\b\d+(?:\.\d+)?\s*(?:pm|A\b|Â|˚A|SYNm)|\d\ufffd\d|\d+\.\d+\.\d+", cov):
            print(f"  OCR_UNIT_OR_RANGE: {bib} {uses[:3]} | fac={fac!r} | cov={cov!r} | ghz={list(ghz)} (from={ghz_from!r})")
        # f) Multiple letter bands in coverage where only ONE or partial was read, or radio letter band read as IR!
        if ghz_from == "band" or re.search(r"\b[JHKLMNQUWCVX][-\s]?bands?\b", cov, re.I):
            if ghz_from == "band" or not ghz:
                print(f"  LETTER_BAND_CHECK: {bib} {uses[:3]} | fac={fac!r} | cov={cov!r} | ghz={list(ghz)} (from={ghz_from!r})")
        # g) Two separate endpoints connected by 'and' or 'or' instead of '-' (e.g. '7.5 and 13.5 µm', '1250 and 3160Å') producing two points instead of a range!
        if ghz_from == "text" and len(ghz) == 2 and ghz[0][0] == ghz[0][1] and ghz[1][0] == ghz[1][1]:
            if re.search(r"\b(between|from)\b|\band\b", cov, re.I) and not re.search(r"\blines?\b|J\s*=|MHz|spw|cent", cov, re.I):
                print(f"  RANGE_AS_TWO_POINTS: {bib} {uses[:3]} | fac={fac!r} | cov={cov!r} | ghz={list(ghz)}")
        # h) lines_ghz with 'to' range (e.g. 'J = 2-1 to J = 6-5' -> misses intermediate 3-2, 4-3, 5-4!)
        if ghz_from == "lines" and re.search(r"\bto\b|\bthrough\b|–.*J", cov, re.I):
            print(f"  LINES_RANGE_ENDPOINTS_ONLY: {bib} {uses[:3]} | fac={fac!r} | cov={cov!r} | ghz={list(ghz)}")
        # i) 'K - 2.1 µm' where minus sign between K and 2.1 was read as a range or something!
        if re.search(r"[JHKLMNQ]\s*[-–−]\s*\d", cov):
            print(f"  BAND_DASH_NUMBER: {bib} {uses[:3]} | fac={fac!r} | cov={cov!r} | ghz={list(ghz)} (from={ghz_from!r})")


if __name__ == "__main__":
    main()
