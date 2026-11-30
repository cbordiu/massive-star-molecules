#!/usr/bin/env python3
"""Build exhaustive, programmatically verified findings for Categories G, H, and I."""

import re
from quote_helper import clean_ws, fmt_quote, make_finding, rec_verified_quote


def build_category_g(atlas: dict, exts: dict) -> list[dict]:
    findings: list[dict] = []

    # Group all detected records by (star, species) sorted by (year, bibcode, id)
    det_by_pair: dict[tuple[str, str], list[dict]] = {}
    for r in atlas["records"]:
        if r["status"] == "detected":
            det_by_pair.setdefault((r["star"], r["species"]), []).append(r)
    for k in det_by_pair:
        det_by_pair[k].sort(key=lambda x: (x["year"], x["bibcode"], x["id"]))

    # G1: Strictly earlier year `detected` record exists for the same (star, species)
    # G2: Same-year multiple `first_detection_claim: true` records for the same (star, species)
    # G3: `first_detection_claim: true` on a non-`detected` (`tentative` / `not_detected`) record
    seen_same_year_pairs: set[tuple[str, str, int]] = set()

    for r in sorted(atlas["records"], key=lambda x: (x["star"], x["species"], x["year"], x["id"])):
        if not r.get("first_detection_claim"):
            continue
        pair = (r["star"], r["species"])
        dets = det_by_pair.get(pair, [])
        strictly_earlier = [d for d in dets if d["year"] < r["year"]]
        ok_q, pq = rec_verified_quote(r)

        if r["status"] != "detected":
            same_yr = [d["id"] for d in dets if d["year"] == r["year"]]
            findings.append(make_finding(
                category="G", subcat="G3", severity="medium", layer="extraction", confidence="confirmed" if ok_q else "likely",
                bibcode=r["bibcode"], star=r["star"], record_id=r["id"], search_index=None,
                field="first_detection_claim", value={"first_detection_claim": True, "status": r["status"]},
                problem=f"`first_detection_claim` is `true` on a `status: '{r['status']}'` record (`{r['species']}` toward `{r['star']}`, later attributed to telluric O3 in `2022MNRAS.517...47A`; same-year `detected` record(s): {same_yr}).",
                evidence=f"DB: `{r['id']}` (`status='{r['status']}'`, `first_detection_claim=True`); same-year detections={same_yr}. {pq}",
                fix=f"Set `first_detection_claim: false` on `{r['id']}`.",
                confirmed_in_paper=ok_q,
            ))
            continue

        if strictly_earlier:
            first_e = strictly_earlier[0]
            e_list = [f"{d['id']} ({d['year']}, {d['emission']}, trans={d['transitions'][:2]})" for d in strictly_earlier[:3]]
            quote_txt = clean_ws((r.get("evidence") or {}).get("quote") or "")
            # Distinguish transition/wavelength-specific first claims vs overlooked prior detections
            is_trans_first = bool(re.search(r"rotational|submillimeter|electronic|FUV|ground-state|v\s*=\s*0|J\s*=|line|overtone|maser|survey", quote_txt, re.I))
            why = (
                f"Paper claims first detection of a specific transition, band, or excitation regime rather than the species itself, while `{r['species']}` was already detected toward `{r['star']}` in `{first_e['bibcode']}` ({first_e['year']})."
                if is_trans_first else
                f"`first_detection_claim: true`, but `{r['species']}` was already `detected` toward `{r['star']}` in `{first_e['bibcode']}` ({first_e['year']})."
            )
            findings.append(make_finding(
                category="G", subcat="G1", severity="medium", layer="extraction", confidence="confirmed" if ok_q else "likely",
                bibcode=r["bibcode"], star=r["star"], record_id=r["id"], search_index=None,
                field="first_detection_claim", value=True,
                problem=why,
                evidence=f"DB: `{r['id']}` (`year={r['year']}`, `species='{r['species']}'`, `transitions={r['transitions'][:3]}`) has earlier detection(s): {'; '.join(e_list)}. {pq}",
                fix=f"Set `first_detection_claim: false` on `{r['id']}` (species-level first detection belongs to `{first_e['id']}`).",
                confirmed_in_paper=ok_q,
            ))
        else:
            # Check same-year multiple claims when no strictly earlier detection exists
            same_yr_claims = [
                d for d in atlas["records"]
                if d["star"] == r["star"] and d["species"] == r["species"]
                and d["year"] == r["year"] and d.get("first_detection_claim") and d["id"] != r["id"]
            ]
            key_sy = (r["star"], r["species"], r["year"])
            if same_yr_claims and key_sy not in seen_same_year_pairs:
                seen_same_year_pairs.add(key_sy)
                all_ids = [r["id"]] + [d["id"] for d in same_yr_claims]
                same_paper = len({x.split("#")[0] for x in all_ids}) == 1
                prob_sy = (
                    f"Both component-split records (`{', '.join(all_ids)}`) in `{r['bibcode']}` carry `first_detection_claim: true` for `{r['species']}` toward `{r['star']}`."
                    if same_paper else
                    f"Multiple `{r['year']}` papers/records (`{', '.join(all_ids)}`) simultaneously carry `first_detection_claim: true` for `{r['species']}` toward `{r['star']}` (companion Letter/survey/proceedings or independent `{r['year']}` discoveries)."
                )
                findings.append(make_finding(
                    category="G", subcat="G2", severity="low", layer="extraction", confidence="confirmed" if ok_q else "likely",
                    bibcode=r["bibcode"], star=r["star"], record_id=r["id"], search_index=None,
                    field="first_detection_claim", value=all_ids,
                    problem=prob_sy,
                    evidence=f"DB: same-year `first_detection_claim=True` records for (`{r['star']}`, `{r['species']}`): {all_ids}. {pq}",
                    fix=f"Retain `first_detection_claim: true` only on the primary/earliest `{r['year']}` discovery record among {all_ids} (or document parallel discovery).",
                    confirmed_in_paper=ok_q,
                ))

    return findings


