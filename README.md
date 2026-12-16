# Atlas of Circumstellar Molecules around Evolved Massive Stars (CSE Atlas)

A curated, auditable atlas of molecular detections in the circumstellar
environments of evolved massive stars (RSGs, YHGs, LBVs, B[e] supergiants, WRs).
You can explore and compare the chemical inventory of each star, and every
number traces back to a verbatim quote and a page in the refereed paper it came from.

**Status (2026-12-16):** the systematic literature search (`docs/protocol.md`,
version 11; query version 6) is complete for 1975–2026, in both phases (class
query Q1, name query Q2): screened by both screeners, checked and extracted. The
atlas holds 419 papers, 274 stars, 127 species and 1,986 records. 417 papers
come from the search; two were added outside it, are flagged, and are left out
of the counts of the review paper (in preparation). Nine papers have no
retrievable full text (`extractions/failed/`). 119 papers are scans read from
OCR text and are flagged (`text_source.py`): 78 from a publisher OCR layer, 41
OCR'd by the atlas. All star names were re-checked against CDS SIMBAD on
2026-12-16; four remain unresolved (`TODO.md`). The hand-selected prototype
(seven stars, 69 papers, 2006–2026) is archived in
`archive/prototype-2026-09-30/` as a recall test.

## Why

- **Nothing like it exists for this sample.** Lists of detected interstellar molecules
  exist (CDMS, McGuire's census, The Astrochymist), and so do reaction networks
  (UMIST, KIDA). There is no per-star, comparable inventory for evolved *massive*
  stars that records:
  - which species were detected,
  - column densities and isotopic ratios,
  - the method and assumptions behind each value,
  - which searches found nothing.
- **Comparative chemistry needs it.** Questions this atlas should make answerable:
  - Which molecules are found around which kinds of star, and which searched-for ones are missing?
  - Do N/O and ¹²C/¹³C track evolutionary stage? (as indications from ratios measured within each paper)
  - Do SiO and SO trace the mass-loss history?
  - How does η Car's nitrogen-rich chemistry compare with AG Car, HD 87643 or the yellow hypergiants?
- **Extracting data from the literature used to be too much work.** Language
  models make it cheap, but only if checking scales with them. That is why the
  atlas's selling point is auditability, not size.
- **It has an anchor dataset.** The ULISSES ALMA sample (20 evolved massive stars,
  one setup, one reduction) is a homogeneous core that literature compilations lack.
  The first science paper would compare ULISSES with the literature across the upper HR diagram.

## Design principles

1. **Trace every value, not just every paper.** Every quantity carries its own
   verbatim quote, page and location. A DOI only tells you which paper a value
   came from; the quote and page let you check it in seconds.
2. **A model proposes, a script checks.** A model (Claude Opus 5.5) extracts. A
   deterministic script with no model involved checks that every quote exists
   in the source on the stated page, and that every number appears in its quote.
   Failures are shown on the site, never hidden.
3. **Store what was measured, with its assumptions.** Abundances from LTE, RADEX
   or different H₂ estimates are not directly comparable. Each value records its
   method, and non-detections and upper limits are first-class data.
   **Headline results, not every number.** One record per species per paper
   (split only for components with a different origin or ejection episode),
   with at most one value per quantity: the paper's own summary value, or a
   min–max range across its components with a quote for each end. Per-line
   intensities, widths and velocities are not stored, except as the upper
   limit of a non-detection. Component-by-component values stay one click away
   in the paper.
4. **Compare inventories, not quantities.** Column densities and abundances
   from RADEX, LTE fits or analytical models, with different source sizes, H₂
   references and distances, are not comparable across papers, so the atlas
   never puts them on a shared axis; they stay with their paper. What is
   compared is the inventory: first raw (what has been reported for each star),
   then within a spectral band, using each paper's recorded searches (coverage,
   sensitivity, beam) to tell "not observed" from "observed, not reported".
   Quantitative comparison across stars belongs to homogeneous datasets such as
   ULISSES.
5. **Data first, website second.** The product will be a versioned dataset
   (Zenodo DOI, VizieR). The static site is one view of it.
6. **Reproducible corpus.** Papers come from a saved NASA ADS query plus
   recorded manual selection, including *negative controls* that should yield
   nothing (`corpus/ads_query.txt`).

## Methodology

The corpus is built like a systematic review, following the PRISMA 2020
stages (identification → screening → eligibility → inclusion). The full
protocol, versioned and dated, is `docs/protocol.md`. Decisions and their
reasons are in `docs/status-review-2026-09-30.md`.

1. **Identification.** One NASA ADS query by stellar class (Q1), run once per
   publication year, from 2025 backwards. It covers refereed astronomy journal
   articles only. The saved result list, not the query string, is the record.
