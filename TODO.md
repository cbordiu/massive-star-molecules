# TODO

Open work, as of 2026-12-16. The long-term plan is in README "Roadmap"; finished items are in the git
history of this file and in `docs/`.

## Papers without a full text

Nine included abstracts have no retrievable PDF (`extractions/failed/`): 1979EExSc...3..161K,
1980AcASn..21..211Z, 1986PAZh...12..361I, 1988AcASn..29..253Z, 1993AZh....70...24L,
1993AcASn..34...26Y, 1999ARep...43..311P, 2001CRLJ...48...31I, 2001CRLRv..47...31I. If a PDF turns up,
add it to `corpus/pdf/`, then `extract.py --year <year> --only <bibcode>`.

## Star names

Every name was checked against CDS SIMBAD on 2026-12-16. Still without an identification:

- [ ] **1978AJ.....83...32D**, three H2O masers the paper calls possible supergiants:
  - `OH 32.8 - 0.3`: SIMBAD has it as V1365 Aql (OH 032.8-00.3, type OH/IR star). Needs a
    `simbad_query` override and a class.
  - `OH 43.8 - 0.1`: the paper says "We cannot, however, be certain that this object is stellar".
    SIMBAD has GAL 043.80-00.13 = IRAS 19095+0930, a dense core. Candidate for a `drop` override.
  - `OH 31.1 - 0.2`: not in SIMBAD under this name.
- `HD 269599s` (1988ApJ...334..639M) stays unresolved by decision (2026-10-29): the component cannot be
  identified with certainty.

## Data quality and site

Tracked as GitHub issues: #6 (NML Cyg isotopologues), #7 (AG Car isotopic ratios),
#8 (IRAS 18576+0341 N2H+), #9 (disagreements between papers), #10 (contested detections),
#11 (known-answer set).

## Later

- [ ] **Review the red supergiant candidates** (type `Red supergiant candidate` in
  `pipeline/star_overrides.json`): the papers call them red supergiants (or candidates), SIMBAD lists
  AGB or Mira stars. GL 2103 = V5102 Sgr and GL 2999 = AS 501 (1984A&A...138..194U),
  GM103 = IRAS F00486-7308 (2010AJ....139.1553V), and the Mercer cluster stars Mc8-03, Mc8-05,
  Mc13-5 = IRC +00389 and Mc13-6 (2010PASJ...62..391D); and, from docs/star-classes-2026-11-23.md,
  MFD2010 6, 2MASS J18452254-0322261, St2-15, St2-26, IRAS 05346-6949, IRAS 04530-6916,
  IRAS 05216-6753 (HD 269404) and TW Peg. Five more were added later: FR Sct, SW Cep, XY Lyr, Y Lyn
  and 2MASS J18203644-1602589. Check each against later work (luminosity, distance,
  cluster membership); a star shown to be an AGB star can be dropped from the atlas with a `drop`
  override, its reason recorded in `docs/`.
