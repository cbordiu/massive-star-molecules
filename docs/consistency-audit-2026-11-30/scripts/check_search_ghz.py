"""Audit Category B: Search frequencies (`ghz`) vs `spectral_coverage` and `facility`."""

import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, load_atlas, load_extractions

# Expected broad GHz ranges by facility/instrument keywords (conservative bounds to catch contradictions)
FACILITY_BOUNDS = [
    # Optical / UV spectrographs & telescopes
    (re.compile(r"\b(UVES|FEROS|HARPS|ESPaDOnS|HERMES|HIRES|MIKE|MAGE|echelle|coud[eé]|ALFOSC|FORS|ISIS|MUSE|CASLEO|Ritter|CFHT|WHT|NOT|du Pont|AAT|CTIO|KPNO 4|KPNO 2\.1|Lick|Shane|McDonald|DAO|Ondrejov|BTA|SAO)\b", re.I), 100_000, 1_100_000, "optical"),
    (re.compile(r"\b(HST|STIS|COS|GHRS|FOS|IUE|FUSE)\b", re.I), 100_000, 3_500_000, "uv/optical"),
    # Near-IR / Mid-IR
    (re.compile(r"\b(SINFONI|CRIRES|ISAAC|NACO|AMBER|GRAVITY|KMOS|GNIRS|Phoenix|IGRINS|FLAMINGOS|NIRSPEC|MOSFIRE|OSIRIS|SpeX|CSHELL|CGS4|UIST|SOFI|LBT|CHARA|Stratoscope|NIRI|NICMOS|WFC3)\b", re.I), 50_000, 400_000, "nir"),
    (re.compile(r"\b(VISIR|MIDI|MATISSE|T-ReCS|MICHELLE|TEXES|ISI|Spitzer|IRS|MIRI|NIRSpec|ISO[- ]?SWS|EXES|FORCAST|COMICS|TIMMI2)\b", re.I), 5_000, 350_000, "mir/nir"),
    # Far-IR / Sub-mm space/airborne
    (re.compile(r"\b(PACS|ISO[- ]?LWS|FIFI-LS)\b", re.I), 1_200, 6_500, "fir"),
    (re.compile(r"\b(SPIRE|HIFI|GREAT|SWAS|Odin)\b", re.I), 400, 6_000, "fir/thz"),
    # Sub-mm / mm interferometers & single dishes
    (re.compile(r"\b(ALMA)\b", re.I), 35, 960, "alma"),
    (re.compile(r"\b(SMA|ASTE|JCMT|CSO|APEX)\b", re.I), 150, 1_600, "submm"),
    (re.compile(r"\b(IRAM[- ]?30|NOEMA|PdBI|Plateau de Bure|SEST|ARO|SMT|NRAO 12|NRAO 11|FCRAO|PMO|CfA|NANTEN|OVRO|BIMA|CARMA|Hat Creek|OSO|TRAO|DRAO| Kitt Peak 12)\b", re.I), 18, 500, "mm"),
    (re.compile(r"\b(Nobeyama|NRO 45|Mopra)\b", re.I), 15, 250, "mm/cm"),
    # Radio / cm / VLBI
    (re.compile(r"\b(J?VLA|VLBA|MERLIN|e-MERLIN|ATCA|Effelsberg|Parkes|Yebes|KVN|KaVA|VERA|JVN|Japanese VLBI|EVN|LBA|GBT|Green Bank|NRAO 43|NRAO 140|Haystack|Pushchino|Nancay|Nan[çc]ay|Dwingeloo|HartRAO|Jodrell|Tidbinbilla|DSN|Warkworth|Medicina|Noto|Torun)\b", re.I), 1.0, 150, "radio"),
]


