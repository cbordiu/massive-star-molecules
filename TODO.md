# TODO

Open work, as of 2026-11-06. The long-term plan is in README "Roadmap".

## Discovery, by year

- [ ] **1975–1980** (extracted 2026-11-06, 38 of 39 papers): 1980AcASn..21..211Z (OH 1612 MHz
  maser in NML Cyg) has no PDF from ADS or the publisher; add one to `corpus/pdf/` by hand, then
  `extract.py --year 1980 --only 1980AcASn..21..211Z`.
- [ ] **2000–2026** (extracted 2026-11-06/07): 37 papers have no PDF (no arXiv version, publisher
  download refused; `extractions/failed/`). Add them to `corpus/pdf/` and re-run their years.
- [ ] **2009:** finish the human check (20/27 rows), then extract.
- [ ] **2024:** extract the two maser papers (2024A&A...688A.143M, 2024AJ....168...53Y).
- [ ] **2017:** human check (25 rows), then extract.
- [ ] **2016:** human check (22 rows), then extract.
- [ ] **2012–2015:** run screener B (stopped on the Codex usage limit), commit, then human check.
- [ ] **Phase 2:** recover the prototype papers whose abstracts name no stellar class
  (`corpus/recall_causes.json`).

## Data quality and site

Tracked as GitHub issues: #6 (NML Cyg isotopologues), #7 (AG Car isotopic ratios),
#8 (IRAS 18576+0341 N2H+), #9 (disagreements between papers), #10 (contested detections),
#11 (known-answer set).

- [ ] **1994AJ....107..747G:** the targets carry Greek letters garbled by the PDF text layer:
  `o 1 CMa`, `ePeg`, `rj Per`, `A Vel`, `<rCMa` (probably ο¹ CMa, ε Peg, η Per, λ Vel, σ CMa;
  check against the paper). Give each a `simbad_query` in `pipeline/star_overrides.json` before
  `promote.py` runs, or it makes unresolved stars with ids from the garbled names.
- [ ] **Star names from 1975–1980** (promote, 2026-11-06; CDS Sesame was timing out):
  1975ApJ...197L..69J writes `NML Cygni` (also "NML Cygnus"), which made a second star
  `nml-cygni` beside `nml-cyg`; 1978AJ.....83...32D's `OH 31.1 - 0.2`, `OH 32.8 - 0.3`,
  `OH 43.8 - 0.1` (H2O detections) did not resolve, and may be out of scope (the paper says
  OH 43.8-0.1 is "if stellar"; it may be an H II region). Decide each, then add a
  `simbad_query` override or drop the star, and re-run `promote.py`.
- [ ] **Star names from 2000–2026** (promote, 2026-11-07): 2018ApJ...869..157C writes `αOri`
  (id `ori`) and 2022MNRAS.517...47A writes `𝜂 Car` with a mathematical-italic eta (id `car`);
  they need `simbad_query` overrides (α Ori, η Car).
- [ ] **Stars looked up while CDS Sesame was down (2026-10-27):** 24 stars in
  `pipeline/stars.json` carry `"sesame": "vizier.cfa.harvard.edu"` (resolved on, or not found
  on, the CfA mirror, which may lag CDS). Once CDS answers, re-resolve them: drop them from
  `stars.json` and re-run `promote.py`, or check each by hand. Known problems among them: `A Vel`
  resolved to `* a Vel`, not λ Vel (the garbled names above); `WOHG64` is a second star beside
  `woh-g-64`; `GL 2103`, `GL 2139`, `GL 2999`, `He 3-1359`, `Hen S12`, `S18`, `M31-2014-DS1`,
  `HD 269599s`, `HD 269858f` need a `simbad_query` override or a CDS check.
- [ ] **1994AJ....107..747G: check on the scan.** (a) Done 2026-10-29: λ Vel and η Per are
  now tentative (`docs/ocr-audit-2026-10-29/`). (b) Spectral types were mapped from a garbled
  Table 1 by list order; η Per and λ Vel cite "simbad". (c) α Ori: the detection quote and the
  band range (n = 0–9). Quotes change through `amend.py`.
- [x] **Independent audit of the OCR'd papers** (status review, eleventh decision): done
  2026-10-29 for all 22 included scans, atlas OCR and publisher OCR (`docs/ocr-audit-2026-10-29/`).
  Open questions from it are listed there: ranges over a whole sample attached to each star, the
  NGC 2359 clouds, and limits on undetected lines in maser records.
- [ ] **Independent audit of the 1975–1980 OCR'd scans** (OCR'd 2026-11-06 with
  `--continue-on-soft-render-error`; Ghostscript and poppler renders of page 1 match): the
  included ones, 1977A&A....54..593B, 1978ApJ...220L.113D, 1980AJ.....85..724M, checked on the
  scan as in `docs/ocr-audit-2026-10-29/`; the two excluded, 1975A&A....40..233B (theory) and
  1976PASA....3...55K (target), only for their eligibility decision.

## Later

- [ ] Phase 2 (`docs/protocol.md`): name queries for every discovered star (reference lists dropped,
  protocol v10, 2026-11-14). Q2 is set (query version 5, protocol v9: name rule, maser terms; probe of 2026-11-04:
  533 new hits, no year limit). Open: the year range of Q2, the Q2 runner in `search.py` (names and their
  hit counts recorded per star), and the 1966–1974 searches (uncommitted, outside phase 1's stop year).
- [ ] **Review the red supergiant candidates** (type `Red supergiant candidate` in
  `pipeline/star_overrides.json`, set 2026-10-28/29): the papers call them red supergiants
  (or candidates), SIMBAD lists AGB or Mira stars. GL 2103 = V5102 Sgr and GL 2999 = AS 501
  (1984A&A...138..194U), GM103 = IRAS F00486-7308 (2010AJ....139.1553V), and the Mercer
  cluster stars Mc8-03, Mc8-05, Mc13-5 = IRC +00389 and Mc13-6 (2010PASJ...62..391D). Eight more
  were added on 2026-11-23 from stars their own papers hedge on (docs/star-classes-2026-11-23.md):
  MFD2010 6, 2MASS J18452254-0322261, St2-15, St2-26, IRAS 05346-6949, IRAS 04530-6916,
  IRAS 05216-6753 (HD 269404) and TW Peg. Check
  each against later work (luminosity, distance, cluster membership); a star shown to be an
  AGB star can be dropped from the atlas with a `drop` override, its reason recorded in `docs/`.
