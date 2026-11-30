"""Deep follow-up checks for Category F (Stars) and Category H (Stellar parameters)."""

import math
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, load_atlas, load_extractions, load_overrides, load_papers_json, load_stars_json


def main() -> None:
    sys.path.insert(0, str(ROOT / "pipeline"))
    import classify

    atlas = load_atlas()
    stars = atlas["stars"]
    extractions = load_extractions()
    overrides = load_overrides()
    papers = load_papers_json()
    included_bibs = {p["bibcode"] for p in papers}

    print("=== F1. Stars in atlas.js whose found_in contains non-included papers or has 0 included papers ===")
    for s in stars:
        fin = s.get("found_in", [])
        bad_bibs = [b for b in fin if b not in included_bibs]
        good_bibs = [b for b in fin if b in included_bibs]
        n_recs = sum(1 for r in atlas["records"] if r["star"] == s["id"])
        if bad_bibs or not good_bibs or n_recs == 0:
            print(f"  GHOST_OR_EMPTY_STAR: id={s['id']} name={s['name']!r} status={s.get('status')} n_recs={n_recs} good_bibs={good_bibs} bad_bibs={bad_bibs}")

    print("\n=== F2. Prefix / edit-distance near-duplicate star IDs or names (e.g. hd-269599 vs hd-269599s) ===")
    all_norms = []
    for s in stars:
        names = {s["id"], s["name"], s.get("ascii", ""), s.get("simbad_id", "")} | set(s.get("aliases", [])) | set(s.get("names_seen", []))
        cleaned = {re.sub(r"[^a-z0-9]", "", n.lower()) for n in names if n}
        all_norms.append((s, cleaned))
    for i in range(len(all_norms)):
        s1, c1 = all_norms[i]
        for j in range(i + 1, len(all_norms)):
            s2, c2 = all_norms[j]
            # Check if any identifier in c1 is c2 + 1 trailing letter (like hd269599s vs hd269599)
            for a in c1:
                if len(a) >= 6:
                    for b in c2:
                        if len(b) >= 6 and a != b and (
                            (a[:-1] == b and a[-1].isalpha() and a[-2].isdigit())
                            or (b[:-1] == a and b[-1].isalpha() and b[-2].isdigit())
                        ):
                            print(f"  NEAR_DUP_NAME: {s1['id']} ({s1['name']!r}, seen={s1['names_seen']}) <-> {s2['id']} ({s2['name']!r}, seen={s2['names_seen']}) via {a!r} / {b!r}")

    print("\n=== F3. Every spectral_type parameter in the database where classify.MK misparses II/III/IV or misses no-space MK ===")
    for s in stars:
        sptypes = [p for p in s.get("params", []) if p.get("param") == "spectral_type"]
        for p in sptypes:
            val = p.get("value", "")
            cls = classify.class_from_sptype(val)
            parsed = classify.parse_sptype(val)
            # Check if val has II or III (not Ib-II or Ia-II) yet parsed['lum'] == 'I'
            if parsed["lum"] == "I" and re.search(r"\bI{2,3}\b", val):
                print(f"  MK_II_III_BUG: star={s['id']} (star.type={s['type']!r}, src={s['type_source']}) bib={p.get('bibcode')} val={val!r} -> parsed={parsed}, cls={cls!r}")
            # Check if val has Ia+ / I+ / hypergiant without space that parsed missed or downgraded
            if re.search(r"Ia\+|Ia0|I\+", val) and cls != "Yellow hypergiant" and parsed["temp"] in ("F", "G"):
                print(f"  YHG_MISSED_BY_MK: star={s['id']} (star.type={s['type']!r}) bib={p.get('bibcode')} val={val!r} -> parsed={parsed}, cls={cls!r}")

    print("\n=== F4. Stars whose papers call them a more specific class than atlas `type` (e.g. Yellow supergiant vs Yellow hypergiant, Blue supergiant vs LBV / B[e]SG) ===")
    for s in stars:
        # Check all sptypes and paper_notes for this star
        sptypes = [p.get("value", "") for p in s.get("params", []) if p.get("param") == "spectral_type"]
        implied_all = [classify.class_from_sptype(v) for v in sptypes]
        implied_counts = {c: implied_all.count(c) for c in set(implied_all) if c}
        # Also check paper_notes of single-target or multi-target papers
        notes_cls = set()
        for bib in s.get("found_in", []):
            if bib not in extractions:
                continue
            ext = extractions[bib].get("extraction") or {}
            if len(ext.get("targets", [])) == 1:
                nt = ext.get("paper_notes", "") + " " + ext.get("eligibility", {}).get("reason", "")
                for pat, cname in [
                    (r"\byellow hypergiant|\bYHG\b", "Yellow hypergiant"),
                    (r"\bluminous blue variable|\bLBV\b", "LBV"),
                    (r"B\[e\]\s*supergiant|\bsgB\[e\]", "B[e] supergiant"),
                    (r"\bWolf[- ]Rayet|\bWR\b", "Wolf-Rayet star"),
                    (r"\bred supergiant|\bRSG\b", "Red supergiant"),
                    (r"\bpost[- ]red supergiant|\bpost[- ]RSG\b", "Post-red supergiant"),
                ]:
                    if re.search(pat, nt, re.I):
                        notes_cls.add(cname)
        if s["type"] in ("Blue supergiant", "Yellow supergiant", "Emission-line star", "B[e] star", "Evolved massive star"):
            if notes_cls - {s["type"]} or set(implied_counts) - {s["type"]}:
                print(f"  BROAD_OR_WRONG_CLASS: {s['id']} ({s['name']!r}): current={s['type']!r} (src={s['type_source']}), otype={s.get('otype')!r}, implied_sptypes={implied_counts}, single_paper_notes={sorted(notes_cls)}, sptypes={sptypes[:6]}")

    print("\n=== H1. Exhaustive unit/scale check across ALL 4,656 stellar_parameters ===")
    for s in stars:
        sid = s["id"]
        sname = s["name"]
        for p in s.get("params", []):
            param = p["param"]
            val = p["value"]
            unit = p["unit"]
            num = p["numeric"]
            bib = p.get("bibcode")
            note = p.get("note", "")

            # Parse first number in val properly (handling scientific notation and ranges)
            m_first = re.search(r"(?<![\d^])([+-]?\d+(?:\.\d+)?(?:\s*[eE]\s*[+-]?\d+|\s*[×xX*]\s*10\s*\^?\s*[+-]?\d+)?)", val.replace(",", ""))
            v0 = None
            if m_first:
                raw_n = m_first.group(1)
                m_sci = re.match(r"([+-]?\d+(?:\.\d+)?)\s*[×xX*]\s*10\s*\^?\s*([+-]?\d+)", raw_n)
                try:
                    if m_sci:
                        v0 = float(m_sci.group(1)) * (10 ** float(m_sci.group(2)))
                    else:
                        v0 = float(re.sub(r"\s+", "", raw_n))
                except ValueError:
                    v0 = None

            # Check luminosity: numeric MUST be log10(L/Lsun) (~ 3.5 to 7.0)
            if param == "luminosity":
                if num is not None:
                    if num > 10 or num < 2:
                        print(f"  H_LUM_SCALE: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")
                    # Unit says L_sun (not log, not 10^x), but value itself is small (< 15), meaning value is log(L/Lsun) while unit says 'L_sun'!
                    if "log" not in unit.lower() and "10^" not in unit and "10^" not in val and "e" not in val.lower() and "×" not in val and "x" not in val.lower():
                        if v0 is not None and 2.5 <= v0 <= 7.5:
                            print(f"  H_LUM_UNIT_LOG_AS_LSUN: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")
                    # Unit says log L/L_sun, but value is > 100 (linear L!)
                    if "log" in unit.lower() and v0 is not None and v0 > 20:
                        print(f"  H_LUM_LINEAR_AS_LOG_UNIT: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")

            # Check teff: numeric MUST be in K (~ 1500 to 100000)
            elif param == "teff":
                if num is not None and (num < 1500 or num > 120000):
                    print(f"  H_TEFF_SCALE: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")
                if v0 is not None and v0 < 150 and "kk" not in unit.lower() and "log" not in unit.lower() and "e" not in val.lower() and "10^" not in val:
                    print(f"  H_TEFF_VAL_UNIT_MISMATCH: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")
                if "kk" in unit.lower():
                    print(f"  H_TEFF_KK_ENTRY: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")
                if "log" in unit.lower():
                    print(f"  H_TEFF_LOG_ENTRY: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")

            # Check distance: numeric MUST be in kpc
            elif param == "distance":
                u_low = unit.lower().strip()
                if u_low == "pc" and v0 is not None and num is not None:
                    # If v0 is e.g. 1.5 and unit is 'pc', paper meant kpc!
                    if v0 < 25:
                        print(f"  H_DIST_KPC_WRITTEN_AS_PC: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")
                    # If numeric == v0 (forgot /1000), numeric will be >= 50!
                    if abs(num - v0) < 1e-6 and v0 >= 25:
                        print(f"  H_DIST_PC_NOT_DIVIDED: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")
                elif u_low == "kpc" and v0 is not None and num is not None:
                    # If v0 >= 100 for a Galactic/LMC/SMC star, paper gave pc and extractor wrote kpc!
                    if v0 >= 80 and not any(x in sid or x in note.lower() for x in ("m31", "m33", "lggs", "d33", "hs80", "ngc-2403", "ic-10", "ngc-6822")):
                        print(f"  H_DIST_PC_WRITTEN_AS_KPC: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")
                    # Or if numeric == v0 / 1000 when unit is already kpc!
                    if v0 >= 0.1 and num < v0 / 100 and p["limit"] != "range":
                        print(f"  H_DIST_KPC_DIVIDED_BY_1000: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")
                elif u_low not in ("pc", "kpc"):
                    print(f"  H_DIST_OTHER_UNIT: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")

            # Check mass_loss_rate: numeric in M_sun/yr
            elif param == "mass_loss_rate":
                if "log" in unit.lower() or (v0 is not None and v0 < 0):
                    print(f"  H_MDOT_LOG_OR_NEG: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")
                if num is not None and (num > 0.1 or num < 1e-10):
                    print(f"  H_MDOT_EXTREME: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")

            # Check initial_mass / current_mass
            elif param in ("initial_mass", "current_mass"):
                if "log" in unit.lower() or (num is not None and (num < 1 or num > 250)):
                    print(f"  H_MASS_EXTREME: {bib} {sid} {param}: val={val!r} unit={unit!r} numeric={num} note={note!r}")

            # Check velocities
            elif param in ("expansion_velocity", "systemic_velocity"):
                if "km" not in unit.lower():
                    print(f"  H_VEL_NON_KMS_UNIT: {bib} {sid} {param}: val={val!r} unit={unit!r} numeric={num} note={note!r}")
                if param == "expansion_velocity" and num is not None and (num <= 0 or num > 3500):
                    print(f"  H_VEXP_EXTREME: {bib} {sid}: val={val!r} unit={unit!r} numeric={num} note={note!r}")


if __name__ == "__main__":
    main()
