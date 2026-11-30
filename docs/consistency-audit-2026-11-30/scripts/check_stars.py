"""Audit Category F: Stars (duplicates by SIMBAD id / aliases / coordinates, target name vs names/aliases, class contradictions, doubtful evolved massive star status)."""

import math
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_atlas, load_extractions, load_overrides, load_papers_json, load_stars_json


def parse_sexagesimal(ra_str: str, dec_str: str) -> tuple[float, float] | None:
    if not ra_str or not dec_str:
        return None
    rp = ra_str.strip().split()
    dp = dec_str.strip().split()
    try:
        if len(rp) == 3:
            ra_deg = (float(rp[0]) + float(rp[1]) / 60.0 + float(rp[2]) / 3600.0) * 15.0
        elif len(rp) == 2:
            ra_deg = (float(rp[0]) + float(rp[1]) / 60.0) * 15.0
        elif len(rp) == 1:
            ra_deg = float(rp[0])
        else:
            return None

        sign = -1.0 if dp[0].startswith("-") else 1.0
        d0 = abs(float(dp[0]))
        if len(dp) == 3:
            dec_deg = sign * (d0 + float(dp[1]) / 60.0 + float(dp[2]) / 3600.0)
        elif len(dp) == 2:
            dec_deg = sign * (d0 + float(dp[1]) / 60.0)
        elif len(dp) == 1:
            dec_deg = sign * d0
        else:
            return None
        return ra_deg, dec_deg
    except ValueError:
        return None


