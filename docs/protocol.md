# Literature search and screening protocol

Version 2, 2026-09-30. Any change to this document is dated and versioned
here; each year's records name the protocol and query version they were made
under.

Changes:
- **v2 (2026-09-30):** no starting set of stars. Phase 1 searches every year with
  the class query only, and the star list is derived from the included papers.
  Name queries run in phase 2, for every discovered star alike. Screening and
  full-text prompts no longer see the atlas's star list. Recall is reported for
  the class query alone. Reason: v1 ran name queries for the stars already in
  the atlas, which gave them a second route into the corpus that newly found
  stars did not have, and made the recall check circular. The 2025 run under
  v1 (commit 11f1bab) is superseded.
- **v1 amendment (2026-09-30):** abstracts are stored in a local, gitignored
  `abstracts.json` rather than in the committed results.
- **v1 (2026-09-30):** first version.

The search follows the usual stages of a systematic review (PRISMA):
identification → screening (title and abstract) → eligibility (full text) →
inclusion. It runs in two phases:

1. **Discovery.** One publication year at a time, from 2025 backwards, with the
   class query Q1 only, so it can stop and resume at any year boundary. A year
   is **done** when every hit has a final decision, the human check has passed
   and its summary is generated.
2. **Completion.** Once discovery is done for every year, every star studied by
   an included paper gets a name query Q2 over the whole year range, and the
   reference lists of all included papers are checked. New hits go through the
   same screening and full-text stages, recorded in their year's folder as
   phase-2 papers.

No star gets a search of its own before it has been discovered, so every star
in the corpus entered the same way. `pipeline/stars.json` is the site's display
list; it is not an input to the search.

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

For each year Y, run Q1 with `year:Y` (phase 1), on the date recorded in the
year's `query.md`. The record of identification is the **result list**
(bibcodes, titles, abstracts, hit counts), not the query string: ADS's index
changes, so re-running the same string later can return different hits.

**Query version 2** (Q1 and Q2 strings unchanged from version 1; what changed is when Q2 runs)

Both queries are restricted to ADS's astronomy collection and journal articles.
Without that filter, "LBV" (laminar burning velocity), "RSG" and "ammonia" pull
in combustion, chemistry and biology papers: a 2025 test returned 120 hits,
about half of them outside astronomy.

Q1, discovery by stellar class (phase 1):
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

Q2, per object (phase 2), for every star studied by an included paper. Its names
are the names used in the included papers plus the identifiers SIMBAD lists
for the resolved object; the names used for each star are recorded with its
query:
```
collection:astronomy doctype:article property:refereed year:Y
(title:(<names>) OR abs:(<names>))
abs:(molecul* OR "CO" OR SiO OR HCN OR NH3 OR ammonia OR "H2" OR H2O OR chemistry
     OR "SO2" OR "SO" OR submillimeter OR millimeter OR ALMA OR IRAM OR APEX OR SMA
     OR "Plateau de Bure" OR NOEMA OR Herschel OR JWST OR Spitzer)
```

Each hit records the query and phase that returned it. A phase-2 hit already
decided in phase 1 is not screened again.

Test counts (2026-09-30): Q1 returns 61 hits in 2025, 61 in 2024, 42 in 2015
and 40 in 2006. Q1 alone found every corpus paper of 2023–2024 and missed two of
2022: an η Car paper that names no stellar class, and the telluric control.
Phase 2 is what recovers papers like these, for every discovered star alike.

**Other sources**, recorded separately with how each paper was found (never
merged silently into the query hits):
- *citation* (phase 2): papers found in the reference lists of included papers
  (`source: citation:<bibcode>`), checked for every included paper alike.
- *known*: papers already in the corpus that neither phase found. They are
  listed for the record but enter the corpus only if they pass screening like
  any other paper.

## Screening (title and abstract)

Each hit gets one decision: **include**, **maybe** or **exclude**. Both
*include* and *maybe* go on to full text; screening leans towards *maybe*,
because abstracts often leave out molecules reported in the body.

Every decision carries:
- a **reason code** (below; `IN` for include, `MAYBE` for maybe);
- a **verbatim quote** from the title or abstract supporting it, checked by a
  deterministic script, like the extraction quotes;
- the **target stars**, as written in the paper. The screener is not shown
  any list of known stars. Names are resolved to objects in phase 2.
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
- **included**, with its target stars and the molecules observed; this is what enters extraction;
- **excluded**, with one of the codes above and a verbatim quote from the full text;
- **no full text**: an outcome, not an exclusion. The paper stays listed until a
  PDF is added by hand to `corpus/pdf/`.

The stars named by included papers form the **discovered star list**, with
the papers each was found in. It feeds phase 2 and the site's curation queue.

## Recall check

The papers already in the corpus are a known-item test. They were found by name
searches, so they test the class query without being its input. For each year,
the summary reports how many of that year's corpus papers **Q1 alone** returns,
and lists each miss with its cause. Misses caused by a query gap lead to a new,
versioned query and a re-run of the year. Other misses wait for phase 2.

After phase 2, the final report gives the papers phase 2 added and those only
found as *known*. These counts measure what the class query misses.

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

## Open points

- Q1 still returns off-topic astronomy (stellar population synthesis, supernova
  spectra, planetary nebulae, WR binaries as black-hole progenitors). At about
  60 hits a year this is screened out rather than excluded in the query, which
  keeps the query simple and its recall auditable.
- `ring nebula` also matches planetary nebulae. These are screened out as
  `EX-TARGET` rather than excluded in the query.
- Resolving names in phase 2 (SIMBAD, and names SIMBAD does not know, such as
  M31 catalogue designations) is specified before phase 2 starts.
- A star never described in class terms by any paper cannot be discovered. The
  known-item recall of Q1 measures this limit.