def build_category_h(atlas: dict, exts: dict) -> list[dict]:
    findings: list[dict] = []
    stars_by_id = {s["id"]: s for s in atlas["stars"]}

    # H1: Specific wrong parameter kind, wrong unit, log-as-linear scale, or printed exponent typo
    h1_cases = [
        # (bibcode, sid, param, val_match, severity, layer, pat, problem, fix)
        ("1981ApJ...248..638L", "rho-cas", "expansion_velocity", "-68", "medium", "extraction", r"-68\.1",
         "Heliocentric shell radial velocity (`-68 km s-1`, near ρ Cas systemic velocity `V_hel ~ -47 km s-1`) is extracted as `expansion_velocity` (`numeric: -68`).",
         "Reclassify or drop `-68 km s-1` from `expansion_velocity` on `rho-cas` in `1981ApJ...248..638L`."),
        ("2008ApJ...681.1574C", "ah-sco", "expansion_velocity", "-12.7", "low", "extraction", r"12\.7",
         "Infall/contraction velocity (`-12.7 km s-1`) of the SiO maser zone is stored under `expansion_velocity` with a negative `numeric: -12.7` (alongside `-14.1 km s-1`).",
         "Annotate infall sign convention or separate contraction velocities from `expansion_velocity` in `2008ApJ...681.1574C`."),
        ("2008ApJ...681.1574C", "ah-sco", "expansion_velocity", "-14.1", "low", "extraction", r"14\.1",
         "3D kinematics model contraction velocity (`-14.1 km s-1`) at `r0 = 10 mas` is stored under `expansion_velocity` with `numeric: -14.1`.",
         "Annotate infall sign convention or separate contraction velocities from `expansion_velocity` in `2008ApJ...681.1574C`."),
        ("2004ApJ...607..460L", "v838-mon", "current_mass", "0.008-0.03", "medium", "extraction", r"OH column|0\.008|0\.03",
         "Mass of the outer photospheric/molecular gas layer (`0.008-0.03 M_sun`, derived from OH column density) is stored as `param: 'current_mass'` (`numeric: 0.019`, stellar mass!) instead of `shell_mass`.",
         "Change `param` from `'current_mass'` to `'shell_mass'` (or drop photospheric layer mass) in `2004ApJ...607..460L`."),
        ("2013ApJ...778...22A", "vy-cma", "mass_loss_rate", "2-4e-4", "medium", "extraction", r"mass-loss rate of.*2-4",
         "`mass_loss_rate` (`value: '2-4e-4'`) has `unit: 'M_sun'` (missing `'yr-1'`) instead of `'M_sun yr-1'`.",
         "Change `unit` from `'M_sun'` to `'M_sun yr-1'` on `vy-cma` `mass_loss_rate` in `2013ApJ...778...22A`."),
        ("2012A&A...548A..72C", "cpd-52-9243", "teff", "log Teff = 4.2", "low", "extraction", r"log T.*4\.2",
         "Logarithmic value string `'log Teff = 4.2'` is paired with linear `unit: 'K'` (`numeric: 15849`) instead of `value: '4.2'`, `unit: 'log K'`.",
         "Set `value: '4.2'` and `unit: 'log K'` (keeping `numeric: 15849`) in `2012A&A...548A..72C`."),
        ("2015AJ....149...13M", "mwc-137", "teff", "log Teff = 4.41", "low", "extraction", r"log\(Teff \[K\]\)",
         "Logarithmic value string `'log Teff = 4.41'` is paired with linear `unit: 'K'` (`numeric: 25704`) instead of `value: '4.41'`, `unit: 'log K'`.",
         "Set `value: '4.41'` and `unit: 'log K'` in `2015AJ....149...13M`."),
        ("2015AJ....149...13M", "mwc-137", "teff", "log Teff = 4.49", "low", "extraction", r"log\(Teff \[K\]\)",
         "Logarithmic value string `'log Teff = 4.49'` is paired with linear `unit: 'K'` (`numeric: 30903`) instead of `value: '4.49'`, `unit: 'log K'`.",
         "Set `value: '4.49'` and `unit: 'log K'` in `2015AJ....149...13M`."),
        ("2015AJ....149...13M", "mwc-137", "teff", "log Teff = 4.48", "low", "extraction", r"log\(Teff \[K\]\)",
         "Logarithmic value string `'log Teff = 4.48'` is paired with linear `unit: 'K'` (`numeric: 30200`) instead of `value: '4.48'`, `unit: 'log K'`.",
         "Set `value: '4.48'` and `unit: 'log K'` in `2015AJ....149...13M`."),
        ("2009A&A...508..759C", "hd-117688", "mass_loss_rate", "log Mdot = -4.2", "low", "extraction", r"Hamann",
         "Logarithmic value string `'log Mdot = -4.2'` is paired with linear `unit: 'M_sun yr-1'` (`numeric: 6.3e-5`) instead of `value: '-4.2'`, `unit: 'log(M_sun yr-1)'`.",
         "Set `value: '-4.2'` and `unit: 'log(M_sun yr-1)'` in `2009A&A...508..759C`."),
        ("2023A&A...669A..76G", "hd-95687", "mass_loss_rate", "log Mdot = -5.50", "low", "extraction", r"mass-loss",
         "Logarithmic value string `'log Mdot = -5.50'` is paired with linear `unit: 'M_sun yr-1'` (`numeric: 3.16e-6`) instead of `value: '-5.50'`, `unit: 'log(M_sun yr-1)'`.",
         "Set `value: '-5.50'` and `unit: 'log(M_sun yr-1)'` in `2023A&A...669A..76G`."),
        ("2023A&A...669A..76G", "v602-car", "mass_loss_rate", "log Mdot = -5.0", "low", "extraction", r"mass-loss",
         "Logarithmic value string `'log Mdot = -5.0'` is paired with linear `unit: 'M_sun yr-1'` (`numeric: 1e-5`) instead of `value: '-5.0'`, `unit: 'log(M_sun yr-1)'`.",
         "Set `value: '-5.0'` and `unit: 'log(M_sun yr-1)'` in `2023A&A...669A..76G`."),
        ("2018ApJ...856..169Z", "nml-cyg", "radius", "2.6", "low", "extraction", r"2\.6.*10\s*-14",
         "Paper Table 1 misprints NML Cyg's stellar radius as `'2.6 × 10^-14'` cm (sign typo for `2.6 × 10^+14` cm = 3736 R_sun); `value: '2.6×10 -14'` contradicts `numeric: 2.6e14` without an explanatory `note`.",
         "Add a `note` on `nml-cyg` `radius` in `2018ApJ...856..169Z` documenting the paper's `-14` exponent typo (and normalise `numeric` to `R_sun`)."),
        ("2022ApJ...933..175G", "eta-car", "teff", "9.47e2", "medium", "extraction", r"9\.47×102 K",
         "Paper Table 3 misprints CMFGEN wind `Teff(τ = 2/3)` as `'9.47×10^2 K'` (and `Teff(τ = 10)` as `'2.28×10^3 K'`, both off by a factor of 10 from standard 9,470 K / 22,800 K η Car-A CMFGEN models); copying `numeric: 947` K gives η Car an unphysical sub-1000 K effective temperature.",
         "Set `numeric: null` (or flag Table 3's factor-of-10 exponent misprint in `note`) on `eta-car` `teff` in `2022ApJ...933..175G`."),
        ("1989A&A...210..225N", "nml-cyg", "distance", "3400", "low", "extraction", r"NML Cyg\s*\|\s*3400",
         "Paper Table 1b prints `3400` pc for NML Cyg directly beneath IRC+10420's `3400` pc (~2× NML Cyg's standard 1.6-2.0 kpc Cyg OB2 distance); copied literally (`numeric: 3.4` kpc) without a `note`.",
         "Add a `note` on `nml-cyg` `distance` in `1989A&A...210..225N` noting Table 1b's `3400 pc` entry."),
        ("2018A&A...609A..67K", "alf-ori", "distance", "4.51", "low", "extraction", r"4\.51|parallax",
         "Parallax (`value: '4.51'`, `unit: 'mas (parallax)'`) is stored as `param: 'distance'` with inverted `numeric: 0.222` (kpc), mixing parallax `value`/`unit` with distance `numeric`.",
         "Store distance (`value: '222'`, `unit: 'pc'`, `numeric: 0.222`, noting 4.51 mas parallax) in `2018A&A...609A..67K`."),
    ]

    for bib, sid, pname, vsub, sev, lay, pat, prob, fix in h1_cases:
        s = stars_by_id[sid]
        matches = [
            (pidx, p) for pidx, p in enumerate(s.get("params", []))
            if p.get("bibcode") == bib and p.get("param") == pname and vsub in str(p.get("value", ""))
        ]
        assert matches, f"Missing expected parameter: {bib} {sid} {pname} {vsub}"
        pidx, pobj = matches[0]
        ok_q, pq = fmt_quote(bib, pat)
        findings.append(make_finding(
            category="H", subcat="H1", severity=sev, layer=lay, confidence="confirmed" if ok_q else "likely",
            bibcode=bib, star=sid, record_id=None, search_index=None,
            field=f"stars['{sid}'].params[{pidx}] ({pname})",
            value={"param": pname, "value": pobj.get("value"), "unit": pobj.get("unit"), "numeric": pobj.get("numeric")},
            problem=prob,
            evidence=f"DB: `{bib}` `{sid}` `params[{pidx}]` (`{pname}`) = {{value: '{pobj.get('value')}', unit: '{pobj.get('unit')}', numeric: {pobj.get('numeric')}, note: '{pobj.get('note')}'}}. {pq}",
            fix=fix,
            confirmed_in_paper=ok_q,
        ))

    # H2: Every `radius` and `age` entry whose `numeric` field is populated in a non-canonical unit scale
    for s in atlas["stars"]:
        sid = s["id"]
        for pidx, pobj in enumerate(s.get("params", [])):
            num = pobj.get("numeric")
            if num is None:
                continue
            pname = pobj.get("param")
            unit = (pobj.get("unit") or "").strip()
            bib = pobj.get("bibcode") or ""
            if pname == "radius" and not re.search(r"R_?sun|R⊙", unit, re.I):
                if bib == "2018ApJ...856..169Z" and sid == "nml-cyg":
                    continue
                is_ang = "mas" in unit.lower()
                findings.append(make_finding(
                    category="H", subcat="H2", severity="medium", layer="derivation", confidence="confirmed",
                    bibcode=bib, star=sid, record_id=None, search_index=None,
                    field=f"stars['{sid}'].params[{pidx}].numeric (radius)",
                    value={"value": pobj.get("value"), "unit": unit, "numeric": num},
                    problem=(
                        f"Angular diameter/radius in `'{unit}'` (`numeric: {num}`) is stored in `radius.numeric` alongside linear radii in `R_sun` (~500–2000), `AU` (~5–22), and `cm` (~10^14) without unit normalisation."
                        if is_ang else
                        f"Linear radius in `'{unit}'` (`numeric: {num}`) is stored unnormalised in `radius.numeric` instead of `R_sun` (contrast `2016MNRAS.462.2995M`, which converted `1.21e14 cm` -> `numeric: 1738` `R_sun`)."
                    ),
                    evidence=f"DB: `stars['{sid}'].params[{pidx}]` from `{bib}` has `param='radius'`, `value='{pobj.get('value')}'`, `unit='{unit}'`, `numeric={num}`.",
                    fix="Normalise `radius.numeric` to `R_sun` in `build_site.py` (and set `numeric: null` or separate `angular_size` when `unit` is `'mas'`).",
                    confirmed_in_paper=False,
                ))
            elif pname == "age" and "log" in unit.lower():
                findings.append(make_finding(
                    category="H", subcat="H2", severity="medium", layer="derivation", confidence="confirmed",
                    bibcode=bib, star=sid, record_id=None, search_index=None,
                    field=f"stars['{sid}'].params[{pidx}].numeric (age)",
                    value={"value": pobj.get("value"), "unit": unit, "numeric": num},
                    problem=f"`age` entry in `'{unit}'` stores logarithmic `numeric: {num}` (~10^{num} yr), whereas other `age` entries store linear years (`1e4`–`2e7` yr).",
                    evidence=f"DB: `stars['{sid}'].params[{pidx}]` from `{bib}` has `param='age'`, `value='{pobj.get('value')}'`, `unit='{unit}'`, `numeric={num}`.",
                    fix="Convert `log yr` (`10**numeric`) to linear `yr` when populating `age.numeric` in `build_site.py`.",
                    confirmed_in_paper=False,
                ))

    return findings


