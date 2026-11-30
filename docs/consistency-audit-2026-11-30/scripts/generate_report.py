#!/usr/bin/env python3
"""Generate `report/findings.jsonl` and `report/consistency-report.md` across Categories A-I."""

import json
from collections import Counter
from pathlib import Path

from build_findings_abc import build_category_a, build_category_b, build_category_c
from build_findings_def import build_category_d, build_category_e, build_category_f
from build_findings_ghi import build_category_g, build_category_h, build_category_i
from common import ROOT, load_atlas, load_extractions

REPORT_DIR = ROOT / "report"
JSONL_OUT = REPORT_DIR / "findings.jsonl"
MD_OUT = REPORT_DIR / "consistency-report.md"

JSONL_KEYS = (
    "category",
    "severity",
    "layer",
    "confidence",
    "bibcode",
    "star",
    "record_id",
    "search_index",
    "field",
    "value",
    "problem",
    "evidence",
    "fix",
)

CAT_TITLES = {
    "A": "A. Species identity",
    "B": "B. Search frequencies (`ghz`)",
    "C": "C. Records against their searches",
    "D": "D. Searches or results left out on purpose (`scope`)",
    "E": "E. Status and emission",
    "F": "F. Stars",
    "G": "G. First-detection claims",
    "H": "H. Stellar parameters",
    "I": "I. Systematic pipeline and contract issues",
}

