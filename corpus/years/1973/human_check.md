# Human check of screening, 1973

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (0): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|

## Excluded by both screeners: random sample of 1 of 1 (seed 1973)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1973ApJ...186..149C | Optical interstellar lines in dark clouds. | A exclude EX-ISM; B exclude EX-TARGET | Observations of the equivalent widths and radial velocities of the interstellar lines of Ca ii, Na i, CR, and CR + are presented for 30 stars. | agree |  |
