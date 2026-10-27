# CSE Atlas: status review and priorities

Review date: 2026-09-30. Based on `site/data/atlas.js` as built on that date
(259 records, 1,013 quantities, 69 papers, 7 curated stars, 54 species) and on
the pipeline code.

## Summary

The provenance design (a verbatim quote and page for every value, checked by a
deterministic script) is the atlas's real strength and is ahead of existing
compilations. The dataset behind it is thinner and less comparable than the
site suggests. Today a researcher can trust any single value, but not yet a
comparison between stars or the absence of a molecule.

The main weaknesses, in order of impact:

1. Coverage is incomplete for the flagship stars, but the site labels them "curated".
2. The audit checks precision only. What the model misses, and which table column a value came from, go unchecked.
3. Values are not normalised, so they cannot be compared across papers or stars.
4. Non-detections mostly lack the sensitivity that would make them useful.
5. The ejecta vs swept-up ISM distinction, central for LBVs and WRs, is not encoded.
6. The process is not yet reproducible: no git history, and a subscription-only extraction CLI.

## Decision taken after this review (2026-09-30)

The extraction contract (`pipeline/prompt.md`, `pipeline/schema.json`) now
stores headline results instead of every number:

- One record per species per paper. Split only when the paper assigns the components a different origin or treats them as separate ejection episodes.
- At most one value per quantity kind (per method): the paper's summary value, or a min–max `range` across components, with `evidence` for the minimum, `evidence_max` for the maximum, and `components` naming what the range spans. `verify.py` checks each end against its own quote.
- No per-line intensities, widths or velocities (`line_width` and `velocity` are removed from the schema), except the upper limit of a non-detection, with its rms and beam in `method`.
- `transitions` still lists every line detected or searched for.

This changes some recommendations below. Recall (Sect. 2) is measured against a
short list of headline values per paper rather than every table cell. The
column-attribution risk remains for ranges built from table rows. Linking line
intensities to transitions (Sect. 3) no longer applies; linking the
`transitions` list to catalogue entries still does. Existing extractions follow
the old granularity until they are re-run.

## Second decision: compare inventories, not quantities (2026-09-30)

Quantities from different papers are not comparable. They come from RADEX/LVG,
LTE fits or analytical models, and rest on different source sizes, H₂
references, distances and temperature scales. Putting them on a shared axis
implies a precision they do not have. The atlas therefore compares molecular
inventories only, and keeps quantities with their paper.

Inventories are comparable only as far as the searches are, so the atlas also
records what each paper searched.

- **Schema and prompt.** Each extraction lists `observations`: one entry per observational setup the paper uses toward the star, with `facility`, `spectral_coverage`, `sensitivity`, `beam` and an evidence quote that `verify.py` checks. Each record names the setups it came from (`observations`, indices into that list).
- **Build.** `build_site.py` parses each coverage string into frequency ranges in GHz; unparsable coverage is left out of the band comparison.
- **Compare page, two views.**
  - *What's reported*: the raw inventory matrix across stars, at any wavelength.
  - *Within a band*: only stars with a recorded search in the chosen band (cm, ALMA Bands 3–7, sub-mm, far-, mid- and near-IR), only records from those searches, and "observed, not reported" where a star was covered but the species is absent. Each column header lists the facilities, sensitivities and beams.
- **Star page.** The log-scale ladder of N and X is replaced by *What was searched* (the coverage table) and *Reported values*, listed per paper with their methods.
- **Molecule page.** The cross-star N/X chart and the T_ex/N/X range table are replaced by an inventory table: status, papers, transitions and facilities per star.
- **Ratios stay.** Isotopic and abundance ratios measured within one paper cancel most of those assumptions. They are shown with paper and method, as indications, never as fitted trends across stars.

Consequences for this review: the normalisation layer (Sect. 3) is dropped; the
sensitivity fields for searches (Sect. 4) become part of the contract. The band
view stays empty until papers are re-extracted, because extractions made
before this date record no searches. Band membership is approximate: overlap
with a band does not guarantee that a given line lay inside the observed windows.

