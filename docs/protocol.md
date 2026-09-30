# Literature search and screening protocol

Version 1, 2026-09-30. Amended 2026-09-30: abstracts are stored in a local,
gitignored `abstracts.json` rather than in the committed results. Any change to this document is dated
and versioned here; each year's records name the protocol and query version
they were made under.

The search follows the usual stages of a systematic review (PRISMA):
identification → screening (title and abstract) → eligibility (full text) →
inclusion. It runs one publication year at a time, from 2025 backwards, so it
can stop and resume at any year boundary. A year is **done** when every hit has
a final decision and its summary is generated.

## Scope

Papers that report **their own observations** (new data, or a reanalysis of
existing data) of **molecules** (detections, tentative detections or upper
limits) in the **circumstellar environment** of an **evolved massive star**.

- **Stars:** luminous blue variables and candidates, yellow hypergiants and
  post-red supergiants, red supergiants, B[e] supergiants, Wolf-Rayet stars,
  and other evolved massive stars (e.g. peculiar Oe supergiants). Galactic and
  extragalactic.
- **Circumstellar environment:** winds, shells, ejecta, discs and tori, and
  extended molecular atmospheres ("MOLspheres"). **Included:** molecular gas in
  WR wind bubbles and ring nebulae, and swept-up gas associated with the star.
  Its origin (ejecta, swept-up, uncertain) is recorded at extraction.
- **Molecules:** as in the extraction contract (`pipeline/prompt.md`):
  molecules and molecular ions; not atoms, ions, recombination lines or dust.
- **Paper types:** refereed research articles.

Out of scope for version 1:
- **Maser-only papers.** Papers reporting maser lines together with thermal
  molecular lines are included, and extraction takes the thermal part.
- **Theory-only papers:** chemical or dynamical models, simulations or
  laboratory spectroscopy without new or reanalysed observations of the star.

## Identification

For each year Y, run every query below with `year:Y`, on the date recorded in
the year's `query.md`. The record of identification is the **result list**
(bibcodes, titles, abstracts, hit counts), not the query string: ADS's index
changes, so re-running the same string later can return different hits.

**Query version 1**

Both queries are restricted to ADS's astronomy collection and journal articles.
Without that filter, "LBV" (laminar burning velocity), "RSG" and "ammonia" pull
in combustion, chemistry and biology papers: a 2025 test returned 120 hits,
about half of them outside astronomy.

Q1, discovery by stellar class (finds stars not yet in the atlas):
```
collection:astronomy doctype:article property:refereed year:Y
abs:("luminous blue variable" OR LBV OR "yellow hypergiant" OR hypergiant
     OR "yellow supergiant" OR "post-red supergiant" OR "red supergiant" OR RSG
     OR "B[e] supergiant" OR "B[e] star" OR "sgB[e]" OR "Wolf-Rayet" OR "WR star"
     OR "WR nebula" OR "ring nebula" OR "evolved massive star" OR "massive evolved star")
abs:(molecul* OR "CO" OR "carbon monoxide" OR SiO OR HCN OR HNC OR "HCO+" OR "N2H+"
     OR NH3 OR ammonia OR H2O OR water OR "SO" OR SO2 OR "CN" OR "H2" OR TiO OR AlO
     OR chemistry OR bandhead OR "band head")
```

Q2, per object, for every star in `pipeline/stars.json` (curated and queued),
using its name and aliases from that file:
```
collection:astronomy doctype:article property:refereed year:Y
(title:(<names>) OR abs:(<names>))
abs:(molecul* OR "CO" OR SiO OR HCN OR NH3 OR ammonia OR "H2" OR H2O OR chemistry
     OR "SO2" OR "SO" OR submillimeter OR millimeter OR ALMA OR IRAM OR APEX OR SMA
     OR "Plateau de Bure" OR NOEMA OR Herschel OR JWST OR Spitzer)
```

The year's hits are the union of Q1 and Q2, deduplicated by bibcode. Each hit
records which queries returned it.

Test counts (2026-09-30):
- Q1: 61 hits in 2025, 61 in 2024, 42 in 2015, 40 in 2006.
- Q2: 8 hits in 2025 across the ten listed stars, before deduplication.

