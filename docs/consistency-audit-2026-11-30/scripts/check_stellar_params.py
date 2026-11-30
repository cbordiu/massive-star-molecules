"""Audit Category H: Stellar parameters (impossible units/scales, value vs numeric mismatches, wrong target attachment, audit.in_paper=False)."""

import math
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_atlas, load_extractions

# Plausible physical bounds for `numeric` around evolved massive stars:
# teff: [1500, 150000] K (watch for kK -> 3.5 instead of 3500, or log Teff -> 4.2 instead of 15800!)
# luminosity: log10(L/Lsun) in [2.5, 7.5] (watch for linear L like 1e5 or 500000 put into numeric, or -5, or > 10!)
# distance: kpc in [0.05, 5000] (watch for pc put as kpc -> 1500 kpc for a Galactic star, or kpc put as pc -> 0.0015 kpc! LMC ~50 kpc, SMC ~60 kpc, M31 ~780 kpc, M33 ~850 kpc, NGC 6822 ~500 kpc, IC 10 ~700 kpc, Sextans A ~1400 kpc, NGC 2403 ~3200 kpc)
# initial_mass / current_mass: M_sun in [0.5, 500]
# mass_loss_rate: M_sun/yr in [1e-10, 1.0] (watch for log Mdot like -4.5 put into numeric!)
# expansion_velocity: km/s in [0.5, 5000] (watch for m/s -> 25000 km/s!)
# systemic_velocity: km/s in [-600, 1000]
# shell_mass: M_sun in [1e-8, 200]
# shell_size: check unit consistency
# radius: check unit consistency (R_sun vs AU vs cm)
# age: check unit consistency (Myr vs yr)


def parse_expected_numeric(param: str, val_str: str, unit_str: str) -> list[str]:
    """Check internal consistency between value, unit, and numeric."""
    issues = []
    return issues


