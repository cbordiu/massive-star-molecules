#!/usr/bin/env python3
"""Build exhaustive, programmatically verified findings for Categories A, B, and C."""

import re
from quote_helper import fmt_quote, make_finding, obs_verified_quote, rec_verified_quote


def build_category_a(atlas: dict, exts: dict) -> list[dict]:
    findings: list[dict] = []
    recs_by_id = {r["id"]: r for r in atlas["records"]}
    species = atlas["species"]

    # A1: NNH+ vs N2H+ (same molecule under two keys)
    r_nnh = recs_by_id["2013ApJS..209...38K#vy-cma#43"]
    ok, pq = fmt_quote("2013ApJS..209...38K", r"NNH\s*\+|N2H\s*\+|Protonated CO")
    if not ok:
        ok, pq = rec_verified_quote(r_nnh)
    n2h_ids = [r["id"] for r in atlas["records"] if r["species"] == "N2H+"]
    findings.append(make_finding(
        category="A", subcat="A1", severity="high", layer="derivation", confidence="confirmed",
        bibcode="2013ApJS..209...38K", star="vy-cma", record_id=r_nnh["id"], search_index=None,
        field="species", value=r_nnh["species"],
        problem="Diazenylium is split across two species keys (`NNH+` and `N2H+`) because `build_site.canonical()` neither maps `NNH+` to `N2H+` nor collapses repeated element tokens.",
        evidence=f"DB: `atlas.species['NNH+']` (`name: ''`, 1 record: `{r_nnh['id']}`, `not_detected`) vs `atlas.species['N2H+']` (`name: 'Diazenylium'`, {len(n2h_ids)} records: {', '.join(n2h_ids)}). General chemical knowledge: `NNH+` and `N2H+` both denote protonated dinitrogen (diazenylium). {pq}",
        fix="Map `NNH+` -> `N2H+` in `SPECIES_SYNONYMS` inside `pipeline/build_site.py:canonical()`.",
        confirmed_in_paper=ok,
    ))

    # A2: H2(18)O and H2(17)O mapped to H2O due to parenthetical stripping in canonical()
    for rid, raw_expected, iso_target in [
        ("2013A&A...559A..93A#vy-cma#5", "H2(18)O", "H218O"),
        ("2013A&A...559A..93A#vy-cma#6", "H2(17)O", "H217O"),
    ]:
        r = recs_by_id[rid]
        assert r["species_raw"] == raw_expected and r["species"] == "H2O"
        ok, pq = fmt_quote("2013A&A...559A..93A", r"rare oxygen isotopic substitutions of water")
        findings.append(make_finding(
            category="A", subcat="A2", severity="high", layer="derivation", confidence="confirmed",
            bibcode=r["bibcode"], star=r["star"], record_id=rid, search_index=None,
            field="species", value=f"{r['species']} (from species_raw='{r['species_raw']}', variant='{r['variant']}')",
            problem=f"`build_site.canonical()` line 97 (`re.sub(r'\\(.*?\\)', '', s)`) strips parenthesised mass numbers as state qualifiers, collapsing `{raw_expected}` into `H2O` instead of `{iso_target}` and producing 3 `H2O` records for VY CMa in one paper while omitting `{iso_target}` from its inventory.",
            evidence=f"DB: record `{rid}` has `species_raw: '{r['species_raw']}'`, `species: 'H2O'`, `variant: '{r['variant']}'`; `atlas.species['{iso_target}']` exists separately (`parent: 'H2O'`). {pq}",
            fix=f"Convert parenthesised mass numbers `\\((\\d+)\\)([A-Z][a-z]?)` to `\\1\\2` before stripping state qualifiers in `pipeline/build_site.py:canonical()`.",
            confirmed_in_paper=ok,
        ))

    # A3: Group names 'TiO rare isotopologues' and 'TiO2 rare isotopologues' dropped into skipped_species
    papers_by_bib = {p["bibcode"]: p for p in atlas["papers"]}
    ext_2013k = exts["2013A&A...551A.113K"]["extraction"]
    ok, pq = fmt_quote("2013A&A...551A.113K", r"We did not observe lines of the rare isotopologues of TiO or TiO2")
    for idx, r in enumerate(ext_2013k["records"]):
        if "isotopologues" in r["species"]:
            findings.append(make_finding(
                category="A", subcat="A3", severity="high", layer="extraction", confidence="confirmed",
                bibcode="2013A&A...551A.113K", star="vy-cma", record_id=None, search_index=None,
                field=f"extraction.records[{idx}].species", value=r["species"],
                problem="Group phrase extracted as `species` instead of individual isotopologue formulas; `build_site.canonical()` rejects it into `skipped_species`, silently dropping these non-detections from VY CMa's inventory in `atlas.js`.",
                evidence=f"DB: `extractions/2013A&A...551A.113K.json` record #{idx} (`status: '{r['status']}'`), `papers['2013A&A...551A.113K'].by_star['vy-cma'].skipped_species` = {papers_by_bib['2013A&A...551A.113K']['by_star']['vy-cma']['skipped_species']}. General chemical knowledge: stable minor Ti isotopes are 46Ti, 47Ti, 49Ti, 50Ti. {pq}",
                fix="Amend `2013A&A...551A.113K` to replace the group record with separate `not_detected` records for individual isotopologues (or drop if unspecified).",
                confirmed_in_paper=ok,
            ))

    # A4: SO17O and SO18O have parent='SOO' and blank name because canonical() strips isotope digits without collapsing O+O -> O2
    for sp_key in ("SO17O", "SO18O"):
        sp_obj = species[sp_key]
        aff = [r for r in atlas["records"] if r["species"] == sp_key]
        for r in aff:
            ok, pq = rec_verified_quote(r)
            findings.append(make_finding(
                category="A", subcat="A4", severity="medium", layer="derivation", confidence="confirmed",
                bibcode=r["bibcode"], star=r["star"], record_id=r["id"], search_index=None,
                field=f"species['{sp_key}'].parent", value=sp_obj["parent"],
                problem=f"`build_site.canonical()` line 107 strips isotope prefixes from `['S','O','{sp_key[2:4]}','O']` without merging adjacent identical elements, yielding non-existent parent `'SOO'` (and `name: ''`) instead of `'SO2'`.",
                evidence=f"DB: `atlas.species['{sp_key}']` has `parent: '{sp_obj['parent']}'`, `name: '{sp_obj['name']}'`, `isotopologue: {sp_obj['isotopologue']}`, whereas main species key in `atlas.species` is `'SO2'`. Record `{r['id']}` (`species_raw: '{r['species_raw']}'`). {pq}",
                fix="Collapse adjacent identical elements after stripping isotope numbers when computing `parent` in `pipeline/build_site.py:canonical()` (or map `SOO` -> `SO2`).",
                confirmed_in_paper=ok,
            ))

    # A5: HDO not marked as isotopologue of H2O
    sp_hdo = species["HDO"]
    for r in [r for r in atlas["records"] if r["species"] == "HDO"]:
        ok, pq = fmt_quote(r["bibcode"], r"HDO")
        findings.append(make_finding(
            category="A", subcat="A5", severity="medium", layer="derivation", confidence="confirmed",
            bibcode=r["bibcode"], star=r["star"], record_id=r["id"], search_index=None,
            field="species['HDO'].isotopologue / parent",
            value={"isotopologue": sp_hdo["isotopologue"], "parent": sp_hdo["parent"], "elements": sp_hdo["elements"]},
            problem="`build_site.tokenize()` treats deuterium `D` as an independent element (`'D'` in `ELEMENTS`) rather than `2H`, so `HDO` gets `isotopologue: false`, `parent: 'HDO'`, `isotopes: []`, and `elements: ['H','D','O']` instead of `isotopologue: true`, `parent: 'H2O'`.",
            evidence=f"DB: `atlas.species['HDO']` = {sp_hdo}; record `{r['id']}`. General chemical knowledge: HDO (singly deuterated water, 1H2H16O) is an isotopologue of H2O. {pq}",
            fix="Treat `D` as isotope `(2, 'H')` when computing `isotopologue`, `isotopes`, `elements`, and `parent` (`'H2O'`) in `pipeline/build_site.py`.",
            confirmed_in_paper=ok,
        ))

    # A6: YO missing from ISOTOPE_MASS and metal list in family() -> mass=null, family='O/H-bearing'
    sp_yo = species["YO"]
    for r in [r for r in atlas["records"] if r["species"] == "YO"]:
        ok, pq = rec_verified_quote(r)
        findings.append(make_finding(
            category="A", subcat="A6", severity="medium", layer="derivation", confidence="confirmed",
            bibcode=r["bibcode"], star=r["star"], record_id=r["id"], search_index=None,
            field="species['YO'].family / mass",
            value={"family": sp_yo["family"], "mass": sp_yo["mass"]},
            problem="`'Y'` (yttrium) is absent from `ISOTOPE_MASS` (lines 149-161) and from the metal set in `family()` (line 210) of `pipeline/build_site.py`, giving `YO` `mass: null` and `family: 'O/H-bearing'` instead of `'Metal-bearing'` (unlike `ScO`, `TiO`, `VO`, `ZrO`).",
            evidence=f"DB: `atlas.species['YO']` has `family: '{sp_yo['family']}'`, `mass: {sp_yo['mass']}`, `elements: {sp_yo['elements']}`; cf. `atlas.species['ScO'].family = 'Metal-bearing'`. Record `{r['id']}`. General chemical knowledge: Y (Z=39, standard atomic mass 89 u) is a group-3 transition metal. {pq}",
            fix="Add `'Y': (89, 88.906)` to `ISOTOPE_MASS` and include `'Y'` in the `family()` metal set in `pipeline/build_site.py`.",
            confirmed_in_paper=ok,
        ))

    # A7: HCl and H37Cl classified as 'O/H-bearing' because Cl is unhandled in family()
    for sp_key in ("HCl", "H37Cl"):
        sp_obj = species[sp_key]
        for r in [r for r in atlas["records"] if r["species"] == sp_key]:
            ok, pq = rec_verified_quote(r)
            findings.append(make_finding(
                category="A", subcat="A7", severity="low", layer="derivation", confidence="confirmed",
                bibcode=r["bibcode"], star=r["star"], record_id=r["id"], search_index=None,
                field=f"species['{sp_key}'].family", value=sp_obj["family"],
                problem=f"`build_site.family()` (lines 205-222) has no branch for halogens (`Cl`, `F`) and falls through to default `'O/H-bearing'` even though `{sp_key}` contains no oxygen and is not an oxide/hydride in the O/H family.",
                evidence=f"DB: `atlas.species['{sp_key}']` has `elements: {sp_obj['elements']}`, `family: '{sp_obj['family']}'`. Record `{r['id']}`. General chemical knowledge: HCl is a hydrogen halide containing hydrogen and chlorine only. {pq}",
                fix="Add a `'Halogen-bearing'` (or `'Other'`) branch before the `'O/H-bearing'` fallback in `pipeline/build_site.py:family()`.",
                confirmed_in_paper=ok,
            ))

    return findings