## Third decision: Markdown input and completeness rules (2026-09-30)

The pilot (`extractions/bench/md_comparison.md`) showed two things. Extraction
models leave out values the paper reports: per-clump table columns, ratios
stated in the text, non-detections mentioned in passing. And the two plain-text
renderings (reading order + layout) double the input while still splitting
tables from their column headers.

- **Input.** The paper now goes to the model as one Markdown rendering made by
  Docling (`pipeline/pdf_to_md.py`: text layer copied, not generated; tables
  with headers; same page markers). This halves the input. `verify.py` searches
  the Markdown alongside the two plain-text renderings, so quotes from any of
  them verify; re-audits of existing extractions are unchanged.
- **Completeness rules** in `pipeline/prompt.md`: every quantity kind reported
  for a species appears once (a table column counts for every species in the
  table); derived or adopted temperatures belong to each species they apply to;
  numeric ratios between species stated anywhere are extracted; every species
  searched for and not detected is a record, including lines used to rule out an
  identification; the record's quote must be a clause naming the species.
- The schema is unchanged. Extractions made before this revision keep their
  input mode in provenance (`input_mode`).
- Amendment (same day), after the revision-3 pilot: a shared temperature (a table
  column, or one adopted for a fit) applies to every species fitted with it, with
  the kind the paper names, `excitation_temperature` when it names none. Reason:
  Sonnet left shared temperatures out; gpt-6.1-sol filed a T_ex column as kinetic.
  Sonnet 5.5 is the extraction model (precise; its errors are omissions).

## Fourth decision: one full-text read per paper, check before full text (2026-09-30)

Protocol v3 (`docs/protocol.md`). The human check now follows screening and is
enforced (`pipeline/gate.py`); it covers every inclusion as well as a sample of
exclusions. The separate full-text eligibility step is gone: one extraction call
per paper decides eligibility (with code and quote), names the targets as
written, tags each record and search with its target, and returns the stellar
parameters the paper states, cited (paper, and the work they are adopted from)
rather than quoted. `verify.py` checks the eligibility quote and that each
stellar-parameter number appears in the paper. Stars are resolved in SIMBAD
after extraction. Reason: v2 read each included paper twice and spent full-text
effort before the screening it depended on was checked; stellar parameters
were missing from the new pipeline.

## Fifth decision: figure text and a completeness pass (2026-09-30)

A review of the 2025 extractions (Codex, confirmed against the papers) found
omissions that every quote check passed: NML Cyg had 10 records where the
paper reports 26 isotopologues, most named only as labels inside Figure A.1;
DFK 52 lacked its adopted CO/H₂ abundance and minimum kinetic temperature; the
¹³CO records lacked the shared temperatures.

- **Figure text.** Docling replaces figures with `<!-- image -->`, dropping
  the text drawn in them. `pdf_to_md.py` now appends, on each page with a
  figure, the PDF text-layer lines the Markdown lacks (bare axis ticks and
  units filtered out), under a marked heading.
- **Completeness pass.** For each included paper a second call gets the paper,
  the instructions and the first answer, and returns only what was left out
  (`pipeline/completeness_prompt.md`). `extract.merge_additions` adds it and
  never changes or drops anything; added quantities carry their own quotes and
  go through the same audit. The first answer and the list of additions are
  kept in the extraction file.
- The audit still checks accuracy, not completeness; a known-answer set is the
  way to measure recall.
- Amendment (same day): a species identified only in a figure is recorded with
  the figure's label lines as its quote (location: the figure). Reason: after
  the figure text was added, NML Cyg's figure-only species (NaCl, OCS, AlOH,
  TiO₂…) were still left out, because the quote rule asked for a sentence
  stating the detection. `extractions/bench/known_answers.json` starts the
  known-answer set; `pipeline/score.py` scores extractions against it.

## Sixth decision: Opus 5.5 for extraction (2026-09-30)

