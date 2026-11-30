"""Audit Category C: Records against their searches (facility mismatch, transition outside search GHz, missing search links, out-of-range indices, unused searches)."""

import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, load_atlas, load_extractions

C_UM_GHZ = 299792.458

# Standard rest frequencies (GHz) for common molecular lines when no explicit frequency is written in `transitions`
KNOWN_LINE_GHZ = [
    # OH masers
    (re.compile(r"\b1612(?:\.\d+)?\s*MHz|\b1612\b"), "OH", 1.612),
    (re.compile(r"\b1665(?:\.\d+)?\s*MHz|\b1665\b"), "OH", 1.665),
    (re.compile(r"\b1667(?:\.\d+)?\s*MHz|\b1667\b"), "OH", 1.667),
    (re.compile(r"\b1720(?:\.\d+)?\s*MHz|\b1720\b"), "OH", 1.720),
    (re.compile(r"\b4660\b"), "OH", 4.660),
    (re.compile(r"\b4750\b"), "OH", 4.751),
    (re.compile(r"\b4765\b"), "OH", 4.766),
    (re.compile(r"\b6016\b"), "OH", 6.017),
    (re.compile(r"\b6030\b"), "OH", 6.031),
    (re.compile(r"\b6035\b"), "OH", 6.035),
    (re.compile(r"\b6049\b"), "OH", 6.049),
    # H2O
    (re.compile(r"6\s*\(?\s*1\s*,?\s*6\s*\)?\s*[-–→>]\s*5\s*\(?\s*2\s*,?\s*3\s*\)?|\b616\s*[-–→>]\s*523\b|1\.35\s*cm"), "H2O", 22.235),
    (re.compile(r"3\s*\(?\s*1\s*,?\s*3\s*\)?\s*[-–→>]\s*2\s*\(?\s*2\s*,?\s*0\s*\)?|\b313\s*[-–→>]\s*220\b"), "H2O", 183.310),
    (re.compile(r"10\s*\(?\s*2\s*,?\s*9\s*\)?\s*[-–→>]\s*9\s*\(?\s*3\s*,?\s*6\s*\)?|\b1029\s*[-–→>]\s*936\b"), "H2O", 321.226),
    (re.compile(r"5\s*\(?\s*1\s*,?\s*5\s*\)?\s*[-–→>]\s*4\s*\(?\s*2\s*,?\s*2\s*\)?|\b515\s*[-–→>]\s*422\b"), "H2O", 325.153),
    # NH3 inversion
    (re.compile(r"^\(?1\s*,\s*1\)?$|J\s*,?\s*K\s*\)?\s*=\s*\(?\s*1\s*,\s*1"), "NH3", 23.694),
    (re.compile(r"^\(?2\s*,\s*2\)?$|J\s*,?\s*K\s*\)?\s*=\s*\(?\s*2\s*,\s*2"), "NH3", 23.723),
    (re.compile(r"^\(?3\s*,\s*3\)?$|J\s*,?\s*K\s*\)?\s*=\s*\(?\s*3\s*,\s*3"), "NH3", 23.870),
    (re.compile(r"^\(?4\s*,\s*4\)?$|J\s*,?\s*K\s*\)?\s*=\s*\(?\s*4\s*,\s*4"), "NH3", 24.139),
    (re.compile(r"^\(?6\s*,\s*6\)?$|J\s*,?\s*K\s*\)?\s*=\s*\(?\s*6\s*,\s*6"), "NH3", 25.056),
    # H2 near-IR / mid-IR rovibrational & pure rotational
    (re.compile(r"\b1\s*[-–]\s*0\s*S\s*\(\s*1\s*\)"), "H2", C_UM_GHZ / 2.1218),
    (re.compile(r"\b1\s*[-–]\s*0\s*S\s*\(\s*0\s*\)"), "H2", C_UM_GHZ / 2.2233),
    (re.compile(r"\b1\s*[-–]\s*0\s*S\s*\(\s*2\s*\)"), "H2", C_UM_GHZ / 2.0338),
    (re.compile(r"\b2\s*[-–]\s*1\s*S\s*\(\s*1\s*\)"), "H2", C_UM_GHZ / 2.2477),
    (re.compile(r"\b0\s*[-–]\s*0\s*S\s*\(\s*0\s*\)|^S\(0\)$"), "H2", C_UM_GHZ / 28.219),
    (re.compile(r"\b0\s*[-–]\s*0\s*S\s*\(\s*1\s*\)|^S\(1\)$"), "H2", C_UM_GHZ / 17.035),
    (re.compile(r"\b0\s*[-–]\s*0\s*S\s*\(\s*2\s*\)|^S\(2\)$"), "H2", C_UM_GHZ / 12.279),
    (re.compile(r"\b0\s*[-–]\s*0\s*S\s*\(\s*3\s*\)|^S\(3\)$"), "H2", C_UM_GHZ / 9.665),
    # CO IR bandheads
    (re.compile(r"first[- ]overtone|band\s*heads?|2\s*[-–]\s*0\s*band|Δv\s*=\s*2", re.I), "CO", C_UM_GHZ / 2.2935),
    (re.compile(r"first[- ]overtone|band\s*heads?|2\s*[-–]\s*0\s*band|Δv\s*=\s*2", re.I), "13CO", C_UM_GHZ / 2.3448),
    (re.compile(r"fundamental|v\s*=\s*1\s*[-–]\s*0|1\s*[-–]\s*0\s*[RP]\s*\(", re.I), "CO", C_UM_GHZ / 4.66),
    (re.compile(r"first[- ]overtone|2\s*[-–]\s*0\s*band", re.I), "SiO", C_UM_GHZ / 4.004),
]