SUBCAT_INFO = {
    # Category A
    "A1": (
        "A1. One molecule under two keys: `NNH+` vs `N2H+` (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py:canonical()`, lines 73–108):** `SPECIES_SYNONYMS` maps only `{'H2CO': 'H2CO', 'SiC2': 'SiC2'}` (effectively a stub) and `tokenize()` preserves element-by-element connectivity (`['N','N','H']` -> `'NNH+'` vs `['N',2,'H']` -> `'N2H+'`). Consequently, protonated dinitrogen (diazenylium) written as `NNH+` in `2013ApJS..209...38K` becomes a separate species entry (`name: ''`) instead of merging with the 7 `N2H+` records.",
    ),
    "A2": (
        "A2. Parenthesised mass numbers stripped as state qualifiers: `H2(18)O` and `H2(17)O` -> `H2O` (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py:canonical()`, line 97):** `s = re.sub(r'\\(.*?\\)', '', s)` strips all parenthesised text as vibrational/spin qualifiers *before* isotopologue tokenisation while copying the raw parentheses into `variant`. Any formula writing an isotope mass number in parentheses — specifically `H2(18)O` and `H2(17)O` in `2013A&A...559A..93A` — has `(18)`/`(17)` deleted, mapping both isotopologues to main `H2O` (`variant: '18'`, `'17'`), creating 3 `H2O` records for VY CMa in one paper and omitting `H218O` and `H217O` from VY CMa's inventory. Every instance in the database (2 records):",
    ),
    "A3": (
        "A3. Isotopologue groups extracted as species names and silently dropped (`extraction`)",
        "Group descriptions (`'TiO rare isotopologues'`, `'TiO2 rare isotopologues'`) in `2013A&A...551A.113K` fail `canonical()` (`line 99`) and are placed in `by_star['vy-cma'].skipped_species`, omitting those non-detections from `atlas.js`.",
    ),
    "A4": (
        "A4. Wrong isotopologue `parent` (`'SOO'`) for `SO17O` and `SO18O` (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py:canonical()`, line 107):** `parent = ''.join(f'{el}{n if n > 1 else \"\"}' for _, el, n in parts) + charge` strips isotopic mass numbers from `parts` (`[(None,'S',1), (None,'O',1), (17,'O',1)]`) without merging adjacent identical elements (`'O' + 'O'` -> `'O2'`). Every asymmetric oxygen-substituted `SO2` isotopologue (`SO17O`, `SO18O`) therefore receives non-existent `parent: 'SOO'` and `name: ''` instead of `parent: 'SO2'`. Every instance in the database (2 species, 2 records):",
    ),
    "A5": (
        "A5. Deuterated water `HDO` not flagged as an isotopologue of `H2O` (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py:tokenize()`, lines 115 & 129):** `'D'` is listed in `ELEMENTS` as a distinct chemical element rather than `2H`. `species_entry('HDO', 'HDO')` therefore sets `isotopologue: false`, `parent: 'HDO'`, `isotopes: []`, and `elements: ['H', 'D', 'O']` instead of `isotopologue: true`, `parent: 'H2O'`, `isotopes: ['2H']`. Every `D`-bearing species instance in `atlas.js` (1 species, 1 record):",
    ),
    "A6": (
        "A6. Missing element `Y` in `ISOTOPE_MASS` and `family()` metal set: `YO` (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py`, lines 149–161 & 210):** `ISOTOPE_MASS` omits yttrium (`'Y'`), giving `YO` `mass: null`, and `family()` checks `els & {'Na', 'K', 'Al', 'Mg', 'Ca', 'Ti', 'V', 'Sc', 'Cr', 'Fe', 'Cu', 'Zn', 'Zr', 'Ba'}` (including `Sc` and `Zr` but omitting group-3 congener `Y`), misclassifying `YO` as `'O/H-bearing'` instead of `'Metal-bearing'`. Every instance in `atlas.js` (1 species, 2 records):",
    ),
    "A7": (
        "A7. Chlorine-bearing hydrides without oxygen (`HCl`, `H37Cl`) classified as `'O/H-bearing'` (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py:family()`, lines 205–222):** `family()` has branches for noble-gas, metal, P, Si, S, N, C, and `H2`, then unconditionally returns `'O/H-bearing'` on line 222. Halogen hydrides `HCl` and `H37Cl` (containing only H and Cl; note `AlCl`, `NaCl`, `KCl` are caught earlier by the metal branch) fall through to `'O/H-bearing'`. Every instance in `atlas.js` (2 species, {n} records):",
    ),
    # Category B
    "B1": (
        "B1. Bandwidths, spectral-window widths, IF passbands, and sideband offsets read as sky frequencies (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py:coverage_ghz()`, lines 273–284):** `width = r'\\s*(?:wide|bandwidth|passband|per\\b|each\\b|window|channel|resolution|spacing|throw|offset)'` only checks tokens *immediately after* the unit (`GHz`) with no closing-parenthesis or pre-number check, and line 284 (`if a >= 1: out.append([a, b])`) accepts any GHz value `>= 1.0`. Thus phrasings like `'bandwidth of 1.875 GHz'`, `'two 1.875 GHz windows'`, `'four 1 GHz windows'`, `'2 GHz band centered at...'`, `'(2 GHz total bandwidth)'`, `'(2 GHz per sideband)'`, `'(1.875 GHz each)'`, `'USB 3 GHz higher'`, and `'WBS 2.4-4 GHz'` (HIFI IF passband) are converted into sky frequencies between 1.0 and 4.0 GHz. Every instance in `atlas.js` ({n} star-searches across 9 papers):",
    ),
    "B2": (
        "B2. Wavelength bandpass width read as sky wavelength (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py:coverage_ghz()`, lines 275 & 289):** `coverage_ghz()` has no guard for `'∼ X µm centered on <line>'`, converting the `0.1 µm` spectral window width on Gemini/GNIRS L-band (~4.05 µm Brα) into λ = 100 nm (`2,997,924.58 GHz`, extreme UV). Every instance in `atlas.js` ({n} search):",
    ),
    "B3": (
        "B3. Quantum numbers, rotational state labels, wavenumbers, and slash shorthand read as frequencies (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py:coverage_ghz()`, lines 269–274):** `separator = r'(?:\\s*(?:,|;|/|\\band\\b|\\bor\\b|\\bat\\b)\\s*|\\s+)'` chains numbers across commas, slashes, `'at'`, and `'or'` onto a later unit (`GHz`, `THz`, `µm`), while `(?<![=\\d.])` blocks only a number immediately preceded by `'='` with no space. Consequently: (i) in `'J=2-1, 86.243 GHz'`, `'1'` bridges `, ` to `'GHz'`; (ii) in `'J = 12-11, 1.38 THz'`, the space after `'='` lets `'12-11'` bridge `, ` to `'THz'` (`11000–12000 GHz`); (iii) in `'H2O 616 → 523 at 22.235 GHz'` and `'H2O 616-523, 22.235 GHz'`, rotational state labels `523`/`616` bridge to `'GHz'`; (iv) in `'1.665/7 GHz'`, trailing digit `'7'` becomes `7.0 GHz`; and (v) in `'809.8 - 820.4 cm-1 or 12.19 - 12.35µm'`, exponent `'1'` from `'cm-1'` bridges `' or '` to `'µm'` (`299,792.458 GHz`). Every instance in `atlas.js` ({n} star-searches across 5 papers):",
    ),
    "B4": (
        "B4. OCR-merged ranges, internal spaces, and comma-corrupted numbers (`extraction` & `derivation`)",
        "**Derivation & extraction pattern (`pipeline/build_site.py:coverage_ghz()`, lines 263–268):** Line 263 strips commas only before `[mg]hz` (`(\\d),(\\d{3})(?=\\s*[mg]hz\\b)`), turning `'22,235 GHz'` (OCR decimal comma) into `22,235 GHz` (`22.2 THz`) while failing to strip thousands commas before `'Å'` in `'3060-10,430 Å'` (`10 Å` soft X-ray!); line 268 (`(\\d) (\\d{3})\\b`) collapses spaces only before 3 digits without a leading decimal group, failing on `'6460-83 15Å'` (`15 Å` X-ray!) and SI decimals `'22.235 079 GHz'` (`79 GHz`!); and OCR-merged ranges `'47706825 Å'` and `'75270GHz'` become `62.841 GHz` (radio on UVES) and `75,270 GHz` (mid-IR on ARO). Every instance in `atlas.js` ({n} star-searches):",
    ),
    "B5a": (
        "B5a. Nominal radio atmospheric-window labels (`1 mm`, `2 mm`, `3 mm`, `1.35 cm`) converted into monochromatic points (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py:coverage_ghz()`, lines 288–291):** Bare atmospheric window names (`'1 mm'`, `'2 mm'`, `'3 mm'`, `'1.35 cm'`) are converted via `c/λ` into exact zero-width frequencies (`299.792`, `149.896`, `99.931`, `22.207` GHz), which do not span the actual observed transitions (e.g. CO 1-0 at 115.27 GHz or 2-1 at 230.54 GHz). Every instance in `atlas.js` ({n} star-searches, plus `2007Natur.447.1094Z` in B4):",
    ),
    "B5b": (
        "B5b. Continuous wavelength intervals written with `'and'` turned into isolated endpoints (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py:coverage_ghz()`, lines 266 & 272):** `'and'` is converted to `'-'` only when `'between '` is present inside `spectral_coverage` itself (`between (\\S+) and (\\S+)`). When `'between'` appeared earlier in the paper sentence (e.g. `'operated between 7.5 and 13.5 µm'` extracted as `'7.5 and 13.5 µm'`), `'and'` acts as a list `separator`, producing two zero-width endpoints and dropping the entire band interior. Every instance in `atlas.js` ({n} star-searches):",
    ),
    "B5c": (
        "B5c. VLTI/AMBER sub-band setup names (`K-2.1 µm`, `K-2.3 µm`) parsed as single wavelengths (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py:coverage_ghz()`, line 289):** Central-wavelength setup names (`'K-2.1 µm'`, `'K-2.3 µm'`) on VLTI/AMBER (`R ~ 1500`, passbands ~0.35 µm wide) are converted to single points (`142,758.313` and `130,344.547` GHz), excluding the 2.29–2.5 µm CO and H2O bands observed in those setups. Every instance in `atlas.js` ({n} star-searches across 4 papers):",
    ),
    "B5d": (
        "B5d. OCR-corrupted near-IR ranges rescued only approximately by `letter_bands_ghz()` (`extraction`)",
        "OCR corruptions `'2.0-2.4 pm'` (`1988ApJ...334..639M`, 13 stars) and `'1.952.45 µm'` (`2012BAAA...55..155T`, 1 star) fail `coverage_ghz()` and fall back to generic K-band `[125000.0, 150000.0]` GHz ({n} star-searches):",
    ),
    "B5e": (
        "B5e. Multi-transition / multi-band truncations in `lines_ghz()` and `letter_bands_ghz()` (`derivation` & `extraction`)",
        "**Derivation pattern (`pipeline/build_site.py:lines_ghz()` lines 295–315 & `letter_bands_ghz()` lines 326–331):** (i) `lines_ghz()` matches `J = u-l` endpoints individually without expanding `'J = 2-1 to J = 6-5'`, omitting `J=3-2, 4-3, 5-4`; (ii) `_FIXED_LINES` misses `'(2,2)'` in `'NH3 (1,1) and (2,2)'` (note: in `2018A&A...612A..48W` only `#1` has `NH3 (1,1) and (2,2)` parsed to `[23.694]`); (iii) `letter_bands_ghz()` requires `'band'` immediately after each letter, turning `'J, H and K band'` into K-band only; and (iv) unitless MHz numbers in `2016MNRAS.461.2309R` trigger `v=0` harmonic fallback. Every instance in `atlas.js` ({n} star-searches):",
    ),
    "B6": (
        "B6. Searches with empty `ghz: []` despite stated coverage or known instrument mode (`derivation` & `extraction`)",
        "**Derivation & extraction patterns behind empty `ghz: []` (`pipeline/build_site.py:coverage_ghz()`, `lines_ghz()`, `letter_bands_ghz()`):** All **53 star-searches** (across 34 unique observations in 26 papers) with `ghz: []` in `atlas.js` fall into five exact causes: (1) `-(?=ghz\\b)` on line 264 fails to strip the hyphen in `'1612-MHz'`; (2) Ångström written as ASCII `'A'`, `'Â'`, decomposed `'˚A'` (U+02DA + `A`), or OCR `'8'`; (3) optical `λ`/`λλ` notation without trailing unit (`'λλ4270-6700'`, `'λ9200 to λ9460'`, `'λ21218'`, plus OCR `'45000 to 18000'` for `'λ5000 to λ8000'`); (4) unsupported `cm-1` wavenumbers, coordinated `'H and K windows'` / `'I, J, H, and K infrared bands'`, or `_FIXED_LINES` gaps (`'H2O maser line'`, `'SiO maser'`, `'NH3 (J,K)=(1,1) and (2,2)'`); and (5) OCR-corrupted units (`'SYNm'`, `'1.22.5µm'`) or unquantified instrument modes (`ISO SWS`, `ESPaDOnS`, `NIRSpec G140H/G235H/G395H`, `STIS E140M`). Every instance in `atlas.js` (all 53 star-searches):",
    ),
    # Category C
    "C1": (
        "C1. Records with empty `observations: []` in papers that have search entries (`extraction`)",
        "All 16 records in `atlas.js` (in papers with `has_coverage: true`) whose `observations` array is empty (`[]`):",
    ),
    "C2": (
        "C2. Searches in `atlas.js` that no record references (`extraction`)",
        "All 12 star-searches in `atlas.js` referenced by 0 molecular records of that star:",
    ),
    "C3": (
        "C3. Record `facility` or `transitions` mismatched against linked searches (`extraction`)",
        "Records whose `facility` (`telescopes`) or reported `transitions` fall outside every search they point to for genuine extraction/linking reasons (note: transitions that fall outside `ghz` *solely* as a downstream consequence of a Category B parser bug — such as `2007ApJ...656.1109M` `[2.0, 2.0]` GHz, `1996MNRAS.282..665R` `[79.0, 79.0]` GHz, `1998IrAJ...25....7R` `[22235.0, 22235.0]` GHz, nominal `1 mm`/`3 mm` points in `2009ApJ...690..837M` & `2016A&A...592A..51Q`, `K-2.3 µm` points in `2017A&A...597A...9W` & `2023A&A...669A..76G`, `0.1 µm` in `2017AJ....154..186K`, and `J=2-1 to J=6-5` in `1992ApJ...401L.109C` & `1993ApJ...407L..33C` — are already reported once in Category B above):",
    ),
    # Category D
    "D1": (
        "D1. Included papers where observations, components, or comparison massive stars were intentionally left out (`scope`)",
        "Neutral inventory of included papers whose `paper_notes` / `eligibility.reason` document purposeful exclusion of interstellar/foreground components, photospheric bands or comparison massive stars, pointing checks, telluric lines, or unanalysed datasets (routine exclusion of non-massive AGB/Mira/YSO/carbon stars in multi-star surveys per `EX-TARGET` is standard protocol behaviour and not repeated here):",
    ),
    "D2": (
        "D2. Targets explicitly dropped via `pipeline/star_overrides.json` (`scope`)",
        "All 5 targets with `drop` rules in `pipeline/star_overrides.json`:",
    ),
    "D3": (
        "D3. Full-text excluded papers (`EX-ISM` and `EX-PHOT`) where evolved massive stars were observed (`scope`)",
        "All 31 full-text excluded papers with code `EX-ISM` (10 papers) or `EX-PHOT` (21 papers), documenting what was excluded, whether the target search went out with it, and consistency with the paper:",
    ),
    # Category E
    "E1": (
        "E1. Maser records carrying quantities (`extraction` / contract mismatch)",
        "All **103** `emission: 'maser'` records in `atlas.js` with non-empty `quantities` (6 `detected`, 1 `tentative`, and 96 `not_detected`), plus 2 `thermal_and_maser` records storing maser-derived `other` quantities. Note the upstream contract conflict: `docs/protocol.md` (line 201) and `report/prompt.md` (line 44) state unconditionally that *'Maser records carry no quantities'*, whereas `pipeline/prompt.md` (line 28) added *'except the upper limit of a maser search that found nothing'* (and 74 of the 96 `not_detected` records store raw 1σ rms noise as `limit: 'upper'`, while 85 store peak flux density `Jy` as `kind: 'integrated_intensity'`):",
    ),
    "E2": (
        "E2. Wrong `emission` classification (`thermal` on SiO `v>=1` / maser lines, or `maser` on thermal/mixed lines) (`derivation` & `extraction`)",
        "**Derivation pattern (`pipeline/build_site.py`, line 604):** `\"emission\": rec.get(\"emission\", \"thermal\")` unconditionally defaults every pre-v5 extraction (`finished <= 2026-09-30`, before schema v5 added `emission`) to `'thermal'`, even when the transitions are vibrationally excited `SiO v=3 J=5-4` masers (`2024A&A...681A..17D`, 15 records) or mixed `v=0` + `v>=1` SiO lines (`2024A&A...681A..50W`, 3 records; `2025A&A...698A.179D`, 1 record). In addition, several post-v5 extractions mislabelled maser or mixed thermal+maser records (and note `pipeline/line_status_audit.py` line 37 checks `rec.get('emission') == 'both'` instead of `'thermal_and_maser'`). Every instance in `atlas.js` (29 records):",
    ),
    "E3": (
        "E3. Record `status` vs `evidence.quote` or line-blending inconsistencies (`extraction`)",
        "Records where `evidence.quote` describes marginal/blended/unconfirmed emission under `detected`, or co-candidate/ambiguous lines under `not_detected` (note: the 3 `detected` `H2O` records in `2013A&A...559A..93A` without a component split are caused by Category A2 `H2(18)O`/`H2(17)O` -> `H2O`):",
    ),
    # Category F
    "F1": (
        "F1. Ghost stars retained from an excluded paper (`derivation`)",
        "**Derivation pattern (`pipeline/promote.py`, line 123):** `by_id = {s['id']: s for s in json.loads(STARS_OUT.read_text())} if STARS_OUT.exists() else {}` loads all previously promoted stars and writes `by_id.values()` back out without pruning stars whose `found_in` papers are no longer `include`. When `1988PAZh...14..240L` was amended from `include` to `exclude` (`EX-ISM`), `hd-193576` (`WR 139`) and `hd-195177` (`WR 143`) remained in `stars.json` and `atlas.js` with `status: 'queued'` and 0 records. Every instance in `atlas.js` (2 stars):",
    ),
    "F2": (
        "F2. Unresolved footnote-suffixed target creating an unlocated star (`hd-269599s`) (`extraction`)",
        "Target `'HD 269599s'` in `1988ApJ...334..639M` retains a table suffix `'s'`, failing SIMBAD lookup (`simbad_id: null`, `ra: null`) instead of resolving to `HD 269599` (`LHA 120-S 111`):",
    ),
    "F3": (
        "F3. Target names missing from star `name` and `aliases` due to alphabetical truncation (`derivation`)",
        "**Derivation pattern (`pipeline/promote.py:aliases()`, line 159 & line 141):** `aliases()` sorts SIMBAD's identifier list alphabetically (placing `1RXS`, `2MASS`, `AAVSO`, `ADS`, `AKARI`, `ASCC`, `BD`, `CSI`, `Gaia` first) and truncates at `[:15]`, without preserving `names_seen` (the target names actually written in the papers). Across `atlas.js`, **{n} stars** are mapped from paper `target` strings (`Betelgeuse`, `Antares`, `AFGL 2343`, `HR 8752`, `WR 130`, `HD 14580`, etc.) that do not appear anywhere in `name`, `ascii`, `simbad_id`, or `aliases`. Every affected star in `atlas.js` ({n} stars):",
    ),
    "F4": (
        "F4. Star class (`type`) contradicting the papers' own classifications or SIMBAD `otype` without override (`derivation` & `extraction`)",
        "**Derivation pattern (`pipeline/classify.py`, lines 27 & 35–42):** (1) `MK = re.compile(r'...(?<![A-Za-z])(I[ab]{0,2}|II|III|IV|V)(?![a-zV])')` omits `'I'` from the negative lookahead `(?![a-zV])`, so `'B5 II'` matches `I` (`'Blue supergiant'` on bright giant `lha-120-s-59`!), while legitimate supergiant/hypergiant suffixes `'B2 Iape'` (`hd-72754`), `'F8I+'` / `'F8Ia+e'` (`irc-+10420`), and OCR `'08:'` (`hd-37836`) fail `MK`; (2) `classify_text()` checks `'candidate'`/`'?'` only on the `'LBV'` branch (line 40), promoting tentative `'? Ofpe/WN9 or B[e]'` (`ls-iv-+00-5`, `wray-15-1656`, both SIMBAD `WR*`) and `'hot B[e]SG candidate'` (`d33-j013333-2+303344-5`) to definitive `'B[e] supergiant'`; and (3) `star_class()` returns on the first matching `spectral_type` entry rather than weighing explicit `'Yellow hypergiant'` / `'LBV'` / `'B[e]SG'` classifications across the star's papers. Every affected star in `atlas.js` ({n} stars):",
    ),
    "F5": (
        "F5. Objects whose physical status as an evolved massive star is doubtful (`scope` & `extraction`)",
        "Objects in `atlas.js` that are stellar merger remnants (`V838 Mon`), YSO/unclassified (`IRAS 19312+1950`), unresolved H II / OH/IR maser candidates (`OH 31.1-0.2`, `OH 32.8-0.3`, `OH 43.8-0.1`), post-collapse failed-SN remnants (`M31-2014-DS1`), X-ray binaries (`CI Cam`), low-mass/AGB/carbon/S-type/PN stars (`α Her`, `λ Vel`, `Case 176`, `V500 Cas`, `HD 269404`), or SIMBAD `AB*`/`Ae*`/`Mi*` candidates ({n} stars):",
    ),
    # Category G
    "G1": (
        "G1. `first_detection_claim: true` despite a strictly earlier detection of the same `(star, species)` in `atlas.js` (`extraction`)",
        "All {n} records in `atlas.js` with `first_detection_claim: true` where `atlas.js` already contains a `detected` record of the same species toward the same star from an earlier publication year:",
    ),
    "G2": (
        "G2. Multiple same-year records claiming first detection of the same `(star, species)` (`extraction`)",
        "All {n} same-year `(star, species, year)` groups (with no prior-year detection) where two or three records simultaneously carry `first_detection_claim: true`:",
    ),
    "G3": (
        "G3. `first_detection_claim: true` on a non-`detected` record (`extraction`)",
        "Record with `status: 'tentative'` carrying `first_detection_claim: true`:",
    ),
    # Category H
    "H1": (
        "H1. Wrong parameter kind, wrong unit, logarithmic value string with linear unit, or misprinted paper exponent (`extraction`)",
        "Individual stellar parameter entries in `atlas.js` with erroneous units, `'log ...'` value strings paired with linear units, radial/contraction velocities under `expansion_velocity`, gas-layer mass under `current_mass`, or unflagged paper Table misprints (16 entries):",
    ),
    "H2": (
        "H2. Unnormalised mixed-unit `numeric` scales in `radius` and `age` (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py`, lines 567 & 623):** `build_site.py` copies `stellar_parameters` `numeric` values into `stars[].params` without unit conversion. While `pipeline/prompt.md` standardises `distance` (`kpc`), `luminosity` (`log L/L_sun`), `teff` (`K`), and `mass_loss_rate` (`M_sun yr-1`), `radius.numeric` mixes `R_sun` (~500–2000), `cm` (~10^14), `AU` (~7–22), and angular `mas` (~4–44), and `age.numeric` mixes linear `yr` (~10^4–10^7) with `log yr` (`7`, `7.2`). Every non-`R_sun` `radius.numeric` and `log yr` `age.numeric` entry in `atlas.js`: ",
    ),
    # Category I
    "I1": (
        "I1. False telescope attribution (`KPNO 2.1m Phoenix` -> `Gemini`) and missing facility patterns (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py:telescopes()`, line 373):** `(r'\\bGemini\\b|\\bGNIRS\\b|\\bPhoenix\\b|\\bTEXES\\b', 'Gemini')` maps `Phoenix` unconditionally to `'Gemini'`, misattributing pre-Gemini `'KPNO 2.1m Phoenix'` (`1999A&A...347L..35R`) to `'Gemini'` on both record and search, while major facilities (`JWST`, `AAT`, `CSO`, `IUE`, `KPNO`, `CTIO`, `Haystack`, `NRAO`, `Lick`, `Jodrell Bank`, `Nançay`) have no entry in `_TELESCOPES` (`telescopes: []`). Every false-positive `telescopes` attribution in `atlas.js` (1 paper: 1 record + 1 search):",
    ),
    "I2": (
        "I2. `display_name()` Bayer Greek conversion failure on two-uppercase constellation codes (`derivation`)",
        "**Derivation pattern (`pipeline/build_site.py:display_name()`, line 30):** `_BAYER_RE` ends with lookahead `(?= [A-Z][a-z]{2}$)`, assuming every 3-letter IAU constellation abbreviation has one uppercase and two lowercase letters. Constellations with an internal uppercase letter (`CMa`, `CVn`, `LMi`, `CrA`, `CrB`, `PsA`, `TrA`) fail the lookahead, leaving `omi01 CMa` and `sig CMa` unconverted. Every instance in `atlas.js` (2 stars):",
    ),
    "I3": (
        "I3. `classify.multiplicity_status()` misclassifies single/non-binary `binarity` entries as `'binary'` (`derivation`)",
        "**Derivation pattern (`pipeline/classify.py:multiplicity_status()`, lines 74–77):** `none_found` checks only `no (?:evidence|indication|sign|detection|hint) ...|single star|not a binary|alone` before line 76 matches `binary|companion` anywhere in `value`. Phrases like `'single (free of the effects of binarity)'`, `'no visible companion'`, `'probably single star (IUE shows no B companion...)'`, `'no indications for a companion'`, `'not known to be a binary'`, and `'only marginal evidence of a binary system'` fall through to `'binary'`, whereas `'WN5+B1II'` lacks those keywords and returns `null`. Every instance in `atlas.js` (7 entries):",
    ),
    "I4a": (
        "I4a. Non-upper-limit quantities stored on thermal `not_detected` records (`extraction`)",
        "All thermal `status: 'not_detected'` records carrying non-temperature quantities with `limit != 'upper'` (chemical-model predictions, solar-scaled inputs, or diameter ratios):",
    ),
    "I4b": (
        "I4b. `isotopic_ratio` attached to denominator isotopologue instead of numerator species (`extraction`)",
        "All 8 records where an `isotopic_ratio` (`12CO/13CO`, `CO/C18O`, `28SiO/29SiO`, `28SiO/30SiO`) is stored on the rare-isotopologue record (`13CO`, `C18O`, `29SiO`, `30SiO`) instead of the numerator species (`pipeline/prompt.md` line 43):",
    ),
    "I4c": (
        "I4c. Duplicate `(kind, method)` quantity entries within a single record (`extraction`)",
        "All 3 records in `atlas.js` with multiple `quantities` sharing identical `(kind, method)` (`pipeline/prompt.md` line 45):",
    ),
    "I5a": (
        "I5a. `verify.py:value_tokens()` scientific-notation bug causing false `in_quote: false` flags (`derivation`)",
        "**Derivation pattern (`pipeline/verify.py:value_tokens()`):** For `m.ne±k` scientific notation (`'1.0e15'`, `'7.5e14'`, `'1e-4'`), `value_tokens()` strips the decimal point or formats `'10±k'`, producing tokens like `'1015'` or `'75'`/`'1014'` that fail against verbatim paper quotes written as `'1.0 × 10^15'`, `'7.5 (14)'`, or `'10^-4'`, setting `in_quote: false` despite `quote.verdict: 'exact'`. Every affected record-quantity entry in `atlas.js` ({n} entries):",
    ),
    "I5b": (
        "I5b. Unverified record or quantity quotes (`verdict == 'not_found'`) in `atlas.js` (`extraction`)",
        "Every record in `atlas.js` where `audit.quote.verdict == 'not_found'` or one or more `audit.values[].quote.verdict == 'not_found'` ({n} records):",
    ),
}