def main() -> None:
    atlas = load_atlas()
    extractions = load_extractions()

    stars_by_id = {s["id"]: s for s in atlas["stars"]}

    total_params = 0
    for s in atlas["stars"]:
        total_params += len(s.get("params", []))
    print(f"=== Total stellar_parameters across {len(atlas['stars'])} stars: {total_params} ===")

    # Check if star_params/*.json exists or all come from extractions
    sp_dir = Path(__file__).resolve().parents[3] / "star_params"
    print(f"star_params dir exists: {sp_dir.exists()}")

    # 1. Check `audit.in_paper == False` in extractions
    print("\n=== 1. Stellar parameters with audit.in_paper == False ===")
    for bib, d in sorted(extractions.items()):
        ext = d.get("extraction") or {}
        if not (d.get("ok") and ext.get("eligibility", {}).get("decision") == "include"):
            continue
        for i, sp in enumerate(ext.get("stellar_parameters", [])):
            aud = sp.get("audit") or {}
            if aud.get("in_paper") is False:
                print(f"  NOT_IN_PAPER: {bib} param #{i} target={sp['target']!r} {sp['param']}={sp['value']!r} {sp['unit']!r} numeric={sp['numeric']} cited={sp['cited']!r}")

    # 2. Check target validity & multi-target parameter duplication / wrong target
    print("\n=== 2. Check parameter scales, units, and value-vs-numeric consistency ===")
    by_star_param = defaultdict(list)

    for s in atlas["stars"]:
        sid = s["id"]
        sname = s["name"]
        for idx, p in enumerate(s.get("params", [])):
            param = p["param"]
            val = p["value"]
            unit = p["unit"]
            num = p["numeric"]
            bib = p.get("bibcode", "?")
            by_star_param[(sid, param)].append(p)

            # Extract numbers from `value`
            nums_in_val = []
            for m in re.finditer(r"[+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?", val.replace(",", "")):
                try:
                    nums_in_val.append(float(m.group(0)))
                except ValueError:
                    pass

            # Parameter-specific checks
            if param == "teff":
                if num is None:
                    print(f"  TEFF_NULL_NUM: {bib} {sid} ({sname}): val={val!r} unit={unit!r}")
                elif num < 1500 or num > 150000:
                    print(f"  TEFF_OUT_OF_RANGE: {bib} {sid} ({sname}): val={val!r} unit={unit!r} numeric={num} note={p.get('note')!r}")
                # Check if unit is kK and numeric wasn't multiplied by 1000, or unit is K and value is e.g. 4.2 (log Teff) or 15 (kK)
                if num is not None and "kk" in unit.lower() and nums_in_val and abs(num - nums_in_val[0]) < 1e-6 and num < 200:
                    print(f"  TEFF_KK_NOT_SCALED: {bib} {sid}: val={val!r} unit={unit!r} numeric={num}")
                if num is not None and "log" in unit.lower() and num < 10:
                    print(f"  TEFF_LOG_NOT_CONVERTED: {bib} {sid}: val={val!r} unit={unit!r} numeric={num}")

            elif param == "luminosity":
                # Schema: "luminosity as log10(L/L_sun)"
                if num is None:
                    print(f"  LUM_NULL_NUM: {bib} {sid} ({sname}): val={val!r} unit={unit!r}")
                elif num < 3.0 or num > 7.5:
                    print(f"  LUM_OUT_OF_RANGE: {bib} {sid} ({sname}): val={val!r} unit={unit!r} numeric={num} note={p.get('note')!r}")
                # Check if value is linear L (e.g. 2.5e5) and numeric matches log10(val), or vice versa!
                if num is not None and nums_in_val and len(nums_in_val) == 1 and "10^" not in val:
                    v0 = nums_in_val[0]
                    if "log" in unit.lower() or "dex" in unit.lower():
                        if v0 > 0 and abs(num - v0) > 0.2:
                            print(f"  LUM_LOG_MISMATCH: {bib} {sid}: val={val!r} unit={unit!r} numeric={num}")
                    else:
                        # Unit does NOT say log (e.g. 'L_sun')
                        if 2.5 <= v0 <= 7.5 and abs(num - v0) < 0.05:
                            # Value is 5.3 with unit 'L_sun'! Paper probably gave log(L/Lsun) = 5.3 while extractor wrote unit='L_sun'!
                            print(f"  LUM_LOG_AS_LINEAR_UNIT: {bib} {sid} ({sname}): val={val!r} unit={unit!r} numeric={num} note={p.get('note')!r}")
                        elif v0 > 100 and abs(math.log10(v0) - num) > 0.15:
                            print(f"  LUM_CALC_MISMATCH: {bib} {sid} ({sname}): val={val!r} unit={unit!r} numeric={num} (log10={math.log10(v0):.2f})")

            elif param == "distance":
                # Schema: "distance in kpc"
                if num is None:
                    print(f"  DIST_NULL_NUM: {bib} {sid} ({sname}): val={val!r} unit={unit!r}")
                elif num <= 0 or num > 1000:
                    print(f"  DIST_EXTREME: {bib} {sid} ({sname}): val={val!r} unit={unit!r} numeric={num} note={p.get('note')!r}")
                # Check unit pc vs kpc vs Mpc!
                u_clean = unit.strip().lower()
                if u_clean == "pc" and nums_in_val:
                    expected = sum(nums_in_val[:2]) / len(nums_in_val[:2]) / 1000.0 if p["limit"] == "range" and len(nums_in_val) >= 2 else nums_in_val[0] / 1000.0
                    if num is not None and (num > expected * 5 or num < expected / 5):
                        print(f"  DIST_PC_KPC_ERROR: {bib} {sid} ({sname}): val={val!r} unit={unit!r} numeric={num} expected_kpc~={expected}")
                elif u_clean == "kpc" and nums_in_val:
                    v0 = nums_in_val[0]
                    if v0 >= 50 and sid not in ("m31-2014-ds1",) and not any(x in sname.lower() or x in sid for x in ("lmc", "smc", "woh", "lha", "rmc", "hd-26", "hd-3", "s-dor", "iras-04", "iras-05", "gm103", "sv-hv", "j004")):
                        print(f"  DIST_LARGE_GALACTIC_CHECK: {bib} {sid} ({sname}): val={val!r} unit={unit!r} numeric={num} note={p.get('note')!r}")
                    if num is not None and abs(num - v0) / max(v0, 1e-9) > 0.5 and p["limit"] != "range":
                        print(f"  DIST_NUM_MISMATCH: {bib} {sid} ({sname}): val={val!r} unit={unit!r} numeric={num}")
                elif "mpc" in u_clean and nums_in_val:
                    expected = nums_in_val[0] * 1000.0
                    if num is not None and (num > expected * 5 or num < expected / 5):
                        print(f"  DIST_MPC_KPC_ERROR: {bib} {sid} ({sname}): val={val!r} unit={unit!r} numeric={num} expected_kpc~={expected}")

            elif param in ("initial_mass", "current_mass"):
                if num is None or num <= 0.5 or num > 300:
                    print(f"  MASS_CHECK: {bib} {sid} ({sname}) {param}: val={val!r} unit={unit!r} numeric={num} note={p.get('note')!r}")

            elif param == "mass_loss_rate":
                # Schema: M_sun/yr
                if num is None:
                    print(f"  MDOT_NULL_NUM: {bib} {sid} ({sname}): val={val!r} unit={unit!r}")
                elif num <= 0 or num > 1.0 or num < 1e-10:
                    print(f"  MDOT_EXTREME: {bib} {sid} ({sname}): val={val!r} unit={unit!r} numeric={num} note={p.get('note')!r}")

            elif param == "expansion_velocity":
                if num is None or num <= 0 or num > 4000:
                    print(f"  VEXP_CHECK: {bib} {sid} ({sname}): val={val!r} unit={unit!r} numeric={num} note={p.get('note')!r}")
                if "m s" in unit.lower() and "km" not in unit.lower():
                    print(f"  VEXP_MS_UNIT: {bib} {sid} ({sname}): val={val!r} unit={unit!r} numeric={num}")

            elif param == "systemic_velocity":
                if num is None or abs(num) > 500:
                    print(f"  VSYS_CHECK: {bib} {sid} ({sname}): val={val!r} unit={unit!r} numeric={num} note={p.get('note')!r}")
                if "m s" in unit.lower() and "km" not in unit.lower():
                    print(f"  VSYS_MS_UNIT: {bib} {sid} ({sname}): val={val!r} unit={unit!r} numeric={num}")

            elif param in ("radius", "shell_size", "shell_mass", "age"):
                print_flag = False
                if num is not None and num < 0:
                    print_flag = True
                if print_flag:
                    print(f"  NEG_PARAM: {bib} {sid} {param}: val={val!r} unit={unit!r} numeric={num}")

    # 3. Cross-check dispersion within the SAME star across papers to catch 1000x unit errors or wrong-target attachments!
    print("\n=== 3. Large intra-star parameter discrepancies across papers (catches pc-as-kpc, wrong target, etc.) ===")
    for (sid, param), plist in sorted(by_star_param.items()):
        sname = stars_by_id[sid]["name"]
        nums = [(p["numeric"], p.get("bibcode"), p["value"], p["unit"], p.get("target"), p.get("note")) for p in plist if p["numeric"] is not None]
        if len(nums) < 2:
            continue
        vals = [x[0] for x in nums]
        if param == "distance":
            if min(vals) > 0 and max(vals) / min(vals) > 4.0:
                print(f"  INTRA_DIST_SPREAD {sid} ({sname}): {nums}")
        elif param == "teff":
            if min(vals) > 0 and max(vals) / min(vals) > 2.5:
                print(f"  INTRA_TEFF_SPREAD {sid} ({sname}): {nums}")
        elif param == "luminosity":
            if max(vals) - min(vals) > 1.2:
                print(f"  INTRA_LUM_SPREAD {sid} ({sname}): {nums}")
        elif param == "systemic_velocity":
            if max(vals) - min(vals) > 40.0:
                print(f"  INTRA_VSYS_SPREAD {sid} ({sname}): {nums}")

    # 4. Also check `radius`, `shell_size`, `shell_mass`, `age` units across the whole database!
    print("\n=== 4. Unit variety and numeric scales for radius, shell_size, shell_mass, age ===")
    for param in ("radius", "shell_size", "shell_mass", "age"):
        entries = []
        for s in atlas["stars"]:
            for p in s.get("params", []):
                if p["param"] == param:
                    entries.append((p.get("bibcode"), s["id"], p["value"], p["unit"], p["numeric"], p.get("note", "")))
        print(f"  -- {param} ({len(entries)} entries) --")
        for e in entries:
            # Print unusual units or scales
            bib, sid, val, unit, num, note = e
            if param == "radius" and (num is None or num > 5000 or num < 1 or "rsun" not in re.sub(r"[^a-z]", "", unit.lower()) and "r⊙" not in unit.lower() and "r_" not in unit.lower()):
                print(f"    RADIUS_UNIT_OR_SCALE: {e}")
            elif param == "shell_mass" and (num is None or num > 100 or "m" not in unit.lower()):
                print(f"    SHELL_MASS_CHECK: {e}")
            elif param == "age" and (num is None or "myr" not in unit.lower()):
                print(f"    AGE_UNIT_CHECK: {e}")

    # 5. Check multi-target papers where two DIFFERENT targets in the same paper were assigned the exact same stellar parameter or swapped parameters!
    print("\n=== 5. Check multi-target papers for parameter attachment issues ===")
    for bib, d in sorted(extractions.items()):
        ext = d.get("extraction") or {}
        if not (d.get("ok") and ext.get("eligibility", {}).get("decision") == "include"):
            continue
        targets = ext.get("targets", [])
        sps = ext.get("stellar_parameters", [])
        for i, sp in enumerate(sps):
            if sp["target"] not in targets:
                print(f"  TARGET_NOT_IN_TARGETS: {bib} sp #{i}: target={sp['target']!r} not in {targets}")
        # Check if note mentions a DIFFERENT target name!
        for i, sp in enumerate(sps):
            for other_t in targets:
                if other_t != sp["target"] and len(other_t) >= 4 and other_t in sp.get("note", ""):
                    print(f"  NOTE_MENTIONS_OTHER_TARGET: {bib} sp #{i}: target={sp['target']!r} param={sp['param']} val={sp['value']!r} note={sp['note']!r}")


