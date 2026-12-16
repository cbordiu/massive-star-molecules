# Literature search and screening protocol

Version 11, 2026-12-14. Any change to this document is dated and versioned
here; each year's records name the protocol and query version they were made
under.

Changes:
- **v11 amendment (2026-12-16):** papers added as *known* stay in the atlas, flagged, and the published review leaves them out of its counts. There
  are two, 2006ApJS..163..173G and 2015A&A...580A..36D. Reason: they come
  from the hand-selected prototype, not from Q1 or Q2, so counting them would
  mix a hand selection into the results of the search. The atlas is a living
  resource and can hold papers found in other ways, if they pass the same
  screening, human check, extraction and audit. The review reports both as
  known misses of the search. `build_site.py` marks these papers
  (`outside_search`, with where each came from) and counts them per year
  (`known`); the site labels them and can filter them out. Queries, screening
  and extraction are unchanged.
- **v11 (2026-12-14):** query version 6. Q1 and Q2 add the molecule terms
  `OH` and `hydroxyl`, and Q1 adds `maser` and `masers` (Q2 has had them
  since v9, which left Q1's terms unchanged). Every phase-1 year (1975–2026)
  is searched again with Q1 and every star with Q2; the new hits are merged
  into each year (`search.py --update`): hits already screened keep their
  decisions and verdicts, and only the new hits are screened and, if they
  pass, added to the human check. Reason: maser papers are in scope since
  v5, yet neither query named OH, the molecule of the 1612, 1665 and
  1667 MHz masers, and Q1 did not name masers at all; the atlas's OH records
  came in through other terms. A probe of the recall check (2026-12-14,
  counts only, nothing screened; `docs/q2-probe-2026-12-14/`) found that the
  prototype corpus's 2015A&A...580A..36D (VY CMa, TiO2, ALMA) was lost when
  v9 dropped Q2's band and facility terms (ADS matches `TiO` to *TiO*, not
  *TiO2*), and that 2006ApJS..163..173G (η Car, HST/STIS) names no molecule
  in its abstract, so no title or abstract query finds it. The probe tested
  in Q2 the band and facility terms of query version 4 and 36 molecule terms
  for species the atlas holds and the queries do not name. New hits (not
  returned by query version 5):

  | Added to Q2 | New hits | What they are |
  |---|---:|---|
  | Band and facility terms (query version 4) | 95 | mostly continuum, dust, transients and imaging |
  | `OH`, `hydroxyl` | 18 | among them OH maser surveys the `maser` term missed |
  | Other molecule terms that ADS searches as formulas | 3 | |
  | `AlF`, `ScO`, `NaCl`, `NS`, `NH`, `CH`, `SH`, `SiN`, `PN` | 480 | ADS matches *alf* (alpha), *Sco*, *neutron star*, *planetary nebula*… |

  The band and facility terms stay out (v9). Of the molecule terms only OH is
  added: most of the others cannot be searched in ADS as a formula, and those
  that can brought 3 hits. Q1 over 1975–2026 with OH, hydroxyl, maser and
  masers: 77 new hits (maser alone: 13, most of them also matched by OH),
  about two thirds of them on galaxies' oxygen abundances, because ADS
  matches `OH` to *O/H*; restricting the term to `"OH maser"` would lose
  thermal OH lines, and the off-topic hits are cheap to exclude. Q2 with OH:
  5 more, all before 2000. Other maser molecules were tested in Q1:
  `methanol OR CH3OH` brought 1 hit (a star-forming region), and
  `"HCN maser"`, `"NH3 maser"`, `"H2S maser"` and `"SiS maser"` none; SiO
  and H2O are already terms. The two prototype papers enter through Other
  sources (*known*) and are screened like any other hit; the change was not
  made to catch them (OH finds neither), and they still count as misses in
  the recall check. The name rule leaves out `a Her` (α Her), a name an
  extraction added after the Q2 run of 2026-11-06, which matched 718
  off-topic hits (Hercules X-1, the Hercules cluster).