def build_category_b(atlas: dict, exts: dict) -> list[dict]:
    findings: list[dict] = []

    def iter_searches():
        for p in atlas["papers"]:
            bib = p["bibcode"]
            for sid, bs in p.get("by_star", {}).items():
                for sidx, obs in enumerate(bs.get("observations") or []):
                    yield bib, sid, sidx, obs

    # Track handled (bib, sid, sidx, subcat) to ensure complete coverage without accidental duplicate emits
    for bib, sid, sidx, obs in iter_searches():
        cov = obs.get("spectral_coverage") or ""
        fac = obs.get("facility") or ""
        ghz = obs.get("ghz") or []
        ghz_from = obs.get("ghz_from") or ""
        ok_q, pq = obs_verified_quote(bib, obs)

        # --- B1: Bandwidths, spectral-window widths, sideband offsets, or IF passbands read as sky frequencies ---
        b1_reasons = {
            "2016ApJ...833...48L": ("`'(2 GHz total bandwidth)'` -> `[2.0, 2.0]` GHz alongside `[88.6316, 88.6316]` GHz; `width` regex checks only after `'GHz'`, missing `'total bandwidth'` inside parentheses after `'GHz'`", r"total bandwidth|88\.6316"),
            "2007ApJ...656.1109M": ("`'(2 GHz per sideband)'` -> sole `ghz: [[2.0, 2.0]]` on SMA 230 GHz receiver (`12CO(2-1)` lacked space before `(2-1)` for `lines_ghz`); `'per sideband'` is not matched by `width`", r"2\s*GHz|230\s*GHz"),
            "2011ApJ...728..149V": ("`'2 GHz band centered at 214.8 GHz...'` -> spurious `[2.0, 2.0]` GHz on CARMA 1 mm receiver; `'band centered'` is not matched by `width` (`\\s*(?:wide|bandwidth|passband|...)`)", r"214\.8|2\s*GHz"),
            "2017A&A...597A..99W": ("`'two 1.875 GHz windows centered at 230.538 and 231.901 GHz...'` -> spurious `[1.875, 1.875]` GHz on ALMA Band 6; `'windows'` is missing from `width`", r"1\.875|230\.538"),
            "2019MNRAS.490.1570B": ("`'four 1 GHz windows around CO J=3-2...'` -> sole `ghz: [[1.0, 1.0]]` on ALMA Band 7 (~345 GHz); `'windows'` is missing from `width` and `a >= 1` accepts 1.0 GHz", r"1\s*GHz|345"),
            "2022MNRAS.517...47A": ("`'with a [total] bandwidth of 1.875 GHz'` -> spurious `[1.875, 1.875]` GHz on ALMA Band 6/7; `'bandwidth of'` precedes the number rather than following `'GHz'`", r"1\.875\s*GHz"),
            "2026A&A...714A.203D": ("`'(1.875 GHz each)'` -> spurious `[1.875, 1.875]` GHz on ALMA Bands 6 & 7; `'each'` is not matched by `width`", r"1\.875"),
            "1995ApJ...450L..67M": ("`'325.15 GHz (LSB; USB 3 GHz higher, rejection ~15 dB)'` -> spurious `[3.0, 3.0]` GHz on CSO 325 GHz receiver; sideband offset `'3 GHz higher'` read as sky frequency", r"325\.15|3\s*GHz"),
            "2012A&A...545A..99T": ("`'Herschel/HIFI bands 1a-7b (DSB, WBS 2.4-4 GHz)'` -> sole `ghz: [[2.4, 4.0]]` GHz (S/C-band) on Herschel HIFI (480-1910 GHz); WBS IF passband read as sky frequency", r"HIFI|WBS"),
        }
        if bib in b1_reasons and any(lo <= 4.0 for lo, _ in ghz):
            why, pat = b1_reasons[bib]
            ok2, pq2 = fmt_quote(bib, pat)
            q_use = pq2 if ok2 else pq
            findings.append(make_finding(
                category="B", subcat="B1", severity="high", layer="derivation", confidence="confirmed" if (ok2 or ok_q) else "likely",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "facility": fac},
                problem=f"`build_site.coverage_ghz()` width filter (`line 275`) only inspects words immediately after the unit (`wide|bandwidth|passband|...`) and allows any `>= 1 GHz` span, misreading bandwidth/IF/offset text: {why}.",
                evidence=f"DB: `spectral_coverage='{cov}'`, `facility='{fac}'`, `ghz={ghz}`, `ghz_from='{ghz_from}'`. {q_use}",
                fix="Extend `coverage_ghz()` in `pipeline/build_site.py` to reject pre-number `'bandwidth of'`, post-unit `'windows'|'band centered'|'per sideband'|'each'|'higher'`, and `'WBS'` IF ranges.",
                confirmed_in_paper=bool(ok2 or ok_q),
            ))

        # --- B2: Wavelength bandpass width read as wavelength ---
        if bib == "2017AJ....154..186K" and sidx == 1:
            ok2, pq2 = fmt_quote(bib, r"0\.1\s*[µμu]m.*Br|GNIRS")
            findings.append(make_finding(
                category="B", subcat="B2", severity="high", layer="derivation", confidence="confirmed",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "facility": fac},
                problem="`build_site.coverage_ghz()` reads the L-band bandpass width `'∼ 0.1µm centered on Brα'` as wavelength λ = 0.1 µm (extreme UV, 2,997,924.58 GHz) on Gemini North GNIRS L-band (~4.05 µm, ~74,000 GHz).",
                evidence=f"DB: `spectral_coverage='{cov}'`, `facility='{fac}'`, `ghz={ghz}`. General spectroscopic knowledge: Brα is at 4.052 µm (~73,986 GHz); 0.1 µm is 1000 Å (EUV). {pq2 or pq}",
                fix="Reject `'~ X µm centered on ...'` bandpass-width phrasings in `coverage_ghz()` and resolve named atomic/recombination anchors (`Brα` -> ~4.05 µm) or `L-band` fallback.",
                confirmed_in_paper=bool(ok2 or ok_q),
            ))

        # --- B3: Quantum numbers, rotational state labels, wavenumbers, or frequency shorthand read as frequencies ---
        if bib == "2018NatCo...9.2534Y" and sidx in (0, 2, 3):
            ok2, pq2 = fmt_quote(bib, r"86\.243442|129\.363359|22\.235080")
            detail = (
                "rotational quantum state `'616-523'` in `'H2O 616-523, 22.235080 GHz'` bridges `, ` via `separator` to inherit `'GHz'`, producing spurious `[523.0, 616.0]` GHz on KVN 22 GHz receiver"
                if sidx == 0 else
                f"lower rotational quantum number `J={sidx - 1}` in `'{cov}'` bridges `, ` via `separator` to inherit `'GHz'` (while `'='` blocks only the upper `J`), producing spurious `[{float(sidx - 1)}, {float(sidx - 1)}]` GHz"
            )
            findings.append(make_finding(
                category="B", subcat="B3", severity="high", layer="derivation", confidence="confirmed",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "facility": fac},
                problem=f"`build_site.coverage_ghz()` `separator` (`line 272`) chains comma-separated tokens before `'GHz'`: {detail}.",
                evidence=f"DB: `spectral_coverage='{cov}'`, `facility='{fac}'`, `ghz={ghz}`. {pq2 or pq}",
                fix="Strip quantum-number labels (`J\\s*=\\s*\\d+\\s*[-–→]\\s*\\d+` and `H2O\\s+616\\s*[-–→]\\s*523`) before numeric unit scanning in `pipeline/build_site.py:coverage_ghz()`.",
                confirmed_in_paper=bool(ok2 or ok_q),
            ))

        if bib == "2012AJ....144...36O" and sidx == 1:
            ok2, pq2 = fmt_quote(bib, r"1\.38\s*THz|216\.9")
            findings.append(make_finding(
                category="B", subcat="B3", severity="high", layer="derivation", confidence="confirmed",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "facility": fac},
                problem="`build_site.coverage_ghz()` negative lookbehind `(?<![=\\d.])` fails when a space follows `=` in `'12C16O(J = 12-11, 1.38 THz, 216.9µm)'`, so `12-11` bridges `, ` to `'THz'` and becomes `[11000.0, 12000.0]` GHz (11-12 THz) on SOFIA GREAT 1.38 THz.",
                evidence=f"DB: `spectral_coverage='{cov}'`, `facility='{fac}'`, `ghz={ghz}`. {pq2 or pq}",
                fix="Strip `J\\s*=\\s*\\d+\\s*[-–→]\\s*\\d+` transitions before scanning numbers in `pipeline/build_site.py:coverage_ghz()`.",
                confirmed_in_paper=bool(ok2 or ok_q),
            ))

        if bib == "2001A&A...368..950V" and any(lo == 523.0 for lo, _ in ghz):
            ok2, pq2 = fmt_quote(bib, r"22\.235|6.*16|Parkes|ATCA")
            findings.append(make_finding(
                category="B", subcat="B3", severity="high", layer="derivation", confidence="confirmed" if (ok2 or ok_q) else "likely",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "facility": fac},
                problem="`build_site.coverage_ghz()` does not include `'→'` in `token` range characters, so in `'H2O 616 → 523 at 22.23508 GHz...'` the lower state `'523'` bridges `' at '` (`separator`) to `'GHz'`, adding spurious `[523.0, 523.0]` GHz on Parkes/ATCA 22 GHz receivers.",
                evidence=f"DB: `spectral_coverage='{cov}'`, `facility='{fac}'`, `ghz={ghz}`. {pq2 or pq}",
                fix="Strip `H2O\\s*6_{?1,?6}?\\s*[-–→]\\s*5_{?2,?3}?` (`616 → 523`) rotational labels in `pipeline/build_site.py:coverage_ghz()`.",
                confirmed_in_paper=bool(ok2 or ok_q),
            ))

        if bib == "1998IrAJ...25....7R" and any(lo == 7.0 for lo, _ in ghz):
            ok2, pq2 = fmt_quote(bib, r"1\.665/7")
            findings.append(make_finding(
                category="B", subcat="B3", severity="high", layer="derivation", confidence="confirmed",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "facility": fac},
                problem="`build_site.coverage_ghz()` splits `'1.665/7 GHz'` on `'/'` (`separator`), reading the trailing last-digit shorthand `'7'` as `7.0 GHz` (`[7.0, 7.0]`) instead of `1.667 GHz` OH mainline on MERLIN 18 cm.",
                evidence=f"DB: `spectral_coverage='{cov}'`, `facility='{fac}'`, `ghz={ghz}`. General spectroscopic knowledge: OH 18 cm mainlines are at 1.6654 and 1.6674 GHz. {pq2 or pq}",
                fix="Expand decimal-suffix slash shorthand `(\\d+\\.\\d+)/(\\d+)\\s*GHz` (where rhs has fewer digits than decimal places) before `separator` splitting in `coverage_ghz()`.",
                confirmed_in_paper=bool(ok2 or ok_q),
            ))

        if bib == "2006ApJ...637.1040R" and sidx == 0:
            ok2, pq2 = fmt_quote(bib, r"809\.8|12\.19")
            findings.append(make_finding(
                category="B", subcat="B3", severity="high", layer="derivation", confidence="confirmed",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "facility": fac},
                problem="In `'809.8 - 820.4 cm-1 or 12.19 - 12.35µm'`, `coverage_ghz()` rejects `'cm'` before `'-1'`, then matches the exponent `'1'` from `'cm-1'` across `' or '` (`separator`) to `'µm'`, creating spurious `1 µm` = `[299792.458, 299792.458]` GHz on Gemini/TEXES mid-IR.",
                evidence=f"DB: `spectral_coverage='{cov}'`, `facility='{fac}'`, `ghz={ghz}`. {pq2 or pq}",
                fix="Support `cm-1` wavenumbers (`ν_GHz = 29.9792458 * k`) or strip `\\d+(?:\\.\\d+)?\\s*(?:[-–]\\s*\\d+(?:\\.\\d+)?)?\\s*cm\\s*[-−]?1` before wavelength parsing in `coverage_ghz()`.",
                confirmed_in_paper=bool(ok2 or ok_q),
            ))

        # --- B4: OCR-merged ranges, internal spaces in decimals/wavelengths, and comma-corrupted numbers ---
        b4_cases = {
            ("2011A&A...532A.138T", "v838-mon", 0): (
                "extraction",
                "OCR-merged range `'47706825 Å'` (for `4770–6825 Å` on VLT/UVES) is parsed as λ = 4,770,682.5 nm -> `[62.841, 62.841]` GHz (5 mm radio!), while `'(gap 5786, 5821 Å)'` adds two isolated chip-gap edge points instead of splitting `[439256, 628496]` GHz.",
                r"UVES|V838 Mon",
                "Amend `spectral_coverage` in `2011A&A...532A.138T` to `'4770-5786 Å, 5821-6825 Å'` and sanity-check optical spectrograph frequencies in `build_site.py`.",
            ),
            ("2007Natur.447.1094Z", "vy-cma", 0): (
                "extraction",
                "OCR-merged `'75270GHz'` (from `'75–270 GHz'` across a line break on p. 2) is copied into `spectral_coverage: '1, 2 and 3mm (75270GHz)'`, yielding `[75270.0, 75270.0]` GHz (75.27 THz mid-IR!) plus three nominal wavelength points (`299.792, 149.896, 99.931` GHz) on ARO 12 m + SMT.",
                r"75270GHz|75–",
                "Amend `spectral_coverage` in `2007Natur.447.1094Z` to `'75-270 GHz'`.",
            ),
            ("2009ApJS..181..473N", "eta-car", 0): (
                "derivation",
                "`coverage_ghz()` line 263 strips thousands commas only before `[mg]hz`, leaving `'3060-10,430 Å'` intact; it splits at `,` into `'3060-10 Å'` and `'430 Å'`, yielding `[979713.915, 299792458.0]` and `[6971917.628, 6971917.628]` GHz (soft X-ray/EUV!) on VLT/UVES.",
                r"3060|UVES",
                "Strip thousands commas `(\\d),(\\d{3})(?!\\d)` before Å/nm units as well in `pipeline/build_site.py:coverage_ghz()`.",
            ),
            ("2013A&A...549A...6K", "vy-cma", 0): (
                "derivation",
                "OCR space in `'6460-83 15Å'` (for `6460–8315 Å` on VLT/UVES) is not collapsed by line 268 (`(\\d) (\\d{3})\\b` requires 3 digits after space), so `'15Å'` is parsed as 15 Å soft X-ray -> `[199861638.667, 199861638.667]` GHz while dropping 6460–8315 Å.",
                r"UVES|6460|83\s*15",
                "Amend `'83 15Å'` -> `'8315 Å'` in `2013A&A...549A...6K` and flag `Å < 900` on optical spectrographs in `build_site.py`.",
            ),
            ("1996MNRAS.282..665R", "nml-cyg", 0): (
                "derivation",
                "SI thin-space decimal formatting in `'4 MHz centred on 22.235 079 GHz'` splits `'22.235'` from `'079 GHz'`, producing `ghz: [[79.0, 79.0]]` GHz (3.8 mm!) instead of `22.235079 GHz` on MERLIN 22 GHz.",
                r"22\.235\s*079",
                "Collapse SI decimal spaces `(\\.\\d{3}) (\\d{3})\\b` -> `\\1\\2` in `pipeline/build_site.py:coverage_ghz()`.",
            ),
            ("1998IrAJ...25....7R", "nml-cyg", 0): (
                "derivation",
                "Table 2 on p. 4 prints `'22,235'` (OCR comma for decimal point in `22.235 GHz`, copied as `'22,235 GHz'`); `coverage_ghz()` line 263 strips `,` before `GHz` as a thousands separator, turning it into `[22235.0, 22235.0]` GHz (22.2 THz mid-IR!) on MERLIN 22 GHz.",
                r"NML Cyg.*22,235",
                "Amend `'22,235 GHz'` -> `'22.235 GHz'` in `1998IrAJ...25....7R` and restrict thousands-comma stripping before `GHz` in `coverage_ghz()` (sky frequencies in GHz are never `>= 1,000 GHz` with thousands commas in radio papers).",
            ),
        }
        if (bib, sid, sidx) in b4_cases:
            layer_b4, prob_b4, pat_b4, fix_b4 = b4_cases[(bib, sid, sidx)]
            ok2, pq2 = fmt_quote(bib, pat_b4)
            findings.append(make_finding(
                category="B", subcat="B4", severity="high", layer=layer_b4, confidence="confirmed",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "facility": fac},
                problem=prob_b4,
                evidence=f"DB: `spectral_coverage='{cov}'`, `facility='{fac}'`, `ghz={ghz}`. {pq2 or pq}",
                fix=fix_b4,
                confirmed_in_paper=bool(ok2 or ok_q),
            ))

        # --- B5: Nominal band labels ('1 mm', '3 mm', '1.35 cm'), 'X and Y' ranges, AMBER K-subband labels, and lines_ghz/letter_bands_ghz truncations ---
        # B5a: Nominal wavelength window labels converted to exact point frequencies c/λ (excluding 2007Natur.447.1094Z already in B4)
        nominal_pts = {99.931, 149.896, 299.792, 22.207}
        hit_nom = [lo for lo, hi in ghz if lo == hi and lo in nominal_pts]
        if hit_nom and re.search(r"\b(?:1|2|3)\s*mm\b|1\.35\s*cm", cov, re.I) and (bib, sid, sidx) not in b4_cases:
            findings.append(make_finding(
                category="B", subcat="B5a", severity="medium" if len(ghz) > len(hit_nom) else "high",
                layer="derivation", confidence="confirmed" if ok_q else "likely",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "facility": fac},
                problem=f"`build_site.coverage_ghz()` converts nominal radio atmospheric-window labels (`1 mm`, `2 mm`, `3 mm`, `1.35 cm`) via `c/λ` into zero-width point frequencies ({hit_nom} GHz), which exclude actual observed lines (e.g. CO 1-0 at 115.27 GHz or 2-1 at 230.54 GHz) when no exact GHz span is parsed.",
                evidence=f"DB: `spectral_coverage='{cov}'`, `facility='{fac}'`, `ghz={ghz}`, `ghz_from='{ghz_from}'`. {pq}",
                fix="Treat bare integer `'1 mm'`, `'2 mm'`, `'3 mm'`, `'1.3 cm'`, `'1.35 cm'` radio window labels as broad receiver bands (or ignore when specific line/GHz ranges are present) in `coverage_ghz()`.",
                confirmed_in_paper=ok_q,
            ))

        # B5b: Continuous spectral ranges written with 'and' ('between X and Y' without 'between', e.g. 'operated between 7.5 and 13.5 µm' or '1250 and 3160 Å')
        b5b_bibs = {
            "2007A&A...474..599P",
            "2009PhST..134a4002N",
            "2018A&A...612A.113T",
            "2019MNRAS.489.2595H",
            "2005A&A...436..653M",
        }
        if bib in b5b_bibs and len(ghz) == 2 and ghz[0][0] == ghz[0][1] and ghz[1][0] == ghz[1][1] and "and" in cov:
            findings.append(make_finding(
                category="B", subcat="B5b", severity="high", layer="derivation", confidence="confirmed" if ok_q else "likely",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "facility": fac},
                problem="`build_site.coverage_ghz()` treats `'and'` as a list `separator` unless preceded immediately by `'between'`, turning continuous wavelength intervals written as `'X and Y µm/Å'` into two isolated zero-width endpoint frequencies and dropping the entire band interior.",
                evidence=f"DB: `spectral_coverage='{cov}'`, `facility='{fac}'`, `ghz={ghz}`. {pq}",
                fix="Recognise `(?:between|from)\\s+<num>\\s+and\\s+<num>` (including when `'between'` precedes `spectral_coverage` in the paper sentence) or amend `'and'` -> `'-'` in range extractions.",
                confirmed_in_paper=ok_q,
            ))

        # B5c: VLTI/AMBER sub-band setting names ('K-2.1 µm', 'K-2.3 µm', 'K2.3 µm') parsed as zero-width single wavelengths
        if re.search(r"K-?2\.[13]\s*[µμu]m", cov) and all(lo == hi for lo, hi in ghz) and len(ghz) >= 1:
            findings.append(make_finding(
                category="B", subcat="B5c", severity="high", layer="derivation", confidence="confirmed" if ok_q else "likely",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "facility": fac},
                problem="VLTI/AMBER medium-resolution setup label (`K-2.1 µm` or `K-2.3 µm`, each ~0.35 µm wide covering ~1.93-2.27 or ~2.12-2.47 µm) is parsed by `coverage_ghz()` as an exact monochromatic point (`142758.313` or `130344.547` GHz), excluding the 2.29-2.5 µm CO and H2O bands observed in the setup.",
                evidence=f"DB: `spectral_coverage='{cov}'`, `facility='{fac}'`, `ghz={ghz}`. {pq}",
                fix="Map VLTI/AMBER `MR-K 2.1` (~1.93-2.27 µm) and `MR-K 2.3` (~2.12-2.47 µm) setups to their passband intervals in `build_site.py` (or write full µm ranges in extractions).",
                confirmed_in_paper=ok_q,
            ))

        # B5d: OCR-damaged µm ranges rescued only approximately by letter_bands_ghz ('2.0-2.4 pm' and '1.952.45 µm')
        if bib in ("1988ApJ...334..639M", "2012BAAA...55..155T") and ghz_from in ("band", "facility"):
            pat_d = r"2\.0-2\.4\s*pm" if bib == "1988ApJ...334..639M" else r"1\.952\.45"
            ok2, pq2 = fmt_quote(bib, pat_d)
            findings.append(make_finding(
                category="B", subcat="B5d", severity="low", layer="extraction", confidence="confirmed" if (ok2 or ok_q) else "likely",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].spectral_coverage",
                value={"spectral_coverage": cov, "ghz": ghz, "ghz_from": ghz_from},
                problem=(
                    "OCR unit typo `'2.0-2.4 pm'` (picometres for `'2.0-2.4 µm'`) copied into `spectral_coverage`; `coverage_ghz()` fails and `search_coverage()` falls back to generic K-band `[125000.0, 150000.0]` GHz from `facility`."
                    if bib == "1988ApJ...334..639M" else
                    "OCR-merged `'1.952.45 µm'` (for `'1.95-2.45 µm'`) in `spectral_coverage` has two decimal points so `coverage_ghz()` fails and falls back to generic `'K-band'` `[125000.0, 150000.0]` GHz instead of `[122364.3, 153739.7]` GHz."
                ),
                evidence=f"DB: `spectral_coverage='{cov}'`, `facility='{fac}'`, `ghz={ghz}`, `ghz_from='{ghz_from}'`. {pq2 or pq}",
                fix=f"Amend `spectral_coverage` in `{bib}` to `{'2.0-2.4 µm' if bib == '1988ApJ...334..639M' else '1.95-2.45 µm'}`.",
                confirmed_in_paper=bool(ok2 or ok_q),
            ))

        # B5e: `lines_ghz()` and `letter_bands_ghz()` parser omissions on multi-transition / multi-band strings
        if bib in ("1992ApJ...401L.109C", "1993ApJ...407L..33C") and ghz_from == "line":
            findings.append(make_finding(
                category="B", subcat="B5e", severity="high", layer="derivation", confidence="confirmed" if ok_q else "likely",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "ghz_from": ghz_from},
                problem="`build_site.lines_ghz()` matches individual `J = u-l` tokens in `'J = 2-1 to J = 6-5'` (or `'J = 1-0 to J = 6-5'`) without expanding `'to'`, omitting intermediate transitions `J=3-2`, `J=4-3`, and `J=5-4` (~128-217 GHz) that the records report.",
                evidence=f"DB: `spectral_coverage='{cov}'`, `ghz={ghz}`, `ghz_from='line'`. {pq}",
                fix="Expand `J\\s*=\\s*(u1)-(l1)\\s+to\\s+(?:J\\s*=\\s*)?(u2)-(l2)` ladders across all intermediate `J` steps in `pipeline/build_site.py:lines_ghz()`.",
                confirmed_in_paper=ok_q,
            ))

        if bib == "2018A&A...612A..48W" and sidx == 0:
            findings.append(make_finding(
                category="B", subcat="B5e", severity="medium", layer="derivation", confidence="confirmed" if ok_q else "likely",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "ghz_from": ghz_from},
                problem="`build_site._FIXED_LINES` matches `'NH3 ... (1,1)'` in `'NH3 (1,1) and (2,2)'` (`23.694 GHz`) but fails to match `'and (2,2)'` (`23.723 GHz`) because `'NH3'` is not repeated before `'(2,2)'`.",
                evidence=f"DB: `spectral_coverage='{cov}'`, `ghz={ghz}`, `ghz_from='line'`. General spectroscopic knowledge: NH3 (2,2) inversion line is at 23.7226 GHz. {pq}",
                fix="Allow coordinated inversion state lists `NH3[^.;]{0,25}\\(2,\\s*2\\)` in `_FIXED_LINES` inside `pipeline/build_site.py`.",
                confirmed_in_paper=ok_q,
            ))

        if bib == "1999A&A...348..888C" and sidx == 0:
            findings.append(make_finding(
                category="B", subcat="B5e", severity="high", layer="derivation", confidence="confirmed" if ok_q else "likely",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "ghz_from": ghz_from},
                problem="`build_site.letter_bands_ghz()` requires `'band'` adjacent to each letter (`\\b([JHKLMNQ])[- ]bands?\\b`), so `'J, H and K band'` matches only `'K band'` (`[125000.0, 150000.0]` GHz) and drops `J` (`215000-270000` GHz) and `H` (`165000-200000` GHz).",
                evidence=f"DB: `spectral_coverage='{cov}'`, `facility='{fac}'`, `ghz={ghz}`, `ghz_from='{ghz_from}'`. {pq}",
                fix="Parse coordinated band lists `\\b([IJHKLMNQ](?:\\s*,\\s*[IJHKLMNQ])*(?:\\s*,?\\s*and\\s+[IJHKLMNQ]))[- ]+(?:infrared\\s+)?(?:bands?|windows?)\\b` in `letter_bands_ghz()`.",
                confirmed_in_paper=ok_q,
            ))

        if bib == "2016MNRAS.461.2309R" and ghz_from == "line":
            findings.append(make_finding(
                category="B", subcat="B5e", severity="medium", layer="extraction", confidence="confirmed" if ok_q else "likely",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "ghz_from": ghz_from},
                problem="Extractor omitted units on `'43122.03'` / `'86243.44'` (MHz) in `spectral_coverage`, so `coverage_ghz()` missed them and `lines_ghz()` substituted `v=0` harmonic estimates (`43.424` / `86.848` GHz, ~300-600 MHz too high for `v=1,2` SiO masers).",
                evidence=f"DB: `spectral_coverage='{cov}'`, `ghz={ghz}`, `ghz_from='line'`. {pq}",
                fix="Append `'MHz'` to the rest frequencies in `2016MNRAS.461.2309R` `observations` (and account for vibrational frequency shifts in `lines_ghz()`).",
                confirmed_in_paper=ok_q,
            ))

        # --- B6: Every search in atlas.js with empty `ghz: []` ---
        if ghz == []:
            # Classify exact cause for every single empty-ghz search in atlas.js!
            if re.search(r"-MHz\b", cov, re.I):
                layer_b6 = "derivation"
                why_b6 = "`coverage_ghz()` line 264 strips hyphens only before `GHz` (`-(?=ghz\\b)`), failing on `'1612-MHz OH'`."
                fix_b6 = "Change `-(?=ghz\\b)` to `-(?=[mg]hz\\b)` in `pipeline/build_site.py:coverage_ghz()` (and allow `'1612[- ]MHz'` in `_FIXED_LINES`)."
            elif re.search(r"\b\d+\s*(?:to|-|–|and)\s*[\d,]+\s*(?:A\b|Â|˚A|8\b)", cov):
                is_ocr8 = bool(re.search(r"\s8\b", cov))
                layer_b6 = "extraction" if is_ocr8 else "derivation"
                why_b6 = (
                    "OCR misread `'Å'` as `'8'` in `'1150-1700 8'` / `'1650-2360 8'`, leaving `ghz` empty on HST/STIS UV spectra."
                    if is_ocr8 else
                    "`coverage_ghz()` matches `'å'` (U+00E5/U+212B) only, missing ASCII `'A'`, `'Â'`, and decomposed ring `'˚A'` (U+02DA + `'A'`) as Ångström units (and thousands comma in `'24,500 A'`)."
                )
                fix_b6 = (
                    "Amend `'8'` -> `'Å'` in `2005ApJS..157..138N` `observations[0..1].spectral_coverage`."
                    if is_ocr8 else
                    "Normalise `'˚A'` (U+02DA+A), `'Â'`, and post-range `'\\bA\\b'` (for 900-30000) to `'å'` and strip thousands commas in `coverage_ghz()`."
                )
            elif bib == "1986A&A...164..101W":
                ok2, pq2 = fmt_quote(bib, r"45000 to 18000 incompletely")
                pq = pq2 or pq
                ok_q = bool(ok2 or ok_q)
                layer_b6 = "extraction"
                why_b6 = "OCR misread `'λ5000 to λ8000'` as `'45000 to 18000'` (cf. `'λ5900'` -> `'25900'` in the same sentence on p. 1) with no wavelength unit, leaving `ghz: []` on CTIO 4 m optical echelle."
                fix_b6 = "Amend `spectral_coverage` in `1986A&A...164..101W` from `'45000 to 18000 incompletely'` to `'5000 to 8000 Å (incomplete)'`."
            elif re.search(r"λλ?\s*\d{4}", cov):
                layer_b6 = "derivation"
                why_b6 = "Optical/near-IR `λ`/`λλ` Ångström notation (`'λλ4270-6700'`, `'λ9200 to λ9460'`, `'λ21218'`) has no trailing unit token, so `coverage_ghz()` returns `[]`."
                fix_b6 = "Parse `λλ?\\s*(\\d{4,5})(?:\\s*(?:[-–]|to)\\s*λ?\\s*(\\d{4,5}))?` as Ångströms in `pipeline/build_site.py:coverage_ghz()`."
            elif re.search(r"cm-1", cov, re.I):
                layer_b6 = "derivation"
                why_b6 = "Wavenumber intervals (`'1970-2200 cm-1'`, `'2110-2200 cm-1'`) are not supported by `coverage_ghz()` (`cm` explicitly excludes `-1`), leaving `ghz: []`."
                fix_b6 = "Add `cm-1` / `cm^-1` wavenumber conversion (`ghz = 29.9792458 * cm_inv`) to `pipeline/build_site.py:coverage_ghz()`."
            elif re.search(r"windows|infrared bands", cov, re.I):
                layer_b6 = "derivation"
                why_b6 = "`letter_bands_ghz()` misses coordinated band lists ending in `'windows'` or `'infrared bands'` (`'H and K windows'`, `'I, J, H, and K infrared bands'`), leaving `ghz: []`."
                fix_b6 = "Extend `letter_bands_ghz()` in `pipeline/build_site.py` to parse coordinated `[IJHKLMNQ]` lists before `'windows'` or `'infrared bands'`."
            elif re.search(r"SYNm|1\.22\.5", cov):
                pat_ocr = r"0\.9-2\.4SYNm|1\.73" if "SYNm" in cov else r"Low-JHK"
                ok2, pq2 = fmt_quote(bib, pat_ocr)
                pq = pq2 or pq
                ok_q = bool(ok2 or ok_q)
                layer_b6 = "extraction"
                why_b6 = (
                    "OCR unit corruption `'1.73-2.44SYNm'` (for `'1.73-2.44 µm'`) copied into `spectral_coverage`, leaving `ghz: []`."
                    if "SYNm" in cov else
                    "OCR-merged range `'1.22.5µm'` (for `'1.2-2.5 µm'` on VLTI/AMBER Low-JHK) has two decimal points so `coverage_ghz()` returns `[]`."
                )
                fix_b6 = f"Amend `spectral_coverage` in `{bib}` to `{'1.73-2.44 µm' if 'SYNm' in cov else '1.2-2.5 µm'}`."
            elif any(k in cov for k in ("H2O maser", "SiO maser", "SiO (J = 1 + 0", "NH3", "CO, 13CO, SO2")):
                layer_b6 = "extraction" if ("+" in cov or "CO, 13CO" in cov or "aR(0,0)" in cov) else "derivation"
                why_b6 = (
                    f"Named transition description (`'{cov}'`) lacks numeric frequencies and misses `_FIXED_LINES`/`lines_ghz()` patterns (e.g. OCR `'+'` in `'J = 1 + 0'`, `'H2O maser'` without `'22'`, `'SiO maser'` without `J`, `'NH3 (J,K)=(1,1)'` exceeding 12-char gap, or unnumbered `'CO, 13CO, SO2, and SO lines'`), leaving `ghz: []`."
                )
                fix_b6 = (
                    f"Record explicit observed line frequencies/bands in `{bib}` `observations[{sidx}].spectral_coverage`."
                    if layer_b6 == "extraction" else
                    "Broaden `_FIXED_LINES` in `pipeline/build_site.py` to match `'H2O maser'` (22.235 GHz), `'NH3 (J,K)=(1,1) and (2,2)'`, and `'SiO maser'` with receiver band context."
                )
            else:
                # Instrument/grating names or vague/blank coverage ('ISO SWS', 'ESPaDOnS', 'NIRSpec G140H...', 'HST-STIS E140M', 'optical', 'most HIFI mixer bands...')
                layer_b6 = "extraction"
                why_b6 = f"`spectral_coverage` (`'{cov}'`) gives no numeric wavelength/frequency span (only instrument/grating mode or generic label on `facility='{fac}'`), so `search_coverage()` returns `ghz: []`."
                fix_b6 = f"Populate explicit numeric wavelength/frequency bounds from the paper/instrument setup in `{bib}` `observations[{sidx}].spectral_coverage` (or add standard grating modes like `SWS`, `E140M`, `ESPaDOnS`, `NIRSpec G140H/G235H/G395H` to `build_site.py`)."

            findings.append(make_finding(
                category="B", subcat="B6", severity="high", layer=layer_b6, confidence="confirmed" if ok_q else "likely",
                bibcode=bib, star=sid, record_id=None, search_index=sidx,
                field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}].ghz",
                value={"ghz": ghz, "spectral_coverage": cov, "facility": fac},
                problem=f"Search has empty `ghz: []`: {why_b6}",
                evidence=f"DB: `spectral_coverage='{cov}'`, `facility='{fac}'`, `ghz=[]`, `ghz_from='{ghz_from}'`. {pq}",
                fix=fix_b6,
                confirmed_in_paper=ok_q,
            ))

    return findings


