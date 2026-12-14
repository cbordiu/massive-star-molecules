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

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (10)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 7 | 1978AJ.....83...32D | New stellar water masers. | **maser** A exclude EX-MASER; B exclude EX-MASER | Eight water masers have been detected, at least six being associated with late-type stars. | agree |  |
| 8 | 1978AJ.....83..188N | Airborne photometric observations between 1.25 and 3.25 µ of late-type stars. | **split** A maybe MAYBE; B exclude EX-PHOT | Tentatively this depression is proposed to be due to the wings of the two vibration-rotation bands (about 2.7 microns) of hot water vapor. | agree |  |
| 9 | 1978ApJ...220..229R | Very long baseline interferometric observations of the hydroxyl masers in VY Can | **maser** A exclude EX-MASER; B exclude EX-MASER | Results are presented for spectral-line VLBI observations of the OH emission from VY CMa. | agree |  |
| 10 | 1978ApJ...220L.113D | Long-period variables: stellar and expansion velocities. | A maybe MAYBE; B include IN | In one star, NML Cyg, there is evidence for a ground-vibrational state maser. | agree |  |
| 11 | 1978ApJ...221..137F | Accurate interferometer positions of H<SUB>2</SUB>O masers. | **maser** A exclude EX-MASER; B exclude EX-MASER | Accurate interferometer positions are reported for strong water-vapor masers in the regions ON 1, W51, VY CMa, Sgr B2, W75, and NGC 7538. | agree |  |
| 12 | 1978ApJ...221..854L | Constraints on the properties of circumstellar shells from observations of therm | A include IN; B include IN | The absence of SiO 86 GHz emission from the Betelgeuse circumstellar shell is shown to require that either all Si is associated into silicate dust grains or SiO | agree |  |
| 13 | 1978ApJ...222..132R | Observations of OH and H<SUB>2</SUB>O microwave maser emission from VY Canis Maj | **maser** A exclude EX-MASER; B exclude EX-MASER | The H2O and main-line OH maser spectra from single antenna measurements show substantial changes within a few months. | agree |  |
| 14 | 1978ApJ...223..835V | Indications of circumstellar ring systems from SiO and H<SUB>2</SUB>O maser line | **split** **maser** A exclude EX-MASER; B exclude EX-THEORY | This structure has been observed in the SiO and H2O spectra from cool supergiants. | agree |  |
| 15 | 1978ApJ...224..512S | Detection of a weak maser emission pedestal associated with the SiO maser. | **maser** A exclude EX-MASER; B exclude EX-MASER | A weak underlying maser emission pedestal is clearly observed in the spectra of all but NML Cyg and R Cas. | agree |  |
| 16 | 1978MNRAS.183..111C | Time variations of the 22-GHz H<SUB>2</SUB>O maser emission spectrum of the star | **maser** A exclude EX-MASER; B exclude EX-MASER | Time variations of the 22-GHz water-vapor maser spectrum of the supergiant star S Per are presented | agree |  |

### Excluded by both screeners: sample top-up, 4 more for 9 of 9 (seed 1978)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 17 | 1978ApJ...219...95L | CO observations of a molecular cloud complex associated with the bright rim near | A exclude EX-ISM; B exclude EX-ISM | CO observations of a molecular cloud complex associated with the bright rim near VY Canis Majoris. | agree |  |
| 18 | 1978ApJ...220..516P | Abundance gradients in the Galaxy derived from H II regions. | A exclude EX-NOMOL; B exclude EX-NOMOL | Photoelectric spectrophotometry of emission lines in the 3700-7400-A range is presented for the Eta Carinae nebula, NGC 2359, and NGC 2467. | agree |  |
| 19 | 1978ApJ...225..482V | The effect of an expanding dust cloud on radial velocity measurements. | A exclude EX-THEORY; B exclude EX-THEORY | A Monte Carlo computation of this process is performed. | agree |  |
| 20 | 1978MNRAS.185..771A | The condensation of dust around eta Carinae. | A exclude EX-NOMOL; B exclude EX-NOMOL | A study is made of the present condensation process of solid material around Car. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (1)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 21 | 1978MNRAS.182...93G | An infrared search for OH/IR stars. | **split** **maser** A exclude EX-NOMOL; B exclude EX-MASER | candidate OH/IR stars discovered during a 1612-MHz radio survey | agree |  |