Recall pilot (`extractions/bench/claude-*-labels/`, scored with
`pipeline/score.py` against the draft known-answer set): on NML Cyg and DFK 52,
under the same prompt and completeness pass, Sonnet 5.5 found 17/28 species and
2/3 key values, Opus 5.5 28/28 and 3/3, with every quote verified and no
species outside the key. Opus uses about 2.5× Sonnet's list-price equivalent
(≈$5 per year at 2025's volume) and is about 4× slower. Recall is the atlas's
weak point, so extraction (`extract.py`, default `EXTRACT_MODEL`) moves to
Opus 5.5; screening stays on Sonnet 5.5. This supersedes the choice of Sonnet
in the third decision.

## Seventh decision: a second, independent screener (2026-10-01)

Protocol v4 (`docs/protocol.md`). Screening gets a second screener: OpenAI
gpt-6.1-sol through the Codex CLI (screener B), next to Claude Sonnet 5.5
(screener A). B decides every hit on its own, from the same prompt, schema and
abstract, without seeing A's decision. A paper goes to full text if either
screener passes it. The human check covers every paper either one passes,
with the disagreements marked, and samples only the exclusions both agree on.
The year summary reports agreement (Cohen's κ) and each screener's errors
against the human verdicts.

- **Reason.** With one screener, a wrong exclusion outside the human sample
  (10 of 52 in 2024) was never seen, and the screener's miss rate could not be
  measured. PRISMA 2020 (item 8) asks how many reviewers screened each record
  and whether they did so independently. A model from another family makes
  errors less correlated with Sonnet's than a second Claude model would.
- **Cost.** Screener A takes about $0.40–0.75 a year in list-price equivalent.
  B runs on the ChatGPT/Codex subscription; the Codex CLI reports tokens but
  no price, so only tokens are recorded for it. Routing on the union adds a
  few papers a year to extraction, at about $1 each.
- **Not changed.** Extraction keeps one model (Opus 5.5) plus the completeness
  pass. A second extractor waits for the known-answer set, which is needed to
  tell which of two disagreeing extractions is right.
- **Retroactive.** 2017–2025 were screened by A alone under v3. For 2024 and
  2025, whose checks have passed, B screens the same hits; papers that B
  passes and A excluded are added to the check as new rows, existing verdicts
  are kept, and any paper the new rows send to full text is extracted. For
  2017–2023 the check is regenerated with B's decisions before any verdict is
  filled.
- **Implementation (same day).** `screen.py --screener A|B` tags each
  `screening.jsonl` line with `screener.id` (v3 lines, without one, are A).
  `gate.py` routes on the union, marks disagreements `split`, samples joint
  exclusions, and appends to a filled check instead of rewriting it; a
  verdict keeps the meaning of the section it was given in, so a v3
  "keep excluded" stands if B later passes the paper. `year_summary.py`
  reports the 2×2 table, κ, per-screener errors and per-screener usage.
  Tests in `tests/test_gate.py`. Until B has screened a year, its gate is
  closed: 2024 and 2025 read "screening incomplete" until B runs on them.

## Eighth decision: masers are in scope (2026-10-01)

Protocol v5 (`docs/protocol.md`) and a contract change (`pipeline/prompt.md`,
`pipeline/schema.json`). Maser-only papers were out of scope since protocol v1
with no recorded reason. The atlas compares inventories, and a maser detection
shows the molecule is in the circumstellar envelope, so excluding masers left
gaps (VX Sgr, VY CMa: no SiO, H₂O or OH records from maser papers). An ADS
count (2006–2025, Q1 filters) puts the cost at about 3 papers a year in phase
1 (58 stellar-class abstracts mention masers, 46 of them already Q1 hits) and
more in phase 2 (VY CMa 20, VX Sgr 16, NML Cyg 6, S Per 4, Betelgeuse 3): about
60–120 papers in all, roughly $1 each to extract. Not a swamp, but
concentrated on a few red supergiants.

- **Contract.** Each record has `emission`: `thermal`, `maser` or
  `thermal_and_maser`. Maser lines carry no quantities (their intensities give
  no column densities or abundances), except the upper limit of a maser search
  that found nothing. `EX-MASER` is removed from the eligibility codes. The
  completeness pass merges a maser addition into a thermal record as
  `thermal_and_maser`. Extractions made before this date have no `emission`;
  `build_site.py` and `site/app.js` read them as `thermal`. Re-auditing copies
  of the 13 existing extractions gave unchanged results; a sample extraction
  with a maser record validates and audits clean.
- **Screening.** The screening prompt is unchanged, so all years share one
  prompt: `EX-MASER` stays a screening code and `gate.py` routes it to full
  text, marked **maser** in the check. An exclusion verdict given to a
  maser-coded paper under the old rule is asked again as a passed paper;
  other verdicts keep their meaning. Seven papers in 2018–2025 carry the code.
- **Site.** A maser record shows a `maser` tag (or `+ maser`) and a "Lines"
  row; a matrix cell whose records are all maser-only shows an *m*. Maser
  detections count as detections in every view.

## Ninth decision: a star's class comes from the papers (2026-10-01)

Issue #4. 23 of 45 stars had only the generic "Evolved massive star", and
SIMBAD's object type was wrong for several (post-AGB for HD 179821 and IRC
+10420, long-period variable for ρ Cas, blue supergiant for η Car).
`pipeline/classify.py` (deterministic, used by `build_site.py`) sets the class
in this order: the paper's own class for the target (a `type` in
`pipeline/star_overrides.json`, with the quote as its reason); the class
implied by a cited spectral type (a class word such as "YHG" or "LBV", or an MK
type with a luminosity class: K/M I → RSG, F/G Ia0/Ia+ → YHG, F/G I → YSG,
O/B/A I → BSG); SIMBAD's type; the generic class. An MK type without a
luminosity class ("M5") implies no class. The star page states where the class
comes from and SIMBAD's type when it differs. Result: no generic stars left
(RSGC1 F01–F14 RSG and F15 post-RSG from 2024A&A...681A..17D; four YHGs from
2023Galax..11...76K; V460 Car RSG; V838 Mon a luminous red nova remnant).