SCRIPTS_TABLE = [
    ("common.py", "Shared stdlib-only loaders for `site/data/atlas.js`, `extractions/*.json`, `pipeline/stars.json`, `pipeline/star_overrides.json`, and `corpus/papers.json`."),
    ("check_species.py", "Scans all 118 species in `atlas.js` and raw `extractions/*.json` `species` strings (including `skipped_species`) for synonyms, formula-order/charge duplicates, parenthetical isotope stripping, wrong `parent`/`isotopologue` flags, missing `mass`, and wrong `family`."),
    ("check_species_details.py", "Inspects every record and raw extraction entry behind each Category A species anomaly."),
    ("check_search_ghz.py", "Audits all 624 star-searches across 409 papers in `atlas.js` for empty `ghz`, bandwidths/resolutions/quantum numbers misread as frequencies, facility-vs-frequency domain contradictions, and point-vs-range anomalies."),
    ("check_search_ghz_deep.py", "Audits `lines_ghz()`, `letter_bands_ghz()`, comma/space/OCR range corruptions, and nominal radio window conversions across all `observations`."),
    ("check_records_searches.py", "Cross-checks all 1,861 records against linked `observations` for out-of-range pointers, stripped target pointers, `observations: []`, unused searches, `facility`/`telescopes` mismatches, and transitions outside `ghz`."),
    ("check_excluded_scope.py", "Scans all 409 included `paper_notes`/`eligibility.reason` texts, `star_overrides.json` `drop` rules, and all 93 excluded full-text papers (`EX-ISM`, `EX-PHOT`, `EX-TARGET`) for intentional scope omissions."),
    ("check_status_emission.py", "Checks same-`(paper, star, species)` multi-records, `status`-vs-`evidence.quote` contradictions, `maser` records carrying `quantities`, and `thermal` vs `maser` misclassifications on SiO/H2O/OH transitions."),
    ("check_stars.py", "Audits all 247 stars in `atlas.js` and `stars.json` for duplicate SIMBAD IDs, coordinate proximity (<30 arcsec), alias overlap, `names_seen` targets missing from `aliases`, ghost stars, class mismatches, and doubtful massive-star status."),
    ("check_stars_params_deep.py", "Cross-checks unresolved stars, `star_overrides.json`, intra-star parameter outliers, `telescopes()`, and `display_name()`."),
    ("check_star_classes_deep.py", "Tests `pipeline/classify.py` (`MK` regex, `classify_text()`, `star_class()`) against all extracted `spectral_type` values, `paper_notes`, and SIMBAD `otype` codes."),
    ("verify_category_f.py", "Verifies star classifications and doubtful-object descriptions directly against `corpus/text/<bibcode>.md`."),
    ("check_first_detections.py", "Audits all 142 `first_detection_claim: true` records against earlier and same-year `detected` records of the same `(star, species)` and non-`detected` statuses."),
    ("check_stellar_params.py", "Audits all 2,860+ `stellar_parameters` entries for wrong units, log-vs-linear scales, negative `expansion_velocity`, misattached parameters, and unnormalised `radius`/`age` `numeric` scales."),
    ("check_systematic_other.py", "Audits `telescopes()` false positives/gaps, Bayer `display_name()` bugs, `quantities` contract violations (`not_detected` non-upper values, denominator `isotopic_ratio`, duplicate `(kind, method)`), `verify.py` `value_tokens()` false failures, and `classify.multiplicity_status()` errors."),
    ("verify_abce.py", "Confirms suspected findings in Categories A, B, C, and E against `corpus/text/<bibcode>.md` with page numbers."),
    ("verify_dghi.py", "Confirms suspected findings in Categories D, G, H, and I against `corpus/text/<bibcode>.md` with page numbers."),
    ("verify_remaining_quotes.py", "Targeted paper-text lookups for remaining quote and table verifications across Categories B, C, E, F, G, and H."),
    ("quote_helper.py", "Extracts verbatim `<= 300`-character quotes with page numbers from `corpus/text/<bibcode>.md` and enforces finding schema invariants."),
    ("build_findings_abc.py", "Programmatically constructs all Category A, B, and C finding objects from `atlas.js`, `extractions/*.json`, and `corpus/text/*.md`."),
    ("build_findings_def.py", "Programmatically constructs all Category D, E, and F finding objects from `atlas.js`, `extractions/*.json`, `stars.json`, `star_overrides.json`, and `corpus/text/*.md`."),
    ("build_findings_ghi.py", "Programmatically constructs all Category G, H, and I finding objects from `atlas.js`, `extractions/*.json`, and `corpus/text/*.md`."),
    ("generate_report.py", "Runs all category builders, validates every finding, and writes `report/findings.jsonl` and `report/consistency-report.md`."),
    ("validate_deliverables.py", "Validates `report/findings.jsonl` and `report/consistency-report.md` against every schema, count, seed-item, and quote-length rule in `report/prompt.md`."),
]


