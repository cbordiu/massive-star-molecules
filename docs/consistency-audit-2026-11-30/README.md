# Consistency audit of the whole database (2026-11-30)

**Why.** Analysing the atlas for the paper's figures turned up inconsistencies that no
existing check catches: one molecule under two keys (`NNH+` and `N2H+`, so VY CMa's
N₂H⁺ non-detection was invisible), and search frequencies read from bandwidths and
widths (`[2.0, 2.0]` GHz from "2 GHz total bandwidth"). cbordiu asked for a
database-wide search for this kind of inconsistency, run by Gemini, with a report.

**How.** Gemini 4 Carbon (High) through the Antigravity CLI (`agy` 1.5.19, print mode,
`--sandbox --mode accept-edits`), on a snapshot of the repository at 2026-11-30 15:39
(extractions, `site/data/atlas.js` of 2026-11-27, `pipeline/`, the 502 Markdown full
texts with the author's e-mail addresses redacted). It was told to write only under
`report/` and to fix nothing, and it did not change any other file (checked with git in
the snapshot). Its prompt is [`prompt.md`](prompt.md); paths in it are relative to the
snapshot (`report/` is this folder). It wrote [`consistency-report.md`](consistency-report.md),
[`findings.jsonl`](findings.jsonl) (865 findings) and the scripts in `scripts/` (now
pointed at the repository root).

Usage: one run of 75 min, 1,985,525 input tokens, 273,306 output, 67,955 thinking,
20,754,993 cache-read (subscription quota; no list price reported). A smoke test
before it: 16,040 input, 158 output.

## How far the report can be trusted

Its patterns were checked against the code and the data, one by one (below). The
patterns are mostly real; several of its explanations of the code are not:
`SPECIES_SYNONYMS` and the line it quotes for the `SOO` parent do not exist in
`build_site.py`, and the `verify.py` "decimal point" bug is really a missing space in
the match (I5a). Some details are wrong: for MWC 137 it gives SiO(8–7) and CS(7–6),
the paper SiO(5–4) and CS(5–4). Its "confirmed" label is its own.

**E1 is mostly an artefact of the prompt**: it said "maser records carry no
quantities", but the contract (`pipeline/prompt.md`) allows the upper limit of a maser
search that found nothing. 96 of the 105 E1 findings are such limits; only the 7
detected or tentative maser records with quantities (and 2 `thermal_and_maser`) are
candidates.

**Spot check of the open extraction findings** (2026-11-30, against the papers and the
contract; 828 of the 865 findings are labelled "confirmed", so the label says nothing):
- G, 6 of 41 sampled: 5 real (the flag is set for a first in a band or transition, e.g.
  the FUV CO bands of α Sco, the ν₂ H₂O lines of VY CMa, or on a quote with no claim);
  1 not an extraction error (2013A&A...558A..17O does claim the first CO in
  LHA 115-S 65, already reported in 2012MNRAS.426L..56O; the field records the claim).
- E3, 9 of 10: 4 real (SiS and TiO₂ in 2016A&A...592A..76D are only blends cited from
  De Beck et al. 2015; HNC `not_detected` beside H₃O⁺ `tentative` for the same line;
  a SiO quote about a marginal line under a strong detection, status right); 3 wrong
  (MWC 137 SiO and CS bandheads "not clearly detected", HCN "not clearly detected": the
  status is right); 2 judgement (HCO⁺ in NML Cyg, listed by the paper among the species
  present though blended).
- H1, 16 of 16: 7 wrong (a value printed as "log Teff = 4.49" with a linear `numeric`
  in K is what the contract asks: the value as printed, a plot-ready number); 6 real
  (three infall velocities stored as `expansion_velocity`, a gas-layer mass as V838 Mon's
  `current_mass`, `M_sun` for a mass-loss rate, a parallax as `distance`); 3 misprints
  in the papers copied faithfully (two judged against "standard" values from general
  knowledge).
- I4a, 8 of 8: real (model predictions and adopted abundances on non-detections).
- C1 and C2, judged from the database only: the records and searches it lists are as
  it says; about 3 records in C1 rest on literature data re-modelled with no search in
  the paper, and several C2 searches are rightly unused (ALMA Band 6 kept for the
  continuum).

So: the database values it quotes were right in every item checked, its judgement on
each item about half to two-thirds right, and the errors cluster where the contract defines a field
(maser limits, `first_detection_claim`, value as printed with a plot-ready number).
Every open item is to be checked in its paper before an amendment.

## Fixed in code (2026-11-30, tests in `tests/`)

| Finding | Fix |
|---|---|
| A1 `NNH+` ≠ `N2H+` | `build_site.FORMULA_SYNONYMS`; a non-isotopologue key is its parent formula, so `NNO` = `N2O` |
| A2 `H2(18)O`, `H2(17)O` read as H₂O (VY CMa, 2013A&A...559A..93A) | a mass number in parentheses is an isotope |
| A4 parent `SOO` of SO¹⁷O, SO¹⁸O; A5 HDO not an isotopologue | `parent_formula()`: same element written twice is merged, D counts as H |
| A6 YO "O/H-bearing" | Y (and other metals) in `family()` |
| B1–B5 (most) search frequencies | `coverage_ghz()`: widths ("total bandwidth", "windows", "each", "per sideband", "band centred", WBS/IF ranges), quantum numbers (`J=2-1`, `v=1, 2`, H₂O `616 → 523`), ångström as `A`/`Â`/`˚A`, λ notation, wavenumbers (cm⁻¹), thousands and decimal commas, thin-space digit groups, `1.665/7 GHz`, hyphenated MHz, radio windows (`3 mm` → 72–116 GHz), implausible values (µm < 0.3, Å outside 500–10⁵, GHz > 6000); `lines_ghz()`: NH₃ (n,n) lines anywhere after NH₃, "H₂O maser"; `letter_bands_ghz()`: lists ("H and K windows", "I, J, H, and K bands") |
| I5a powers of ten not found in their quote | `verify.in_text()` accepts "10 13" for 10¹³ (not "10 130"): values not found in their quote 116 → 65 |
| F4 (part) "B5 II" read as a supergiant | `classify.MK`: II is not I |
| I3 "single", "no visible companion", "not known to be a binary" → binary; "WN5+B1II" missed | `classify.MULTIPLICITY` |
| I2 `omi01 CMa`, `sig CMa` | `display_name()`: constellations with two capitals |
| I1 KPNO Phoenix → Gemini | Phoenix is Gemini only without KPNO |
| F3 paper names not searchable (aliases cut at 15) | the site's search includes `names_seen` |

Rebuilt atlas against the committed one: 69 of 761 searches change frequency (all
checked by eye), 3 records change species (H₂¹⁸O, H₂¹⁷O, N₂H⁺), 117 species,
LHA 120-S 59 loses its class (its only cited type is B5 II), 6 multiplicity states change.

## Left open

**Extraction errors (each to be checked in the paper, then `amend.py`):**
E3 status against quote (10), C1 records without a search (16), C2 searches no record
uses (12), C3 records against their searches (16), H1 parameter kind or unit (16), I4
quantities (19: non-limits on non-detections, ratios on the wrong species,
duplicates), E1 maser detections with quantities (9), E2 emission labels made after v5
(10), G first-detection claims contradicted by an earlier record (41), and garbled
`spectral_coverage` in OCR'd papers (about 10 searches: "2.0-2.4 pm", "1150-1700 8",
"1.73-2.44SYNm", "45000 to 18000"). `amend.py` cannot change a search yet; that needs
an `--set-observation` amendment. I5b (102 records with a quote not found) is the
"Needs a look" list.