def main() -> None:
    sys.path.insert(0, str(ROOT / "pipeline"))
    import build_site

    atlas = load_atlas()
    extractions = load_extractions()

    # Deduplicate observations by (bibcode, facility, spectral_coverage, sensitivity, beam) across by_star,
    # while tracking all (star, search_index) pairs!
    unique_obs = defaultdict(list)
    total_star_obs = 0
    for p in atlas["papers"]:
        bib = p["bibcode"]
        for star, bdata in p.get("by_star", {}).items():
            for idx, o in enumerate(bdata.get("observations", [])):
                total_star_obs += 1
                key = (bib, o.get("facility", ""), o.get("spectral_coverage", ""), tuple(tuple(x) for x in o.get("ghz", [])), o.get("ghz_from", ""))
                unique_obs[key].append((star, idx, o))

    print(f"=== Total (paper, star, search) entries: {total_star_obs}; unique (paper, fac, cov, ghz): {len(unique_obs)} ===")

    print("\n=== 1. Facility vs GHz domain contradictions ===")
    for (bib, fac, cov, ghz, ghz_from), uses in sorted(unique_obs.items()):
        if not ghz:
            continue
        lo_all = min(x[0] for x in ghz)
        hi_all = max(x[1] for x in ghz)
        # Check against FACILITY_BOUNDS; if multiple facilities are named in one string (e.g. 'Herschel + VLA'), skip single-facility bound or check union
        matched_bounds = [(label, lo, hi) for pat, lo, hi, label in FACILITY_BOUNDS if pat.search(fac)]
        if matched_bounds:
            min_allowed = min(b[1] for b in matched_bounds)
            max_allowed = max(b[2] for b in matched_bounds)
            if lo_all < min_allowed or hi_all > max_allowed:
                stars_idx = [(u[0], u[1]) for u in uses]
                print(
                    f"  FAC_CONTRADICTION: {bib} {stars_idx[:3]} | fac={fac!r} | cov={cov!r} | "
                    f"ghz={list(ghz)} (from={ghz_from!r}) | expected=[{min_allowed}, {max_allowed}] ({[b[0] for b in matched_bounds]})"
                )

    print("\n=== 2. Suspicious low frequencies (< 18 GHz) or ultra-high frequencies (> 1,000,000 GHz) ===")
    for (bib, fac, cov, ghz, ghz_from), uses in sorted(unique_obs.items()):
        if not ghz:
            continue
        stars_idx = [(u[0], u[1]) for u in uses]
        for a, b in ghz:
            # Legitimate <18 GHz: OH ~1.6-1.73, CH ~3.3, H2CO ~4.83, excited OH ~4.6-6.1, CH3OH ~6.6-6.7 & 12.1-12.2, HC3N/HC5N ~9-15, VLA C/X/Ku bands
            is_known_cm = (1.55 <= a <= 1.75 and 1.55 <= b <= 1.75) or (4.6 <= a <= 6.8 and 4.6 <= b <= 6.8) or (12.1 <= a <= 12.3 and 12.1 <= b <= 12.3)
            if (a < 18.0 and not is_known_cm) or b > 900_000:
                print(f"  EXTREME_GHZ: {bib} {stars_idx[:3]} | fac={fac!r} | cov={cov!r} | interval=[{a}, {b}] in ghz={list(ghz)} (from={ghz_from!r})")

    print("\n=== 3. Large internal spread within a single search's ghz (max/min > 2.5) ===")
    for (bib, fac, cov, ghz, ghz_from), uses in sorted(unique_obs.items()):
        if not ghz:
            continue
        lo_all = min(x[0] for x in ghz)
        hi_all = max(x[1] for x in ghz)
        if lo_all > 0 and hi_all / lo_all > 2.5:
            stars_idx = [(u[0], u[1]) for u in uses]
            print(f"  WIDE_SPREAD_GHZ (ratio={hi_all/lo_all:.1f}): {bib} {stars_idx[:3]} | fac={fac!r} | cov={cov!r} | ghz={list(ghz)} (from={ghz_from!r})")

    print("\n=== 4. Searches using `ghz_from == 'band'` or `'lines'` or `'facility'` — inspect ALL of them! ===")
    for (bib, fac, cov, ghz, ghz_from), uses in sorted(unique_obs.items()):
        if ghz_from in ("band", "lines", "facility"):
            stars_idx = [(u[0], u[1]) for u in uses]
            print(f"  FROM_{ghz_from.upper()}: {bib} {stars_idx[:3]} | fac={fac!r} | cov={cov!r} | ghz={list(ghz)}")

    print("\n=== 5. Searches where coverage text has width/bandwidth/resolution/centered/velocity/quantum keywords and ghz_from=='text' ===")
    suspect_text_re = re.compile(
        r"\b(bandwidth|band\s*width|total|instantaneous|passband|window|spw|centered|centred|around|width|wide|res\.|resolution|channel|km\s*s|km/s|J\s*=|v\s*=|ν\s*=|\d{5,}\s*[Åå]|\d{5,}\s*nm)\b",
        re.I,
    )
    for (bib, fac, cov, ghz, ghz_from), uses in sorted(unique_obs.items()):
        if ghz_from == "text" and suspect_text_re.search(cov):
            stars_idx = [(u[0], u[1]) for u in uses]
            print(f"  SUSPECT_TEXT_COV: {bib} {stars_idx[:3]} | fac={fac!r} | cov={cov!r} | ghz={list(ghz)}")

    print("\n=== 6. Searches with EMPTY `ghz` (`[]`) — inspect ALL of them! ===")
    empty_count = 0
    for (bib, fac, cov, ghz, ghz_from), uses in sorted(unique_obs.items()):
        if not ghz:
            empty_count += 1
            stars_idx = [(u[0], u[1]) for u in uses]
            print(f"  EMPTY_GHZ: {bib} {stars_idx[:3]} | fac={fac!r} | cov={cov!r}")
    print(f"Total unique searches with empty ghz: {empty_count}")

    print("\n=== 7. Also check searches in extractions/<bib>.json that were dropped from atlas.js (e.g. target not matched) ===")
    for bib, d in sorted(extractions.items()):
        ext = d.get("extraction") or {}
        if not (d.get("ok") and ext.get("eligibility", {}).get("decision") == "include"):
            continue
        for k, o in enumerate(ext.get("observations", [])):
            ghz, src = build_site.search_coverage(o.get("spectral_coverage", ""), o.get("facility", ""))
            # Check if this observation appears in any star's by_star in atlas
            p_atlas = next((p for p in atlas["papers"] if p["bibcode"] == bib), None)
            if p_atlas:
                # Was k kept for any star?
                mine_all = set(p_atlas.get("target_ids", {}).keys())
                if not (mine_all & set(o.get("targets", []))):
                    print(f"  ORPHAN_OBS_IN_EXT: {bib} obs #{k} targets={o.get('targets')} (paper target_ids={p_atlas.get('target_ids')}): fac={o.get('facility')!r} cov={o.get('spectral_coverage')!r}")


if __name__ == "__main__":
    main()