ROTOR_B = {
    "CO": 57.636, "13CO": 55.101, "C18O": 54.891, "C17O": 56.180,
    "SiO": 21.712, "29SiO": 21.449, "30SiO": 21.213, "Si17O": 21.0, "Si18O": 20.19,
    "HCN": 44.316, "H13CN": 43.170, "HC15N": 43.027,
    "HNC": 45.332, "HN13C": 43.545,
    "HCO+": 44.594, "H13CO+": 43.377,
    "CS": 24.496, "13CS": 23.124, "C34S": 24.103, "C33S": 24.293,
    "SiS": 9.077, "29SiS": 8.911, "30SiS": 8.755, "Si34S": 8.828,
    "HC3N": 4.549, "HC5N": 1.331, "N2H+": 46.587, "CN": 56.694, "13CN": 54.352,
    "PN": 23.495, "AlCl": 7.313, "NaCl": 6.513, "KCl": 3.842, "AlF": 16.488,
}


def estimate_transition_ghz(species: str, trans: str) -> list[float]:
    """Estimate frequency in GHz of a single transition string."""
    # Ignore if explicitly marked 'not observed'
    if re.search(r"not observed", trans, re.I):
        return []
    out = []
    # 1. Explicit frequency or wavelength in transition string
    for m in re.finditer(r"(?<![A-Za-z\d.])(\d+(?:\.\d+)?)\s*(THz|GHz|MHz|µm|μm|um|mm|cm|nm|Å)\b", trans, re.I):
        val = float(m.group(1))
        u = m.group(2).lower()
        if val <= 0:
            continue
        if u == "thz":
            out.append(val * 1e3)
        elif u == "ghz":
            out.append(val)
        elif u == "mhz":
            out.append(val / 1e3)
        elif u in ("µm", "μm", "um"):
            out.append(C_UM_GHZ / val)
        elif u == "mm":
            out.append(C_UM_GHZ / (val * 1e3))
        elif u == "cm":
            out.append(C_UM_GHZ / (val * 1e4))
        elif u == "nm":
            out.append(C_UM_GHZ / (val / 1e3))
        elif u == "å":
            out.append(C_UM_GHZ / (val / 1e4))
    if out:
        return out

    # 2. Known fixed lines
    for pat, sp_match, freq in KNOWN_LINE_GHZ:
        if species == sp_match and pat.search(trans):
            return [freq]

    # 3. Pure rotational J_up - J_low of linear rotors (ONLY if not rovibrational R/P/Q branch or Δv band!)
    if species in ROTOR_B and not re.search(r"band|overtone|[RPQ]\s*\(?\s*\d|Δv|v\s*=\s*\d+\s*[-–→]\s*\d+", trans, re.I):
        # Match J = u - l or bare u - l (not v = ...)
        m = re.search(r"(?:J\s*=\s*|N\s*=\s*|\(\s*|^)(\d{1,2})\s*(?:-|–|→|->)\s*(\d{1,2})(?:\s*\)|$|\b)", trans)
        if m:
            u_j, l_j = int(m.group(1)), int(m.group(2))
            if u_j == l_j + 1 and u_j >= 1:
                # Adjust slightly for v>=1 of SiO (~0.7% per v), tolerance will handle 3%
                return [2.0 * ROTOR_B[species] * u_j]

    return []


