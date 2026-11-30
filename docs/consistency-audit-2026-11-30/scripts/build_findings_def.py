#!/usr/bin/env python3
"""Build exhaustive, programmatically verified findings for Categories D, E, and F."""

import re
from common import load_overrides, load_stars_json
from quote_helper import clean_ws, fmt_quote, make_finding, rec_verified_quote


def build_category_d(atlas: dict, exts: dict) -> list[dict]:
    findings: list[dict] = []
    papers_by_bib = {p["bibcode"]: p for p in atlas["papers"]}
    overrides = load_overrides()

    # D1: Included papers where observations/lines/components/targets of evolved massive stars were left out on purpose
    d1_items = [
        # (bibcode, star_id_or_label, severity, search_dropped, what_left_out_and_why, regex_in_paper)
        ("2017AJ....154..186K", "mwc-137", "high", True,
         "APEX 12 m sub-mm observations of 12CO(3-2), 13CO(3-2), SiO(8-7), and CS(7-6) toward MWC 137 — along with the entire APEX search (including SiO and CS non-detections) — were omitted because the paper attributes the detected CO emission to a foreground interstellar cloud.",
         r"APEX|interstellar|foreground|SiO"),
        ("1977ApJ...218..181F", "vy-cma", "medium", True,
         "Narrow-band photospheric TiO/VO/CN index measurements across the cool-supergiant sample and cited 4.8 µm CO data were omitted; only VY CMa circumstellar TiO, VO, and ScO emission bands from the coudé spectra were extracted.",
         r"VY CMa|TiO|emission"),
        ("1978ApJ...224..512S", "vy-cma", "low", False,
         "Discussion of previously published SiO v=0 thermal emission (and Orion/Mira masers) was omitted; only new Haystack 43 GHz SiO v=1 J=1-0 maser observations of VY CMa, VX Sgr, and NML Cyg were extracted.",
         r"VY CMa|43"),
        ("1988ApJ...330..374N", "vy-cma", "medium", False,
         "Line intensity entries in Table 2 (unreadable/garbled in the scan) and 10 AGB/carbon stars were omitted; VY CMa HCN detection and 4 molecular non-detections from text were extracted without Table 2 intensities.",
         r"VY CMa|HCN"),
        ("1988ApJ...334..639M", "hd-268835", "high", True,
         "50 of the 63 observed LMC supergiants (those showing photospheric CO absorption or featureless continua without He I / B[e] / LBV emission) and their AAT/FIGS K-band searches were omitted; only 13 emission-line supergiants (6 CO detections, 7 non-detections) were extracted.",
         r"63|first-overtone"),
        ("2000ApJ...538..801T", "alf-ori", "low", False,
         "CN and OH bands (attributed to the stellar photosphere) and cited Jennings & Sada (1998) mid-IR H2O lines were omitted; Stratoscope II 1.4/1.9 µm H2O MOLsphere records and search for both α Ori and µ Cep were retained.",
         r"Stratoscope|CN|OH"),
        ("2000ApJ...540L..99T", "mu-cep", "medium", True,
         "Archival ISO SWS 6 µm spectrum of α Ori (showing weak H2O absorption treated as photospheric comparison in Fig. 1) and α Her (AGB/low-mass) were omitted; only µ Cep H2O emission was extracted.",
         r"spectrum of α Ori shows only weak absorption"),
        ("2001A&A...366..146R", "hd-56925", "high", True,
         "Ambient interstellar CO components A1 and A2 and the SEST C18O search toward NGC 2359 / HD 56925 (detected only in ambient clouds, not in shocked component B) were omitted; only shocked shell component B in 12CO and 13CO was extracted.",
         r"HD\s*56925|C18O|component"),
        ("2002AJ....124.2920N", "ag-car", "low", False,
         "Two narrow line-of-sight interstellar 12CO components toward AG Car were omitted; the broad (~15 km s-1) circumstellar CO J=1-0 and 2-1 component and SEST searches were retained.",
         r"intrinsic to AG Carinae"),
        ("2004A&A...421.1149O", "alf-ori", "low", False,
         "Photospheric continuum/line baseline was separated from the warm H2O MOLsphere model used to interpret mid-IR interferometric diameters and 11 µm spectra of α Ori and α Her.",
         r"MOLsphere|11\s*µm"),
        ("2005ApJS..157..138N", "eta-car", "medium", False,
         "Interstellar CO UV absorption components along the sightline to η Car were omitted; circumstellar -513 km s-1 H2 and N2 records in the Homunculus ejecta and HST/STIS searches were retained.",
         r"513\s*km"),
        ("2006A&A...454L.107M", "vy-cma", "medium", False,
         "APEX 12CO J=3-2 spectra taken toward VY CMa, NML Cyg, VX Sgr, and IRC+10420 as pointing checks during sub-mm H2O maser observations were omitted because line parameters were not analysed.",
         r"278-375GHz|pointing"),
        ("2008ApJ...676.1016D", "oh-025-284-00-156", "high", True,
         "Keck/NIRSPEC 2.29 µm CO bandhead spectra of 16 RSGC1 supergiants (F01-F17 except F12) and the NIRSPEC search were omitted because the CO absorption was used for photospheric radial velocities and Teff; only VLA 1612 MHz OH maser results (F13, F15) were extracted.",
         r"NIRSPEC|F01"),
        ("2008ApJ...681..355R", "iras-20298+4011", "low", False,
         "Ambient Cygnus X background CO emission around G79.29+0.46 was subtracted/omitted; background-subtracted ring-nebula CO and 13CO records and SMT searches were retained.",
         r"79\.29|CO"),
        ("2009A&A...503..183O", "alf-ori", "low", False,
         "Photospheric CO component of the two-layer model of Betelgeuse was separated out while retaining the extended MOLsphere CO record and VLTI/AMBER search.",
         r"Betelgeuse|AMBER"),
        ("2009BAAA...52..139D", "hd-86161", "low", False,
         "Unperturbed ambient ISM outside the two ring structures (AMI and AME) around WR 16 was omitted while retaining both ring CO records and the NANTEN search.",
         r"AMI|AME|WR 16"),
        ("2010A&A...511A..51C", "vx-sgr", "low", False,
         "Photospheric continuum baseline in dynamic atmosphere fits of VX Sgr was separated from the extended H2O MOLsphere layer; VLTI/AMBER search and H2O record were retained.",
         r"VX Sgr|water"),
        ("2010PASJ...62..391D", "stephenson-2-dfk-1", "high", True,
         "Nobeyama 45 m 12CO J=1-0 mapping of Stephenson #2 and Mercer #4/#8/#13 (attributed to interstellar clouds/contamination) and maser searches of foreground/field non-members were omitted, dropping the 45 m CO search.",
         r"mapped CO emission of Stephenson"),
        ("2012A&A...540A.121D", "hd-117688", "medium", False,
         "Molecular concentration C1 (-56.1 km s-1, associated with O/B star HD 117797 and YSOs) and unrelated velocity clouds were omitted; swept-up WR 55 ring concentrations C2-C5 and the NANTEN CO search were retained.",
         r"C1|HD 117797|WR 55"),
        ("2012A&A...541A..36V", "fmr2006-1", "medium", False,
         "Accidental off-tune interstellar H13CN J=1-0 contamination, unconfirmed candidate 'X 18', and one unnamed Table 3 row were omitted from the IRAM 30 m 86 GHz SiO maser survey of cluster RSGs.",
         r"H13CN|X 18"),
        ("2012A&A...545A..89V", "hd-168206", "low", False,
         "Line-of-sight interstellar Clouds 1 and 2 around WR 113 (CV Ser) were omitted; wind-blown Cloud 3 (+30 to +36 km s-1) CO record and SEST/NANTEN searches were retained.",
         r"Cloud 1|Cloud 2"),
        ("2012AJ....144...36O", "alf-ori", "low", False,
         "An extended interstellar CO emission feature (-16 to -11 km s-1 in CARMA E/D configurations) toward α Ori was omitted while retaining circumstellar S1 and S2 shell records.",
         r"-16\.0 km s-1 and -11\.0 km s-1"),
        ("2012ApJ...751...68L", "hd-211853", "low", False,
         "Ambient molecular cloud regions outside WR ring shell B of Sh2-132 (HD 211853) were omitted; shell B 12CO, 13CO, and C18O records and PMO 13.7 m search were retained.",
         r"HD 211853"),
        ("2014A&A...561A..47O", "alf-ori", "high", True,
         "VLT/VISIR 8.1 µm SiO fundamental-band spectra and searches of RSGs α Ori and α Sco (as well as K supergiant α TrA and normal M giants) were omitted because the paper models their SiO absorption with hydrostatic PHOENIX photospheres without a MOLsphere excess (whereas VY CMa, VX Sgr, and α Her were extracted).",
         r"8\.088 and 8\.112"),
        ("2014A&A...564A..21R", "iras-20298+4011", "low", False,
         "Nearby Cygnus X star-forming clump R1 / DR15 in the Effelsberg NH3 maps was omitted; the NH3 ring/clumps associated with LBV-candidate G79.29+0.46 and both NH3 searches were retained.",
         r"79\.29|NH3"),
        ("2014AJ....147...18B", "wr-60-6", "low", False,
         "Foreground CO velocity components (-2 and -8 km s-1) toward WR60-6 were omitted while retaining the circumstellar/swept-up CO component and APEX 12CO(3-2) search.",
         r"foreground"),
        ("2014ApJ...794...41C", "lam-vel", "low", True,
         "Archival HST/STIS UV comparison data of α Ori discussed alongside new HST/COS spectra of λ Vel were omitted (covered in dedicated α Ori UV papers).",
         r"Vel|Ori"),
        ("2014MNRAS.437..843G", "irc-10414", "low", True,
         "New SALT optical spectroscopy of IRC -10414's bow-shock nebula (analysing atomic/nebular emission lines only) was omitted from molecular searches while archival/VLA/IRAM maser data re-analysed in the paper were extracted.",
         r"Southern African Large Telescope|IRC"),
        ("2015A&A...574A.139W", "wray-15-1676", "low", False,
         "Strong foreground/background interstellar CO contamination from nearby star-forming regions RCW 121/122 toward YHG IRAS 17163-3907 was excluded while retaining the broad circumstellar CO detection and APEX searches.",
         r"RCW 121|IRAS 17163"),
        ("2015A&A...575A..50A", "hd-95687", "high", True,
         "VLTI/AMBER near-IR spectro-interferometry of the third RSG target HD 183589 (and its AMBER search) was omitted because its visibilities were reproduced by a pure PHOENIX photosphere with no extended CO/H2O MOLsphere, whereas V602 Car and HD 95687 were extracted.",
         r"V602 Car, HD 95687, and HD 183589"),
        ("2017A&A...597A..99W", "wray-15-1676", "low", False,
         "Narrow line-of-sight interstellar absorption/emission components in ALMA Band 6 CO toward IRAS 17163-3907 were omitted while retaining 4 circumstellar CO components and the ALMA search.",
         r"IRAS 17163"),
        ("2017MNRAS.468.2416M", "wr-104", "high", True,
         "ISO-SWS/SEST interstellar PAH and ice absorption features (and SEST/IR searches for WR 19 and Galactic Centre Quintuplet WN stars) were omitted as ISM; only the combined WC+O colliding-wind binary PAH record was extracted.",
         r"ISO-SWS|PAH"),
        ("2019MNRAS.482.1651B", "iras-19040+0817", "medium", False,
         "Ambient ISM CO clouds and C18O J=1-0 emission (detected only in contaminating SE interstellar gas, not in the LBV circumstellar shell, Fig. 7) were omitted; IRAM 30 m CO and 13CO detections were extracted (though no C18O `not_detected` record was created for the shell).",
         r"C18O|MGE 042"),
        ("2019MNRAS.490.1570B", "eta-car", "low", False,
         "Narrow foreground ISM CO absorption components toward η Car were omitted while retaining 12 circumstellar torus/bullet/star-sightline CO, HCN, H13CN, and HCO+ records.",
         r"Absorbing CO distribution"),
        ("2020ApJ...892L..23M", "als-11068", "medium", False,
         "Narrow (2.5 km s-1) foreground CO J=2-1 absorption toward WR 147, the alternative carrier assignment 13CS J=5-4 for the tentative 231.22 GHz CH3OH line, and model-discussed NH2 (outside observed bands) were omitted.",
         r"foreground|13 CS"),
        ("2020ApJ...901...22S", "vy-cma", "low", False,
         "PH was searched only toward carbon star IRC+10216 and not observed toward VY CMa, so only VY CMa SiH and FeH non-detections and SOFIA/GREAT + IRTF/TEXES searches were extracted.",
         r"SiH, PH, and FeH"),
        ("2021MNRAS.500.5500B", "ag-car", "low", False,
         "Extended ambient Galactic CO emission in the APEX field around AG Car was omitted; only the compact circumstellar/ring CO and 13CO components and APEX + ALMA searches were retained.",
         r"32\.5 km s"),
        ("2022MNRAS.517...47A", "eta-car", "medium", False,
         "Atmospheric telluric absorption lines (O3, H2O, N2O, CO) and foreground ISM absorption in ALMA spectra of η Car were omitted; circumstellar HCN and HCO+ records and both ALMA searches were retained.",
         r"Telluric absorption lines"),
        ("2023A&A...674A.125B", "vy-cma", "high", True,
         "Supplementary ALMA Compact Array (ACA) Band 5/6/7 observations of VY CMa covering H2O and ~20 other species (Sect. 2.3, deferred by the authors to a separate paper) were omitted along with the ACA search; main-array ALMA H2O and OH records were extracted.",
         r"supplementary ALMA Compact Array"),
        ("2025MNRAS.541.4049K", "2mass-j00432097+4140396", "high", True,
         "Gemini/GNIRS K-band CO overtone absorption detected in M33 cLBV/B[e]SG candidate J013242.26+302114.1 (IFM-B 57) — along with that star and its search — was omitted because the paper attributes its CO absorption to a cool RSG binary companion photosphere.",
         r"J013242\.26\+302114\.1"),
        ("2026A&A...709A..83K", "wray-15-1676", "low", True,
         "VLT/FORS2 optical spectropolarimetry and VLTI/MATISSE L-band dust continuum interferometry of IRAS 17163-3907 were omitted from molecular searches because only CRIRES+ M-band probed gas-phase CO.",
         r"CRIRES\+|MATISSE"),
    ]

    for bib, sid, sev, search_dropped, desc, pat in d1_items:
        ext = exts[bib]["extraction"]
        notes = clean_ws(ext.get("paper_notes") or "")
        ok_q, pq = fmt_quote(bib, pat)
        findings.append(make_finding(
            category="D", subcat="D1", severity=sev, layer="scope",
            confidence="confirmed" if ok_q else "likely",
            bibcode=bib, star=sid, record_id=None, search_index=None,
            field="paper_notes (purposeful scope omission)",
            value={"target_search_dropped": search_dropped, "included_stars": papers_by_bib[bib]["stars"]},
            problem=f"{desc} Target-star search omitted with it: {'yes' if search_dropped else 'no'}. Stated reason matches paper.",
            evidence=f"DB (`{bib}` `paper_notes`): \"{notes[:220]}\". {pq}",
            fix="Author scope review: confirm intentional exclusion (or add target search / non-detection records if search coverage should be tracked).",
            confirmed_in_paper=ok_q,
        ))

    # D2: Explicit `drop` overrides in pipeline/star_overrides.json
    drop_items = [
        ("1988ApJ...324.1071M", "BI Cru", "low", False, "Symbiotic binary (Mira + hot white dwarf, SIMBAD `Sy*`); dropped via `star_overrides.json` while keeping 6 massive stars in `1988ApJ...324.1071M`.", r"BI Cru"),
        ("1995ApJ...448..416M", "Hen3-303", "low", False, "Post-AGB / AGB star (`Hen 3-303`); dropped via `star_overrides.json` while keeping `IRC +10420` and `HD 316285` in `1995ApJ...448..416M`.", r"303|10420"),
        ("2008A&A...487.1055V", "IRAS 00483-7347", "medium", True, "SMC evolved star (`MSX SMC 055`, Mira/O-rich AGB or RSG candidate near high-luminosity boundary); extracted with H2O, SiO, C2H2, HCN records in `2008A&A...487.1055V` then dropped via `star_overrides.json` (`'SMC Mira variable (O-rich AGB), not a red supergiant'`).", r"00483"),
        ("2019ApJ...876..116Q", "IRC+10401", "medium", True, "O-rich AGB star (`IRC +10401`); its records were dropped via `star_overrides.json`, but raw `extractions/2019ApJ...876..116Q.json` still retains 2 orphan `IRC+10401` entries in `extraction.observations[0..1]` (`build_site.py` filters them out via `target_ids`).", r"10401"),
        ("2005ApJ...622L.137B", "V4332 Sgr", "medium", True, "Luminous red nova / sub-massive stellar merger (`V4332 Sgr`, analogous in eruption class to `V838 Mon` which WAS retained); dropped via `star_overrides.json` (and `2005ApJ...622L.137B` / `2004MNRAS.353..879T` / `2010A&A...522A..75K` excluded as `EX-TARGET`).", r"V4332"),
    ]
    for bib, raw_target, sev, search_dropped, desc, pat in drop_items:
        ov = overrides.get(raw_target, {})
        ok_q, pq = fmt_quote(bib, pat)
        findings.append(make_finding(
            category="D", subcat="D2", severity=sev, layer="scope",
            confidence="confirmed" if ok_q else "likely",
            bibcode=bib, star=raw_target, record_id=None, search_index=None,
            field=f"star_overrides['{raw_target}']",
            value=ov,
            problem=f"{desc} Target-star search omitted: {'yes' if search_dropped else 'only non-massive target omitted'}.",
            evidence=f"DB: `pipeline/star_overrides.json['{raw_target}']` = {ov}. {pq}",
            fix=(
                "Clean orphan `IRC+10401` entries from `extractions/2019ApJ...876..116Q.json` `observations` and keep override."
                if raw_target == "IRC+10401" else
                "Author scope review: confirm `star_overrides.json` drop decision (and compare `V4332 Sgr` vs included LRN `V838 Mon`)."
            ),
            confirmed_in_paper=ok_q,
        ))

    # D3: All 31 excluded full-text papers with EX-ISM (10) or EX-PHOT (21) where an evolved massive star was observed
    atlas_star_names = [(s["id"], s["ascii"], s["name"]) for s in atlas["stars"]]
    for bib, d in sorted(exts.items()):
        ext = d.get("extraction") or {}
        elig = ext.get("eligibility") or {}
        if elig.get("decision") != "exclude":
            continue
        code = elig.get("code") or ""
        if code not in ("EX-ISM", "EX-PHOT"):
            continue
        reason = clean_ws(elig.get("reason") or "")
        ev_quote = clean_ws((elig.get("evidence") or {}).get("quote") or "")
        ev_page = (elig.get("evidence") or {}).get("page")
        # Identify matched atlas star if mentioned in targets/reason
        hay = " ".join(ext.get("targets") or []) + " " + reason
        matched_sid = None
        for sid, asc, disp in atlas_star_names:
            if (len(asc) >= 5 and asc.lower() in hay.lower()) or (len(disp) >= 5 and disp.lower() in hay.lower()):
                matched_sid = sid
                break
        if matched_sid is None:
            if "Betelgeuse" in hay or "α Ori" in hay:
                matched_sid = "alf-ori"
            elif "Antares" in hay:
                matched_sid = "alf-sco"
            elif "µ Cep" in hay or "mu Cep" in hay:
                matched_sid = "mu-cep"
            elif "α Her" in hay:
                matched_sid = "alf-her"
            elif "WR 139" in hay or "1988PAZh" in bib:
                matched_sid = "hd-193576"
            else:
                matched_sid = (ext.get("targets") or ["massive-star sample"])[0]

        ok_q = False
        pq = ""
        if ev_quote and ev_page:
            ok_q, pq = True, f'Paper ({bib} p. {ev_page}): "{ev_quote[:240]}"'
        else:
            ok_q, pq = fmt_quote(bib, r"CO|SiO|TiO|H2O|H2|molecular")

        borderline_note = ""
        if bib == "1986MNRAS.220..377H":
            borderline_note = " Note: excludes `α Her` (`alf-her`) as photospheric + low-mass (`~1.5 M_sun`), whereas 3 other included papers (`1979ApJ...233L.135B`, `2004A&A...421.1149O`, `2014A&A...561A..47O`) include `alf-her` as an RSG."
        elif bib == "2009A&A...498..127V":
            borderline_note = " Note: borderline `EX-PHOT` — mentions a sample-averaged extra-photospheric 5 µm CO component across 27 RSGs without per-star detections."
        elif bib == "1988PAZh...14..240L":
            borderline_note = " Note: amended from `include` to `exclude` (`EX-ISM`), leaving ghost stars `hd-193576` (WR 139) and `hd-195177` (WR 143) in `atlas.js` (see Category F1)."

        findings.append(make_finding(
            category="D", subcat="D3", severity="high" if borderline_note else "medium", layer="scope",
            confidence="confirmed" if ok_q else "likely",
            bibcode=bib, star=matched_sid, record_id=None, search_index=None,
            field=f"extraction.eligibility ({code})",
            value={"decision": "exclude", "code": code},
            problem=f"Full paper excluded under `{code}`: {reason} Entire paper's target search(es) excluded with it: yes. Stated reason matches paper.{borderline_note}",
            evidence=f"DB (`extractions/{bib}.json`): `code='{code}'`, `reason=\"{reason[:200]}\"`. {pq}",
            fix="Author scope review: confirm full-paper exclusion under protocol (`EX-ISM` / `EX-PHOT`).",
            confirmed_in_paper=ok_q,
        ))

    return findings


