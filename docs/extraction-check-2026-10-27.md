# Extraction check by hand, 2026-10-27

A spot check of the atlas extractions against the papers, by the user. It measures
how often a record is **wrong** (precision) and how often the paper holds something
the extraction **left out** (recall). Only the user fills in verdicts.

## Sample

Drawn at random (`random.Random("extraction-check-2026-10-27")`, `sample` over the
sorted bibcodes): 8 of the 202 included papers and 2 of the 38 excluded ones in
`extractions/`. Papers already checked by hand elsewhere were left out of the
frame: the known-answer set (`extractions/bench/known_answers.json`, 4 papers) and
the OCR audit in `TODO.md` (19 papers). The sample has no paper before 2000; the
OCR audit covers the scans. In total: 27 records, 27 quantities, 10 searches.

## How to check a paper

1. **Blind first.** Before opening the extraction, read the paper and write down
   the targets and every molecule searched for, with its status (detected /
   tentative / not detected) and emission (thermal / maser). Write it under
   "Blind list". This keeps the recall check from being anchored on what the
   model found.
2. **Compare.** Then go through the extraction's records (table below, full
   detail in the JSON), the searches and the paper-level items.
3. **Mark each item** with one verdict:
   - `ok`: right as recorded.
   - `wrong`: would mislead a reader of the atlas (wrong species, target,
     status, value, unit or column; a quote that does not support the claim).
   - `imprecise`: right but incomplete or loosely worded (missing error,
     vague method, transition not named).
   - `missing`: in the paper, not in the extraction (one row per item, in
     "Missing records").

## Checklist

**Paper**
- [ ] Eligibility: does the decision follow the inclusion criteria
      (`docs/protocol.md`)? Does the quote support it? For the two excluded
      papers, this is the only check: is there really no molecular observation
      of an evolved massive star in them?
- [ ] Targets: every star with molecular data listed, names as written; each
      resolved to the right star (`→ id`; check the id on the site or in
      `pipeline/stars.json`).
- [ ] Searches (`observations`): one per observational setup; facility,
      spectral coverage, sensitivity and beam as in the paper.
- [ ] Missing records: compare with your blind list. One record per species
      per target; non-detections and tentative detections count.
- [ ] Stellar parameters: spot check distance, spectral type, mass-loss rate
      and expansion velocity. Is the value the paper's, and is the adopted
      source (`this_paper` / cited paper) right?

**Each record**
- [ ] Species: right molecule and isotopologue (¹³CO is not CO; SiO is not
      ²⁹SiO); a radical or ion as in the paper.
- [ ] Target: the right star (multi-target papers mix them up).
- [ ] Status: `detected` / `tentative` / `not_detected` matches the paper's
      own wording, not a stronger or weaker one.
- [ ] Emission: `thermal`, `maser` or `thermal_and_maser`. Maser records
      carry no quantities.
- [ ] Transitions: listed when the paper names them.
- [ ] Evidence quote: says what the record claims (detection of that species
      toward that star), not just a sentence that mentions it.
- [ ] Headline quantities (only the paper's summary value or a min–max range):
  - [ ] the value is the paper's, from the right row **and column** (the
        audit only checks that the number appears in the quote);
  - [ ] unit, error and limit (upper / lower / range) are right;
  - [ ] for a range, both ends are right, each with its own quote;
  - [ ] the method (LTE, RADEX, rotational diagram, model) is the paper's;
  - [ ] the kind is right (`other` only when nothing else fits).
- [ ] Searches linked: the record points to the observations it came from.
- [ ] First-detection claim: set only when the paper claims one.

## After the check

- Wrong quotes: fix through `pipeline/amend.py` (it keeps the original and logs
  the change). Wrong star ids: `pipeline/star_overrides.json` with a reason.
  Missing records, or errors in many records of one paper: list the paper for a
  re-extraction.
- Summary: counts of ok / wrong / imprecise over the records, and missing
  records over (records + missing). With 27 records, zero `wrong` still allows
  an error rate up to about 11% (95%, rule of three: 3/27). So a clean sample
  says "rare", not "none". Errors that cluster (one paper, one kind of table,
  one quantity kind) are more useful than the rate.
- Record the result, dated, in `docs/` and as a line in README "Status". The
  status review recommends a per-value review status (unreviewed / checked /
  corrected) for the site; that is a contract change, decided separately.