## Tenth decision: scanned papers are detected and flagged (2026-10-13)

Going back in time, more papers exist only as scans. A scan's text layer, when
it has one, was made by OCR (by ADS or the publisher), so `verify.py` then
matches quotes against OCR text, not against what the paper printed: an OCR
misreading can be copied by the extraction and pass, and a correct quote can
fail. The audit means less for these papers, and the site should say so. OCR
in our own pipeline (Docling with RapidOCR) is not adopted: it would change the
text the audit checks, and its quality on molecular notation and tables is
untested.

- **Detection.** `pipeline/text_source.py` (deterministic, poppler): a page is
  scanned when its images cover at least 60% of it, a paper is a scan when
  most of its pages are. Sources: `text_layer` (typeset), `scan_ocr` (scanned,
  with an OCR text layer), `scan_no_text` (scanned, a majority of the scanned
  pages with under 50 letters or digits). Recorded per paper in
  `corpus/text_sources.json` by `pdf_to_text.py` and by `extract.py`. All 182
  corpus PDFs (2005–2026) are `text_layer`. Typeset papers with full-page
  figures have some pages counted as scanned (at most 17 of 47, in
  2022MNRAS.510..383A), but none comes near the majority. An ADS scan,
  1985ApJ...292..640K, is `scan_ocr` (30 of 30 pages); its OCR layer prints
  the bibcode as "1985ApJ. . .292 . .640K".
- **Pipeline.** A `scan_ocr` paper is converted and extracted as usual, from
  its OCR layer. A `scan_no_text` paper is not converted by `pdf_to_md.py` and
  not sent to the model: `extract.py` writes it to `extractions/failed/` with
  outcome `no_text_layer`.
- **Site.** A scanned paper carries a "Scan · OCR text" tag in the Papers
  view; its passed audits read "Verified in OCR text", and its records' evidence
  says the quote was matched against OCR text and should be checked on the
  page. Typeset papers are unchanged. The extraction contract is unchanged.