- **v10 (2026-11-14):** phase 2 is the name query Q2 alone; the reference
  lists of included papers are not checked, and the *citation* source is not
  used. Query versions are unchanged. Reasons: (1) PRISMA 2020 lists citation
  searching as an optional other method, not a required step; the final report
  states that it was not done. (2) Q2 already targets what citation searching
  mostly recovers, papers that name a star but not its class: it found 496
  hits phase 1 had not, and all 7 prototype papers Q1 missed. (3) With 410
  included papers and some tens of references each, it would bring several
  thousand candidates, each needing two screener calls and a human check, for
  few papers the two queries do not already reach. (4) ADS has no reference
  list for many scanned papers from before about 1980, so the check could not
  cover every included paper alike. Known limit: papers on samples or clusters
  that name neither a class nor each star in the abstract are missed by both
  queries (v9: Q2 recalls about half the star–paper pairs of phase 1); the
  recall check reports them as *known* misses where the prototype corpus
  shows them.
- **v9 (2026-11-06):** query version 5, Q2 only (Q1 is unchanged, so no
  phase-1 year is searched again). Q2 takes Q1's molecule terms plus `maser`
  and `masers`, in place of its own molecule, band and facility terms
  (submillimeter, millimeter, ALMA, IRAM, APEX, SMA, Plateau de Bure, NOEMA,
  Herschel, JWST, Spitzer); it leaves out ADS's earth-science collection; and
  its names follow a name rule (Identification): names ADS cannot search as
  a phrase are searched only together with a class term. Maser papers are
  in scope since v5; Q2 is the query that reaches them, by star name, and Q1
  keeps its terms. Reason: an ADS probe of Q2 for all 241 discovered stars
  (2026-11-04, no year limit, nothing screened; `docs/q2-probe-2026-11-04/`)
  found that most off-topic hits came from names, not topic terms. ADS drops
  a leading single letter or stopword from a phrase, so `S 65`, `W 20`, `S18`,
  `MY Cep`, `k Cep` and `a Ori` matched a number or a constellation alone
  (stratospheric ozone, Mars, Cepheus A); `Antares` matched the ANTARES
  neutrino telescope; and `collection:astronomy` includes GeoRL, JGR and
  P&SS, which Q1's class terms had kept out. SIMBAD pads identifiers
  (`HD   6884`), which broke the phrase and matched about 3,300 papers per HD
  star until the spaces were collapsed. New hits (not phase-1 hits) and recall
  of the (star, included paper) pairs of phase 1, out of 528:

  | Q2 variant | New hits | Before 1975 | 1975–1999 | 2000–2026 | Recall |
  |---|---:|---:|---:|---:|---:|
  | Query version 4 | 889 | 36 | 332 | 521 | 239 |
  | Molecule terms only, no band or facility terms | 727 | 31 | 308 | 388 | 236 |
  | Q1's molecule terms + maser | 946 | 47 | 380 | 519 | 245 |
  | … without earth science | 903 | 46 | 372 | 485 | 245 |
  | … with the name rule (**version 5**) | **533** | 37 | 224 | 272 | **245** |

  Version 5 loses none of the included papers version 4 or the other variants
  find. The band and facility terms mostly brought instrument, photometry and
  X-ray papers. Recall stays near half for every variant: papers on samples
  and clusters often do not name each star in the abstract, so the reference
  lists of included papers (Other sources) are part of phase 2, not an extra.