def esc_md(val) -> str:
    if val is None:
        return "—"
    s = val if isinstance(val, str) else json.dumps(val, ensure_ascii=False)
    return s.replace("|", "\\|").replace("\n", " ").strip()


def fmt_star_md(star_val: str | None, stars_by_id: dict[str, dict]) -> str:
    if not star_val:
        return "—"
    if star_val in stars_by_id:
        return f"`{star_val}` ({esc_md(stars_by_id[star_val]['name'])})"
    return f"— ({esc_md(star_val)})"


def fmt_rec_or_search_md(f: dict) -> str:
    parts = []
    if f["record_id"] is not None:
        parts.append(f"rec `{f['record_id']}`")
    if f["search_index"] is not None:
        parts.append(f"search `{f['search_index']}`")
    return " / ".join(parts) if parts else "—"


def main():
    atlas = load_atlas()
    exts = load_extractions()
    stars_by_id = {s["id"]: s for s in atlas["stars"]}
    valid_rec_ids = {r["id"] for r in atlas["records"]}

    all_findings: list[dict] = []
    for builder in (
        build_category_a,
        build_category_b,
        build_category_c,
        build_category_d,
        build_category_e,
        build_category_f,
        build_category_g,
        build_category_h,
        build_category_i,
    ):
        all_findings.extend(builder(atlas, exts))

    # Validate every finding object before writing
    for idx, f in enumerate(all_findings):
        if f["record_id"] is not None:
            assert f["record_id"] in valid_rec_ids, f"Invalid record_id at #{idx}: {f['record_id']}"
        if f["search_index"] is not None:
            assert isinstance(f["search_index"], int) and f["search_index"] >= 0, f"Invalid search_index at #{idx}: {f['search_index']}"

    # 1. Write report/findings.jsonl
    with JSONL_OUT.open("w", encoding="utf-8") as fh:
        for f in all_findings:
            row = {k: f[k] for k in JSONL_KEYS}
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    # 2. Build report/consistency-report.md
    md: list[str] = []
    md.append("# CSE Atlas Database Consistency Audit Report\n")
    md.append(
        "Comprehensive internal consistency audit of the **CSE Atlas** (`site/data/atlas.js`: "
        f"{len(atlas['stars'])} stars, {len(atlas['species'])} species, {len(atlas['papers'])} included papers, "
        f"{len(atlas['records'])} molecular records; `extractions/*.json`: {len(exts)} full-text extractions, "
        "409 included and 93 excluded), cross-checked against pipeline code (`pipeline/build_site.py`, "
        "`pipeline/promote.py`, `pipeline/classify.py`, `pipeline/verify.py`) and primary paper texts "
        "(`corpus/text/<bibcode>.md`). Every row in the category tables below corresponds 1-to-1 to an entry in `report/findings.jsonl`.\n"
    )

    # Summary Table
    md.append("## 1. Summary of Findings\n")
    md.append(
        "| Category | Findings | Confirmed in Paper Text | Severity (`high` / `medium` / `low`) | Layer (`extraction` / `derivation` / `scope`) |"
    )
    md.append("| :--- | ---: | ---: | :---: | :---: |")

    tot_n = len(all_findings)
    tot_conf = sum(1 for f in all_findings if f["_confirmed_in_paper"])
    tot_sev = Counter(f["severity"] for f in all_findings)
    tot_lay = Counter(f["layer"] for f in all_findings)

    for cat in ("A", "B", "C", "D", "E", "F", "G", "H", "I"):
        cf = [f for f in all_findings if f["category"] == cat]
        n = len(cf)
        c_pap = sum(1 for f in cf if f["_confirmed_in_paper"])
        sev = Counter(f["severity"] for f in cf)
        lay = Counter(f["layer"] for f in cf)
        md.append(
            f"| **{CAT_TITLES[cat]}** | {n} | {c_pap} | "
            f"{sev['high']} / {sev['medium']} / {sev['low']} | "
            f"{lay['extraction']} / {lay['derivation']} / {lay['scope']} |"
        )

    md.append(
        f"| **Total** | **{tot_n}** | **{tot_conf}** | "
        f"**{tot_sev['high']} / {tot_sev['medium']} / {tot_sev['low']}** | "
        f"**{tot_lay['extraction']} / {tot_lay['derivation']} / {tot_lay['scope']}** |\n"
    )
    md.append(
        "> **Notes on severity and scope:** `high` changes what the atlas says about a star's molecular inventory, "
        "star identity/membership, or where it was searched; `medium` indicates a wrong derived field, status/emission "
        "metadata, parameter unit/scale, or unlinked search; `low` is cosmetic or minor bookkeeping. Category D (`scope`) "
        "and doubtful-star scope items in Category F5 are neutral author-level scope decisions rather than pipeline bugs.\n"
    )

    # Category Sections A–I
    for cat in ("A", "B", "C", "D", "E", "F", "G", "H", "I"):
        cf = [f for f in all_findings if f["category"] == cat]
        md.append(f"## {CAT_TITLES[cat]} ({len(cf)} findings)\n")

        # Sort subcategories naturally (A1..A7, B1..B6, etc.)
        subcats_seen = sorted({f["_subcat"] for f in cf})

        for sc in subcats_seen:
            sf = [f for f in cf if f["_subcat"] == sc]
            title, desc_tmpl = SUBCAT_INFO[sc]
            desc = desc_tmpl.replace("{n}", str(len(sf)))
            md.append(f"### {title} ({len(sf)})\n")
            md.append(f"{desc}\n")
            md.append(
                "| Bibcode | Star (id / name) | Record / Search | Severity / Layer | Field & Current Value | Why Inconsistent | Evidence | Confidence | Suggested Fix |"
            )
            md.append("| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |")
            for f in sf:
                fval = f"`{esc_md(f['field'])}` = `{esc_md(f['value'])}`"
                md.append(
                    f"| `{esc_md(f['bibcode'])}` "
                    f"| {fmt_star_md(f['star'], stars_by_id)} "
                    f"| {fmt_rec_or_search_md(f)} "
                    f"| `{f['severity']}` / `{f['layer']}` "
                    f"| {fval} "
                    f"| {esc_md(f['problem'])} "
                    f"| {esc_md(f['evidence'])} "
                    f"| `{f['confidence']}` "
                    f"| {esc_md(f['fix'])} |"
                )
            md.append("")

    # Scripts section at the end of the report
    md.append("## Scripts Run (`report/scripts/`)\n")
    md.append("| Script | What It Checks |")
    md.append("| :--- | :--- |")
    for sname, sdesc in SCRIPTS_TABLE:
        md.append(f"| `report/scripts/{sname}` | {esc_md(sdesc)} |")
    md.append("")

    MD_OUT.write_text("\n".join(md), encoding="utf-8")
    print(f"Wrote {tot_n} findings ({tot_conf} confirmed in paper text) -> {JSONL_OUT} and {MD_OUT}")
    for cat in ("A", "B", "C", "D", "E", "F", "G", "H", "I"):
        cf = [f for f in all_findings if f["category"] == cat]
        print(f"  {cat}: {len(cf)} findings (paper-confirmed={sum(1 for x in cf if x['_confirmed_in_paper'])})")


if __name__ == "__main__":
    main()
