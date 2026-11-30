# Consistency audit of the CSE Atlas database

You are auditing a database of molecular observations around evolved massive stars
(red supergiants, yellow hypergiants, LBVs, B[e] supergiants, Wolf-Rayet stars),
compiled from 409 refereed papers. Your job is to **find internal inconsistencies
across the whole database and write a report**. You fix nothing.

## What is in this folder

- `extractions/<bibcode>.json`: one file per paper read in full (502: 409 included,
  93 excluded at full text; `extraction.eligibility.decision`). Each included file
  holds `extraction.targets` (stars as written), `extraction.records` (one record per
  species per target per paper: `species`, `status` detected / tentative /
  not_detected, `emission` thermal / maser / both, `transitions`, `facility`,
  `observations` = indices into the paper's searches, `quantities`,
  `first_detection_claim`, `evidence` quote + page), `extraction.observations` (the
  searches: `facility`, `spectral_coverage`, `sensitivity`, `beam`, `targets`),
  `extraction.paper_notes` (the extractor's notes, including what it left out and
  why), and `extraction.stellar_parameters`. Records made before 2026-10-01 may lack
  `emission` (they are thermal).
- `site/data/atlas.js`: the built database (JSON after `window.ATLAS =`). Keys:
  `stars` (id, name, type = class, simbad_id, otype, aliases, ra/dec, overrides,
  type_source, params), `species` (key, parent, isotopologue, family, elements),
  `papers` (with `by_star.<star id>.observations`, where each search carries the
  derived fields `ghz` = frequency ranges in GHz, `ghz_from`, `telescopes`),
  `records` (with `star` = star id and `species` = normalised key). It is generated
  from the extractions by `pipeline/build_site.py` (species keys: `canonical()`;
  search frequencies: `coverage_ghz()`, `lines_ghz()`, `letter_bands_ghz()`,
  `search_coverage()`; telescopes and domains) and `pipeline/promote.py` (target
  names to star ids, with `pipeline/stars.json` and the hand overrides in
  `pipeline/star_overrides.json`).
- `corpus/text/<bibcode>.md`: the full text of each paper (Markdown, page markers).
  Open a paper only to confirm or refute a specific suspected issue; do not read
  the corpus wholesale.
- `docs/protocol.md` (scope and eligibility codes), `docs/star-classes-2026-11-23.md`
  (how classes were decided), `README.md` (design principles).

## Rules of the atlas that define "inconsistent"

- One record per species per target per paper, split only for components of a
  different origin. Isotopologues are separate species (13CO is not CO).
- "No record" is not "not detected": a species is not detected only when a record
  says so.
- Maser records carry no quantities.
- Each record points to the searches (`observations`) it came from; a search says
  where the paper looked (facility, spectral coverage, sensitivity, beam).
- Gas that the paper attributes to unrelated interstellar or foreground material is
  out of scope (EX-ISM); photospheric bands used for classification are out of scope.
- Values from different papers are never compared; you do not need to check
  numerical values against each other across papers.

## What to look for

Write small Python scripts (standard library only, in `report/scripts/`) to scan
the whole database, then judge each hit. Cover at least these categories:

A. **Species identity.** One molecule under two keys (synonyms, alternative
   formula orders, charge written differently); isotopologue flags or parents that
   are wrong; a `species_raw` that maps to the wrong key; groups written as species;
   keys that look like typos.
B. **Search frequencies (`ghz`) that do not follow from the coverage text or the
   facility.** Bandwidths, spectral-window widths, resolutions, velocity ranges or
   quantum numbers read as frequencies; a width read as a wavelength; OCR-merged
   ranges read as one number; a band that contradicts the facility (a near-IR
   spectrograph at UV frequencies, an optical echelle at 60 GHz, a radio telescope
   in the optical); searches whose coverage text clearly gives a band but whose
   `ghz` is empty.