2. **Screening, by two independent screeners.** Every hit is screened on
   title and abstract by Claude Sonnet 5.5 (screener A) and, separately, by
   OpenAI gpt-6.1-sol via the Codex CLI (screener B). Each returns include,
   maybe or exclude, with a reason code, a verbatim quote (checked by script)
   and the target stars. Both use the same prompt and criteria, and neither
   sees the other's decision. A paper goes on if either screener passes it.
3. **Human check (a gate).** The user confirms or overturns every paper either
   screener passed, with disagreements marked. The user also checks a random
   sample of the exclusions both screeners agree on: all of them up to 30 hits
   a year, otherwise 10%, minimum 10, with a recorded seed. Nothing of a year
   is read in full text until its check has passed (`pipeline/gate.py`).
   Agreement between the screeners (Cohen's κ) and each screener's errors
   against the verdicts are reported per year.
4. **Full text: eligibility and extraction.** One read per paper by Claude
   Opus 5.5 decides eligibility (with a code and quote) and extracts the
   molecular records, the searches and the cited stellar parameters, under
   the extraction contract (`pipeline/prompt.md`, `pipeline/schema.json`). A
   second call adds what the first answer left out. Extraction has one model;
   a second extractor waits for the known-answer set. Maser lines (in scope
   from protocol v5) are recorded for the inventory, flagged `maser`, with no
   quantities.
5. **Audit.** A deterministic script (`pipeline/verify.py`, no model) checks
   that every quote is in the paper on its stated page and that every number
   is in its quote. It checks that a quote exists, not that it was read
   correctly; the known-answer set (`extractions/bench/known_answers.json`)
   measures recall and meaning.
6. **Stars** are resolved in SIMBAD after extraction (`pipeline/promote.py`).
7. **Completion (phase 2, after all years):** a name query for every
   discovered star. Reference lists are not checked (protocol v10).

Each year's `corpus/years/<Y>/summary.md` gives the flow counts, the
exclusions by code, the recall check and the cost. Every model decision
records its model, effort, CLI version, prompt and schema hashes, and token
usage.

**Years screened before v4** (2017–2025, screener A alone) get screener B
retroactively: `make year Y=<year>` keeps the search and A's decisions and
runs only B. A check that already has verdicts gets new rows appended and its
verdicts kept; an unfilled one is redrawn.

## Pipeline

```
ADS query ─► corpus/bibcodes.txt ─► fetch_corpus.py ─► corpus/pdf/*.pdf
                                                          │
                                           pdf_to_text.py ▼
                     corpus/text/<bib>.txt (reading order) + .layout.txt (tables)
                     corpus/text_sources.json  (typeset or scanned: text_source.py)
                                                          │
        extract.py  (claude -p, no tools, JSON schema, empty workspace per paper: pipeline/llm.py)
                                                          ▼
                     extractions/<bib>.json  (records + provenance: model, hashes, usage)
                                                          │
        verify.py   (deterministic: quote on page? number in its quote?)
                                                          ▼
        build_site.py ─► site/data/atlas.js ─► static site (site/index.html)
```

```bash
make venv venv-md         # environment; exact versions in requirements.lock
make year Y=2025          # search and screening; stops for your check (docs/protocol.md)
make extract-year Y=2025  # after the check: full text, extraction, audit, SIMBAD stars
make serve                # audit, rebuild site data, serve http://localhost:8765
make test                 # offline tests (no network, no model calls)
make corpus               # fresh clone only: re-fetch the full texts of the corpus (ADS token)
```

The site is plain HTML/CSS/JS with no build step. You can also open
`site/index.html` directly from disk.

### Literature search, one year at a time

The corpus is built by the protocol in `docs/protocol.md`: an ADS class query
per publication year, screening on title and abstract, **your check of the
screening**, then one full-text read per paper that decides eligibility and
extracts everything, with every decision recorded and quoted. Years run from
2025 backwards, and each run resumes where it stopped.

**Requirements:** an ADS token in `~/.ads/dev_key`, Claude Code and the Codex
CLI installed and logged in (the model calls run on your Claude and
ChatGPT/Codex subscriptions, not on paid API keys), and the environment from
`make venv`.

**1. Search and screen a year:**

```bash
make year Y=2025
```

This searches ADS, has both screeners decide every hit on its title and abstract, and writes
`corpus/years/<Y>/summary.md` and `human_check.md`, then stops. If it is
interrupted (a usage limit, a closed laptop), run the same command again;
failed calls are retried and finished decisions are kept.

**2. Check the screening (you):** in `corpus/years/<Y>/human_check.md`, fill
the Verdict column with `agree` or `overturn` for every paper that either
screener passed and for the random sample of joint exclusions. Nothing of the year is read
in full text until every row has a verdict; `extract.py` refuses otherwise.

**3. Extract the year:**

```bash
make extract-year Y=2025
```

One full-text read per paper that passed your check: it decides eligibility,
names the target stars, and extracts molecules, searches and stellar
parameters. Then the audit, SIMBAD resolution of the stars, and the summary.
The year is done when the summary's status reads DONE. `make site` rebuilds the
website.

**4. Commit** screening and extraction as data, authored by the model, and any
code change separately (AGENTS.md).

**How the model calls are contained** (`pipeline/llm.py`): each Claude decision is one
`claude -p` call with no tools at all, so the model cannot read or write files,
run commands or browse; it can only return JSON, which must match the stage's
schema. Each call runs in an empty temporary directory with no MCP servers,
settings, hooks, plugins, skills or saved session, and with a fixed system
prompt that treats paper text as data. All file handling is done by the
pipeline's own scripts, and every quote is checked against the source by
string matching. Each decision records the model, effort, CLI version, session
id, prompt hash and token usage. The Codex CLI (screener B) has no "no
tools" switch: it runs `codex exec` in a read-only sandbox in an empty
directory, with every tool, web search and plugin disabled one by one, and an
answer that shows any tool use is rejected.

**Models:** screening runs on Claude Sonnet 5.5 (A) and gpt-6.1-sol (B);
full-text extraction runs on Claude Opus 5.5, which was more complete in the
recall pilot. See the sixth and seventh decisions in
`docs/status-review-2026-09-30.md`.

**Usage:** a year takes roughly $5–9 in list-price equivalent: screener A
costs about $0.012 per abstract, and extraction with the completeness pass
about $1 per paper (2024: $0.75 + $7.92). This counts against your plan's
usage limits rather than being billed. Screener B uses the Codex
subscription; the Codex CLI reports its tokens but no price.

### Files

| Path | What |
|---|---|
| `corpus/ads_query.txt` | ADS queries and the selection decisions |
| `corpus/bibcodes.txt` | The screened corpus (controls marked) |
| `docs/protocol.md`, `pipeline/queries.json` | Search and screening protocol, and the versioned ADS queries |
| `corpus/years/<Y>/` | One year of the search: query, hits, screening, full-text decisions, human check, summary |
| `pipeline/llm.py` | The locked-down model call used by screening, full-text checks and extraction |
| `corpus/papers.json` | ADS metadata (DOI, arXiv id, citations) |
| `pipeline/prompt.md`, `pipeline/schema.json` | The extraction contract (both are hashed into provenance) |
| `extractions/*.json` | Model output, audit results and provenance per paper |
| `extractions/v1/` | First run (single quote per record), kept to show why the contract changed |
| `pipeline/stars.json` | Star metadata and curation status |

Full texts (`corpus/pdf`, `corpus/text`) are copyrighted and not committed.
Only facts, short quotes and links (DOI, arXiv, ADS) are published.

## What the prototype taught us

- **v1 lesson:** one quote per record is not enough. Gemini attached temperatures
  and line intensities that came from other parts of the paper, and the value
  check flagged them. v2 gives every quantity its own quote.
- **v3 lesson (contract of 2026-09-30):** storing every table row made
  extraction expensive and its completeness impossible to check (a model
  benchmark returned 9 of 77 per-clump values, all of them verified). The
  contract now asks for headline values and ranges across components.
  Extractions made before that date follow the old granularity until re-run.
- **Text rendering matters.** `pdftotext -layout` keeps tables intact but
  interleaves the columns of two-column prose. Reading order does the reverse.
  The model gets both files, and the audit accepts a quote found in either one
  on the stated page.
- **The audit cannot check meaning.** It proves a quote exists, not that the model
  read it correctly. Example: v2 initially labelled N/N(CO) as an "abundance".
  That kind of error needs a second, independent extraction and human review.

## Roadmap

- [ ] Known-answer set: 10–15 papers extracted by hand; measure what the extraction model gets right and what it misses before scaling.
- [x] Second, independent screener (gpt-6.1-sol, protocol v4), run on 2021–2025; 2017–2020 still to run.
- [ ] Second extraction model and a review queue for disagreements, once the known-answer set can score them.
- [ ] Identifiers: SIMBAD for stars, CDMS species tags for molecules, frequencies matched against Splatalogue.
- [ ] Scale to the queued stars (AG Car, HD 87643, HR 5171 A, IRC +10420, AFGL 2343, VY CMa, AFGL 2298), then the ULISSES sample.
- [x] Comparison views: raw inventory matrix, and a coverage-aware matrix per spectral band.
- [ ] Re-extract the corpus under the 2026-09-30 contract, so that the band comparison has coverage for every paper.
- [ ] Versioned data release (Zenodo + VizieR) and an accompanying paper.
