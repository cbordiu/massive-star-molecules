# TODO

Open work, as of 2026-10-02. The long-term plan is in README "Roadmap".

## Discovery, by year

- [ ] **2023ApJS..265...10Y** (VX Sgr H2O and SiO maser monitoring): no full
  text. No arXiv version; the publisher refused the automated download. Get the
  PDF from https://doi.org/10.3847/1538-4365/acac8c, save it as
  `corpus/pdf/2023ApJS..265...10Y.pdf`, then `make extract-year Y=2023`
  (only that paper, ~$1).
- [ ] **2024 human check, rows 20–22** (added for protocol v5): maser papers
  2024A&A...688A.143M and 2024AJ....168...53Y (the earlier "agree" is asked
  again), and a sample top-up, 2024MNRAS.528L..38D. Then
  `make extract-year Y=2024`.
- [ ] **2025 human check, rows 19–20** (added for protocol v5): maser papers
  2025PASJ...77..459S and 2025PASJ...77..733T (split: B says EX-TARGET). Then
  `make extract-year Y=2025`.
- [ ] **2017–2020:** screener B (`make year Y=<year>`, ~11k Codex tokens per
  abstract), the human check, then extraction (~$1 per paper).

## Data quality

- [ ] **F01–F15** (RSGC1, 2024A&A...681A..17D) have their class from the paper
  (issue #4) but are still not resolved in SIMBAD, so they have no coordinates;
  add `simbad_query` overrides "[FMR2006] N" (Figer et al. 2006 numbering), then
  re-run `promote.py`. **F15 is probably the same star as [FMR2006] 15**, now a
  separate entry (from 2023Galax..11...76K): the overrides would merge them.
  The two papers class it differently (post-RSG vs YHG); decide which class the
  merged star shows.
- [ ] **2021ApJ...920L..38S** (NML Cyg, 1 mm survey): review the
  isotopologues. The paper reports 13C, 29Si and 30Si isotopologues of CO,
  HCN, SiO and SiS, but the extraction (re-run 2026-10-02) has no isotopologue
  record; the interrupted first run had only 13CO and H13CN, from one general
  sentence. Decide whether such lists should give records (a prompt change is a
  contract change) or add them by re-run.
- [ ] **2021MNRAS.500.5500B** (AG Car): the two "isotopic ratios" are wrong.
  R12/13 = 25 ± 4 is a CO/13CO J=2-1 line-intensity ratio, not 12C/13C; the
  ≈ 30 from N(CO)/N(13CO) is the isotopic ratio, but is shown as exact. Both
  sit on the 13CO record, not CO (the numerator), and the completeness pass
  added the second quantity of a kind the record already had. Proposed: the
  prompt says line ratios are not `isotopic_ratio` (contract change), the
  completeness merge in `extract.py` refuses a duplicate kind, then re-run.
- [ ] **2023A&A...678A..55R** (IRAS 18576+0341): N2H+ has two records from the
  same paper, one detected and one not detected. Check whether these are two
  regions or an extraction error (one record per species per target).
- [ ] **Disagreements between papers**: nothing compares papers, and the
  overview pages (molecule cards, Compare matrix, star summaries) show the best
  status per star and species, so "detected" hides a non-detection elsewhere.
  Add a deterministic check in `build_site.py` (no model) that flags every
  star-species pair whose papers disagree, and show it with each paper's
  search (band, sensitivity, beam) instead of resolving it. Cases on
  2026-10-02: NML Cyg Si18O (detected 2022AJ....164..230S, not detected
  2022MNRAS.510..383A) and C18O (not detected 2022MNRAS.510..383A, detected
  2025A&A...698A.179D).
- [ ] **Contested detections** (contract change): papers that confirm or
  dispute an earlier report ("we do not confirm the X reported by Y") are not
  captured. Add a field for it, with quote and the cited paper; useful for the
  review of early-type supergiants.
- [ ] **Known-answer set** (`extractions/bench/known_answers.json`): check the
  draft by hand; it is the only measure of extraction recall.

## Later

- [ ] Phase 2 (`docs/protocol.md`): name queries for every discovered star and
  the reference lists of included papers, after discovery reaches 2006.