C. **Records against their searches.** A record whose `facility` or `transitions`
   do not match the search it points to (e.g. a millimetre rotational line linked to
   an infrared search); a transition outside the frequency range of every search it
   points to; records with no search; indices out of range; searches no record uses
   although the paper reports a result from them.
D. **Searches or results left out on purpose.** Papers whose `paper_notes` (or
   eligibility reason) say that observations were excluded (e.g. gas judged
   interstellar, a comparison star, a component). For each: what was left out, why,
   whether a search toward the target star itself (with non-detections) went out with
   it, and whether the stated reason matches the paper. These are decisions for the
   atlas's author, not errors: list them neutrally.
E. **Status and emission.** Within one paper, the same target and species both
   detected and not detected without a stated component split; a quote that says
   tentative, possible or marginal under a `detected` record, or a detection under
   `not_detected`; `maser` on species or lines that are thermal, and `thermal` on
   SiO v>=1, H2O 22 GHz or OH 1612/1665/1667/1720 MHz lines reported as masers; maser
   records with quantities.
F. **Stars.** One physical star under two ids (same SIMBAD id, overlapping aliases,
   coordinates within a few arcseconds); a target name mapped to a star whose names
   and aliases do not include it; a class (`type`) that contradicts the papers' own
   words or the SIMBAD type without an override explaining it; objects whose status
   as an evolved massive star is doubtful (e.g. merger remnants, AGB stars or Miras,
   young stellar objects, planetary nebulae, symbiotic stars), with the evidence.
G. **First-detection claims.** `first_detection_claim` true where the atlas already
   has an earlier detection of the same species toward the same star.
H. **Stellar parameters.** Units or scales that cannot be right (pc as kpc, log L as
   L, kK as K), parameters attached to the wrong target.
I. Anything else systematic you find.

Already known (include them, and find the rest): `NNH+` and `N2H+` are separate
keys (VY CMa, 2013ApJS..209...38K); `ghz` [2.0, 2.0] from "2 GHz total bandwidth"
(2016ApJ...833...48L); [1.0, 1.0] from the lower J of "J=2-1, 86.243442 GHz"
(2018NatCo...9.2534Y); 2997924.58 GHz from "∼ 0.1µm centered on Brα"
(2017AJ....154..186K); 62.841 GHz from the OCR-merged "47706825 Å"
(2011A&A...532A.138T); the APEX CO, SiO and CS data of 2017AJ....154..186K (MWC 137)
left out as interstellar, with the APEX search.

## How to report

Write `report/consistency-report.md`:

1. A summary table: category, number of findings, how many you confirmed in the
   paper text, severity (high: changes what the atlas says about a star's inventory
   or where it was searched; medium: wrong derived field or label; low: cosmetic),
   and the layer at fault: `extraction` (the model's reading; fixed by amendment or
   re-extraction), `derivation` (build_site.py / promote.py; fixed in code), or
   `scope` (a decision for the author).
2. One section per category, with a table per finding: bibcode, star (id and name),
   record or search index, the field and its current value, why it is inconsistent,
   evidence (the database values; a quote from the paper of at most 300 characters,
   with page, when you checked the text), confidence (confirmed / likely / unsure),
   and a suggested fix in one line.
3. For each derivation fault, the pattern behind it (which text the parser misreads)
   and every instance of that pattern, not a sample.

Also write `report/findings.jsonl`, one JSON object per finding with the keys
`category`, `severity`, `layer`, `confidence`, `bibcode`, `star`, `record_id` (from
atlas.js, or null), `search_index` (or null), `field`, `value`, `problem`,
`evidence`, `fix`.

Constraints: edit or create no file outside `report/`; use no network; add nothing
from memory that the files do not support (if you rely on general knowledge, such as
a molecule's synonym or a star's nature, say so in `evidence`); write "unsure"
rather than guess; quotes from papers at most 300 characters. Be exhaustive within
each pattern: when a check is mechanical, report every instance. End the report with
the scripts you ran and what each checks.