**Code, not yet done:** H2 radius and age `numeric` in mixed units (28); F1 two
queued stars left from an excluded paper (hd-193576, hd-195177); B5b ranges written
with "and" read as two points; `line_status_audit.py` tests `emission == "both"`, but
extractions write `thermal_and_maser`, so mixed records were outside the 2026-11-23
selection.

**Decided by cbordiu, 2026-11-30** (applied the same day):
- V838 Mon stays, as a luminous red nova remnant outside class statistics: a `caveat`
  override (shown on the site) with `class_statistics: false` keeps it out of every
  class group and total (Compare groups, the search grid, coverage per class). The
  caveat rests on 2021A&A...655A..32K ("The red nova outbursts are thought to be caused
  by stellar mergers") and 2023A&A...670A..13L ("The nature of the explosion is still
  uncertain. Currently, the most accepted model favours a stellar merger").
- MWC 137 (2017AJ....154..186K): the APEX search is recorded (`amend.py
  --add-observation`, search 2), and the SiO and CS records point to it, with J=5-4,
  as non-detections ("No obvious signal was detected in either the SiO(5-4) or
  CS(5-4) molecular lines", p. 12). The CO stays out as interstellar.
- LHA 120-S 59: B[e] supergiant candidate (the paper's B[e]SG, with spectral type
  B5 II and below its "luminosity limit").
- IRC +10420: yellow hypergiant (override; the F8 Ia of 1976 implied a yellow
  supergiant).
- V838 Mon's "current mass" of 0.008–0.03 M☉ (2004ApJ...607..460L) is the mass of the
  outer photosphere; dropped (`amend.py --drop-parameter`, kept in
  `dropped_parameters` and listed under the fact sheet with the reason).
- The two M31 B[e] supergiants of 2025MNRAS.541.4049K were to become candidates, on
  the override's word "candidate"; the paper classifies both as B[e] supergiants, so
  they stay, with the override's reason now quoting the abstract.

**Decisions for cbordiu (open):**
- D1/D3 (72): searches and results left out on purpose. MWC 137 (2017AJ....154..186K):
  the APEX 2016 search (¹²CO, ¹³CO 3–2 detected and judged interstellar; SiO 5–4 and
  CS 5–4 not detected) went out with the cold gas; recording it needs an
  `--add-observation` amendment.
- F5 (28): objects whose status as evolved massive stars is doubtful, V838 Mon first
  (a merger of a B-type star with a low-mass companion; V4332 Sgr was dropped on
  2026-11-23 for this reason).
- F4: classes against the papers' words (IRC +10420 yellow supergiant or hypergiant;
  "? Ofpe/WN9 or B[e]" taken as B[e] supergiants); LHA 120-S 59 now unclassified.
- E2: 19 records from extractions made before the maser flag (v5) default to thermal
  (e.g. SiO v=3 in 2024A&A...681A..17D); re-extraction would fix them.
- A3: "TiO / TiO2 rare isotopologues" not detected (2013A&A...551A.113K) stay
  skipped: the paper does not name them.
- A7: HCl in "O/H-bearing" (no halogen family).

## The value audit, extended (2026-12-02, cbordiu's go-ahead)

Of the 105 value quotes "not found", 104 were single table cells ("0.497", "<15"), which
`verify.py` rejected for being under 8 characters: a bare number proves nothing. Such a quote
is now checked as a cell (`check_cell`): a whole cell on its claimed page, in a row that names
the record's target or species, is `cell` (verified); a whole cell in a row naming neither (a
table broken one cell per line, rows labelled by component) is `cell_unattributed`, shown as
"Table cell, row unchecked". `in_text` also accepts numbers as text layers print them: a
decimal point as ":" or "�" (MNRAS fonts), an exponent's minus sign lost or mangled
("10�4", "10~4"), "1.0 (14)" for 1.0×10¹⁴, "1, 000", and "1016−17" for 10¹⁶–10¹⁷;
`value_tokens` keeps decimal exponents (10^19.2). Nothing here accepts a different digit.

Result: value quotes not found 105 → 3 (73 `cell`, 29 `cell_unattributed`); values not in
their quote 64 → 27; records needing a look 183 → 81 (102 verified, none moved the other way).