def main() -> None:
    sys.path.insert(0, str(ROOT / "pipeline"))
    import build_site

    atlas = load_atlas()
    extractions = load_extractions()

    papers_by_bib = {p["bibcode"]: p for p in atlas["papers"]}

    print("=== 1. Raw extractions: out-of-range observation indices, target mismatches, or empty observations ===")
    for bib, d in sorted(extractions.items()):
        ext = d.get("extraction") or {}
        if not (d.get("ok") and ext.get("eligibility", {}).get("decision") == "include"):
            continue
        obs_list = ext.get("observations")
        recs = ext.get("records", [])
        if obs_list is None:
            print(f"  NO_OBS_ARRAY_IN_EXT: {bib} ({len(recs)} records)")
            continue
        if len(obs_list) == 0 and len(recs) > 0:
            print(f"  EMPTY_OBS_ARRAY_IN_EXT: {bib} ({len(recs)} records)")
            continue

        used_obs_ext = set()
        for r_idx, r in enumerate(recs):
            robs = r.get("observations", [])
            if not robs:
                print(f"  REC_NO_OBS_IN_EXT: {bib} rec #{r_idx} target={r.get('target')!r} sp={r.get('species')!r} status={r.get('status')} fac={r.get('facility')!r}")
            for k in robs:
                used_obs_ext.add(k)
                if k < 0 or k >= len(obs_list):
                    print(f"  OBS_INDEX_OUT_OF_RANGE: {bib} rec #{r_idx} target={r.get('target')!r} sp={r.get('species')!r}: index {k} not in 0..{len(obs_list)-1}")
                else:
                    otargets = obs_list[k].get("targets", [])
                    if r.get("target") not in otargets:
                        print(
                            f"  OBS_TARGET_MISMATCH (dropped in atlas.js!): {bib} rec #{r_idx} target={r.get('target')!r} sp={r.get('species')!r} "
                            f"points to obs #{k} ({obs_list[k].get('facility')!r}) whose targets={otargets}"
                        )

        # Check unused observations in raw extraction
        for k, o in enumerate(obs_list):
            if k not in used_obs_ext:
                print(f"  UNUSED_OBS_IN_EXT: {bib} obs #{k} targets={o.get('targets')} fac={o.get('facility')!r} cov={o.get('spectral_coverage')!r}")

    print("\n=== 2. Atlas.js: per-(paper, star) unused searches and records with empty `observations` ===")
    recs_by_p_star = defaultdict(list)
    for r in atlas["records"]:
        recs_by_p_star[(r["bibcode"], r["star"])].append(r)

    for p in atlas["papers"]:
        bib = p["bibcode"]
        for star, bdata in p.get("by_star", {}).items():
            obs = bdata.get("observations", [])
            srecs = recs_by_p_star[(bib, star)]
            used = set()
            for r in srecs:
                if not r["observations"]:
                    print(f"  ATLAS_REC_NO_OBS: {r['id']} ({star} {r['species']}) has_cov={bdata.get('has_coverage')} n_star_obs={len(obs)} fac={r['facility']!r}")
                used.update(r["observations"])
            for k, o in enumerate(obs):
                if k not in used:
                    print(f"  ATLAS_UNUSED_SEARCH: {bib} star={star} search #{k}: fac={o.get('facility')!r} cov={o.get('spectral_coverage')!r} (star has {len(srecs)} records)")

    print("\n=== 3. Atlas.js: Record `telescopes`/`facility` vs pointed Search `telescopes`/`facility` mismatch ===")
    for r in atlas["records"]:
        bib, star = r["bibcode"], r["star"]
        obs_list = papers_by_bib[bib]["by_star"][star].get("observations", [])
        if not r["observations"]:
            continue
        linked = [obs_list[j] for j in r["observations"]]
        rec_tels = set(r.get("telescopes", []))
        obs_tels = {t for o in linked for t in o.get("telescopes", [])}
        # Flag if record names a telescope NOT in any of its linked searches!
        if rec_tels and obs_tels and not (rec_tels <= obs_tels):
            print(
                f"  TELESCOPE_MISMATCH: {r['id']} ({r['species']}): rec.fac={r['facility']!r} (tels={sorted(rec_tels)}) "
                f"vs search indices={r['observations']} search.facs={[o.get('facility') for o in linked]} (tels={sorted(obs_tels)})"
            )
        elif not rec_tels and not obs_tels:
            # Compare raw facility strings loosely
            rfac = r["facility"].lower()
            ofacs = " | ".join(o.get("facility", "").lower() for o in linked)
            rwords = {w for w in re.findall(r"[a-z]{3,}", rfac) if w not in ("and", "the", "telescope", "band", "spectrograph", "spectrometer", "receiver", "array")}
            owords = {w for w in re.findall(r"[a-z]{3,}", ofacs)}
            if rwords and owords and not (rwords & owords):
                print(f"  RAW_FAC_MISMATCH: {r['id']} ({r['species']}): rec.fac={r['facility']!r} vs search.facs={[o.get('facility') for o in linked]}")

    print("\n=== 4. Atlas.js: Record transitions outside the GHz range of EVERY search the record points to ===")
    for r in atlas["records"]:
        bib, star = r["bibcode"], r["star"]
        obs_list = papers_by_bib[bib]["by_star"][star].get("observations", [])
        if not r["observations"]:
            continue
        linked = [obs_list[j] for j in r["observations"]]
        # Gather all ghz intervals across linked searches; note if any linked search has empty ghz!
        any_empty_ghz = any(not o.get("ghz") for o in linked)
        intervals = [iv for o in linked for iv in o.get("ghz", [])]
        if not intervals:
            continue

        for tr in r.get("transitions", []):
            ests = estimate_transition_ghz(r["species"], tr)
            for f in ests:
                # Allow 4% margin + 2 GHz (to accommodate approximate 2*B*J, sidebands, or rounding)
                covered = any((lo * 0.95 - 2.0) <= f <= (hi * 1.05 + 2.0) for lo, hi in intervals)
                if not covered:
                    print(
                        f"  TRANS_OUTSIDE_GHZ {'(has_empty_search)' if any_empty_ghz else ''}: {r['id']} ({r['species']}) "
                        f"trans={tr!r} (~{f:.3f} GHz) not in {intervals} | searches={[(j, obs_list[j].get('facility'), obs_list[j].get('spectral_coverage'), obs_list[j].get('ghz_from')) for j in r['observations']]}"
                    )


if __name__ == "__main__":
    main()