## Eleventh decision: the atlas OCRs scans without a text layer (2026-10-26)

Revises the tenth decision. Nineteen papers (1976–1998, 191 pages) were scans
without a text layer, so nothing in them could be read; among them are the
SiO-maser, NH3 and 658 GHz H2O-maser papers and 1994A&A...285..247B. Two of
them (1997Ap&SS.251...55R, 1998Ap&SS.255..293T) had been labelled typeset and
extracted from empty Markdown, because their scans are cut into strips that
cover under half of each page; `text_source.classify()` now counts a page with
no text as scanned.

- **Test.** Four short ADS scans with a publisher OCR layer and verified quotes
  (1994AJ....107..747G, 1989ApJ...344L..13C, 1977MNRAS.180...37C,
  1997MNRAS.287..663H) were OCR'd again with Tesseract after dropping their
  layer, and copies of their extractions re-audited. No quote failed; 15 of 25
  exact matches became fuzzy (similarity about 0.99), partly because the quotes
  had copied the publisher OCR's own misreadings. Tesseract read "v=1, J=7-6"
  where the publisher layer has "v = l, J=l-6", but "C," for C2; both read
  α Ori as "a Ori".
- **Tool.** OCRmyPDF 16.13 + Tesseract 5.5 (English), `--force-ocr`, into
  `corpus/pdf_ocr/` (gitignored, like `corpus/pdf/`); the scan in `corpus/pdf/`
  is kept. ADS scans made by `jb2pdf` break the PDF specification (an image
  with both ImageMask and ColorSpace), which Ghostscript refuses; they were
  OCR'd with `--continue-on-soft-render-error` after checking that a page
  renders the same in Ghostscript and in poppler.
- **Pipeline.** A new source, `scan_ocr_local`: a `scan_no_text` paper with a
  copy in `corpus/pdf_ocr/`. `text_sources.json` records the copy's hash and
  the OCR tools; `text_source.text_pdf()` gives the copy to `pdf_to_md.py`,
  `pdf_to_text.py` and `extract.py`, so the model reads, and `verify.py`
  checks quotes against, the atlas's own OCR text.
- **Trust.** For these papers the audit shows only that a quote is in the OCR
  text, not that the OCR read the page right: a misread subscript or value is
  copied by the extraction and passes. The site labels them "Scan · OCR by the
  atlas" and "Found in atlas OCR text", and asks for species, names and values
  to be checked on the page. Every included record from these papers gets an
  independent check on the scan (TODO.md). The extraction contract is
  unchanged.

## 1. Coverage: "curated" overstates what is there

| Star | Papers screened | Extracted | Pending | No full text |
|---|---:|---:|---:|---:|
| η Car | 15 | 6 | 9 | 0 |
| VY CMa | 31 | 12 | 7 | 12 |
| IRC +10420 | 10 | 9 | 0 | 1 |
| α Ori | 10 | 9 | 1 | 0 |
| AFGL 2343 | 6 | 6 | 0 | 0 |
| G79.29+0.46 | 5 | 5 | 0 | 0 |
| HD 87643 | 2 | 2 | 0 | 0 |

- **η Car** is missing most of its key papers. Pending: Smith 2018 (molecular
  torus), Bordiu & Rizzo 2019 (inner-ejecta chemistry), Morris 2020 (CO, water,
  tentative methanol), Gull 2020, Zapata 2022, Loinard 2016, Morris 2017 and
  Smith 2007. Several were extracted under the v2 contract
  (`extractions/v2/2019MNRAS.490.1570B.json` has 20 records) but never re-run
  under the current one. η Car contributes only 24 records.
- **VY CMa** is missing its discovery papers: Ziurys 2007 (Nature), PO, NaCl,
  AlO, AlOH, PN, the ARO 1 mm survey, Adande 2013 (sulfur chemistry), Singh
  2023 and Ravi 2024. The detection history and first-detection views are
  therefore wrong for exactly the molecules that make this star interesting.