def ang_sep_arcsec(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    d1 = math.radians(dec1)
    d2 = math.radians(dec2)
    dra = math.radians(ra1 - ra2)
    ddec = d1 - d2
    a = math.sin(ddec / 2) ** 2 + math.cos(d1) * math.cos(d2) * math.sin(dra / 2) ** 2
    return math.degrees(2 * math.asin(min(1.0, math.sqrt(a)))) * 3600.0


def norm_name(s: str) -> str:
    s = s.lower()
    # Replace Greek letters with Bayer abbreviations or vice versa for comparison
    greek_map = {
        "α": "alf", "β": "bet", "γ": "gam", "δ": "del", "ε": "eps", "ζ": "zet",
        "η": "eta", "θ": "tet", "ι": "iot", "κ": "kap", "λ": "lam", "μ": "mu", "µ": "mu",
        "ν": "nu", "ξ": "ksi", "ο": "omi", "π": "pi", "ρ": "rho", "σ": "sig",
        "τ": "tau", "υ": "ups", "φ": "phi", "χ": "chi", "ψ": "psi", "ω": "ome",
        "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9",
    }
    for k, v in greek_map.items():
        s = s.replace(k, v)
    s = re.sub(r"^(?:v\*|\*|name|em\*|cl\*|\*\*)\s+", "", s)
    s = re.sub(r"[^a-z0-9+-]", "", s)
    return s


def main() -> None:
    atlas = load_atlas()
    stars = atlas["stars"]
    overrides = load_overrides()
    papers = load_papers_json()
    extractions = load_extractions()

    print(f"=== Total stars in atlas.js: {len(stars)} ===")

    # 1. Duplicate SIMBAD IDs
    by_simbad = defaultdict(list)
    for s in stars:
        if s.get("simbad_id"):
            by_simbad[s["simbad_id"]].append(s["id"])
    print("\n=== 1. Duplicate SIMBAD IDs ===")
    for sim_id, sids in sorted(by_simbad.items()):
        if len(sids) > 1:
            print(f"  DUP_SIMBAD: {sim_id} -> {sids}")

    # 2. Overlapping normalized names / aliases / simbad_id across different star IDs
    print("\n=== 2. Overlapping aliases / names across stars ===")
    name_to_stars = defaultdict(set)
    for s in stars:
        all_names = [s["name"], s.get("ascii", ""), s.get("simbad_id", "")] + s.get("aliases", []) + s.get("names_seen", [])
        for n in all_names:
            nn = norm_name(n)
            if nn:
                name_to_stars[nn].add((s["id"], n))
    for nn, entries in sorted(name_to_stars.items()):
        sids = {e[0] for e in entries}
        if len(sids) > 1:
            print(f"  OVERLAP_NAME {nn!r}: {sorted(entries)}")

    # 3. Coordinate proximity (< 30 arcsec)
    print("\n=== 3. Stars within 30 arcsec of each other ===")
    coords = []
    for s in stars:
        c = parse_sexagesimal(s.get("ra", ""), s.get("dec", ""))
        if c:
            coords.append((s, c[0], c[1]))
        else:
            print(f"  NO_COORDS: id={s['id']} name={s['name']!r} resolved={s.get('resolved')} found_in={s.get('found_in')}")
    for i in range(len(coords)):
        s1, r1, d1 = coords[i]
        for j in range(i + 1, len(coords)):
            s2, r2, d2 = coords[j]
            if abs(d1 - d2) > 0.02:
                continue
            sep = ang_sep_arcsec(r1, d1, r2, d2)
            if sep <= 30.0:
                print(
                    f"  CLOSE_COORDS: {sep:.2f}\" between {s1['id']} ({s1['name']!r}, simbad={s1.get('simbad_id')!r}, seen={s1.get('names_seen')}) "
                    f"and {s2['id']} ({s2['name']!r}, simbad={s2.get('simbad_id')!r}, seen={s2.get('names_seen')})"
                )

    # 4. Target name mapped to a star whose names and aliases do not include it (and check if override explains it)
    print("\n=== 4. Target name in names_seen NOT matching star name/simbad_id/aliases ===")
    for s in stars:
        known_raw = [s["name"], s.get("ascii", ""), s.get("simbad_id", "")] + s.get("aliases", [])
        known_norm = {norm_name(x) for x in known_raw if x}
        # Also allow stripping leading 0s in numbers or LGGS/2MASS/[MPH2006] prefixes? Let's print all non-trivial mismatches!
        for n in s.get("names_seen", []):
            nn = norm_name(n)
            has_ov = n in overrides
            # Check substring or exact normalized match
            matched = (nn in known_norm) or any(nn in kn or kn in nn for kn in known_norm if len(nn) >= 5)
            if not matched:
                ov_info = overrides.get(n)
                print(
                    f"  NAME_MISMATCH: star={s['id']} (name={s['name']!r}, simbad={s.get('simbad_id')!r}, otype={s.get('otype')!r}, "
                    f"resolved_by={s.get('resolved_by')!r}) <- target={n!r} | has_override={has_ov} "
                    f"| aliases_sample={s.get('aliases', [])[:6]} | papers={[p['bibcode'] for p in papers if p.get('target_ids', {}).get(n) == s['id']]}"
                )

    # 5. Class (type) contradictions & doubtful evolved massive stars
    print("\n=== 5. Star classes, SIMBAD otypes, spectral types, and doubtful objects ===")
    suspect_otypes = {"AGB", "AB*", "AB?", "Mi*", "Mi?", "C*", "S*", "PN", "PN?", "pA*", "pA?", "Y*O", "Y*?", "Sy*", "Sy?", "CV*", "No*", "HII", "ISM", "Cl*", "Gl?", "G", "Rad", "IR", "OH*", "LP*", "LP?", "V*", "**", "*"}
    for s in stars:
        otype = s.get("otype")
        stype = s.get("type")
        tsrc = s.get("type_source", {})
        sptypes = [p["value"] for p in s.get("params", []) if p.get("param") == "spectral_type"]
        lums = [(p["value"], p["unit"], p["numeric"], p.get("bibcode")) for p in s.get("params", []) if p.get("param") == "luminosity"]
        masses = [(p["param"], p["value"], p["unit"], p["numeric"], p.get("bibcode")) for p in s.get("params", []) if p.get("param") in ("initial_mass", "current_mass")]
        has_type_ov = any("type" in overrides.get(n, {}) for n in s.get("names_seen", []))

        # Flag if:
        # a) type is generic "Evolved massive star"
        # b) otype is a non-massive/doubtful class (AGB, Mira, C*, S*, PN, pA*, Y*O, Sy*, CV*, HII, etc.)
        # c) spectral types among params conflict with `type` (e.g. luminosity class III/IV/V, or AGB/PN/etc., or WR vs LBV vs RSG vs BSG)
        # d) low luminosity (log L < 4.5) or low initial mass (< 8 Msun)
        low_lum = [l for l in lums if l[2] is not None and l[2] < 4.5]
        low_mass = [m for m in masses if m[3] is not None and m[0] == "initial_mass" and m[3] < 8.0]
        non_massive_otype = otype in {"AB*", "AB?", "Mi*", "Mi?", "C*", "S*", "PN", "PN?", "pA*", "pA?", "Y*O", "Y*?", "Sy*", "Sy?", "CV*", "No*", "HII"}
        if (
            stype == "Evolved massive star"
            or "remnant" in stype.lower()
            or non_massive_otype
            or low_lum
            or low_mass
            or (otype in suspect_otypes and not has_type_ov and tsrc.get("from") != "spectral_type")
        ):
            print(
                f"  STAR_CLASS_CHECK: id={s['id']:26s} | name={s['name']!r:22s} | type={stype!r:26s} | "
                f"src={tsrc.get('from')!r:13s} | otype={str(otype):5s} | has_ov={str(has_type_ov):5s} | "
                f"sptypes={sptypes[:4]} | low_L={low_lum} | low_M={low_mass} | papers={s.get('found_in')}"
            )

    # 6. Check ALL stars where multiple spectral_type entries or SIMBAD type vs paper text conflict!
    print("\n=== 6. Stars where cited spectral_types imply different classes or have luminosity class II/III/IV/V ===")
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "pipeline"))
    import classify
    for s in stars:
        sptypes = [(p.get("bibcode"), p.get("value", "")) for p in s.get("params", []) if p.get("param") == "spectral_type"]
        implied = [(bib, val, classify.class_from_sptype(val)) for bib, val in sptypes]
        distinct_cls = {c for _, _, c in implied if c}
        non_sg_lum = [(bib, val) for bib, val in sptypes if re.search(r"\b(II|III|IV|V)\b", val) and not re.search(r"\bI[ab]?-II", val)]
        if len(distinct_cls) > 1 or (distinct_cls and s["type"] not in distinct_cls and s["type_source"].get("from") != "paper") or non_sg_lum:
            print(f"  SPTYPE_CONFLICT: {s['id']} (type={s['type']!r}, src={s['type_source']}, otype={s.get('otype')!r}): implied={implied}, non_sg={non_sg_lum}")

    # 7. Check paper_notes and eligibility quotes of included papers for mentions of AGB, Mira, YSO, PN, symbiotic, merger, giant, dwarf, HII, cluster, foreground
    print("\n=== 7. Included papers mentioning doubtful star classes in paper_notes or eligibility ===")
    kw = re.compile(r"\b(AGB|post-AGB|proto-PN|planetary nebula|symbiotic|YSO|young stellar|protostar|red nova|merger|Mira|carbon star|S star|dwarf|subgiant|main[- ]sequence|Cepheid|Herbig|T Tauri)\b", re.I)
    for bib, d in sorted(extractions.items()):
        ext = d.get("extraction") or {}
        if not (d.get("ok") and ext.get("eligibility", {}).get("decision") == "include"):
            continue
        notes = ext.get("paper_notes", "")
        ereason = ext.get("eligibility", {}).get("reason", "")
        equote = ext.get("eligibility", {}).get("evidence", {}).get("quote", "")
        blob = f"{notes} || {ereason} || {equote}"
        m = kw.findall(blob)
        if m:
            print(f"  DOUBTFUL_KW {bib} targets={ext.get('targets')} matches={sorted(set(x.lower() for x in m))}: notes={notes[:180]!r}")


if __name__ == "__main__":
    main()