def build_category_i(atlas: dict, exts: dict) -> list[dict]:
    findings: list[dict] = []
    recs_by_id = {r["id"]: r for r in atlas["records"]}

    # I1: `build_site.telescopes()` false match (`KPNO 2.1m Phoenix` -> `['Gemini']`)
    r_phx = recs_by_id["1999A&A...347L..35R#alf-ori#1"]
    s_phx = atlas["papers"][[p["bibcode"] for p in atlas["papers"]].index("1999A&A...347L..35R")]["by_star"]["alf-ori"]["observations"][0]
    ok_q, pq = fmt_quote("1999A&A...347L..35R", r"Kitt Peak|2\.1|Phoenix")
    findings.append(make_finding(
        category="I", subcat="I1", severity="medium", layer="derivation", confidence="confirmed" if ok_q else "likely",
        bibcode="1999A&A...347L..35R", star="alf-ori", record_id=r_phx["id"], search_index=0,
        field="telescopes",
        value={"record_telescopes": r_phx["telescopes"], "facility": r_phx["facility"]},
        problem="`build_site.telescopes()` line 373 maps `\\bPhoenix\\b` unconditionally to `'Gemini'`, mislabelling `'KPNO 2.1m Phoenix...'` (Kitt Peak 2.1 m before Phoenix moved to Gemini South) as `['Gemini']` on both record `#alf-ori#1` and search `0` (meanwhile 120+ records from `JWST`, `AAT`, `CSO`, `IUE`, `KPNO`, `CTIO`, `Haystack`, `Lick`, `Jodrell Bank`, `Nançay` get `telescopes: []`).",
        evidence=f"DB: `{r_phx['id']}` `facility='{r_phx['facility']}'`, `telescopes={r_phx['telescopes']}`; search #0 `facility='{s_phx['facility']}'`, `telescopes={s_phx['telescopes']}`. {pq}",
        fix="Guard `\\bPhoenix\\b` with `(?!.*\\bKPNO\\b)(?!.*Kitt Peak)` in `pipeline/build_site.py:telescopes()` and add patterns for `JWST`, `AAT`, `CSO`, `IUE`, `KPNO`, `CTIO`, `Haystack`, `NRAO`, `Jodrell Bank`, `Nançay`.",
        confirmed_in_paper=ok_q,
    ))

    # I2: `build_site.display_name()` Bayer Greek conversion bug on two-uppercase constellation abbreviations (`CMa`)
    for s in atlas["stars"]:
        if re.match(r"^(?:alf|bet|gam|del|eps|zet|eta|tet|iot|kap|lam|mu|nu|ksi|omi|pi|rho|sig|tau|ups|phi|chi|psi|ome)\d*\s+[A-Z]", s["name"]):
            sj_bib = next((p["bibcode"] for p in atlas["papers"] if s["id"] in p.get("stars", [])), "2018MNRAS.475.2003O")
            findings.append(make_finding(
                category="I", subcat="I2", severity="low", layer="derivation", confidence="confirmed",
                bibcode=sj_bib, star=s["id"], record_id=None, search_index=None,
                field=f"stars['{s['id']}'].name",
                value=s["name"],
                problem="`build_site.display_name()` line 30 uses lookahead `(?= [A-Z][a-z]{2}$)`, which requires two lowercase letters in the 3-letter IAU constellation abbreviation and fails on constellations with a second uppercase letter (`CMa`, `CVn`, `LMi`, `CrA`, `CrB`, `PsA`, `TrA`), leaving SIMBAD Bayer names unconverted.",
                evidence=f"DB: `stars['{s['id']}']` has `name='{s['name']}'`, `ascii='{s['ascii']}'`, `simbad_id='{s['simbad_id']}'` (cf. `alf-ori` -> `'α Ori'`).",
                fix="Change `(?= [A-Z][a-z]{2}$)` to `(?= [A-Z][A-Za-z]{2}$)` in `pipeline/build_site.py:display_name()`.",
                confirmed_in_paper=False,
            ))

    # I3: `classify.multiplicity_status()` misclassifies negated/marginal `binarity` strings as `'binary'` (and misses `'WN5+B1II'`)
    for s in atlas["stars"]:
        sid = s["id"]
        for pobj in s.get("params", []):
            if pobj.get("param") != "binarity":
                continue
            val = pobj.get("value") or ""
            ms = pobj.get("multiplicity")
            bib = pobj.get("bibcode") or ""
            if ms == "binary" and re.search(r"free of the effects of binarity|no visible companion|probably single|no indications? for a companion|not known to be a binary|marginal evidence of a binary", val, re.I):
                ok_q, pq = fmt_quote(bib, r"binary|companion|single")
                findings.append(make_finding(
                    category="I", subcat="I3", severity="medium", layer="derivation", confidence="confirmed" if ok_q else "likely",
                    bibcode=bib, star=sid, record_id=None, search_index=None,
                    field=f"stars['{sid}'].params (binarity.multiplicity)",
                    value={"value": val, "multiplicity": ms},
                    problem="`classify.multiplicity_status()` lines 74-77 check a narrow `none_found` regex (`no ... companion|single star|not a binary`) before matching `binary|companion` anywhere in `value`, misclassifying negated/single/marginal binarity statements as `'binary'`.",
                    evidence=f"DB: `stars['{sid}'].params` (`{bib}`) has `param='binarity'`, `value='{val}'`, `multiplicity='{ms}'`. {pq}",
                    fix="Broaden `none_found` in `pipeline/classify.py:multiplicity_status()` to match `'free of ... binarity'`, `'no (?:visible |indications? (?:for|of) a? )?companion'`, `'not known to be a binary'`, and `'marginal evidence'`.",
                    confirmed_in_paper=ok_q,
                ))
            elif ms is None and "+" in val and re.search(r"WN\d+\s*\+\s*[OB]", val):
                ok_q, pq = fmt_quote(bib, r"WN5|binary")
                findings.append(make_finding(
                    category="I", subcat="I3", severity="medium", layer="derivation", confidence="confirmed" if ok_q else "likely",
                    bibcode=bib, star=sid, record_id=None, search_index=None,
                    field=f"stars['{sid}'].params (binarity.multiplicity)",
                    value={"value": val, "multiplicity": ms},
                    problem="`classify.multiplicity_status()` does not match composite spectroscopic binary notation `'WN5+B1II'`, returning `multiplicity: null` instead of `'binary'`.",
                    evidence=f"DB: `stars['{sid}'].params` (`{bib}`) has `param='binarity'`, `value='{val}'`, `multiplicity={ms}`. {pq}",
                    fix="Match composite spectral types `(?:WN|WC|WO|O|B)\\d*\\s*\\+\\s*[OBAFGKM]` as `'binary'` in `pipeline/classify.py:multiplicity_status()`.",
                    confirmed_in_paper=ok_q,
                ))

    # I4: Record `quantities` contract violations on thermal records:
    # (a) `not_detected` records carrying `limit != 'upper'` non-temperature quantities (model predictions or solar-scaled inputs stored as measured quantities!)
    for r in atlas["records"]:
        if r["status"] == "not_detected" and r["emission"] != "maser":
            bad_qs = [
                q for q in (r.get("quantities") or [])
                if q.get("limit") != "upper" and q.get("kind") not in ("excitation_temperature", "rotational_temperature")
            ]
            if bad_qs:
                ok_q, pq = rec_verified_quote(r)
                q_sum = [(q.get("kind"), q.get("limit"), q.get("value"), q.get("unit"), q.get("method")) for q in bad_qs]
                findings.append(make_finding(
                    category="I", subcat="I4a", severity="medium", layer="extraction", confidence="confirmed" if ok_q else "likely",
                    bibcode=r["bibcode"], star=r["star"], record_id=r["id"], search_index=None,
                    field="quantities (non-upper on status='not_detected')",
                    value=q_sum,
                    problem="Thermal `not_detected` record stores non-upper-limit quantities (theoretical chemical-model predictions, adopted solar-scaled input columns, or model diameter ratios with `limit='none'`/`'range'`/`'lower'`) instead of observational upper limits only.",
                    evidence=f"DB: `{r['id']}` (`species='{r['species']}'`, `status='not_detected'`), non-upper `quantities={q_sum}`. {pq}",
                    fix=f"Remove theoretical/adopted non-upper-limit quantities from `not_detected` record `{r['id']}`.",
                    confirmed_in_paper=ok_q,
                ))

    # (b) `isotopic_ratio` attached to denominator isotopologue instead of numerator (`pipeline/prompt.md` line 43)
    denom_rids = [
        "1989ChA&A..13...46Z#vy-cma#1",
        "1989ChA&A..13...46Z#vy-cma#2",
        "1989ChA&A..13...46Z#vx-sgr#1",
        "2009ApJ...690..837M#irc-+10420#2",
        "2009ApJ...690..837M#alf-ori#2",
        "2009ApJ...690..837M#nml-cyg#2",
        "2021A&A...655A..32K#v838-mon#3",
        "2021MNRAS.500.5500B#ag-car#2",
    ]
    for rid in denom_rids:
        r = recs_by_id[rid]
        ir_qs = [q for q in r["quantities"] if q.get("kind") == "isotopic_ratio"]
        ok_q, pq = rec_verified_quote(r)
        q_sum = [(q.get("value"), q.get("unit")) for q in ir_qs]
        findings.append(make_finding(
            category="I", subcat="I4b", severity="low", layer="extraction", confidence="confirmed" if ok_q else "likely",
            bibcode=r["bibcode"], star=r["star"], record_id=rid, search_index=None,
            field="quantities (isotopic_ratio on denominator species)",
            value={"record_species": r["species"], "isotopic_ratio": q_sum},
            problem=f"`isotopic_ratio` (`{q_sum}`) is attached to the denominator isotopologue record (`{r['species']}`) instead of the numerator species (`CO` or `SiO`), reversing the convention in `pipeline/prompt.md` line 43 and duplicating or misplacing ratios across records.",
            evidence=f"DB: `{rid}` (`species='{r['species']}'`), `isotopic_ratio={q_sum}`. {pq}",
            fix=f"Attach `isotopic_ratio` `{q_sum[0][1]}` to the numerator species record (or invert to `{r['species']}/main`) in `{r['bibcode']}`.",
            confirmed_in_paper=ok_q,
        ))

    # (c) Duplicate `(kind, method)` entries within a single record's `quantities` (`pipeline/prompt.md` line 45)
    for r in atlas["records"]:
        counts: dict[tuple[str, str], list[dict]] = {}
        for q in r.get("quantities") or []:
            k = (q.get("kind") or "", q.get("method") or "")
            counts.setdefault(k, []).append(q)
        for (kind, meth), qlist in counts.items():
            if len(qlist) > 1:
                ok_q, pq = rec_verified_quote(r)
                vals = [(q.get("value"), q.get("unit")) for q in qlist]
                findings.append(make_finding(
                    category="I", subcat="I4c", severity="low", layer="extraction", confidence="confirmed" if ok_q else "likely",
                    bibcode=r["bibcode"], star=r["star"], record_id=r["id"], search_index=None,
                    field="quantities (duplicate kind + method)",
                    value={"kind": kind, "method": meth, "entries": vals},
                    problem=f"Record contains {len(qlist)} `quantities` entries with identical `(kind='{kind}', method='{meth}')` ({vals}), violating the one-entry-per-`(kind, method)` rule (`pipeline/prompt.md` line 45).",
                    evidence=f"DB: `{r['id']}` (`species='{r['species']}'`), duplicate `(kind, method)` entries={vals}. {pq}",
                    fix=f"Distinguish `method` labels (e.g. by isotope pair or clump/aperture) on `{r['id']}`.",
                    confirmed_in_paper=ok_q,
                ))

    # I5: `verify.py` `value_tokens()` scientific-notation false failure (`'1.0e15'` -> `'1015'`) and `not_found` quote audits in `atlas.js`
    for r in atlas["records"]:
        for vidx, v in enumerate(((r.get("audit") or {}).get("values") or [])):
            if v.get("quote", {}).get("verdict") == "exact" and v.get("in_quote") is False and re.search(r"\d\.\d+[eE][+-]?\d+|\de[+-]?\d+", str(v.get("value", ""))):
                findings.append(make_finding(
                    category="I", subcat="I5a", severity="low", layer="derivation", confidence="confirmed",
                    bibcode=r["bibcode"], star=r["star"], record_id=r["id"], search_index=None,
                    field=f"audit.values[{vidx}].in_quote",
                    value={"value": v.get("value"), "tokens": v.get("tokens"), "in_quote": False},
                    problem="`pipeline/verify.py:value_tokens()` strips `'.'` from `'a.beN'` (`'1.0e15'` -> token `'1015'`, or `'1e-4'` -> `'10-4'` when paper prints `'10^-4'` / `'1.0 × 10^15'` / `'7.5 (14)'`), flagging verified quotes as `in_quote: false` in `atlas.js`.",
                    evidence=f"DB: `{r['id']}` `audit.values[{vidx}]` has `value='{v.get('value')}'`, `tokens={v.get('tokens')}`, `quote.verdict='exact'`, `in_quote=False`.",
                    fix="Tokenize scientific notation `m × 10^n` into mantissa `m` and exponent `n` separately (supporting `a(b)` compact exponent notation) in `pipeline/verify.py:value_tokens()`.",
                    confirmed_in_paper=False,
                ))

    # Genuine `verdict == 'not_found'` on record or quantity quotes in `atlas.js`
    for r in atlas["records"]:
        qv = ((r.get("audit") or {}).get("quote") or {}).get("verdict")
        nf_vals = [
            (vidx, v.get("value"))
            for vidx, v in enumerate(((r.get("audit") or {}).get("values") or []))
            if (v.get("quote") or {}).get("verdict") == "not_found"
        ]
        if qv == "not_found" or nf_vals:
            q_raw = clean_ws((r.get("evidence") or {}).get("quote") or "")
            findings.append(make_finding(
                category="I", subcat="I5b", severity="low", layer="extraction", confidence="confirmed",
                bibcode=r["bibcode"], star=r["star"], record_id=r["id"], search_index=None,
                field="audit.quote / audit.values.quote (verdict='not_found')",
                value={"record_quote_verdict": qv, "not_found_values": nf_vals},
                problem=(
                    "Record `evidence.quote` (`'<3510-7'`, 7 chars) is shorter than `verify.py`'s 8-character minimum and garbles `'≤ 3.5 × 10^-7'`, failing quote verification (`verdict: 'not_found'`)."
                    if qv == "not_found" else
                    f"{len(nf_vals)} quantity `evidence.quote` string(s) on this record failed verification (`verdict: 'not_found'`) against `corpus/text/{r['bibcode']}.md` (typically reconstructed or truncated table cells)."
                ),
                evidence=f"DB: `{r['id']}` (`species='{r['species']}'`, `status='{r['status']}'`) has `audit.quote.verdict='{qv}'`, `not_found` quantity quotes={nf_vals}.",
                fix=f"Replace unverified `evidence.quote` string(s) on `{r['id']}` with verbatim `>= 8`-character substrings from `corpus/text/{r['bibcode']}.md`.",
                confirmed_in_paper=False,
            ))

    return findings