## Papers

### 2006A&A...456..549D

*Probing the mass-loss history of AGB and red supergiant stars from CO rotational line profiles. I. Theoretical model - Mass-loss history unravelled in VY CMa*  
https://ui.adsabs.harvard.edu/abs/2006A%26A...456..549D  
Extraction: `extractions/2006A&A...456..549D.json` (claude-opus-5-5)

- Decision: **include** (IN). Quote: "To illustrate the diagnostic strength of the rotational CO profiles, we now apply our code to model the observed CO rotational line transitions emitted in the CSE around VY CMa."
- Targets: VY CMa → `vy-cma`
- Searches: 2; stellar parameters: 21

Blind list (before opening the extraction): 


| # | Target | Species | Status | Emission | Quantities | Verdict | Note |
|---|---|---|---|---|---|---|---|
| 0 | VY CMa | CO | detected | thermal | other 5.1e-5 M_sun yr-1 (mean gas mass-loss rate over the full envelope); kinetic_temperature >100 K; other 3.3e-5 M_sun yr-1 (gas mass-loss rate, constant mass-loss best fit) |  |  |

| Paper-level | Verdict | Note |
|---|---|---|
| Eligibility |  |  |
| Targets and star ids |  |  |
| Searches (coverage, sensitivity, beam) |  |  |
| Missing records |  |  |
| Stellar parameters (spot check) |  |  |

### 2007ApJ...656.1109M

*The Molecular Envelope around the Red Supergiant VY CMa*  
https://ui.adsabs.harvard.edu/abs/2007ApJ...656.1109M  
Extraction: `extractions/2007ApJ...656.1109M.json` (claude-opus-5-5)

- Decision: **include** (IN). Quote: "The high angular resolution (< 2′′ ) allows us to derive the structure of the envelope as observed in the 1.3 mm continuum, 12CO(2-1), 13CO(2-1) and SO(65-54) lines emission."
- Targets: VY CMa → `vy-cma`
- Searches: 1; stellar parameters: 16

Blind list (before opening the extraction): 


| # | Target | Species | Status | Emission | Quantities | Verdict | Note |
|---|---|---|---|---|---|---|---|
| 0 | VY CMa | 12CO | detected | thermal | abundance 3e-4 [CO]/[H2]; mass 0.15 M_sun (total molecular gas mass in envelope); other 6.4e-5 mass-loss rate M_sun/yr in inner slowly expanding envelope (~100 yr ago); kinetic_temperature 500 K (at 2.25e15 cm; T(r) ∝ r^-0.7); other 4.5e-5 mass-loss rate M_sun/yr at 1e16 cm, varying as (1e16 cm/r)^0.5 in slowly expanding envelope |  |  |
| 1 | VY CMa | 13CO | detected | thermal | isotopic_ratio 60 12C/13C; kinetic_temperature 500 K (at 2.25e15 cm; T(r) ∝ r^-0.7) |  |  |
| 2 | VY CMa | SO | detected | thermal | column_density 1e16 cm-2; abundance 1e-6 relative to H2; excitation_temperature 40 K |  |  |

| Paper-level | Verdict | Note |
|---|---|---|
| Eligibility |  |  |
| Targets and star ids |  |  |
| Searches (coverage, sensitivity, beam) |  |  |
| Missing records |  |  |
| Stellar parameters (spot check) |  |  |

### 2010A&A...511A..51C

*VLTI/AMBER spectro-interferometric imaging of VX Sagittarii's inhomogenous outer atmosphere*  
https://ui.adsabs.harvard.edu/abs/2010A%26A...511A..51C  
Extraction: `extractions/2010A&A...511A..51C.json` (claude-opus-5-5)

- Decision: **include** (IN). Quote: "We conclude that H2O molecules strongly affect the visibility, and thus this molecule seems to be a dominant absorber in the molecular layers."
- Targets: VX Sgr → `vx-sgr`
- Searches: 1; stellar parameters: 13

Blind list (before opening the extraction): 


| # | Target | Species | Status | Emission | Quantities | Verdict | Note |
|---|---|---|---|---|---|---|---|
| 0 | VX Sgr | H2O | detected | thermal | – |  |  |

| Paper-level | Verdict | Note |
|---|---|---|
| Eligibility |  |  |
| Targets and star ids |  |  |
| Searches (coverage, sensitivity, beam) |  |  |
| Missing records |  |  |
| Stellar parameters (spot check) |  |  |