- **The matrix treats unread papers as absent.** A researcher reads a gap as
  "never reported" when it can mean "not yet read".

**Recommendations**
- Define "curated" as something that can be checked: every screened paper extracted or explicitly excluded.
- Show papers screened / extracted / pending / no full text on each star page.
- Mark matrix cells whose star has pending or unavailable papers.

## 2. The audit measures precision, not recall or meaning

- **Nothing measures what the model missed.** In the Gemini 3.8 Flash
  benchmark (low effort, `extractions/bench/`), the 2022 η Car paper returned 9
  of the 77 quantities in the reference extraction. It took only clump F from
  Table 2. Every returned value passed the audit, and the atlas would have
  looked complete. The Pro extractions may skip rows too, and nothing would
  show it.
- **"Number appears in its quote" does not catch values from the wrong
  column.** Table rows carry several numbers. Flash quoted the same row
  (`F (+2.0, −0.2) 173 2.75 (0.24) 4.83 (0.85) 17.38 (7.85) 2.44 (0.19) 0.92 (0.15)`)
  for SiO, SiS, SiN, ¹³CO and ¹³CN. The audit would equally pass the SiS value
  filed under SiO.
- **No record has been reviewed by a person**, and the data has no field to
  say so. "Quote verified" on the site reads as more than it means.

**Recommendations**
- Build the known-answer set from the roadmap (10–15 papers extracted by hand) before choosing a model or scaling.
- Add a deterministic recall check: count the numeric cells per table in the layout text and compare with the extracted quantities per table.
- Check column attribution by locating the table header and asserting that the value's column matches the species or quantity.
- Add a per-value review status (unreviewed / checked by a person / corrected), and show it on the site.

## 3. Values are not comparable yet

| Issue | Count |
|---|---:|
| Distinct unit strings | 123 (across 1,013 quantities) |
| Quantities of kind `other` | 140 |
| Quantities with no method | 122 |
| Integrated intensities not tied to a transition | 308 |
| Records listing more than one transition | 136 |

- Units carry scale and context as free text: `10^14 cm-2`, `K km s-1 (T*A)`,
  `Msun (total molecular mass, d = 1.7 kpc)`,
  `mK (3-sigma upper limit on line peak, Tmb)`.
- Values and errors are stored as strings. Asymmetric errors and ranges have
  no structure.
- The assumptions behind each number (distance, H₂ column, beam, temperature
  scale, LTE vs non-LTE) mostly sit in prose.
- Line quantities are tied to their transition only through the free-text
  `location`, e.g. "Table 1 (661−752)".
- Papers that reanalyse the same observations are not linked, so the same
  data can be counted twice.

**Recommendations**
- Add a normalisation layer next to the verbatim values: numeric value, error (including asymmetric) and limit, in canonical units.
- Store the temperature scale, beam, assumed distance and H₂ reference as fields, and add a flag saying whether a value can be compared.
- Link each line quantity to a transition by CDMS/JPL catalogue tag, with frequency and upper-level energy. This is also the prerequisite for Splatalogue matching.
- Split the common `other` cases into their own kinds: mass-loss rate, radius, density, ortho/para ratio.
- Add an observation/dataset identifier so reanalyses can be linked.

## 4. Non-detections

Only 27 records are non-detections, and only 12 of them carry a sensitivity
(rms or σ). A non-detection without rms, beam and frequency coverage cannot tell
someone planning observations whether a search is worth repeating.

**Recommendations**
- Make rms, beam, spectral resolution and frequency window required fields for `not_detected` and `tentative` records (null allowed only with a reason).
- Build a per-star "what has already been observed" view: frequency coverage by facility, with beam and sensitivity. It feeds directly into ALMA and IRAM proposals, and no existing resource offers it.

## 5. Origin of the gas

The census (`docs/research/molecular-object-census.md`) identifies the hard
problem for LBVs and WRs: whether the molecular gas is stellar ejecta or
swept-up interstellar gas. The schema has only a free-text `region`.

