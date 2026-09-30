# Atlas of Circumstellar Chemistry (CSE Atlas)

A curated, auditable atlas of molecular detections in the circumstellar
environments of evolved massive stars (RSGs, YHGs, LBVs, B[e] supergiants, WRs).
You can explore and compare the chemical inventory of each star, and every
number traces back to a verbatim quote and a page in the refereed paper it came from.

**Status:** prototype. One star (η Car) is curated, from 15 papers published 2006–2026.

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
2. **A model proposes, a script checks.** The model (Gemini) extracts. A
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

## Pipeline

```
ADS query ─► corpus/bibcodes.txt ─► fetch_corpus.py ─► corpus/pdf/*.pdf
                                                          │
                                           pdf_to_text.py ▼
                     corpus/text/<bib>.txt (reading order) + .layout.txt (tables)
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
make venv venv-md   # environment; exact versions in requirements.lock
make corpus    # needs an ADS token in ~/.ads/dev_key
make year Y=2025          # literature search and screening; stops for your check (docs/protocol.md)
make extract-year Y=2025  # after the check: full-text extraction, audit, SIMBAD star resolution
make extract   # needs Claude Code logged in (runs on the subscription)
make test      # offline tests (no network, no model calls)
make site      # audit + build data
make serve     # http://localhost:8765
```

The site is plain HTML/CSS/JS with no build step. You can also open
`site/index.html` directly from disk.

### Literature search, one year at a time

The corpus is built by the protocol in `docs/protocol.md`: an ADS class query
per publication year, screening on title and abstract, **your check of the
screening**, then one full-text read per paper that decides eligibility and
extracts everything, with every decision recorded and quoted. Years run from
2025 backwards, and each run resumes where it stopped.

**Requirements:** an ADS token in `~/.ads/dev_key`, Claude Code installed and
logged in (the model calls run on your Claude subscription, not a paid API
key), and the environment from `make venv`.

**1. Search and screen a year:**

```bash
make year Y=2025
```

This searches ADS, screens every hit on its title and abstract, and writes
`corpus/years/<Y>/summary.md` and `human_check.md`, then stops. If it is
interrupted (a usage limit, a closed laptop), run the same command again;
failed calls are retried and finished decisions are kept.

**2. Check the screening (you):** in `corpus/years/<Y>/human_check.md`, fill
the Verdict column with `agree` or `overturn` for every paper that passed
screening and for the random sample of exclusions. Nothing of the year is read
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

**How the model calls are contained** (`pipeline/llm.py`): each decision is one
`claude -p` call with no tools at all, so the model cannot read or write files,
run commands or browse; it can only return JSON, which must match the stage's
schema. Each call runs in an empty temporary directory with no MCP servers,
settings, hooks, plugins, skills or saved session, and with a fixed system
prompt that treats paper text as data. All file handling is done by the
pipeline's own scripts, and every quote is checked against the source by
string matching. Each decision records the model, effort, CLI version, session
id, prompt hash and token usage.

**Models:** screening runs on Claude Sonnet 5.5, full-text extraction on Claude
Opus 5.5 (more complete in the recall pilot; see the sixth decision in
`docs/status-review-2026-09-30.md`).

**Usage:** a year takes roughly $5–7 in list-price equivalent (screening about $0.015 per
abstract, about $1 per included paper for extraction with the completeness pass),
which counts against your plan's usage
limits rather than being billed.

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

- [ ] Known-answer set: 10–15 papers extracted by hand; measure what Gemini gets right and what it misses before scaling.
- [ ] Second-model cross-check (e.g. Claude) and a review queue for disagreements.
- [ ] Identifiers: SIMBAD for stars, CDMS species tags for molecules, frequencies matched against Splatalogue.
- [ ] Scale to the queued stars (AG Car, HD 87643, HR 5171 A, IRC +10420, AFGL 2343, VY CMa, AFGL 2298), then the ULISSES sample.
- [x] Comparison views: raw inventory matrix, and a coverage-aware matrix per spectral band.
- [ ] Re-extract the corpus under the 2026-09-30 contract, so that the band comparison has coverage for every paper.
- [ ] Versioned data release (Zenodo + VizieR) and an accompanying paper.
