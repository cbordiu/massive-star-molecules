"""Audit Category I: Systematic checks across quantities, telescope derivation, Bayer names, multiplicity, audit verdicts, and species-vs-quote."""

import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, load_atlas, load_extractions


def main() -> None:
    sys.path.insert(0, str(ROOT / "pipeline"))
    import build_site
    import classify

    atlas = load_atlas()
    extractions = load_extractions()
    records = atlas["records"]

    print("=== I1. Telescope derivation (`telescopes(facility)`): false matches & unrecognised common facilities ===")
    fac_to_tels = defaultdict(int)
    for r in records:
        fac_to_tels[(r["facility"], tuple(r.get("telescopes", [])))] += 1
    for p in atlas["papers"]:
        for star, bdata in p.get("by_star", {}).items():
            for o in bdata.get("observations", []):
                fac_to_tels[(o.get("facility", ""), tuple(o.get("telescopes", [])))] += 1

    for (fac, tels), cnt in sorted(fac_to_tels.items()):
        # Check potential false matches (e.g. KPNO Phoenix -> Gemini, McDonald IGRINS -> Gemini, GTC EMIR -> IRAM 30 m, etc.)
        if "Gemini" in tels and re.search(r"KPNO|Kitt Peak|2\.1\s*m|4\s*m|McDonald|DCT|Discovery", fac, re.I) and not re.search(r"Gemini", fac, re.I):
            print(f"  FALSE_TEL_GEMINI (n={cnt}): fac={fac!r} -> tels={list(tels)}")
        if "IRAM 30 m" in tels and not re.search(r"IRAM|30\s*m|Pico Veleta", fac, re.I):
            print(f"  CHECK_TEL_IRAM30 (n={cnt}): fac={fac!r} -> tels={list(tels)}")
        if "VLT" in tels and not re.search(r"VLT|ESO|UT[1-4]|Paranal|SINFONI|CRIRES|ISAAC|UVES|VISIR|NACO", fac, re.I):
            print(f"  CHECK_TEL_VLT (n={cnt}): fac={fac!r} -> tels={list(tels)}")
        if "NOT" in tels and not re.search(r"Nordic|Sofin|ALFOSC|\bNOT\b", fac):
            print(f"  CHECK_TEL_NOT (n={cnt}): fac={fac!r} -> tels={list(tels)}")
        if "ARO SMT / 12 m" in tels and re.search(r"NRAO 11|Kitt Peak 11", fac, re.I):
            print(f"  CHECK_TEL_ARO (n={cnt}): fac={fac!r} -> tels={list(tels)}")

    # Summarise top unrecognised facilities (`tels == ()`)
    unrec = Counter()
    for (fac, tels), cnt in fac_to_tels.items():
        if not tels and fac.strip():
            unrec[fac] += cnt
    print("  Top unrecognised facility strings (tels=[]):")
    for fac, cnt in unrec.most_common(35):
        print(f"    n={cnt:3d}: {fac!r}")

    print("\n=== I2. Bayer `display_name()` failures in `atlas.js` stars ===")
    for s in atlas["stars"]:
        if re.match(r"^(alf|bet|gam|del|eps|zet|eta|tet|iot|kap|lam|mu|nu|ksi|xi|omi|pi|rho|sig|tau|ups|phi|chi|psi|ome)\.?(\d{0,2})\s+[A-Z]", s["name"]):
            print(f"  BAYER_NOT_CONVERTED: id={s['id']} name={s['name']!r} simbad_id={s.get('simbad_id')!r}")

    print("\n=== I3. Record `quantities` rule violations ===")
    for r in records:
        st = r["status"]
        sp = r["species"]
        qtys = r.get("quantities", [])
        kind_methods = Counter()
        for qi, q in enumerate(qtys):
            kind = q["kind"]
            val = q["value"]
            lim = q["limit"]
            unit = q["unit"]
            meth = q["method"]
            kind_methods[(kind, meth)] += 1

            # 1) integrated_intensity on a `detected` record (schema: only for upper limit of not_detected or tentative)
            if kind == "integrated_intensity" and st == "detected":
                print(f"  INT_INTENSITY_ON_DETECTED: {r['id']} ({sp}) qty #{qi}: val={val!r} lim={lim} unit={unit!r}")

            # 2) per-line flux / brightness temp / line width / velocity stored under `other` on a `detected` record!
            if kind == "other" and st == "detected":
                if re.search(r"\b(Jy|K\s*km|W\s*m-2|erg\s*s-1\s*cm-2|flux|intensity|antenna temp|brightness temp|FWHM|line\s*width)\b", unit + " " + meth, re.I) and not re.search(r"mass|loss|density|rate|luminosity|photon|radius|size|time|age", unit + " " + meth, re.I):
                    print(f"  PER_LINE_OTHER_ON_DETECTED: {r['id']} ({sp}) qty #{qi}: val={val!r} lim={lim} unit={unit!r} meth={meth!r}")

            # 3) `not_detected` record with a quantity whose limit != 'upper'!
            if st == "not_detected" and lim != "upper":
                print(f"  NONDET_NON_UPPER_QTY: {r['id']} ({sp}) qty #{qi}: kind={kind} val={val!r} lim={lim} unit={unit!r}")

            # 4) `abundance` whose unit says relative to CO / SiO / another molecule (not H2 or H)!
            if kind == "abundance" and re.search(r"\b(CO|SiO|H2O|OH|HCN|CS|SO|dust)\b", unit) and not re.search(r"\bH2?\b|hydrogen|nuclei", unit, re.I):
                print(f"  ABUNDANCE_NOT_REL_H2: {r['id']} ({sp}) qty #{qi}: val={val!r} unit={unit!r} meth={meth!r}")

            # 5) `abundance_ratio` whose unit is relative to H2 or H, or is actually an isotopic ratio!
            if kind == "abundance_ratio":
                if re.fullmatch(r"\s*(relative to H2|relative to H|/\s*H2|X\(.*?\))\s*", unit, re.I):
                    print(f"  ABUND_RATIO_REL_H2: {r['id']} ({sp}) qty #{qi}: val={val!r} unit={unit!r}")
                if re.search(r"\b(12C/13C|13C|17O|18O|29Si|30Si|33S|34S|15N|37Cl)\b", unit) and atlas["species"][sp]["parent"] in unit:
                    # Check if both sides have the same parent species -> should be isotopic_ratio!
                    pass

            # 6) `isotopic_ratio` or `abundance_ratio` attached to the DENOMINATOR species instead of numerator!
            if kind in ("abundance_ratio", "isotopic_ratio"):
                m_rat = re.match(r"^\s*\[?([A-Za-z0-9+]+)\]?\s*/\s*\[?([A-Za-z0-9+]+)\]?(?:\s|$)", unit)
                if m_rat:
                    num_sp, den_sp = m_rat.group(1), m_rat.group(2)
                    try:
                        nk, np, _ = build_site.canonical(num_sp)
                        dk, dp, _ = build_site.canonical(den_sp)
                        if dk == sp and nk != sp:
                            print(f"  RATIO_ON_DENOMINATOR: {r['id']} (rec.sp={sp}) qty #{qi}: {kind} val={val!r} unit={unit!r}")
                    except ValueError:
                        pass

            # 7) Range (`limit == 'range'`) where min > max!
            if lim == "range":
                parts = re.split(r"\s+-\s+|–", val)
                if len(parts) == 2:
                    try:
                        lo, hi = float(parts[0].strip()), float(parts[1].strip())
                        if lo > hi:
                            print(f"  RANGE_MIN_GT_MAX: {r['id']} ({sp}) qty #{qi}: kind={kind} val={val!r}")
                    except ValueError:
                        pass

        # 8) Duplicate (kind, method) in same record
        for (kind, meth), cnt in kind_methods.items():
            if cnt > 1:
                print(f"  DUP_KIND_METHOD_IN_REC: {r['id']} ({sp}): kind={kind} meth={meth!r} count={cnt}")

    print("\n=== I4. Check `audit` failures in atlas.js records & observations (`not_found`, `in_quote=False`) ===")
    for r in records:
        aud = r.get("audit") or {}
        qverd = (aud.get("quote") or {}).get("verdict")
        if qverd in ("not_found", "fuzzy"):
            print(f"  REC_QUOTE_AUDIT_{qverd.upper()}: {r['id']} ({r['species']}): sim={(aud.get('quote') or {}).get('similarity')} quote={r['evidence']['quote'][:100]!r}")
        for vi, va in enumerate(aud.get("values") or []):
            vverd = (va.get("quote") or {}).get("verdict")
            if vverd == "not_found" or not va.get("in_quote", True):
                print(f"  QTY_AUDIT_FAIL: {r['id']} ({r['species']}) val #{vi}: verdict={vverd} in_quote={va.get('in_quote')} val={va.get('value')!r}")

    print("\n=== I5. Check `classify.multiplicity_status` false positives/negatives on `binarity` parameters ===")
    for s in atlas["stars"]:
        for p in s.get("params", []):
            if p.get("param") == "binarity":
                ms = p.get("multiplicity")
                kn = p.get("key_number")
                val = p.get("value", "")
                note = p.get("note", "")
                # Flag if val says 'single' or 'no companion' or 'not a binary' yet ms == 'binary' or 'suspected'!
                if re.search(r"\bsingle\b|\bno\b|\bnot\b|\bwithout\b|\bunlikely\b|\bruled out\b|\breject", val + " " + note, re.I) and ms in ("binary", "multiple"):
                    print(f"  MULT_FALSE_BINARY: {p.get('bibcode')} {s['id']} -> ms={ms!r} kn={kn!r} | val={val!r} | note={note!r}")
                if ms is None:
                    print(f"  MULT_NONE: {p.get('bibcode')} {s['id']} -> ms=None | val={val!r} | note={note!r}")

    print("\n=== I6. Check species vs quote isotopologue mismatch (e.g. quote says 13CO/C18O/29SiO ONLY, record says CO/SiO) ===")
    for r in records:
        sp = r["species"]
        raw = r["species_raw"]
        q = r["evidence"]["quote"]
        if sp == "CO" and re.search(r"13\s*CO|C\s*18\s*O|C\s*17\s*O", q) and not re.search(r"(?<!13)(?<!14)\bCO\b|12\s*CO", re.sub(r"13\s*CO", "", q)):
            print(f"  ISO_QUOTE_MISMATCH_CO: {r['id']} raw={raw!r} sp={sp!r} quote={q!r}")
        if sp == "SiO" and re.search(r"(?:29|30)\s*SiO|Si\s*(?:17|18)\s*O", q) and not re.search(r"(?<!29)(?<!30)\bSiO\b|28\s*SiO", re.sub(r"(?:29|30)\s*SiO", "", q)):
            print(f"  ISO_QUOTE_MISMATCH_SIO: {r['id']} raw={raw!r} sp={sp!r} quote={q!r}")
        if sp == "HCN" and re.search(r"H\s*13\s*CN|HC\s*15\s*N", q) and not re.search(r"(?<!13)\bHCN\b|H\s*12\s*CN", re.sub(r"H\s*13\s*CN", "", q)):
            print(f"  ISO_QUOTE_MISMATCH_HCN: {r['id']} raw={raw!r} sp={sp!r} quote={q!r}")


if __name__ == "__main__":
    main()