- **v8 (2026-10-18):** the stop year of phase 1 is 1975 (it was 1986).
  Query version 4 is unchanged. Reason: an ADS probe of Q1 for 1968–1996
  (2026-10-18, counts only, nothing screened) found that before 1975 Q1
  returns 0–3 hits a year and ADS has abstracts for only 31–57% of refereed
  papers, against 64–76% for 1975–1985, where Q1 returns 2–12 hits a year
  (84 in all). The circumstellar radio lines begin around 1968 (OH masers in
  NML Cyg and VY CMa), but Q1 does not reach them: the early papers name the
  star or call it an "infrared star", "OH/IR object" or "M supergiant", not
  by the class terms of Q1. The discovery of OH in NML Cyg
  (1968AJS....73R.209W, with a 2,014-character abstract) and the first stellar
  SiO masers (1974ApJ...192L..97B, 1975ApJ...197..329S) are not Q1 hits. 1975 is where Q1 still returns hits
  and most papers have abstracts; papers before it, and those Q1 misses after
  it, are left to phase 2 (name queries and reference lists). In the same
  probe, of refereed papers naming one of 13 well-known stars in the title
  and a molecule in the abstract, Q1 returned 4 of 66 for 1968–1985, 1 of 43
  for 1986–1996 and 24 of 73 for 1997–2007 (an unscreened control set, some
  of it off topic).
- **v7 (2026-10-02):** query version 4. The molecule terms of Q1 and Q2
  add `12CO` and `13CO`. Reason: the recall check of 2017 missed
  2017ApJ...842...79M (η Car, Homunculus), whose abstract names its class
  ("luminous blue variable") but writes its molecules as <SUP>12</SUP>CO and
  <SUP>13</SUP>CO; ADS indexes these as `12co` and `13co`, which the term
  "CO" does not match. Over 2017–2025 (ADS, 2026-10-02) the terms add 3 Q1
  hits: that paper, 2025AJ....169..230H (VY CMa) and one off topic. Q2 gets
  the same terms, since it has not run yet. As for v6, every year searched is
  searched again, earlier decisions stand, and only new hits are screened; the
  2017 paper no longer tests Q1.
- **v6 (2026-10-02):** query version 3. Q1 adds the class phrase
  "evolved massive binary". Reason: the recall check of 2020 missed
  2020MNRAS.499.5269G (η Car, Herschel lines), whose abstract calls the star
  "the evolved massive binary star", which the exact phrase "evolved massive
  star" does not match. Looser forms were tested in ADS (2026-10-02, 2017–2025)
  and rejected: `"evolved massive"` added 49 hits, 48 of them off topic, because
  ADS stems it to match "evolution of massive" (galaxies, white dwarfs, black
  holes); proximity operators are refused inside the Q1 field query. The
  added phrase brings 3 hits over 2017–2025: that paper and two on massive
  binaries. Every year already searched is searched again under v3; hits
  screened under v2 keep their decisions and verdicts, and only the new hits
  are screened and, if they pass, added to the human check. The 2019 miss,
  2019MNRAS.490.1570B (η Car, ALMA), names no stellar class at all and is
  left to phase 2 (a name query); Q1 takes no star names (v2). Because the
  change was made to catch a known paper, that paper no longer tests Q1: the
  2020 summary keeps the miss under v2 and its cause.
- **v5 (2026-10-01):** maser-only papers are in scope. Maser lines count as
  molecular observations; they are recorded for the inventory (species,
  transitions, facility, searches) with `emission: maser` and no quantities,
  except the upper limit of a maser search that found nothing. Papers with
  both maser and thermal lines keep both, in one record per species
  (`thermal_and_maser`). The screening prompt is unchanged, so every year is
  screened the same way: `EX-MASER` stays a screening code, and the gate now
  routes it to full text like a pass, marked **maser** in the human check. An
  exclusion verdict given under the old rule to a maser-coded paper is asked
  again, as a passed paper; other verdicts stand. `EX-MASER` is no longer an
  eligibility code at full text. Reason: the atlas compares inventories, and a
  maser detection shows the molecule is in the envelope; excluding masers left
  stars such as VX Sgr and VY CMa without SiO, H2O or OH records from those
  papers. The earlier exclusion had no recorded reason. Expected volume
  (ADS counts, 2026-10-01, 2006–2025, Q1 filters): stellar-class abstracts
  that mention masers, 58 (46 already Q1 hits), about 3 a year; name searches
  add more in phase 2 (VY CMa 20, VX Sgr 16, NML Cyg 6, S Per 4, Betelgeuse 3),
  so about 60–120 maser papers in all, mostly VLBI monitoring of a few red
  supergiants. Extractions made before v5 hold thermal lines only and have no
  `emission` field; readers treat them as `thermal`.
