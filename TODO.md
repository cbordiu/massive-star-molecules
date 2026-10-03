# TODO

Open work, as of 2026-10-03. The long-term plan is in README "Roadmap".

## Discovery, by year

- [ ] **2024:** extract the two maser papers (2024A&A...688A.143M, 2024AJ....168...53Y).
- [ ] **2017:** human check (25 rows), then extract.
- [ ] **2016:** human check (22 rows), then extract.
- [ ] **2012–2015:** run screener B (stopped on the Codex usage limit), commit, then human check.
- [ ] **Phase 2:** recover the prototype papers whose abstracts name no stellar class
  (`corpus/recall_causes.json`).

## Data quality

- [ ] **2021ApJ...920L..38S** (NML Cyg): isotopologues the paper lists are missing; decide
  whether such lists give records (contract change) or re-run.
- [ ] **2021MNRAS.500.5500B** (AG Car): R12/13 = 25 is a line ratio, not 12C/13C, and both ratios
  sit on 13CO. Fix the prompt (contract change) and the completeness merge, then re-run.
- [ ] **2023A&A...678A..55R** (IRAS 18576+0341): two N2H+ records, detected and not; two regions
  or an extraction error?
- [ ] **Disagreements between papers:** flag star–species pairs whose papers disagree (deterministic,
  in `build_site.py`) and show each paper's search. E.g. NML Cyg Si18O, C18O.
- [ ] **Contested detections** (contract change): capture "we do not confirm X reported by Y".
- [ ] **Known-answer set** (`extractions/bench/known_answers.json`): check the draft by hand.

## Site

- [ ] **Visualizations:** papers per year, individual and cumulative.

## Later

- [ ] Phase 2 (`docs/protocol.md`): name queries for every discovered star and reference lists of
  included papers, once discovery reaches 2006.
