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

## Later

- [ ] Phase 2 (`docs/protocol.md`): name queries for every discovered star and reference lists of
  included papers, once discovery reaches 2006.