- **v4 (2026-10-01):** screening has two independent screeners: Claude
  Sonnet 5.5 (screener A, as before) and OpenAI gpt-6.1-sol through the Codex
  CLI (screener B). Each decides every hit on its own, from the same prompt,
  schema and criteria, without seeing the other's decision. A paper goes to
  full text if either screener passes it. The human check covers every paper
  either screener passes, flags the disagreements, and samples only the
  exclusions both screeners agree on. Each year's summary reports the
  agreement between the screeners (Cohen's κ) and each screener's errors
  against the human verdicts. Extraction is unchanged (one model, Opus 5.5).
  Reason: with one screener, an exclusion it got wrong outside the human
  sample was never seen, and its error rate could not be measured; PRISMA 2020
  (item 8) asks how many reviewers screened each record and whether they
  worked independently. A second model from another family makes errors less
  correlated with the first's than a second Claude model would. Years screened
  under v3 (2017–2025) get screener B retroactively: for 2024 and 2025, whose
  checks have passed, papers that B passes and A excluded are added to the
  check as new rows, the sample of joint exclusions is topped up to its size,
  and existing verdicts are kept, each read by the section it was listed in;
  for 2017–2023 the check is regenerated before any verdict is filled.
  Implemented in `screen.py --screener A|B`, `gate.py` and `year_summary.py`
  (2026-10-01); `make year Y=<year>` runs B on a year already screened by A.
- **v3 (2026-09-30):** the human check follows screening directly and is an
  enforced gate: nothing reads a full text for a year whose check has not
  passed. Eligibility and extraction are one full-text read per paper, not
  two: the extraction call decides eligibility (with code and quote), names
  the targets, and extracts molecules, searches and the stellar parameters the
  paper states. Stellar parameters carry a citation (paper, and the work they
  are adopted from), not a quote. Stars are resolved in SIMBAD after
  extraction. The human check also lists the included papers. Reason: v2 read
  each paper twice and spent full-text effort before the screening it depends
  on was checked.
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
   class query Q1 only, so it can stop and resume at any year boundary. Per
   year: search → screening by two independent screeners → **human check
   (gate)** → full-text extraction → audit → star resolution. A year is **done** when its human check has passed
   and every paper that passed screening has a full-text outcome.
2. **Completion.** Once discovery is done for every year, every star studied by
   an included paper gets a name query Q2 over the whole year range. New hits
   go through the same screening and full-text stages, recorded in their
   year's folder as phase-2 papers. Reference lists of included papers are
   not checked (v10).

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

- **Masers** (from v5): maser lines count as molecular observations, alone or
  with thermal lines. They are recorded for the inventory, without quantities.

Out of scope:
- **Theory-only papers:** chemical or dynamical models, simulations or
  laboratory spectroscopy without new or reanalysed observations of the star.

## Identification

For each year Y, run Q1 with `year:Y` (phase 1), on the date recorded in the
year's `query.md`. The record of identification is the **result list**
(bibcodes, titles, abstracts, hit counts), not the query string: ADS's index
changes, so re-running the same string later can return different hits.

**Query version 6** (v11, 2026-12-14: Q1 and Q2 add OH and hydroxyl, Q1 adds maser and masers; v9, 2026-11-06: Q2 takes Q1's molecule terms plus maser, leaves out earth science, and follows the name rule; v7: Q1 and Q2 add the molecule terms 12CO and 13CO; v6: Q1 adds "evolved massive binary". Version 2 had the Q1 and Q2 strings of version 1 and changed when Q2 runs. Q1 is the same in versions 4 and 5)

Both queries are restricted to ADS's astronomy collection and journal articles.
Without that filter, "LBV" (laminar burning velocity), "RSG" and "ammonia" pull
in combustion, chemistry and biology papers: a 2025 test returned 120 hits,
about half of them outside astronomy. Q2 also leaves out the earth-science
collection, which overlaps the astronomy one (GeoRL, JGR, P&SS).

Q1, discovery by stellar class (phase 1):
```
collection:astronomy doctype:article property:refereed year:Y
abs:("luminous blue variable" OR LBV OR "yellow hypergiant" OR hypergiant
     OR "yellow supergiant" OR "post-red supergiant" OR "red supergiant" OR RSG
     OR "B[e] supergiant" OR "B[e] star" OR "sgB[e]" OR "Wolf-Rayet" OR "WR star"
     OR "WR nebula" OR "ring nebula" OR "evolved massive star" OR "massive evolved star"
     OR "evolved massive binary")
abs:(molecul* OR "CO" OR "carbon monoxide" OR SiO OR HCN OR HNC OR "HCO+" OR "N2H+"
     OR NH3 OR ammonia OR H2O OR water OR "SO" OR SO2 OR "CN" OR "H2" OR TiO OR AlO
     OR chemistry OR bandhead OR "band head" OR 12CO OR 13CO OR OH OR hydroxyl
     OR maser OR masers)
```

Q2, per object (phase 2), for every star studied by an included paper, over
the years of phase 1 (1975–2026; `Q2_years`, one query per star with
`year:1975-2026`), with its names split by the name rule below into `<names>` and `<context names>`
(a part with no names is left out):
```
collection:astronomy doctype:article property:refereed year:Y -collection:earthscience
(title:(<names>) OR abs:(<names>)
 OR ((title:(<context names>) OR abs:(<context names>))
     abs:(<the class terms of Q1> OR supergiant OR supergiants)))
abs:(molecul* OR "CO" OR "carbon monoxide" OR SiO OR HCN OR HNC OR "HCO+" OR "N2H+"
     OR NH3 OR ammonia OR H2O OR water OR "SO" OR SO2 OR "CN" OR "H2" OR TiO OR AlO
     OR chemistry OR bandhead OR "band head" OR 12CO OR 13CO OR maser OR masers
     OR OH OR hydroxyl)
```

**Name rule** (v9). The names of a star are recorded with its query, with
the reason for each name left out or moved to `<context names>`.
1. *Sources:* the names used in the included papers, the star's display name,
   SIMBAD's main identifier, and the SIMBAD identifiers from the HD, HR, HIP,
   IRAS, IRC, AFGL (RAFGL, CRL), MWC, Hen, WR and OH catalogues, variable-star
   names (`V*`), Bayer and Flamsteed names (`*`) and `NAME` entries. Other
   catalogues (Gaia, 2MASS, TIC, WISE…) are left out: in the probe they added
   no hit. SIMBAD's prefixes (`V*`, `*`, `NAME`) are dropped and runs of
   spaces collapsed (`HD   6884` → `HD 6884`).
2. *Left out:* names garbled by a text layer (`<rCMa`, `a Ori`, `A Vel`),
   when the star's correct names are in the list.
3. *Context names:* names ADS cannot search as a phrase are searched only
   together with a class term: one letter and a number (`S18`, `W 20`,
   `S 65`, `F10`); a name whose first word is a single Latin letter or an
   ADS stopword (`S Per`, `W Per`, `k Cep`, `MY Cep`, `AS 320`); and names
   that are also common words or names of other things (`Antares`). A name
   led by a stopword is also matched exactly (`=title:`, `=abs:`), so the
   stopword is kept. Greek-letter names (`α Ori`, `η Car`) search well and
   are ordinary names.
4. *Check before screening:* each name's hit count is recorded with the
   star's query. A name whose hits are mostly off topic on a look at their
   titles is moved to context names or left out, with the reason.

Each hit records the query and phase that returned it. A phase-2 hit already
decided in phase 1 is not screened again.

Test counts (2026-09-30): Q1 returns 61 hits in 2025, 61 in 2024, 42 in 2015
and 40 in 2006. Q1 alone found every corpus paper of 2023–2024 and missed two of
2022: an η Car paper that names no stellar class, and the telluric control.
Phase 2 is what recovers papers like these, for every discovered star alike.

**Other sources**, recorded separately with how each paper was found (never
merged silently into the query hits):
- *citation*: not used from v10 (reference lists of included papers are not
  checked; see Changes).
- *known*: papers already in the corpus that neither phase found. They are
  listed for the record but enter the corpus only if they pass screening like
  any other paper. Each is added to its year's hits with `queries: ["known"]`
  and where it came from (`search.py --known`, v11). They are in the
  atlas, flagged, and outside the counts of the published review (v11
  amendment).

## Screening (title and abstract)

Each hit gets one decision from each of two screeners: **include**,
**maybe** or **exclude**. Both *include* and *maybe* count as passing;
screening leans towards *maybe*, because abstracts often leave out molecules
reported in the body.

| Screener | Model | Interface |
|---|---|---|
| A | Claude Sonnet 5.5 (`claude-sonnet-5-5`), low effort | Claude Code print mode (`claude -p`) |
| B | OpenAI gpt-6.1-sol (`gpt-6.1-sol`), medium effort | Codex CLI (`codex exec`) |

- **Independence.** Both screeners get the same prompt
  (`pipeline/screen_prompt.md`), schema (`pipeline/screen_schema.json`),
  title and abstract. Neither sees the other's decision, and neither is shown
  any list of known stars.
- **Containment.** Both calls go through `pipeline/llm.py`, in an empty
  temporary directory, returning JSON only. Claude Code runs with no tools at
  all. The Codex CLI has no such switch, so it runs in a read-only sandbox with
  every tool, web search and plugin disabled one by one, and an answer that
  shows any tool use is rejected.
- **Routing.** A paper goes to full text if *either* screener passes it (the
  union). A paper both screeners exclude goes to full text only if the human
  check overturns the exclusion.
- **Disagreement** means one screener passes the paper and the other excludes
  it. Two exclusions with different codes are not a disagreement for routing,
  but they are counted in the summary.
- **Agreement** is reported per year and pooled over all years, on the binary
  pass/exclude decision: the raw agreement, Cohen's κ, and the count of
  disagreements in each direction.

Every decision carries:
- a **reason code** (below; `IN` for include, `MAYBE` for maybe);
- a **verbatim quote** from the title or abstract supporting it, checked by a
  deterministic script, like the extraction quotes;
- the **target stars**, as written in the paper. The screener is not shown
  any list of known stars. Names are resolved to objects in phase 2.
- the **screener**: its letter (A or B), model, effort, CLI version and
  prompt and schema hashes, or a person.
- the **usage** of every attempt (tokens; Claude Code also reports a
  list-price equivalent, the Codex CLI does not).

Exclusion reason codes:

| Code | Meaning |
|---|---|
| `EX-NOMOL` | No molecular observations: continuum, atomic or ionised gas only |
| `EX-PHOT` | Photospheric molecular bands only (spectral classification, T_eff); MOLspheres are included |
| `EX-MASER` | Maser lines only. From v5 a screening code only: routed to full text, not an exclusion |
| `EX-THEORY` | Models, simulations or laboratory work without new or reanalysed observations of the star |
| `EX-CITED` | Molecules only cited from other works, including reviews |
| `EX-TARGET` | Not an evolved massive star (AGB, post-AGB, YSO, PN, low-mass star), or the star is only a comparison |
| `EX-ISM` | Molecular gas attributed to unrelated interstellar or foreground material |
| `EX-TYPE` | Not a research article (erratum, thesis, catalogue note, conference abstract) |

## Human check (gate)

Right after screening, the user reviews, in `human_check.md`:
- every paper that *either* screener passed (confirm or overturn), with both
  decisions shown and the disagreements marked; and
- a sample of the exclusions *both* screeners agree on: all of them in years
  with 30 hits or fewer, otherwise 10% (minimum 10), drawn at random with a
  recorded seed.

Each row gets `agree` or `overturn`, with a note for every overturn. Verdicts
are on the paper, not on a screener, and read by the section the row is
listed in: `agree` sends a paper listed as passed to full text and keeps a
paper listed as excluded out. A filled check is never rewritten; rows a later
screening adds are appended under their own heading. An overturned inclusion is dropped; an
overturned exclusion is sent to full text. If more than one sampled joint
exclusion is overturned, the criteria or prompt are fixed and the year is
re-screened. `extract.py` refuses a year whose check has not passed.

The verdicts score both screeners. For each screener, the summary reports the
papers it passed that the check dropped, and the papers it excluded that the
check kept (from disagreement rows and overturned joint exclusions). Errors
among unsampled joint exclusions are estimated from the sample's overturn
rate, and the estimate is reported with the number of papers it rests on.

## Full-text extraction (eligibility included)

Papers that passed screening and the human check are fetched (arXiv, else the
publisher; a PDF added by hand to `corpus/pdf/` is used as is) and converted to
Markdown. One model call per paper, following the extraction contract
(`pipeline/prompt.md`, `pipeline/schema.json`), returns:
- **eligibility**: included, or excluded with one of the codes above, with a
  verbatim quote and page;
- **targets**: the evolved massive stars with eligible molecular data, as written;
- the molecular **records** and **searches**, each tagged with its target, every
  value with its own verbatim quote (see the contract);
- **stellar parameters** of each target that the paper states (distance,
  luminosity, T_eff, masses, mass-loss rate…), each with its citation: this
  paper, and the work it is adopted from when the paper cites one. No quote;
  a deterministic check flags a value whose number does not appear in the paper.

A paper with no retrievable full text is recorded as **no full text**: an
outcome, not an exclusion, retried when a PDF is added.

The targets of included papers are resolved to stars in SIMBAD
(`pipeline/promote.py`, deterministic; hand fixes with reasons in
`pipeline/star_overrides.json`). They form the **discovered star list**, which
feeds phase 2 and the site.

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
  screening.jsonl   # one line per hit and screener: decision, code, quote, targets, screener
  human_check.md    # the user's verdicts: every paper either screener passed, a sample of joint exclusions
  summary.md        # generated: flow counts, screener agreement and errors, exclusions by code, recall check, gate status
```
and one file per paper that reached full text:
```
extractions/<bibcode>.json   # eligibility, targets, records, searches, stellar parameters, audit, provenance
```

`corpus/papers.json`, `corpus/bibcodes.txt` and `pipeline/stars.json` are
generated from the included papers; they are not edited by hand. The
hand-selected prototype corpus is archived in `archive/prototype-2026-09-30/`,
where it serves as the known-item recall test.

## Order of work

1. 2025, then 2024, and so on backwards. The stop year is set by the user
   (initially 2006, the start of the current corpus; 1986, then 1975 from v8).
2. 2026 last, marked incomplete with its run date, and re-run once the year is over.

## Open points

- Q1 still returns off-topic astronomy (stellar population synthesis, supernova
  spectra, planetary nebulae, WR binaries as black-hole progenitors). At about
  60 hits a year this is screened out rather than excluded in the query, which
  keeps the query simple and its recall auditable.
- `ring nebula` also matches planetary nebulae. These are screened out as
  `EX-TARGET` rather than excluded in the query.
- Q2 runs over 1975–2026, the years of phase 1 (decided 2026-11-06). Whether it
  should reach back further is not yet decided. Q1 misses most papers on
  well-known stars before about 2000 (v8), and the first circumstellar
  detections predate 1975, so phase 2 may need to reach back further than
  phase 1 does.
- The names Q2 uses are set by the name rule (v9). Names SIMBAD does not know,
  such as M31 catalogue designations, enter only as the papers write them.
- In the v9 probe, `α Her` still matched Hercules (moving groups, dwarf
  galaxies) as an ordinary name, and MY Cep kept some Cepheus star-formation
  hits as a context name. Screening removes these.
- The two screeners share a prompt, so a flaw in how the criteria are worded
  reaches both. Agreement between them measures model disagreement, not
  correctness; the human verdicts are what measure correctness.
- A star never described in class terms by any paper cannot be discovered. The
  known-item recall of Q1 measures this limit.