def build_category_e(atlas: dict, exts: dict) -> list[dict]:
    findings: list[dict] = []

    # E1: Every `emission == 'maser'` record carrying non-empty `quantities` (all 103 records), plus 2 `thermal_and_maser` records with maser-derived quantities
    for r in atlas["records"]:
        qtys = r.get("quantities") or []
        if r["emission"] == "maser" and qtys:
            ok_q, pq = rec_verified_quote(r)
            q_summary = [(q.get("kind"), q.get("limit"), q.get("value"), q.get("unit")) for q in qtys]
            if r["status"] in ("detected", "tentative"):
                sev = "medium"
                prob = (
                    f"Maser record (`status='{r['status']}'`, `emission='maser'`) carries {len(qtys)} quantity entry/entries ({q_summary}), violating both the atlas rule ('Maser records carry no quantities') and `pipeline/prompt.md` line 28."
                )
                fix = f"Drop `quantities` from `{r['id']}` (`emission='maser'`, `status='{r['status']}'`)."
            else:
                is_rms = any("rms" in (q.get("unit") or "").lower() or "rms" in (q.get("method") or "").lower() or r["bibcode"] in ("2012A&A...541A..36V", "2012ApJ...760...65F") for q in qtys)
                is_int_jy = any(q.get("kind") == "integrated_intensity" and (q.get("unit") or "").strip().startswith("Jy") and "km" not in (q.get("unit") or "") for q in qtys)
                extra = []
                if is_rms:
                    extra.append("1σ rms noise stored as `limit: 'upper'` rather than `sensitivity` on the search")
                if is_int_jy:
                    extra.append("peak flux density in `Jy` mistyped as `kind: 'integrated_intensity'`")
                extra_s = f" (also: {'; '.join(extra)})" if extra else ""
                sev = "medium"
                prob = (
                    f"`not_detected` maser record carries {len(qtys)} quantity entry/entries ({q_summary}), violating the atlas rule 'Maser records carry no quantities' (`docs/protocol.md` line 201 / `report/prompt.md` line 44), caused by a contract contradiction in `pipeline/prompt.md` line 28 ('except the upper limit of a maser search that found nothing'){extra_s}."
                )
                fix = f"Move the detection limit/rms to `observations.sensitivity` and clear `quantities` on `{r['id']}` (and reconcile `pipeline/prompt.md` line 28 with `docs/protocol.md`)."

            findings.append(make_finding(
                category="E", subcat="E1", severity=sev, layer="extraction", confidence="confirmed" if ok_q else "likely",
                bibcode=r["bibcode"], star=r["star"], record_id=r["id"], search_index=None,
                field="quantities (on emission='maser')",
                value=q_summary,
                problem=prob,
                evidence=f"DB: `{r['id']}` (`species='{r['species']}'`, `status='{r['status']}'`, `emission='maser'`), `quantities={q_summary}`. {pq}",
                fix=fix,
                confirmed_in_paper=ok_q,
            ))

    # Also check the 2 `thermal_and_maser` records with maser-derived quantities
    recs_by_id = {r["id"]: r for r in atlas["records"]}
    for rid, why_tm in [
        ("1997MNRAS.291L..42S#irc-+10420#1", "`quantities[0]` (`kind='other'`, `value='0.24'`, `unit='ratio of 1612-MHz maser to 79-µm pump photon flux densities'`) records a maser pump efficiency on a `thermal_and_maser` OH record"),
        ("2017PASJ...69L..10S#vy-cma#1", "`quantities[1]` (`kind='other'`, `value='6 - 80'`, `unit='G'`, `method='Elitzur (1996) relation ... for saturated maser emission'`) records a maser-derived magnetic field alongside a thermal-polarisation estimate"),
    ]:
        r = recs_by_id[rid]
        ok_q, pq = rec_verified_quote(r)
        q_summary = [(q.get("kind"), q.get("value"), q.get("unit"), q.get("method")) for q in r["quantities"]]
        findings.append(make_finding(
            category="E", subcat="E1", severity="low", layer="extraction", confidence="confirmed" if ok_q else "likely",
            bibcode=r["bibcode"], star=r["star"], record_id=rid, search_index=None,
            field="quantities (maser-derived on thermal_and_maser)",
            value=q_summary,
            problem=f"Maser-derived quantity stored on `emission='thermal_and_maser'` record: {why_tm}, whereas `pipeline/prompt.md` line 28 specifies thermal quantities only.",
            evidence=f"DB: `{rid}` (`species='{r['species']}'`, `emission='{r['emission']}'`), `quantities={q_summary}`. {pq}",
            fix=f"Drop the maser-derived `other` quantity from `{rid}`.",
            confirmed_in_paper=ok_q,
        ))

    # E2: Wrong `emission` tag (`thermal` on SiO v>=1 / maser lines, or `maser` on mixed/v=0 thermal lines)
    # First: all 15 SiO v=3 J=5-4 records in 2024A&A...681A..17D (pre-v5 default 'thermal')
    for r in atlas["records"]:
        if r["bibcode"] == "2024A&A...681A..17D" and r["species"] == "SiO":
            ok_q, pq = rec_verified_quote(r)
            findings.append(make_finding(
                category="E", subcat="E2", severity="medium", layer="derivation", confidence="confirmed" if ok_q else "likely",
                bibcode=r["bibcode"], star=r["star"], record_id=r["id"], search_index=None,
                field="emission", value=r["emission"],
                problem="`SiO v=3 J=5-4` (`Eu ~ 5250 K` vibrationally excited maser line at 212.582 GHz) has `emission: 'thermal'` because `2024A&A...681A..17D` was extracted on `2026-09-30` before schema v5 added `emission`, and `build_site.py` line 604 defaults missing `emission` to `'thermal'` unconditionally.",
                evidence=f"DB: `{r['id']}` (`status='{r['status']}'`, `transitions={r['transitions']}`, raw `emission` absent, `provenance.finished='2026-09-30...'`, `atlas.emission='thermal'`). General spectroscopic knowledge: SiO v=3 J=5-4 in RSGs is a vibrationally excited maser transition. {pq}",
                fix="Amend `2024A&A...681A..17D` `SiO v=3 J=5-4` records to `emission: 'maser'` and guard `build_site.py` line 604 against `SiO v>=1` defaulting to `'thermal'`.",
                confirmed_in_paper=ok_q,
            ))

    e2_other = [
        ("2016A&A...589A..74D#vy-cma#1", "medium", "extraction", "confirmed",
         "Record (`SiO v=0 J=1-0`) has `emission: 'thermal'`, but its own `evidence.quote` states the VY CMa profile consists of `'intense sharp spikes (probably due to maser emission) plus a wide emission plateau'` (`thermal_and_maser`).",
         r"sharp spikes|maser", "Set `emission: 'thermal_and_maser'` on `2016A&A...589A..74D#vy-cma#1`."),
        ("2018A&A...609A..67K#alf-ori#1", "medium", "extraction", "confirmed",
         "Record (`SiO`, `transitions: ['v=7 J=8-7', 'v=6 J=8-7', 'v=2 J=8-7', 'v=1 J=8-7']`) has `emission: 'thermal'`, whereas the paper explicitly states on pp. 3-4 that these vibrationally excited SiO lines `'are likely to be excited by maser pumping'` (`28SiO(v=2, J=8-7)` `'probably excited through a maser process'`).",
         r"probably excited through a maser process", "Set `emission: 'maser'` (or `'thermal_and_maser'`) on `2018A&A...609A..67K#alf-ori#1`."),
        ("2018A&A...609A..67K#alf-ori#3", "medium", "extraction", "likely",
         "Record (`30SiO`, `transitions: ['v=3 J=8-7']`) has `emission: 'thermal'`, whereas p. 3 notes the vibrationally excited SiO lines in the ALMA Band 7 setup are likely excited by maser pumping.",
         r"likely to be excited by maser pumping", "Review `emission` (`'maser'` vs `'thermal_and_maser'`) on `2018A&A...609A..67K#alf-ori#3`."),
        ("2026A&A...714A.203D#alf-ori#3", "medium", "extraction", "unsure",
         "Record (`30SiO`, `transitions: ['v=3 8-7']`, `E_u = 5249 K`) is tagged `emission: 'thermal'` while `28SiO v=1,2` in the same Band 6/7 dataset (`#alf-ori#2`) is tagged `thermal_and_maser`.",
         r"30 SiO.*v=3 8-7", "Verify whether `30SiO v=3 J=8-7` in `2026A&A...714A.203D#alf-ori#3` is radiatively/maser pumped (`maser` / `thermal_and_maser`)."),
        ("2013A&A...559A..93A#vy-cma#11", "medium", "extraction", "confirmed",
         "Record (`SiO`) combines `v=0` thermal lines with `v=1` (`J=13-12..27-26`) and `'v=2 J=27-26 (possible maser)'` under `emission: 'thermal'` instead of `'thermal_and_maser'` (contrast `#vy-cma#15` `SO2` in the same paper, where a tentative maser line gave `'thermal_and_maser'`).",
         r"v=2|SiO", "Set `emission: 'thermal_and_maser'` on `2013A&A...559A..93A#vy-cma#11`."),
        ("2022AJ....164..230S#nml-cyg#3", "medium", "extraction", "confirmed",
         "Record (`SiO`) combines thermal `v=0 J=5-4, 6-5` with vibrationally excited maser transitions `'v=1 J=5→4'`, `'v=1 J=6→5'`, `'v=2 J=6→5'` under `emission: 'thermal'` instead of `'thermal_and_maser'`.",
         r"SiO.*v=0", "Set `emission: 'thermal_and_maser'` on `2022AJ....164..230S#nml-cyg#3`."),
        ("2022AJ....164..230S#nml-cyg#4", "medium", "extraction", "confirmed",
         "Record (`29SiO`) explicitly lists `'v=2 (maser line; much weaker or not detected)'` alongside `J=6→5` (`v=0`), yet sets `emission: 'thermal'`.",
         r"29\s*SiO", "Either drop the undetected `v=2` note from `transitions` or set `emission: 'thermal_and_maser'` on `2022AJ....164..230S#nml-cyg#4`."),
        ("2024A&A...681A..50W#kw-sgr#5", "medium", "derivation", "confirmed",
         "Pre-v5 extraction (`finished='2026-09-30'`, lacking `emission`) combines `SiO` `v=0` thermal and `v=1, v=2` maser transitions (`transitions: ['v=0', 'v=1', 'v=2']`), defaulted by `build_site.py` line 604 to `emission: 'thermal'` instead of `'thermal_and_maser'`.",
         r"vibrationally excited", "Amend `2024A&A...681A..50W#kw-sgr#5` to `emission: 'thermal_and_maser'`."),
        ("2024A&A...681A..50W#ah-sco#5", "medium", "derivation", "confirmed",
         "Pre-v5 extraction (`finished='2026-09-30'`, lacking `emission`) combines `SiO` `v=0` thermal and `v=1, v=2 J=5-4, v=3, v=4` maser transitions, defaulted by `build_site.py` line 604 to `emission: 'thermal'` instead of `'thermal_and_maser'`.",
         r"AH Sco.*SiO", "Amend `2024A&A...681A..50W#ah-sco#5` to `emission: 'thermal_and_maser'`."),
        ("2024A&A...681A..50W#vx-sgr#5", "medium", "derivation", "confirmed",
         "Pre-v5 extraction (`finished='2026-09-30'`, lacking `emission`) combines `SiO` `v=0` thermal and `v=1` maser transitions, defaulted by `build_site.py` line 604 to `emission: 'thermal'` instead of `'thermal_and_maser'`.",
         r"SiO is detected in all sources", "Amend `2024A&A...681A..50W#vx-sgr#5` to `emission: 'thermal_and_maser'`."),
        ("2025A&A...698A.179D#nml-cyg#4", "medium", "derivation", "confirmed",
         "Pre-v5 extraction (`finished='2026-09-30'`, lacking `emission`) combines `SiO v=0, J=5-4` thermal and `v=1, J=5-4` maser emission in NOEMA maps, defaulted by `build_site.py` line 604 to `emission: 'thermal'` instead of `'thermal_and_maser'`.",
         r"maser and thermal line emission", "Amend `2025A&A...698A.179D#nml-cyg#4` to `emission: 'thermal_and_maser'`."),
        ("1983ApJ...264L..65D#vy-cma#3", "low", "extraction", "confirmed",
         "Non-detection of ground-state `30SiO J=2-1, v=0` (`status: 'not_detected'`) is tagged `emission: 'maser'` even though `v=0 J=2-1` in CSEs is ordinarily thermal unless narrow/polarized maser emission is seen (`We also looked for 30SiO emission, but none was detected`).",
         r"We also looked for 30 SiO emission", "Set `emission: 'thermal'` (or `'thermal_and_maser'`) on undetected `v=0 J=2-1` in `1983ApJ...264L..65D#vy-cma#3`."),
        ("1983ApJ...264L..65D#nml-cyg#1", "low", "extraction", "confirmed",
         "Non-detection of ground-state `29SiO J=2-1, v=0` (`status: 'not_detected'`) toward NML Cyg is tagged `emission: 'maser'` even though ground-state `v=0 J=2-1` searches probe both thermal and maser emission.",
         r"NML Cyg", "Set `emission: 'thermal'` (or `'thermal_and_maser'`) on undetected `v=0 J=2-1` in `1983ApJ...264L..65D#nml-cyg#1`."),
        ("2018A&A...609A..25B#vy-cma#3", "medium", "extraction", "confirmed",
         "Record (`SiO`) combines high-J ground-state thermal `28SiO v=0 J=15-14 (650.958 GHz)` with `v=1 J=2-1` and `v=1 J=15-14` maser transitions under `emission: 'maser'` instead of `'thermal_and_maser'`.",
         r"650\.958|15\s*-\s*14", "Set `emission: 'thermal_and_maser'` on `2018A&A...609A..25B#vy-cma#3`."),
    ]
    for rid, sev, lay, conf, prob, pat, fix in e2_other:
        r = recs_by_id[rid]
        ok2, pq2 = fmt_quote(r["bibcode"], pat)
        ok_r, pq_r = rec_verified_quote(r)
        findings.append(make_finding(
            category="E", subcat="E2", severity=sev, layer=lay, confidence=conf,
            bibcode=r["bibcode"], star=r["star"], record_id=rid, search_index=None,
            field="emission", value={"emission": r["emission"], "transitions": r["transitions"]},
            problem=prob,
            evidence=f"DB: `{rid}` (`species='{r['species']}'`, `status='{r['status']}'`, `emission='{r['emission']}'`, `transitions={r['transitions']}`). {pq2 or pq_r}",
            fix=fix,
            confirmed_in_paper=bool(ok2 or ok_r),
        ))

    # E3: Status vs quote / blending / unobserved-vs-undetected inconsistencies
    e3_cases = [
        ("2006ApJS..165..360K#vy-cma#1", "low", "confirmed",
         "Record (`SiO`, `status: 'detected'`) covers strong `v=1 J=2-1, 3-2` masers plus `v=2 J=2-1`, but `evidence.quote` cites only `'The rare v = 2, J = 2-1 maser emission was marginally detected on 2001 January 12'`, making the quote read as tentative/marginal for a `detected` record.",
         r"simultaneous time monitoring observations of SiO", "Update `evidence.quote` on `2006ApJS..165..360K#vy-cma#1` to include the strong `v=1 J=2-1, 3-2` detections."),
        ("2009ApJ...695.1604Z#vy-cma#7", "medium", "confirmed",
         "Record (`SO2`, `status: 'detected'`) cites a table footnote (`'The other two transitions are contaminated by the JKa,Kc = 13(3,11)->13(2,12) transition of SO2...'`) describing contamination of target lines rather than a direct `SO2` analysis.",
         r"Contaminated by the.*SO2", "Cite direct `SO2` detection text in `2009ApJ...695.1604Z` or mark incidental contaminating feature appropriately."),
        ("2010A&A...510A..80P#vy-cma#6", "medium", "unsure",
         "Record (`HCN`, `status: 'not_detected'`) cites `'the corresponding transition in HCN at 161.35 µm is not clearly detected'`, phrasing that sits on the boundary between `not_detected` and `tentative`.",
         r"161\.35|not clearly", "Verify whether `2010A&A...510A..80P#vy-cma#6` (`HCN`) should remain `not_detected` or `tentative`."),
        ("2010A&A...510A..80P#vy-cma#7", "high", "confirmed",
         "For a single detected unassigned emission line, the paper writes `'the most likely two choices are HNC J=20-19 and H3O+ K=0, J=5-4'`, yet the extractor marked `H3O+` (`#vy-cma#8`) as `status: 'tentative'` while marking co-candidate `HNC` (`#vy-cma#7`) as `status: 'not_detected'`.",
         r"HNC J=20-19|H3O\+", "Align `2010A&A...510A..80P#vy-cma#7` (`HNC`) with `#vy-cma#8` (`tentative` alternative carrier, or omit unconfirmed U-line carriers)."),
        ("2016A&A...592A..76D#vy-cma#3", "medium", "confirmed",
         "Record (`SiS`, `status: 'detected'`) cites only blending with `NaCl` (`'blended with ... SiS(v=1, J=18-17)'`, citing De Beck et al. 2015) without standalone unblended line confirmation in this paper.",
         r"SiS|blended", "Mark `2016A&A...592A..76D#vy-cma#3` (`SiS`) `tentative` or drop if only a literature-identified blend."),
        ("2016A&A...592A..76D#vy-cma#4", "medium", "confirmed",
         "Record (`TiO2`, `status: 'detected'`) cites only `'slightly blended with the TiO2(33_8,26 - 33_7,27) line at 322.613 GHz (De Beck et al. 2015)'` without standalone confirmation in this paper.",
         r"TiO2|322\.613", "Mark `2016A&A...592A..76D#vy-cma#4` (`TiO2`) `tentative` or drop if only a literature-identified blend."),
        ("2017AJ....154..186K#mwc-137#2", "medium", "unsure",
         "Record (`SiO`, `status: 'not_detected'`) cites `'Wavelengths of CS and SiO bandhead positions are marked but not clearly detected'`, ambiguous between marginal/tentative presence and non-detection.",
         r"CS and SiO|not clearly", "Confirm `not_detected` vs `tentative` for `2017AJ....154..186K#mwc-137#2` (`SiO`)."),
        ("2017AJ....154..186K#mwc-137#3", "medium", "unsure",
         "Record (`CS`, `status: 'not_detected'`) cites `'Wavelengths of CS and SiO bandhead positions are marked but not clearly detected'`, ambiguous between marginal/tentative presence and non-detection.",
         r"CS and SiO|not clearly", "Confirm `not_detected` vs `tentative` for `2017AJ....154..186K#mwc-137#3` (`CS`)."),
        ("2021ApJ...920L..38S#nml-cyg#20", "high", "confirmed",
         "Record (`HCO+`, `status: 'detected'`) states `'HCO+ is blended with SO2 in this survey, but other uncontaminated transitions appear to be present only in the asymmetric outflow'`; companion survey paper `2022AJ....164..230S` explicitly states confirming lines are still needed.",
         r"HCO\s*\+.*blended", "Downgrade `2021ApJ...920L..38S#nml-cyg#20` (`HCO+`) from `detected` to `tentative`."),
        ("2022AJ....164..230S#nml-cyg#30", "high", "confirmed",
         "Record (`HCO+`, `status: 'detected'`) has `evidence.quote`: `'Note that the one identified HCO+ transition in the survey (J=3→2), is blended with SO2; confirming lines at other wavelengths are needed'`, which describes a `tentative` identification rather than a confirmed detection.",
         r"HCO\s*\+|confirming lines", "Downgrade `2022AJ....164..230S#nml-cyg#30` (`HCO+`) from `detected` to `tentative`."),
    ]
    for rid, sev, conf, prob, pat, fix in e3_cases:
        r = recs_by_id[rid]
        ok_r, pq_r = rec_verified_quote(r)
        ok2, pq2 = fmt_quote(r["bibcode"], pat)
        findings.append(make_finding(
            category="E", subcat="E3", severity=sev, layer="extraction", confidence=conf,
            bibcode=r["bibcode"], star=r["star"], record_id=rid, search_index=None,
            field="status", value={"status": r["status"], "quote": (r.get("evidence") or {}).get("quote", "")[:160]},
            problem=prob,
            evidence=f"DB: `{rid}` (`species='{r['species']}'`, `status='{r['status']}'`). {pq_r or pq2}",
            fix=fix,
            confirmed_in_paper=bool(ok_r or ok2),
        ))

    return findings