### 2010AJ....139.1553V

*A Spitzer Space Telescope Far-infrared Spectral Atlas of Compact Sources in the Magellanic Clouds. II. The Small Magellanic Cloud*  
https://ui.adsabs.harvard.edu/abs/2010AJ....139.1553V  
Extraction: `extractions/2010AJ....139.1553V.json` (claude-opus-5-5)

- Decision: **include** (IN). Quote: "Then, it was suggested that it may be due to a blend of the cluster of relatively strong transitions of water vapour and OH emission lines around that wavelength (cf. Lerate et al. 2006). The detectio"
- Targets: GM103 → `gm103`
- Searches: 1; stellar parameters: 4

Blind list (before opening the extraction): 


| # | Target | Species | Status | Emission | Quantities | Verdict | Note |
|---|---|---|---|---|---|---|---|
| 0 | GM103 | H2O | tentative | thermal | – |  |  |
| 1 | GM103 | OH | tentative | thermal | – |  |  |

| Paper-level | Verdict | Note |
|---|---|---|
| Eligibility |  |  |
| Targets and star ids |  |  |
| Searches (coverage, sensitivity, beam) |  |  |
| Missing records |  |  |
| Stellar parameters (spot check) |  |  |

### 2014A&A...572A..17M

*Properties of the CO and H<SUB>2</SUB>O MOLsphere of the red supergiant Betelgeuse from VLTI/AMBER observations*  
https://ui.adsabs.harvard.edu/abs/2014A%26A...572A..17M  
Extraction: `extractions/2014A&A...572A..17M.json` (claude-opus-5-5)

- Decision: **include** (IN). Quote: "Our observations in the absorption lines are well reproduced by a molecular layer at 1.2 stellar radii containing both CO and H2O."
- Targets: Betelgeuse → `alf-ori`
- Searches: 2; stellar parameters: 11

Blind list (before opening the extraction): 


| # | Target | Species | Status | Emission | Quantities | Verdict | Note |
|---|---|---|---|---|---|---|---|
| 0 | Betelgeuse | CO | detected | thermal | column_density 3.01e21 cm-2; excitation_temperature 2300 K; mass 5.1e-6 M_sun |  |  |
| 1 | Betelgeuse | H2O | detected | thermal | column_density 3.28e20 cm-2; excitation_temperature 2300 K; mass 3.6e-7 M_sun |  |  |

| Paper-level | Verdict | Note |
|---|---|---|
| Eligibility |  |  |
| Targets and star ids |  |  |
| Searches (coverage, sensitivity, beam) |  |  |
| Missing records |  |  |
| Stellar parameters (spot check) |  |  |

### 2023A&A...669A..56Q

*History of two mass loss processes in VY CMa. Fast outflows carving older ejecta*  
https://ui.adsabs.harvard.edu/abs/2023A%26A...669A..56Q  
Extraction: `extractions/2023A&A...669A..56Q.json` (claude-opus-5-5)

- Decision: **include** (IN). Quote: "216.20 - 235.45 GHz which covers molecular lines from species such as NaCl, H2S, H2O, SiO, SiS, 13 CO, and PN, among others (Table 1)"
- Targets: VYCMa → `vy-cma`
- Searches: 1; stellar parameters: 9

Blind list (before opening the extraction): 


| # | Target | Species | Status | Emission | Quantities | Verdict | Note |
|---|---|---|---|---|---|---|---|
| 0 | VYCMa | NaCl | detected | thermal | – |  |  |
| 1 | VYCMa | Na37Cl | detected | thermal | – |  |  |
| 2 | VYCMa | H2S | detected | thermal | – |  |  |
| 3 | VYCMa | SiO | detected | thermal | – |  |  |
| 4 | VYCMa | SiS | detected | thermal | – |  |  |
| 5 | VYCMa | Si33S | detected | thermal | – |  |  |
| 6 | VYCMa | SO | detected | thermal | – |  |  |
| 7 | VYCMa | SO2 | detected | thermal | – |  |  |
| 8 | VYCMa | 13CO | detected | thermal | – |  |  |
| 9 | VYCMa | AlOH | detected | thermal | – |  |  |
| 10 | VYCMa | TiO2 | detected | thermal | – |  |  |
| 11 | VYCMa | AlCl | detected | thermal | – |  |  |
| 12 | VYCMa | PN | detected | thermal | – |  |  |
| 13 | VYCMa | H2O | detected | maser | – |  |  |