def build_category_c(atlas: dict, exts: dict) -> list[dict]:
    findings: list[dict] = []
    papers_by_bib = {p["bibcode"]: p for p in atlas["papers"]}

    # C1: Every record in atlas.js with `observations: []` (where paper has has_coverage=True)
    for r in atlas["records"]:
        bib = r["bibcode"]
        sid = r["star"]
        bs = papers_by_bib[bib]["by_star"][sid]
        if bs.get("has_coverage") and r["observations"] == []:
            ok_q, pq = rec_verified_quote(r)
            n_obs = len(bs.get("observations") or [])
            if bib in ("1992ApJ...394..320S", "2001A&A...368L..34C", "2004ApJ...610..427Z"):
                prob = f"Record models/re-analyses archival or literature data (`facility='{r['facility']}'`) with `observations: []` ({n_obs} searches recorded for `{sid}`); either link to a corresponding search entry or exclude pure literature re-modelling per protocol."
                fix = f"Add the corresponding observation entry (or drop if pure literature re-analysis without new spectra) in `{bib}`."
            elif bib == "2007A&A...471..551Q":
                prob = f"`13CO` record on `{sid}` (`facility='IRAM 30m'`) has `observations: []` even though `{sid}` has {n_obs} IRAM 30 m searches (`0, 1, 2` covering 1 mm, 2 mm, 3 mm) in the same paper."
                fix = f"Link `{r['id']}` `observations` to the IRAM 30 m searches (`[0, 2]` for J=2-1 and J=1-0) in `2007A&A...471..551Q`."
            elif bib in ("2007ApJ...668L.131M", "2010ApJ...712L..93T"):
                prob = f"Record (`{r['species']}`, `{r['status']}`, `facility='ARO'`) has `observations: []` despite `{sid}` having {n_obs} ARO searches in `{bib}` (note: in `2010ApJ...712L..93T` several of these are literature/model comparisons rather than newly searched lines)."
                fix = f"Link `{r['id']}` to the relevant ARO observation indices in `{bib}` (or drop unsearched literature/model comparison species)."
            elif bib == "2013MNRAS.436.1708R":
                prob = f"`{r['species']}` tentative record (`facility='VLBA 43 and 86 GHz'`) has `observations: []` despite `{sid}` having {n_obs} VLBA/VLA searches in `2013MNRAS.436.1708R`."
                fix = f"Link `{r['id']}` to the 43 and 86 GHz VLBA observation indices in `2013MNRAS.436.1708R`."
            else:
                prob = f"Record has empty `observations: []` although `has_coverage=True` ({n_obs} searches for `{sid}`)."
                fix = f"Populate `observations` on `{r['id']}` in `{bib}`."

            findings.append(make_finding(
                category="C", subcat="C1", severity="high", layer="extraction", confidence="confirmed" if ok_q else "likely",
                bibcode=bib, star=sid, record_id=r["id"], search_index=None,
                field="observations", value=r["observations"],
                problem=prob,
                evidence=f"DB: `{r['id']}` (`species='{r['species']}'`, `status='{r['status']}'`, `transitions={r['transitions']}`, `facility='{r['facility']}'`), `observations=[]`; star `{sid}` has {n_obs} searches in `{bib}`. {pq}",
                fix=fix,
                confirmed_in_paper=ok_q,
            ))

    # C2: Every unused search in atlas.js (search in by_star[sid].observations referenced by 0 records of sid)
    used_by_star: dict[tuple[str, str], set[int]] = {}
    for r in atlas["records"]:
        for idx in r["observations"]:
            used_by_star.setdefault((r["bibcode"], r["star"]), set()).add(idx)

    unused_details = {
        ("1988ApJ...324.1071M", "cpd-52-9243", 1): ("high", "confirmed", "AAT FIGS H & K spectrum was obtained for CPD -52°9243 (Fig. 3) covering CO 2.3 µm and H2 S(1), yet both records (`CO`, `H2`) link only to search #0 (`MSO CIGS`), leaving search #1 (`AAT FIGS`) unreferenced.", r"FIGS on the AAT|CPD -52", "Add search index `1` (`AAT FIGS`) to `observations` and `facility` of the `CPD -52°9243` `CO` and `H2` records in `1988ApJ...324.1071M`."),
        ("1988ApJ...324.1071M", "cd-57-3107", 1): ("high", "confirmed", "AAT FIGS H & K spectrum was obtained for CPD -57°2874 (`cd-57-3107`, Fig. 3) covering CO 2.3 µm and H2 S(1), yet both records (`CO`, `H2`) link only to search #0 (`MSO CIGS`), leaving search #1 (`AAT FIGS`) unreferenced.", r"FIGS on the AAT|57°2874", "Add search index `1` (`AAT FIGS`) to `observations` and `facility` of the `CPD -57°2874` `CO` and `H2` records in `1988ApJ...324.1071M`."),
        ("2001ApJ...557..844H", "vy-cma", 1): ("medium", "confirmed", "ISO LWS search (`45 to 200 µm`) is listed for VY CMa in `observations[1]`, used in the paper for continuum SED modelling while citing Barlow's H2O rotational lines, but no record links to it.", r"long-wavelength spectrometers, SWS and LWS", "Either link the `H2O` record to `observations[1]` if LWS H2O lines are in scope, or omit continuum-only LWS from molecular `observations` in `2001ApJ...557..844H`."),
        ("2005ApJS..157..138N", "eta-car", 1): ("low", "unsure", "HST STIS E230M (`1650-2360 Å`) is recorded as `observations[1]`, whereas both reported molecular records (`H2`, `CH`? — check Homunculus UV lines) link only to E140M (`observations[0]`), leaving `observations[1]` unused.", r"E230M", "Verify whether any molecular species were searched in E230M (`1650-2360 Å`) or annotate as atomic-only setup in `2005ApJS..157..138N`."),
        ("2014A&A...572A..17M", "alf-ori", 1): ("medium", "confirmed", "VLTI/AMBER `MR_H 1.65` (H-band) setup (`observations[1]`) covers second-overtone CO and H2O MOLsphere continuum/bands used in the paper's joint fit, but `CO` and `H2O` records link only to `observations[0]` (`MR_K 2.3`).", r"MR_H|1\.65", "Link `alf-ori` `CO`/`H2O` records to `observations[1]` if H-band molecular opacity was fitted, or note H-band as continuum-only in `2014A&A...572A..17M`."),
        ("2016A&A...593A.112K", "hd-268835", 4): ("medium", "confirmed", "CASLEO REOSC optical echelle (`4560-7100 Å`, `5780-9100 Å`, covering the 6159/6180 Å TiO band region) is listed as `observations[4]` for `LHA 120-S 73` (`hd-268835`), while `TiO` links only to FEROS (`observations[3]`).", r"REOSC/CASLEO", "Link `hd-268835` `TiO` to `observations[4]` if CASLEO spectra contributed to the optical TiO analysis, or remove atomic-only optical setups in `2016A&A...593A.112K`."),
        ("2017A&A...597A...9W", "hd-119796", 0): ("high", "confirmed", "VLTI/AMBER `MR-K 2.1 µm` (`observations[0]`, covering the 2.0 µm H2O band shown in Fig. 1 left) is unused because `hd-119796` `H2O` (`#2`) links only to `observations[1]` (`MR-K 2.3 µm`).", r"MR-K 2\.1", "Add search index `0` (`MR-K 2.1 µm`) to `hd-119796` `H2O` (`2017A&A...597A...9W#hd-119796#2`) `observations`."),
        ("2018ApJ...869..157C", "alf-ori", 1): ("medium", "confirmed", "HST STIS `E230M (λc 1978, 1640-2150 Å)` search (`observations[1]`) is unreferenced by all 3 `alf-ori` records (`CO`, `OH`, `H2`), which only link to FUV `E140M` (`observations[0]`) even though NUV OH/CO bands fall in E230 settings.", r"E230|molecular absorptions", "Link NUV molecular records (e.g. `OH` around 3064-3118 Å or `CO` fourth-positive bands extending >1640 Å) to the matching STIS NUV grating searches in `2018ApJ...869..157C`."),
        ("2018ApJ...869..157C", "alf-ori", 2): ("medium", "confirmed", "HST STIS `E230M (λc 2707, 2865-3118 Å, covering OH A-X ~3064 Å)` search (`observations[2]`) is unreferenced by `alf-ori` `OH` (`#2`), which points only to `observations[0]` (`1150-1700 Å`).", r"E230|molecular absorptions", "Link `2018ApJ...869..157C#alf-ori#2` (`OH`) to `observations[2]` (`2865-3118 Å`)."),
        ("2018ApJ...869..157C", "alf-ori", 3): ("low", "unsure", "HST STIS `E230H (λc 2263, 2132-2393 Å)` search (`observations[3]`) is unreferenced by all `alf-ori` molecular records in `2018ApJ...869..157C`.", r"E230", "Verify whether molecular features were analysed in `E230H (2132-2393 Å)` or omit non-molecular NUV grating settings in `2018ApJ...869..157C`."),
        ("2018ApJ...869..157C", "alf-ori", 4): ("low", "unsure", "HST STIS `E230H (λc 2513, 2386-2649 Å)` search (`observations[4]`) is unreferenced by all `alf-ori` molecular records in `2018ApJ...869..157C`.", r"E230", "Verify whether molecular features were analysed in `E230H (2386-2649 Å)` or omit non-molecular NUV grating settings in `2018ApJ...869..157C`."),
        ("2019A&A...627A.114K", "vy-cma", 0): ("medium", "confirmed", "ALMA Band 6 search (`observations[0]`, `220.6-224.3, 235.2-237.1, 238.1-240.0 GHz`) is unreferenced by all 7 VY CMa records (which link only to Band 7 `observations[1]`); paper notes state Band 6 spectral lines were already published in Kamiński et al. 2013b and here used for continuum spectral index.", r"Band 6 observations took place", "Either omit continuum-only Band 6 from molecular `observations` in `2019A&A...627A.114K` or document why no line records attach to it."),
    }

    for p in atlas["papers"]:
        bib = p["bibcode"]
        for sid, bs in p.get("by_star", {}).items():
            obs_list = bs.get("observations") or []
            used = used_by_star.get((bib, sid), set())
            for sidx, obs in enumerate(obs_list):
                if sidx not in used:
                    sev, conf, prob, pat, fix = unused_details[(bib, sid, sidx)]
                    ok2, pq2 = fmt_quote(bib, pat)
                    ok_o, pq_o = obs_verified_quote(bib, obs)
                    q_use = pq2 or pq_o
                    findings.append(make_finding(
                        category="C", subcat="C2", severity=sev, layer="extraction", confidence=conf,
                        bibcode=bib, star=sid, record_id=None, search_index=sidx,
                        field=f"papers['{bib}'].by_star['{sid}'].observations[{sidx}]",
                        value={"facility": obs.get("facility"), "spectral_coverage": obs.get("spectral_coverage")},
                        problem=prob,
                        evidence=f"DB: `{bib}` `{sid}` search #{sidx} (`facility='{obs.get('facility')}'`, `spectral_coverage='{obs.get('spectral_coverage')}'`) is referenced by 0 of {bs.get('n_records')} records for `{sid}`. {q_use}",
                        fix=fix,
                        confirmed_in_paper=bool(ok2 or ok_o),
                    ))

    # C3: Record `facility` / `transitions` mismatches against linked searches (genuine coverage/telescope discrepancies, not mere downstream B bugs)
    recs_by_id = {r["id"]: r for r in atlas["records"]}
    c3_cases = [
        (
            "2007A&A...465..457C#hd-179821#1", "high",
            "Record has `facility: 'IRAM PdBI (+ 30m zero-spacing)'` (`telescopes: ['IRAM 30 m', 'NOEMA / PdBI']`), but raw `extraction.observations[2]` (`IRAM 30m OTF`) omitted `'AFGL2343'` from `targets` (listing only `'IRC+10420'`), so `build_site.py` dropped pointer `2` and linked `hd-179821#1` only to PdBI searches `[0, 1]`.",
            r"AFGL\s*2343|30\s*m",
            "Add `'AFGL2343'` to `extraction.observations[2].targets` in `2007A&A...465..457C.json`.",
        ),
        (
            "2007A&A...465..457C#irc-+10420#1", "medium",
            "Record lists `transitions: ['J=1-0', 'J=2-1', 'J=6-5']` (`CO J=6-5` at ~691.5 GHz is CSO archival/literature data compared in modelling), while linked searches `[0, 1, 2]` are IRAM PdBI and IRAM 30 m at 115 and 230 GHz only.",
            r"6-5|691|CSO",
            "Remove literature `'J=6-5'` from `2007A&A...465..457C#irc-+10420#1` `transitions` (or add the sub-mm search if newly analysed).",
        ),
        (
            "1995ApJ...449..365G#vx-sgr#1", "medium",
            "Record lists `transitions: ['J = 1-0, v = 1', 'J = 2-1, v = 1']` (~43.1 and ~86.2 GHz), whereas the sole linked search `[0]` is `'VLBA 7 mm (SiO v=1 J=1-0)'` (`43.122 GHz` only; 86 GHz `J=2-1` was single-dish/literature context).",
            r"J\s*=\s*2\s*-\s*1|86",
            "Remove `'J = 2-1, v = 1'` from `1995ApJ...449..365G#vx-sgr#1` `transitions` or add the 86 GHz search if observed in this paper.",
        ),
        (
            "2006ApJ...645.1448T#mu-cep#2", "medium",
            "Record lists `transitions: ['first overtone bands (2.3 µm)', 'second overtone bands (1.7 µm)']`, but linked search `[0]` (`ISO SWS`) has `spectral_coverage: '1.4, 1.9, 2.03, and 2.2-4.2 µm'`, omitting the 1.6-1.7 µm H-band CO Δv=3 region.",
            r"second overtone|1\.7",
            "Update `observations[0].spectral_coverage` in `2006ApJ...645.1448T` to `'2.38-45 µm'` / full ISO SWS + NIR coverage covering 1.7 µm.",
        ),
        (
            "2007ApJ...656.1109M#vy-cma#1", "medium",
            "Record (`facility: 'SMA'`) lists `transitions: ['J=2-1', 'J=3-2', 'J=6-5', 'J=7-6']`, bundling literature JCMT CO `J=3-2, 6-5, 7-6` spectra from Kemper et al. (2003) into a record linked only to search `[0]` (`SMA 1.3 mm (230 GHz) receivers`).",
            r"Kemper|JCMT",
            "Restrict `2007ApJ...656.1109M#vy-cma#1` `transitions` to SMA `['J=2-1']` (literature Kemper et al. 2003 JCMT lines are already in `2003A&A...407..609K`).",
        ),
        (
            "2007ApJ...666L..29T#vy-cma#1", "high",
            "Record (`PO`, `facility: 'ARO 10 m SMT (1 mm) and 12 m (2 mm)'`) includes `'2 mm lines (not detected)'` (~152 GHz on ARO 12 m), but `observations` contains only search `[0]` (`ARO SMT 10 m` at `239.9-240.2, 283.6-283.8 GHz`), omitting the ARO 12 m 2 mm search.",
            r"12\s*m|2\s*mm",
            "Add an `observations` entry for the ARO 12 m 2 mm PO search in `2007ApJ...666L..29T` and link `#vy-cma#1` to it.",
        ),
        (
            "2008A&A...488..203Q#hd-179821#8", "medium",
            "Record (`SiO`) lists `transitions: ['J=2-1', 'J=3-2', 'J=5-4']` (~86.8, ~130.3, ~217.1 GHz), but linked search `[1]` has `spectral_coverage: '29SiO J=2-1, HCN J=1-0, SiO J=5-4, HCN J=3-2'` (omitting 2 mm `SiO J=3-2`).",
            r"SiO|3-2",
            "Add `SiO J=3-2` (~130.3 GHz) to `observations[1].spectral_coverage` in `2008A&A...488..203Q`.",
        ),
        (
            "2009ApJ...697..409D#irc-+10420#1", "medium",
            "Record (`CO`, `facility: 'SMA'`) lists `transitions: ['J=2-1', 'J=1-0', 'J=3-2', 'J=4-3', 'J=6-5']`, bundling literature single-dish lines from Kemper et al. (2003) and Teyssier et al. (2006) into a record linked only to SMA 230 GHz search `[0]`.",
            r"Kemper|Teyssier",
            "Restrict `2009ApJ...697..409D#irc-+10420#1` `transitions` to the newly observed SMA `['J=2-1']` transition.",
        ),
        (
            "2009ApJ...697..409D#irc-+10420#2", "medium",
            "Record (`13CO`, `facility: 'SMA'`) lists `transitions: ['J=2-1', 'J=1-0']` (`J=1-0` at 110.2 GHz is literature IRAM 30 m data from Bujarrabal et al. 2001), while linked search `[0]` is SMA 230 GHz (`220.4 GHz` LSB).",
            r"Bujarrabal|13CO J=1-0",
            "Restrict `2009ApJ...697..409D#irc-+10420#2` `transitions` to SMA `['J=2-1']`.",
        ),
        (
            "2010A&A...523A..18D#vy-cma#1", "medium",
            "Record (`CO`) includes `'J=1-0'` (115.27 GHz) in `transitions`, whereas linked searches `[0, 1]` cover `691.5 GHz` (APEX) and `230.5-345.8 GHz` (JCMT) only (`J=1-0` came from literature SEST/IRAM/OSO/NRO compilations).",
            r"APEX|JCMT",
            "Either add the 3 mm `J=1-0` archival search to `observations` or restrict `transitions` to the searches listed in `2010A&A...523A..18D`.",
        ),
        (
            "2010A&A...523A..18D#irc-+10420#1", "medium",
            "Record (`CO`) includes `'J=1-0'` (115.27 GHz) in `transitions`, whereas linked searches `[0, 1, 2]` are JCMT (`230.5-691.5 GHz`), IRAM 30 m (`230.5 GHz` only), and CSO (`230.5-691.5 GHz`), none covering 115.27 GHz.",
            r"10420|IRAM",
            "Include `'CO(1-0)'` (115.27 GHz) in `2010A&A...523A..18D` IRAM 30 m `spectral_coverage` (or drop literature-only transitions).",
        ),
        (
            "2012AJ....144...36O#alf-ori#2", "medium",
            "Record (`CO`, `facility: 'CARMA; SOFIA GREAT'`) lists `'J=6-5'`, `'J=10-9'`, `'J=16-15'` (~691, 1152, 1841 GHz from Kemper et al. / De Beck et al. / Herschel HIFI literature) alongside `J=2-1` (CARMA) and `J=12-11` (SOFIA GREAT), outside linked searches `[0, 1]`.",
            r"Kemper|De Beck",
            "Restrict `2012AJ....144...36O#alf-ori#2` `transitions` to CARMA `J=2-1` and SOFIA GREAT `J=12-11`.",
        ),
        (
            "2013A&A...559A..93A#vy-cma#12", "medium",
            "Record (`29SiO`) includes `'v=0 J=18-17'` (~772.9 GHz, HIFI setting 1342209730 at ~772 GHz in Table 1), which falls outside all 6 HIFI frequency intervals listed in `observations[0].spectral_coverage` (`554-659, 750-755, 967-1207, 1762-1843 GHz`).",
            r"29\s*SiO|18-17",
            "Add the missing Herschel/HIFI ~770-775 GHz LO setting from Table 1 to `observations[0].spectral_coverage` in `2013A&A...559A..93A`.",
        ),
        (
            "2013A&A...559A..93A#vy-cma#17", "medium",
            "Record (`H13CN`) includes `'v2=1 J=7-6 l=1e'` (~604.4 GHz), which falls outside the 6 HIFI frequency intervals listed in `observations[0].spectral_coverage` (gap between 579 and 619 GHz).",
            r"604|H\s*13\s*CN",
            "Add the Herschel/HIFI ~604 GHz setting from Table 1 to `observations[0].spectral_coverage` in `2013A&A...559A..93A`.",
        ),
        (
            "2022MNRAS.510..383A#nml-cyg#3", "medium",
            "Record (`SiO`) includes `'v=1 J=13-12'` (~560.3 GHz) and `'v=1 J=15-14'` (~646.4 GHz) from archival Herschel/HIFI, whereas linked search `[1]` (`Herschel HIFI`) specifies only `'CO J=6-5, J=10-9, J=16-15'` (`691.6, 1152.7, 1844.4 GHz`).",
            r"Teyssier|13-12|15-14",
            "Expand `observations[1].spectral_coverage` in `2022MNRAS.510..383A` to include all re-analysed Herschel/HIFI bands (`557-1844 GHz`).",
        ),
        (
            "2022MNRAS.510..383A#nml-cyg#4", "medium",
            "Record (`29SiO`) includes `'J=13-12'` (~557.2 GHz) from archival Herschel/HIFI, whereas linked search `[1]` (`Herschel HIFI`) specifies only `'CO J=6-5, J=10-9, J=16-15'` (`691.6, 1152.7, 1844.4 GHz`).",
            r"29\s*SiO|13-12",
            "Include the 557 GHz HIFI band in `observations[1].spectral_coverage` in `2022MNRAS.510..383A`.",
        ),
    ]

    for rid, sev, prob, pat, fix in c3_cases:
        r = recs_by_id[rid]
        bib, sid = r["bibcode"], r["star"]
        obs_list = papers_by_bib[bib]["by_star"][sid]["observations"]
        linked = [{"idx": i, "fac": obs_list[i].get("facility"), "ghz": obs_list[i].get("ghz")} for i in r["observations"]]
        ok2, pq2 = fmt_quote(bib, pat)
        ok_r, pq_r = rec_verified_quote(r)
        q_use = pq2 or pq_r
        findings.append(make_finding(
            category="C", subcat="C3", severity=sev, layer="extraction", confidence="confirmed" if (ok2 or ok_r) else "likely",
            bibcode=bib, star=sid, record_id=rid, search_index=r["observations"][0] if len(r["observations"]) == 1 else None,
            field="transitions / facility vs observations",
            value={"transitions": r["transitions"], "facility": r["facility"], "linked_searches": linked},
            problem=prob,
            evidence=f"DB: `{rid}` has `transitions={r['transitions']}`, `facility='{r['facility']}'`, `observations={r['observations']}`, linked searches={linked}. {q_use}",
            fix=fix,
            confirmed_in_paper=bool(ok2 or ok_r),
        ))

    return findings