Q1 alone found every corpus paper of 2023–2024. It missed two of 2022: an
η Car paper that names no stellar class, and the telluric control. Q2 is what
catches papers like these, so the recall check applies to the union.

**Other sources**, recorded separately with how each paper was found (never
merged silently into the query hits):
- *citation*: papers found in the reference lists of included papers
  (`source: citation:<bibcode>`).
- *known*: papers already in the corpus that the queries missed.

## Screening (title and abstract)

Each hit gets one decision: **include**, **maybe** or **exclude**. Both
*include* and *maybe* go on to full text; screening leans towards *maybe*,
because abstracts often leave out molecules reported in the body.

Every decision carries:
- a **reason code** (below; `IN` for include, `MAYBE` for maybe);
- a **verbatim quote** from the title or abstract supporting it, checked by a
  deterministic script, like the extraction quotes;
- the **target stars** named (star ids from `stars.json`, or the name as
  written for a star not yet listed);
- the **screener**: model and prompt hash, or a person.

Exclusion reason codes:

| Code | Meaning |
|---|---|
| `EX-NOMOL` | No molecular observations: continuum, atomic or ionised gas only |
| `EX-PHOT` | Photospheric molecular bands only (spectral classification, T_eff); MOLspheres are included |
| `EX-MASER` | Maser lines only |
| `EX-THEORY` | Models, simulations or laboratory work without new or reanalysed observations of the star |
| `EX-CITED` | Molecules only cited from other works, including reviews |
| `EX-TARGET` | Not an evolved massive star (AGB, post-AGB, YSO, PN, low-mass star), or the star is only a comparison |
| `EX-ISM` | Molecular gas attributed to unrelated interstellar or foreground material |
| `EX-TYPE` | Not a research article (erratum, thesis, catalogue note, conference abstract) |

**Human check:** the user reviews a sample of each year's model exclusions: all
of them in years with 30 hits or fewer, otherwise at least 10% (minimum 10),
drawn at random with a recorded seed. Disagreements are recorded; if more than
one in the sample is overturned, the year is re-screened after the criteria
or prompt are fixed.

## Eligibility (full text)

Only *include* and *maybe* papers are fetched. Outcomes:
- **included**, with its target stars; this is what enters extraction;
- **excluded**, with one of the codes above and a verbatim quote from the full text;
- **no full text**: an outcome, not an exclusion. The paper stays listed until a
  PDF is added by hand to `corpus/pdf/`.

A star named by an included paper but missing from `stars.json` is added to the
curation queue, with the paper as its first source.

## Recall check

The papers already in the corpus are a known-item test. For each year, every
corpus paper of that year must appear among the query hits. Each miss is
recorded in the year's summary with its cause. If the cause is a query gap,
the query is fixed and versioned, and the year is re-run under the new
version. The miss is also listed under *known*.

## Records

One folder per year:
```
corpus/years/<Y>/
  query.md          # query and protocol versions, exact strings, run date, hit counts per query
  ads_results.json  # raw ADS results: bibcode, title, metadata, queries that returned it
  abstracts.json    # the abstracts screened (local only, gitignored: publisher text)
  screening.jsonl   # one line per hit: decision, code, quote, targets, screener
  fulltext.jsonl    # one line per paper sent to full text: outcome, code, quote, targets
  summary.md        # generated: flow counts, exclusions by code, recall check, human-check result
```

`corpus/bibcodes.txt` (the extraction input) is generated from the included
papers of all done years; it is not edited by hand. The screening decisions
made before this protocol stay in `corpus/ads_query.txt` as history. The papers
concerned are re-screened under this protocol when their year is processed.

## Order of work

1. 2025, then 2024, and so on backwards. The stop year is set by the user
   (initially 2006, the start of the current corpus).
2. 2026 last, marked incomplete with its run date, and re-run once the year is over.

## Open points for version 1

- Q1 still returns off-topic astronomy (stellar population synthesis, supernova
  spectra, planetary nebulae, WR binaries as black-hole progenitors). At about
  60 hits a year this is screened out rather than excluded in the query, which
  keeps the query simple and its recall auditable.
- `ring nebula` also matches planetary nebulae. These are screened out as
  `EX-TARGET` rather than excluded in the query.
- Chasing citations (*other sources*) runs once per year, after that year's
  full-text stage.
