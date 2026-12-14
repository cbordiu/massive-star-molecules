# Q2 and OH probe, 2026-12-14

ADS probes run under query version 5, before query version 6 (protocol v11, `docs/protocol.md`), which records
the results and the decision. Counts only: nothing was screened, and no model was called. They followed the
review of the recall check against the prototype corpus, which found two eligible papers neither query returns:
2015A&A...580A..36D (De Beck et al., ALMA, TiO2 in VY CMa) and 2006ApJS..163..173G (Gull et al., η Car).

## What ran

- `probe.py`: for each of the 245 stars in `pipeline/stars.json`, with the name rule and years of query
  version 5, Q2 as it is and Q2 with two term groups added: the band and facility terms of query version 4
  (submillimeter, millimeter, ALMA, IRAM, APEX, SMA, Plateau de Bure, NOEMA, Herschel, JWST, Spitzer) and 36
  molecule terms for species the atlas holds and Q2 does not name. The plain Q2 returned the 796 hits of the
  Q2 run of 2026-11-06, once α Her was searched with the names it had then (`a Her`, added since by an
  extraction, matched 718 off-topic hits). Each new hit was then attributed to its terms by ADS itself
  (`bibcode:(…) abs:(term)`), because ADS's synonyms match short formulas to other words.
- `oh.py`: Q1 over 1975–2026 with and without `OH OR hydroxyl`, and Q2 with it, per star.
- By hand, Q1 over 1975–2026 with `maser OR masers`, `methanol OR CH3OH`, and `"HCN maser" OR "NH3 maser" OR
  "H2S maser" OR "SiS maser"`.

*New* means not in any year's `ads_results.json` and not returned by the query of version 5.

## Results

| Added | Query | New hits |
|---|---|---:|
| Band and facility terms | Q2 | 95 |
| `OH`, `hydroxyl` | Q2 | 18 |
| Other molecule terms ADS searches as formulas (CS, CH+, VO, TiO2…) | Q2 | 3 |
| `AlF`, `ScO`, `NaCl`, `NS`, `NH`, `CH`, `SH`, `SiN`, `PN` (ADS: *alf*, *Sco*, *neutron star*, *planetary nebula*…) | Q2 | 480 |
| `OH`, `hydroxyl` | Q1 | 73 |
| `maser`, `masers` | Q1 | 13 |
| `OH`, `hydroxyl`, `maser`, `masers` | Q1 | 77 |
| `OH`, `hydroxyl`, beyond Q1's | Q2 | 5 |
| `methanol`, `CH3OH` | Q1 | 1 |
| `"HCN maser"`, `"NH3 maser"`, `"H2S maser"`, `"SiS maser"` | Q1 | 0 |

The Q2 probe finds 2015A&A...580A..36D (through `ALMA`, `submillimeter`, `TiO2`); no variant finds
2006ApJS..163..173G. About two thirds of Q1's OH hits are on galaxies' oxygen abundances (ADS matches `OH` to
*O/H*).

## Files

`probe.py` and `oh.py` are the scripts as run. The hit lists were kept in the session's scratchpad, not here.
Re-running them queries ADS's current index under the current `queries.json` (now version 6), so they no longer
reproduce the comparison unless `Q2_topic` and `Q1` are set back to version 5.
