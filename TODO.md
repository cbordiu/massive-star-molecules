# TODO

Open work, as of 2026-10-03. The long-term plan is in README "Roadmap".

## Discovery, by year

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
- [ ] **Stars looked up while CDS Sesame was down (2026-10-27):** 24 stars in
  `pipeline/stars.json` carry `"sesame": "vizier.cfa.harvard.edu"` (resolved on, or not found
  on, the CfA mirror, which may lag CDS). Once CDS answers, re-resolve them: drop them from
  `stars.json` and re-run `promote.py`, or check each by hand. Known problems among them: `A Vel`
  resolved to `* a Vel`, not λ Vel (the garbled names above); `WOHG64` is a second star beside
  `woh-g-64`; `GL 2103`, `GL 2139`, `GL 2999`, `He 3-1359`, `Hen S12`, `S18`, `M31-2014-DS1`,
  `HD 269599s`, `HD 269858f` need a `simbad_query` override or a CDS check.
- [ ] **1994AJ....107..747G: check on the scan.** (a) The five non-detections rest on one
  sentence (p. 4, "none of the program stars shows unam[biguous]…"), but p. 4 also says
  "…Vel and tj Per) there is no strong evidence for the consistency between bands seen in
  a Ori": λ Vel and η Per may be tentative or inconclusive, not undetected. (b) Spectral
  types were mapped from a garbled Table 1 by list order; η Per and λ Vel cite "simbad".
  (c) α Ori: the detection quote and the band range (n = 0–9). Quotes change through
  `amend.py`.
- [ ] **Independent audit of the papers OCR'd by the atlas** (`scan_ocr_local`, status review,
  eleventh decision). Their quotes were checked only against our Tesseract text, which misreads
  subscripts, superscripts and Greek letters (C2 read as "C,", H2 as "H,", α as "a"). For every
  included record, check species, transitions, star names and values on the scan, by someone
  other than the extraction: 1976A&A....50..153G, 1979AJ.....84.1200C, 1983A&A...117..127G,
  1984A&A...138..194U, 1984A&A...140...24L, 1986Ap&SS.121..357L, 1986JRASC..80..268U,
  1989Ap&SS.157....3E, 1994A&A...285..247B, 1994ApJ...428..329C, 1995Ap&SS.224..271S,
  1995ApJ...448..416M, 1995ApJ...448..426S, 1995ApJ...450L..67M, 1996ApJ...470..597M,
  1997Ap&SS.251...55R, 1998Ap&SS.255..293T, 1998IrAJ...25....7R, 1998IrAJ...25...43N.

## Later

- [ ] Phase 2 (`docs/protocol.md`): name queries for every discovered star and reference lists of
  included papers, once discovery reaches 2006.
- [ ] **Review the red supergiant candidates** (type `Red supergiant candidate` in
  `pipeline/star_overrides.json`, set 2026-10-28/29): the papers call them red supergiants
  (or candidates), SIMBAD lists AGB or Mira stars. GL 2103 = V5102 Sgr and GL 2999 = AS 501
  (1984A&A...138..194U), GM103 = IRAS F00486-7308 (2010AJ....139.1553V), and the Mercer
  cluster stars Mc8-03, Mc8-05, Mc13-5 = IRC +00389 and Mc13-6 (2010PASJ...62..391D). Check
  each against later work (luminosity, distance, cluster membership); a star shown to be an
  AGB star can be dropped from the atlas, with the decision and its reason recorded in `docs/`.