**Recommendation**
- Add an `origin` field (ejecta / swept-up / ISM / uncertain), with the paper's own wording as its evidence quote.
- Let comparison views filter on it. Otherwise comparisons across the upper HR diagram mix different kinds of gas.

## 6. Reproducibility and process

- **The repository has no commits.** A project whose selling point is
  traceability has no history of its data, prompt changes or amendments.
- **Extraction depends on `agy`, which needs a logged-in subscription**, so
  nobody outside can reproduce a run. Failed attempts are also costly: tool-step
  rejections and output-limit retries burned about 1.2M tokens per failed run
  for Flash at high effort. A direct API call with a schema-constrained
  response removes both problems.
- **Two extractors are mixed.** η Car was extracted by Gemini 3.1 Pro, and the
  other six stars by Claude Opus 5.5 as a demo. That is disclosed on the Method
  page, but no cross-check between them exists.
- **The README is out of date.** It says one star is curated; the site shows seven.
- **There are no tests** for `verify.py` or `build_site.py`, although the trust
  model rests on `verify.py`.

**Recommendations**
- Make an initial commit, and commit every extraction run and amendment.
- Add an API-based extraction backend next to `agy`.
- Add unit tests for `verify.py`, using quotes that should and should not match, including the wrong-column case.
- Update the README status.

## 7. Making it useful to researchers

1. **Downloads.** CSV, VOTable and JSON with a fixed documented schema, per star, per molecule and in full. The data currently exists only inside `atlas.js`.
2. **Citable units.** A permanent link per record, BibTeX for the source papers behind any filtered view, a versioned DOI and a "how to cite" line.
3. **Links to star properties.** T_eff, L, mass-loss rate, distance and evolutionary stage with sources, joined to the molecular data. The N/O and ¹²C/¹³C trends from the README then become one plot.
4. **Reference AGB stars.** A few well-studied O-rich and C-rich AGB stars (e.g. IK Tau, IRC +10216) as comparison points. Most readers will want this comparison first.
5. **Corrections from readers.** A "report a problem with this value" link that opens a pre-filled issue. The amendment log already records corrections, and specialists will find errors faster than any audit.
6. **Honest empty states.** Show "no record", "paper pending" and "no full text" separately in every view.

## Priorities

1. **Close the coverage holes.** Re-extract the 9 pending η Car papers, get the VY CMa full texts (arXiv versions or institutional access), and give "curated" a checkable meaning.
2. **Measure recall.** Build the known-answer set and the table recall and column checks. Without them neither the model choice nor any completeness claim can be defended.
3. **Make values comparable.** Normalise values and link lines to transitions.
4. **Version and release.** Initial commit, tests for `verify.py`, then downloads.

Adding more stars before the first seven are complete and comparable would
multiply the current gaps.

## Appendix: model benchmark (2026-09-30, interrupted)

Two η Car papers, compared with the Gemini 3.1 Pro (high) reference. Costs use
Gemini API paid-tier list prices and include failed attempts. Scripts:
`pipeline/benchmark.py` and `pipeline/bench_report.py`; outputs in
`extractions/bench/`.

| Model | 2012ApJ...749L...4L (APEX) | 2022ApJ...939L..30B (ALMA, per-clump table) |
|---|---|---|
| Gemini 3.1 Pro high (reference) | $0.78, 5.3 min, 8 records, 38 quantities | $1.21, 14 min, 6 records, 77 quantities |
| Gemini 3.8 Flash low | $0.08, 37 s, 35/38 quantities match; 5/8 record quotes exact, 3 near-matches | $0.11, 31 s, 9/77 quantities (clump F only); found the SiC₂ non-detection that Pro missed |
| Gemini 3.8 Flash high | cancelled before finishing | failed both runs: each hit the output limit after 60–115k thinking tokens, about 1.2M tokens (~$2.3) per run |

Every value Flash returned was correct, but at low effort it skips table rows,
so it cannot replace Pro. Claude Sonnet (5.5 via the API, or 4.6 via `agy`) is
untested. Its estimated cost is about $0.3–0.4 per paper, based on Pro's token
counts.
