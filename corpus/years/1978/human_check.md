# Human check of screening, 1978

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (1): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1978ApJS...36..217J | An atlas of Copernicus ultraviolet spectra of Wolf-Rayet stars. | A maybe MAYBE; B maybe MAYBE | the line-strength ratio of molecular hydrogen to atomic species appears to be substantially greater in the scans of the WN stars than in the Gamma-2 Vel scans | agree | needs full text assessment |

## Excluded by both screeners: random sample of 5 of 5 (seed 1978)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 2 | 1978A&A....63..103C | Massive stars evolution with mass-loss. | A exclude EX-THEORY; B exclude EX-THEORY | The evolution of stars with initial masses of 20, 30, 40, 60, 80, and 100 solar masses and Population I chemical composition (X = 0.700, Z = 0.02) is calculated | agree |  |
| 3 | 1978ApJ...219L..33B | Detection of molecular hydrogen emission from five planetary nebulae. | A exclude EX-TARGET; B exclude EX-TARGET | The v = 1 to 0 S(1) line of molecular hydrogen has been detected in five planetary nebulae. | agree |  |
| 4 | 1978ApJ...223..244A | The effect of the heavy element abundance on the evolution of stars. | A exclude EX-THEORY; B exclude EX-THEORY | These results demonstrate how the evolution of massive stars is determined by their initial heavy-element abundance | agree |  |
| 5 | 1978ApJ...225..165L | Three southern hemisphere Of stars, HD 163758, HD 150958, and HD 152386. I. The  | A exclude EX-NOMOL; B exclude EX-TARGET | the narrow N III emission lines at 4634 and 4641 A and the broad He II emission lines at 4686 A were displaced redward with respect to the absorption features | agree |  |
| 6 | 1978PASJ...30...21W | Model Study of the Sphericity Effects in Extended Atmospheres of Late-Type Stars | A exclude EX-THEORY; B exclude EX-THEORY | Spherical static models of nongray LTE atmospheres are constructed to study sphericity effects in the atmospheres of red giants and supergiants. | agree |  |