| Paper-level | Verdict | Note |
|---|---|---|
| Eligibility |  |  |
| Targets and star ids |  |  |
| Searches (coverage, sensitivity, beam) |  |  |
| Missing records |  |  |
| Stellar parameters (spot check) |  |  |

### 2024ApJ...974..113A

*CHARA Near-infrared Imaging of the Yellow Hypergiant Star ρ Cassiopeiae: Convection Cells and Circumstellar Envelope*  
https://ui.adsabs.harvard.edu/abs/2024ApJ...974..113A  
Extraction: `extractions/2024ApJ...974..113A.json` (claude-opus-5-5)

- Decision: **include** (IN). Quote: "We measured the diameter of the molecular features of the CO first-overtone bands, and it is 2.91±0.19 mas. The extended structure observed above the photosphere (with a diameter of 2.08 +0.01 -0.02 m"
- Targets: ρ Cas → `rho-cas`
- Searches: 1; stellar parameters: 20

Blind list (before opening the extraction): 


| # | Target | Species | Status | Emission | Quantities | Verdict | Note |
|---|---|---|---|---|---|---|---|
| 0 | ρ Cas | CO | detected | thermal | other 2.91 mas (angular diameter of the CO-emitting circumstellar envelope) |  |  |

| Paper-level | Verdict | Note |
|---|---|---|
| Eligibility |  |  |
| Targets and star ids |  |  |
| Searches (coverage, sensitivity, beam) |  |  |
| Missing records |  |  |
| Stellar parameters (spot check) |  |  |

### 2026ApJ..1000L..49A

*High-resolution Near-Infrared Spectroscopy of the B[e] Supergiant LHA 115-S 18: Discovery of Hot Water Vapor Emission*  
https://ui.adsabs.harvard.edu/abs/2026ApJ..1000L..49A  
Extraction: `extractions/2026ApJ..1000L..49A.json` (claude-opus-5-5)

- Decision: **include** (IN). Quote: "In this work, we report the first detection of hot water vapor in the circumstellar disk of the SMC supergiant LHA 115-S 18."
- Targets: LHA 115-S 18 → `lha-115-s-18`
- Searches: 1; stellar parameters: 7

Blind list (before opening the extraction): 


| # | Target | Species | Status | Emission | Quantities | Verdict | Note |
|---|---|---|---|---|---|---|---|
| 0 | LHA 115-S 18 | 12CO | detected | thermal | excitation_temperature 2000 K; column_density 0.2e21 cm-2; isotopic_ratio 5 12CO/13CO |  |  |
| 1 | LHA 115-S 18 | 13CO | detected | thermal | excitation_temperature 2000 K |  |  |
| 2 | LHA 115-S 18 | H2O | detected | thermal | excitation_temperature 1800 K; column_density 5e21 cm-2; abundance_ratio 25 N(H2O)/N(CO), relative to CO (≈) |  |  |

| Paper-level | Verdict | Note |
|---|---|---|
| Eligibility |  |  |
| Targets and star ids |  |  |
| Searches (coverage, sensitivity, beam) |  |  |
| Missing records |  |  |
| Stellar parameters (spot check) |  |  |

### 2006AJ....132.1890B

https://ui.adsabs.harvard.edu/abs/2006AJ....132.1890B  
Extraction: `extractions/2006AJ....132.1890B.json` (claude-opus-5-5)

- Decision: **exclude** (EX-NOMOL). Quote: "The IR luminosities of the C-rich stars are 5×103 - 2×104 L⊙, so we identify all 16 C-rich stars as AGB stars."

| Paper-level | Verdict | Note |
|---|---|---|
| Exclusion correct |  |  |

### 2014A&A...562A..93C

https://ui.adsabs.harvard.edu/abs/2014A%26A...562A..93C  
Extraction: `extractions/2014A&A...562A..93C.json` (claude-opus-5-5)

- Decision: **exclude** (EX-NOMOL). Quote: "The midinfrared spectrum is dominated by the central star and mostly shows forbidden lines of [FeII], with an underlying continuum that decreases with wavelength up to ∼15 µm and then inverts its slop"

| Paper-level | Verdict | Note |
|---|---|---|
| Exclusion correct |  |  |