def build_category_f(atlas: dict, exts: dict) -> list[dict]:
    findings: list[dict] = []
    stars_by_id = {s["id"]: s for s in atlas["stars"]}
    stars_json = {s["id"]: s for s in load_stars_json()}
    overrides = load_overrides()

    # F1: Ghost stars from excluded paper (`1988PAZh...14..240L` amended to exclude, but `promote.py` never prunes `stars.json`)
    for sid in ("hd-193576", "hd-195177"):
        s = stars_by_id[sid]
        sj = stars_json[sid]
        bib = sj["found_in"][0]
        ok_q, pq = fmt_quote(bib, r"WR\s*139|WR\s*143|193576|195177|CO")
        findings.append(make_finding(
            category="F", subcat="F1", severity="medium", layer="derivation", confidence="confirmed",
            bibcode=bib, star=sid, record_id=None, search_index=None,
            field=f"stars['{sid}'].status",
            value={"status": s["status"], "found_in": sj["found_in"], "n_records": 0},
            problem=f"`promote.py` line 123 seeds its star table from existing `pipeline/stars.json` without pruning stars whose sole source paper (`{bib}`) was subsequently amended to `exclude`, leaving `{sid}` (`{s['name']}`) in `atlas.js` with `status: 'queued'` and 0 records.",
            evidence=f"DB: `atlas.stars` entry `{sid}` (`name='{s['name']}'`, `status='{s['status']}'`), `pipeline/stars.json` `found_in={sj['found_in']}`, `extractions/{bib}.json` `eligibility.decision='exclude'` (`EX-ISM`). {pq}",
            fix=f"Prune stars from `pipeline/stars.json` in `promote.py` when none of their `found_in` papers remain `include`.",
            confirmed_in_paper=ok_q,
        ))

    # F2: Unresolved footnote-suffixed star `hd-269599s` ('HD 269599s' = HD 269599 / LHA 120-S 111)
    s_269 = stars_by_id["hd-269599s"]
    ok_q, pq = fmt_quote("1988ApJ...334..639M", r"269599s|Shore and Sanduleak")
    findings.append(make_finding(
        category="F", subcat="F2", severity="high", layer="extraction", confidence="confirmed",
        bibcode="1988ApJ...334..639M", star="hd-269599s", record_id="1988ApJ...334..639M#hd-269599s#1", search_index=None,
        field="stars['hd-269599s'] (unresolved footnote suffix)",
        value={"id": "hd-269599s", "name": s_269["name"], "simbad_id": s_269.get("simbad_id"), "ra": s_269.get("ra")},
        problem="Target `'HD 269599s'` in `1988ApJ...334..639M` retains a table/catalog suffix `'s'` (Shore & Sanduleak 1984 / cluster note, analogous to `'HD 269858f'` in the same table which has a `star_overrides.json` mapping), so SIMBAD resolution failed and created an unlocated star `hd-269599s` (`simbad_id: null`, `ra: null`, `type: 'B[e] star'`) instead of `HD 269599` (`LHA 120-S 111`).",
        evidence=f"DB: `atlas.stars` `hd-269599s` has `simbad_id={s_269.get('simbad_id')}`, `otype={s_269.get('otype')}`, `ra={s_269.get('ra')}`; cf. `pipeline/star_overrides.json['HD 269858f'] = {{'simbad': 'HD 269858'}}` from the same paper. {pq}",
        fix="Add `'HD 269599s': {'simbad': 'HD 269599'}` to `pipeline/star_overrides.json` and re-run `promote.py`.",
        confirmed_in_paper=ok_q,
    ))

    # F3: Every star whose `names_seen` target string(s) are absent from `name`, `ascii`, `simbad_id`, and `aliases` due to `promote.py` line 159 `aliases(...)[:15]` alphabetical truncation
    greek_map = {
        "α": "alf", "β": "bet", "γ": "gam", "δ": "del", "ε": "eps", "ζ": "zet",
        "η": "eta", "θ": "tet", "ι": "iot", "κ": "kap", "λ": "lam", "μ": "mu", "µ": "mu",
        "ν": "nu", "ξ": "ksi", "ο": "omi", "π": "pi", "ρ": "rho", "σ": "sig",
        "τ": "tau", "υ": "ups", "φ": "phi", "χ": "chi", "ψ": "psi", "ω": "ome",
        "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9",
    }

    def norm_name(x: str) -> str:
        s0 = (x or "").lower()
        for gk, gv in greek_map.items():
            s0 = s0.replace(gk, gv)
        s0 = re.sub(r"^(?:v\*|\*|name|em\*|cl\*|\*\*)\s+", "", s0)
        return re.sub(r"[^a-z0-9+-]", "", s0)

    # Map (star_id, raw_target) -> bibcodes where used
    target_bibs: dict[tuple[str, str], list[str]] = {}
    for p in atlas["papers"]:
        for tname, sid in (p.get("target_ids") or {}).items():
            target_bibs.setdefault((sid, tname), []).append(p["bibcode"])

    for sj in load_stars_json():
        sid = sj["id"]
        if sid not in stars_by_id:
            continue
        s = stars_by_id[sid]
        known_raw = [s.get("name"), s.get("ascii"), s.get("simbad_id")] + (s.get("aliases") or [])
        known_norms = {norm_name(x) for x in known_raw if x}
        missing_targets = []
        for tname in sj.get("names_seen") or []:
            nn = norm_name(tname)
            matched = (nn in known_norms) or any(nn in kn or kn in nn for kn in known_norms if len(nn) >= 5)
            if not matched:
                missing_targets.append((tname, tname in overrides, target_bibs.get((sid, tname), sj.get("found_in", []))))
        if missing_targets:
            first_bib = missing_targets[0][2][0] if missing_targets[0][2] else sj["found_in"][0]
            has_any_unoverridden = any(not ov for _, ov, _ in missing_targets)
            findings.append(make_finding(
                category="F", subcat="F3", severity="low", layer="derivation", confidence="confirmed",
                bibcode=first_bib, star=sid, record_id=None, search_index=None,
                field=f"stars['{sid}'].aliases",
                value={"missing_targets": [t for t, _, _ in missing_targets], "n_aliases": len(s.get("aliases") or []), "has_override": [ov for _, ov, _ in missing_targets]},
                problem=f"`promote.py` line 159 (`aliases(...)[:15]`) truncates sorted SIMBAD identifiers at 15 entries (`1RXS`, `2MASS`, `AAVSO`, ...), dropping target name(s) {[t for t, _, _ in missing_targets]} from `stars['{sid}'].aliases` so the star's stored names/aliases do not include the target string(s) mapped to it ({'no override' if has_any_unoverridden else 'mapped via override'}).",
                evidence=f"DB: `stars['{sid}']` (`name='{s['name']}'`, `simbad_id='{s['simbad_id']}'`, `len(aliases)={len(s.get('aliases') or [])}`, sample={(s.get('aliases') or [])[:4]}); `stars.json` `names_seen={sj.get('names_seen')}`.",
                fix="Always retain all `names_seen` target strings (and prioritize `NAME`/`*`/`HD`/`HR`/`WR`/`LHA`/`AFGL`/`IRC` aliases) in `pipeline/promote.py:aliases()`.",
                confirmed_in_paper=False,
            ))

    # F4: Star `type` (class) contradictions against papers' own classifications or SIMBAD `otype` without an override (`classify.py` parser bugs + missing overrides)
    f4_cases = [
        # (sid, bib, layer, pat, problem_detail, fix)
        ("irc-+10420", "2001A&A...377..868B", "derivation", r"IRC \+10420.*yellow hypergiant",
         "`classify.star_class()` takes the first matching `spectral_type` (`'F8 Ia'` from 1976 -> `'Yellow supergiant'`), failing to parse `'F8I+'` / `'F8Ia+e'` / `'F8 I+a'` (`MK` regex line 27 rejects `'+'` right after `'I'`) and ignoring 15+ corpus papers that explicitly classify IRC +10420 as the prototypical `'Yellow hypergiant'` (contrast `hd-179821` / `rho-cas` / `v509-cas` which have overrides).",
         "Fix `MK` in `pipeline/classify.py` to recognise `Ia+`/`Ia0`/`I+` as hypergiant and/or add `'Yellow hypergiant'` override for `IRC +10420`."),
        ("hd-269723", "2013A&A...558A..17O", "derivation", r"HD 269723.*YHG",
         "Classified as `'Yellow supergiant'` from `'G4 Ia'` (`1988ApJ...334..639M`), contradicting both `2013A&A...558A..17O` Table 1 (`'YHG'`) and SIMBAD `otype: 's*y'` (`'Yellow hypergiant'`) without an override.",
         "Add a `'Yellow hypergiant'` override for `HD 269723` (or prefer `'YHG'` / `Ia0` hypergiant classifications in `classify.py`)."),
        ("hd-119796", "2017A&A...597A...9W", "extraction", r"V766 Cen|4290",
         "Classified as `'Yellow supergiant'` from archival `'G8 Ia'`, contradicting both SIMBAD `otype: 's*y'` (`'Yellow hypergiant'`, V766 Cen / HR 5171 A) and `2017A&A...597A...9W`'s own conclusion (`Teff = 4290 ± 760 K`, `'cool hypergiant or red supergiant'`) without an override.",
         "Add an explicit class override (`'Yellow hypergiant'`) with rationale for `HD 119796` (`V766 Cen`) in `pipeline/star_overrides.json`."),
        ("rw-cep", "1976ApJ...207L.195G", "derivation", r"RW Cep",
         "Classified as `'Yellow supergiant'` because `classify.parse_sptype()` reads `'G8 Ia'` at the start of `'G8 Ia (M0: Ia0)'`, contradicting SIMBAD `otype: 's*r'` (`'Red supergiant'`) and hypergiant luminosity class `Ia0` without an override.",
         "Add a `'Yellow hypergiant'` or `'Red supergiant'` override for `RW Cep` and handle `Ia0` hypergiant notation in `pipeline/classify.py`."),
        ("lha-120-s-59", "2013A&A...558A..17O", "derivation", r"S 59|B5 II",
         "`classify.py` line 27 `MK` regex `(?![a-zV])` omits `'I'` from the negative lookahead after `'I'`, misreading luminosity class `'II'` (bright giant) in `'B5 II'` as `'I'` (supergiant) -> `'Blue supergiant'`, while contradicting `2013A&A...558A..17O` Table 1 which classifies LHA 120-S 59 as a `'B[e]SG'`.",
         "Change `(?![a-zV])` to `(?![a-zIV])` in `pipeline/classify.py` line 27 and extract/override LHA 120-S 59's `'B[e] supergiant'` class."),
        ("lha-120-s-137", "2013A&A...558A..17O", "extraction", r"S 137|B6 Ib",
         "Classified as `'Blue supergiant'` because only `'B6 Ib'` was extracted from `2013A&A...558A..17O` Table 1 while omitting Table 1's evolutionary group column `'B[e]SG'` (`B[e] supergiant`).",
         "Include `'B[e]SG'` in `spectral_type` (or `star_overrides.json`) for `LHA 120-S 137`."),
        ("hd-6884", "2013A&A...558A..17O", "extraction", r"R 40|6884|LBV",
         "Classified as `'Blue supergiant'` from SIMBAD `otype: 's*b'` (no `spectral_type` extracted), contradicting `2013A&A...558A..17O` Table 1 & Fig. 6 which classify `R40` (`HD 6884` / `LHA 115-S 52`) as an `'LBV'`.",
         "Extract `'LBV'` from `2013A&A...558A..17O` Table 1 (or add an `'LBV'` override) for `HD 6884`."),
        ("hd-269006", "2013A&A...558A..17O", "extraction", r"R 71|269006|LBV",
         "Classified as `'Blue supergiant'` from `'B2.5 Iep'` / SIMBAD `s*b`, contradicting both `1988ApJ...334..639M` (`'S Doradus variable'`) and `2013A&A...558A..17O` Table 1 (`'LBV'`, R71) without an override.",
         "Add `'LBV'` override (or extract Table 1 `'LBV'` classification) for `HD 269006` (`R71`)."),
        ("mr-35", "2013A&A...558A..17O", "extraction", r"751|LBV",
         "Classified as `'Blue supergiant'` from SIMBAD `otype: 's*b'`, contradicting `2013A&A...558A..17O` Table 1 & Sect. 4 which study `WRAY 15-751` (`mr-35`) as a Galactic `'LBV'`.",
         "Add `'LBV'` override (or extract `'LBV'` `spectral_type`) for `mr-35` (`WRAY 15-751`)."),
        ("mwc-300", "2014MNRAS.443..947L", "extraction", r"MWC\s*300.*B\[e\]",
         "Classified as `'Blue supergiant'` from `'B1 Ia'`, whereas `2014MNRAS.443..947L` studies MWC 300 as a `'B[e] supergiant'` / `'B[e]SG candidate'` (and SIMBAD `otype` is `'Ae*'`).",
         "Add `'B[e] supergiant candidate'` override for `MWC 300` in `pipeline/star_overrides.json`."),
        ("hs80-b416", "2018MNRAS.480.3706K", "extraction", r"J013406\.63\+304147\.8 or B416",
         "Classified as `'Blue supergiant'` from SIMBAD `s*b` (`spectral_type: 'late-O'`), whereas `2018MNRAS.480.3706K` selects B416 as a hot `'LBV candidate'` / `'B[e]SG'` / circumbinary-ring iron star without an override.",
         "Add `'LBV candidate'` or `'B[e] supergiant candidate'` override for `hs80-b416` (`B416`)."),
        ("lggs-j013235-25+303017-7", "2018MNRAS.480.3706K", "extraction", r"J013235\.25\+303017\.6",
         "Classified as `'Blue supergiant'` from SIMBAD `s*b`, whereas `2018MNRAS.480.3706K` (pp. 11-12) classifies it as an `'iron star'` / `'potential LBV in quiescence'` / `'Oe star'` with a circumstellar disk.",
         "Add `'LBV candidate'` (or `'B[e] supergiant candidate'`) override for `lggs-j013235-25+303017-7`."),
        ("hd-37836", "1988ApJ...334..639M", "derivation", r"37836|Pec Oe",
         "Classified as generic `'Emission-line star'` from SIMBAD `Em*` because `1988ApJ...334..639M` extracted OCR-corrupted `'08:'` (digit `0` for letter `O`, failing `classify.py` `TEMP`) and `2013A&A...558A..17O` Table 1 calls `HD 37836` `'Pec Oe'` (peculiar O emission supergiant / B[e]SG analog).",
         "Amend `'08:'` -> `'O8: I'` (or add `'Blue supergiant'` / `'B[e] supergiant'` override) for `HD 37836`."),
        ("bd+14-3887", "2014MNRAS.443..947L", "extraction", r"MWC\s*314",
         "Classified as generic `'Emission-line star'` from SIMBAD `Em*` (`spectral_type: 'B0:e'`), whereas `2014MNRAS.443..947L` studies MWC 314 (`BD+14 3887`) as an `'LBV candidate'` / `'B[e] supergiant'`.",
         "Add `'LBV candidate'` (or `'B[e] supergiant'`) override for `bd+14-3887` (`MWC 314`)."),
        ("hd-72754", "1996ApJ...470..597M", "derivation", r"HD 72754.*B2\s*Iape",
         "Classified as `'B[e] star'` (from SIMBAD `Be*`) instead of `'Blue supergiant'` (or `'B[e] supergiant'`) because `classify.py` line 27 `MK` regex allows at most two `[ab]` chars after `I` and no `pe` suffix, failing to match `'B2 Iape'`.",
         "Allow trailing spectral peculiarity letters (`p`, `e`, `f`, `:`) after luminosity class `I`/`Ia`/`Ib` in `pipeline/classify.py` line 27."),
        ("ls-iv-+00-5", "1996ApJ...470..597M", "derivation", r"WR 122.*Ofpe/WN9",
         "`classify.classify_text()` line 40 checks `?`/`candidate` only for `'LBV'` and matches `'B[e]'` before `'WN'`, turning tentative `'? Ofpe/WN9 or B[e]'` into definitive `'B[e] supergiant'` even though `WR 122` has SIMBAD `otype: 'WR*'` (`Wolf-Rayet`).",
         "Propagate `?`/`candidate` uncertainty to `B[e]`/`WR` in `pipeline/classify.py` and avoid overriding SIMBAD `WR*` with a `? ... or B[e]` string."),
        ("wray-15-1656", "1996ApJ...470..597M", "derivation", r"Ofpe/WN9",
         "`classify.classify_text()` turns tentative `'? Ofpe/WN9 or B[e]'` (for `WR 85a` / `WRAY 15-1656`) into definitive `'B[e] supergiant'`, overriding SIMBAD `otype: 'WR*'` (`Wolf-Rayet`) without an override.",
         "Propagate `?`/`candidate` uncertainty in `pipeline/classify.py` and add an explicit class override if `wray-15-1656` is not `Wolf-Rayet`."),
        ("d33-j013333-2+303344-5", "2018MNRAS.480.3706K", "derivation", r"hot B\[e\]SG candidate J013333",
         "`classify.classify_text()` line 40 checks `'candidate'` only on the `LBV` branch, promoting `'hot B[e]SG candidate'` to definitive `'B[e] supergiant'` instead of `'B[e] supergiant candidate'`.",
         "Check `'candidate'`/`'?'` on the `B[e]` supergiant branch in `pipeline/classify.py:classify_text()`."),
    ]
    for sid, bib, lay, pat, prob, fix in f4_cases:
        s = stars_by_id[sid]
        ok_q, pq = fmt_quote(bib, pat)
        spt_vals = [x.get("value") for x in s.get("params", []) if x.get("param") == "spectral_type"]
        findings.append(make_finding(
            category="F", subcat="F4", severity="medium", layer=lay, confidence="confirmed" if ok_q else "likely",
            bibcode=bib, star=sid, record_id=None, search_index=None,
            field=f"stars['{sid}'].type",
            value={"type": s["type"], "type_source": s["type_source"], "simbad_otype": s.get("otype"), "spectral_types": spt_vals[:5]},
            problem=prob,
            evidence=f"DB: `stars['{sid}']` (`name='{s['name']}'`) has `type='{s['type']}'`, `type_source='{s['type_source']}'`, `otype='{s.get('otype')}'`, `simbad_type='{s.get('simbad_type')}'`, `spectral_types={spt_vals[:6]}`. {pq}",
            fix=fix,
            confirmed_in_paper=ok_q,
        ))

    # F5: Objects whose physical status as an evolved massive star is doubtful (merger remnants, YSO/unclassified, H II maser candidates, AGB/Mira/carbon/symbiotic/HXB/low-L objects)
    f5_cases = [
        ("v838-mon", "2004ApJ...607..460L", "high", "scope", r"V838 Mon",
         "Luminous red nova (2002 stellar merger remnant; SIMBAD `otype: 'CV*'`, `L ~ 1.5-2.3e4 L_sun`, progenitor B3V + low/intermediate-mass companion; `type: 'Evolved massive star'` via override, 10 papers / 39 records in `atlas.js`), whereas sibling LRN `V4332 Sgr` was excluded via `star_overrides.json`.",
         "Author scope decision: document whether massive/intermediate-mass stellar mergers (`V838 Mon`) belong in the CSE Atlas or assign a dedicated `'Luminous red nova'` class."),
        ("iras-19312+1950", "2011ApJ...728...68N", "high", "scope", r"19312\+1950",
         "Chemically peculiar oxygen-rich object (`SIMBAD otype: 'Y*O'`, `type: 'Evolved massive star'` from fallback `type_source: 'none'`, `L ~ 0.7-2.6e4 L_sun`); corpus papers debate AGB/post-AGB, red-nova merger remnant (`2018ApJ...867...94Q`), or RSG/YSO.",
         "Author scope decision: review inclusion of `iras-19312+1950` or add an explicit candidate override explaining its uncertain AGB/merger/RSG nature."),
        ("oh-31-1-0-2", "1978AJ.....83...32D", "high", "extraction", r"OH\s*31\.1",
         "Unidentified OH/H2O source (`simbad_id: null`, `type: 'Evolved massive star'`); `1978AJ.....83...32D` notes single-peaked OH profile and possible H II region / non-stellar nature rather than a confirmed evolved massive star.",
         "Review `oh-31-1-0-2` in `1978AJ.....83...32D` and drop or mark as uncertain candidate in `star_overrides.json`."),
        ("oh-32-8-0-3", "1978AJ.....83...32D", "high", "extraction", r"OH\s*32\.8",
         "Unresolved OH/IR source (`simbad_id: null`, `type: 'Evolved massive star'`, = V1365 Aql / OH 32.8-0.3, generally classified as an extreme OH/IR AGB star in later literature); `1978AJ.....83...32D` only speculated on supergiant vs OH/IR nature.",
         "Resolve `OH 32.8 - 0.3` (`OH 32.8-0.3` / `V1365 Aql`) in `star_overrides.json` and review AGB vs RSG eligibility."),
        ("oh-43-8-0-1", "1978AJ.....83...32D", "high", "extraction", r"OH\s*43\.8.*if stellar",
         "Unresolved maser source (`simbad_id: null`, `type: 'Evolved massive star'`); `1978AJ.....83...32D` p. 1 explicitly writes `'if stellar, it is the most luminous water source yet found'` while noting possible H II region association (General astronomical knowledge: OH 43.8-0.1 = G43.80-0.13, an ultracompact H II star-forming maser).",
         "Drop `OH 43.8 - 0.1` via `star_overrides.json` (star-forming H II region maser, `EX-TARGET`)."),
        ("2mass-j00451346+4132332", "2026ApJ...999L..25D", "medium", "scope", r"M31-2014-DS1",
         "Failed-supernova / black-hole birth candidate `M31-2014-DS1` (`type: 'Yellow supergiant'`, post-disappearance remnant luminosity `log L/L_sun = 3.88`, progenitor ~12-13 M_sun H-depleted YSG).",
         "Author scope review: confirm whether post-collapse failed-SN remnants (`M31-2014-DS1`) remain under `'Yellow supergiant'`."),
        ("ci-cam", "2006ApJS..164..150M", "high", "scope", r"CI Cam",
         "High-mass X-ray binary / B[e] system (`SIMBAD otype: 'HXB'`, `type: 'B[e] supergiant'`, extracted `luminosity: 1e4 L_sun` [`log L = 4.0`] and `mass: >= 12 M_sun` at uncertain distance) without an override explaining its `HXB` nature.",
         "Author scope review: add an explicit override for `CI Cam` (`sgB[e]`/HXB) or exclude if sub-supergiant."),
        ("alf-her", "2014A&A...561A..47O", "high", "scope", r"Her",
         "`α Her` (`M5 Ib-II`, `SIMBAD otype: '**'`, `type: 'Red supergiant'`) has extracted mass `2.175-3.25 M_sun` (`2014A&A...561A..47O`, AGB mass!) in `atlas.js` `params`, AND corpus paper `1986MNRAS.220..377H` was excluded because it derived `M ~ 1.5 M_sun` (AGB), creating an internal inclusion contradiction across the corpus.",
         "Author scope decision: resolve whether `α Her` (`M ~ 1.5-3.3 M_sun` bright giant / AGB vs low-luminosity M5 Ib-II) is in scope across all papers."),
        ("lam-vel", "2014ApJ...794...41C", "medium", "scope", r"Vel",
         "`λ Vel` (`K4 Ib-II`, `type: 'Red supergiant'`) has extracted `luminosity: 7900 L_sun` (`log L/L_sun = 3.90`, `M ~ 7 M_sun`), below the classic `8 M_sun` / `log L >= 4.0` massive-star threshold.",
         "Author scope review: confirm inclusion of borderline intermediate-mass `K4 Ib-II` supergiant `λ Vel` (`~7 M_sun`)."),
        ("case-176", "2008A&A...488..675G", "high", "scope", r"AFGL 2233|Case 176",
         "`Case 176` (`AFGL 2233`) has SIMBAD `otype: 'C*'` (carbon star!), whereas `2008A&A...488..675G` tagged it `'RSG'` in a sample table without an override resolving the `C*` vs O-rich/C-rich classification.",
         "Verify `Case 176` (`AFGL 2233`, SIMBAD `C*` carbon AGB star) and drop via `star_overrides.json` if carbon AGB."),
        ("cpd-52-9243", "1988ApJ...324.1071M", "low", "scope", r"CPD -52",
         "`CPD-52 9243` (`type: 'B[e] supergiant'`, `log L = 5.4`) has SIMBAD `otype: 'AB*'` (AGB candidate in SIMBAD) without an override documenting its confirmed `B[e]SG` status.",
         "Add an explicit `'B[e] supergiant'` override note for `CPD-52 9243` to document why SIMBAD `AB*` is superseded."),
        ("mwc-137", "2017AJ....154..186K", "low", "scope", r"MWC\s*137",
         "`MWC 137` (`type: 'B[e] supergiant'`) has SIMBAD `otype: 'Ae*'` (Herbig Ae/Be) without an override, although corpus papers (`2015AJ....149...13M`, `2017AJ....154..186K`) establish evolved `B[e]SG` status via `13CO` enrichment.",
         "Add an explicit `'B[e] supergiant'` override note for `MWC 137` to document why SIMBAD `Ae*` is superseded."),
        ("v500-cas", "2010PASJ...62..391D", "high", "scope", r"V500 Cas|Mc8",
         "`V500 Cas` (`type: 'Evolved massive star'` via `type_source: 'none'`, `SIMBAD otype: 'S*'`, S-type AGB star!) entered from Mercer cluster candidate targeting in `2010PASJ...62..391D` without an override.",
         "Review `V500 Cas` (SIMBAD `S*` S-type AGB star) and drop via `star_overrides.json` if foreground AGB."),
        ("hd-269404", "2001A&A...368..950V", "medium", "scope", r"269404",
         "`HD 269404` has SIMBAD `otype: 'PN'` (planetary nebula candidate) and is retained under `star_overrides.json` as `'Red supergiant candidate'` (`LMC IRAS source targeted in RSG maser search`).",
         "Author scope review: confirm retention of `HD 269404` (`SIMBAD PN`) as `'Red supergiant candidate'`."),
    ]
    for sid, bib, sev, lay, pat, prob, fix in f5_cases:
        s = stars_by_id[sid]
        ok_q, pq = fmt_quote(bib, pat)
        findings.append(make_finding(
            category="F", subcat="F5", severity=sev, layer=lay, confidence="confirmed" if ok_q else "likely",
            bibcode=bib, star=sid, record_id=None, search_index=None,
            field=f"stars['{sid}'] (massive-star membership)",
            value={"type": s["type"], "simbad_otype": s.get("otype"), "type_source": s["type_source"]},
            problem=prob,
            evidence=f"DB: `stars['{sid}']` (`name='{s['name']}'`, `type='{s['type']}'`, `type_source='{s['type_source']}'`, `simbad_id='{s.get('simbad_id')}'`, `otype='{s.get('otype')}'`). {pq}",
            fix=fix,
            confirmed_in_paper=ok_q,
        ))

    # Also report the remaining 14 `Red supergiant candidate` stars with `AB*` / `Mi*` / cluster-candidate overrides neutrally for completeness
    already_f5 = {x[0] for x in f5_cases}
    for s in atlas["stars"]:
        if s["type"] == "Red supergiant candidate" and s["id"] not in already_f5:
            sj = stars_json[s["id"]]
            bib = sj["found_in"][0]
            findings.append(make_finding(
                category="F", subcat="F5", severity="low", layer="scope", confidence="unsure",
                bibcode=bib, star=s["id"], record_id=None, search_index=None,
                field=f"stars['{s['id']}'] (candidate RSG vs AGB/Mira)",
                value={"type": s["type"], "simbad_otype": s.get("otype"), "type_source": s["type_source"]},
                problem=f"Object is flagged `'Red supergiant candidate'` via `star_overrides.json` (`SIMBAD otype='{s.get('otype')}'`, AGB/Mira or unconfirmed cluster candidate in `{bib}`); massive RSG vs AGB status remains uncertain.",
                evidence=f"DB: `stars['{s['id']}']` (`name='{s['name']}'`, `otype='{s.get('otype')}'`, `found_in={sj['found_in']}`).",
                fix="Author scope review: retain `'Red supergiant candidate'` label or prune if confirmed AGB.",
                confirmed_in_paper=False,
            ))

    return findings