if __name__ == "__main__":
    main()


def check_exact_math() -> None:
    atlas = load_atlas()
    print("\n=== 6. Unresolved stars & exact math value+unit vs numeric ===")
    for s in atlas["stars"]:
        if "269599" in str(s) or "111" in s["id"] or not s.get("resolved"):
            print(
                f"  UNRESOLVED_OR_MATCH: id={s['id']} name={s['name']!r} resolved={s.get('resolved')} "
                f"otype={s.get('otype')} type={s.get('type')!r} seen={s.get('names_seen')} papers={s.get('found_in')}"
            )

    for s in atlas["stars"]:
        sid = s["id"]
        for p in s.get("params", []):
            param, val, unit, num, bib = p["param"], p["value"], p["unit"], p["numeric"], p.get("bibcode")
            if param in ("spectral_type", "binarity"):
                continue
            u = unit.lower()
            vclean = re.split(r"[±]", val)[0].strip() if "±" in val else val.strip()
            m = re.fullmatch(r"[~≈<>≤≥\s]*([+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)", vclean.replace(",", ""))
            if not m:
                continue
            v = float(m.group(1))
            if num is None:
                if param in ("teff", "luminosity", "distance", "initial_mass", "current_mass", "mass_loss_rate", "expansion_velocity", "systemic_velocity"):
                    print(f"  PLAIN_VAL_NULL_NUM: {bib} {sid} {param}: val={val!r} unit={unit!r} num=None note={p.get('note')!r}")
                continue
            if param == "distance":
                exp = v / 1000.0 if u == "pc" else (v * 1000.0 if u == "mpc" else (v if u == "kpc" else None))
                if exp is not None and abs(num - exp) > max(0.05 * abs(exp), 1e-4):
                    print(f"  DIST_MATH_ERR: {bib} {sid}: val={val!r} unit={unit!r} num={num} exp={exp}")
            elif param == "teff":
                exp = v * 1000.0 if ("kk" in u or "10^3" in u) else (10 ** v if "log" in u else v)
                if abs(num - exp) > max(0.05 * abs(exp), 5):
                    print(f"  TEFF_MATH_ERR: {bib} {sid}: val={val!r} unit={unit!r} num={num} exp={exp:.1f}")
            elif param == "luminosity":
                if "log" in u or "dex" in u:
                    exp = v
                elif "10^3" in u:
                    exp = math.log10(v * 1e3) if v > 0 else None
                elif "10^4" in u:
                    exp = math.log10(v * 1e4) if v > 0 else None
                elif "10^5" in u:
                    exp = math.log10(v * 1e5) if v > 0 else None
                elif "erg" in u:
                    exp = math.log10(v / 3.828e33) if v > 0 else None
                else:
                    exp = math.log10(v) if v > 0 else None
                if exp is not None and abs(num - exp) > 0.08:
                    print(f"  LUM_MATH_ERR: {bib} {sid}: val={val!r} unit={unit!r} num={num} exp={exp:.2f}")
            elif param in ("initial_mass", "current_mass", "shell_mass"):
                exp = 10 ** v if "log" in u else v
                if abs(num - exp) > max(0.05 * abs(exp), 0.05):
                    print(f"  MASS_MATH_ERR: {bib} {sid} {param}: val={val!r} unit={unit!r} num={num} exp={exp}")
            elif param == "mass_loss_rate":
                exp = 10 ** v if "log" in u else v
                if exp > 0 and abs(math.log10(max(num, 1e-30)) - math.log10(exp)) > 0.1:
                    print(f"  MDOT_MATH_ERR: {bib} {sid}: val={val!r} unit={unit!r} num={num} exp={exp}")


if __name__ == "__main__":
    check_exact_math()
