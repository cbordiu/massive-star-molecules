# Human check of screening, 1977

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (1): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1977MNRAS.180...37C | Wolf-Rayet stars - VII. Optical spectropolarimetry of WC9 stars. | A maybe MAYBE; B maybe MAYBE | consistent with Rayleigh scattering by either molecules or very small solid particles | agree | needs full text assessment |

## Excluded by both screeners: random sample of 1 of 1 (seed 1977)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 2 | 1977ApJ...212..102S | Copernicus observations of distant unreddened stars. II. Line of sight to HD 508 | A exclude EX-ISM; B exclude EX-ISM | About 20% of the low-velocity neutral gas is contained in a dense cloud with 10% to 50% of its hydrogen in molecular form | agree |  |
