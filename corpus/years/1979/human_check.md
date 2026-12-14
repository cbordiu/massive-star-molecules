# Human check of screening, 1979

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (1): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1979AJ.....84.1200C | Wavelength dependence of polarization. XXXVI. Changes in polarization across TiO | A include IN; B include IN | Changes in linear polarization are found to occur across the TiO bands in both stars. | agree |  |

## Excluded by both screeners: random sample of 6 of 6 (seed 1979)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 2 | 1979A&A....71..151D | Interaction of hot stars and the interstellar medium. IX. Morphology, excitation | A exclude EX-TARGET; B exclude EX-TARGET | an optical region excited by a relatively hot star (spectral type O 7 or earlier) which is neither a Wolf-Rayet star nor a member of a rich stellar cluster | agree |  |
| 3 | 1979A&A....74...62C | Massive stars: evolution with mass-loss. II. Mass-loss in early phases, and evol | A exclude EX-THEORY; B exclude EX-THEORY | Evolutionary sequences of stars with initial mass 20, 60, 100 M0 and Pop I chemical composition (X = 0.700, Z = 0.020) are computed from the main sequence to ea | agree |  |
| 4 | 1979ApJ...231..193D | Effects of mass loss on the evolution of massive stars. II. Critical mass loss r | A exclude EX-THEORY; B exclude EX-THEORY | A critical mass-loss rate is discussed which, in the absence of binary mass transfer or extremely high mass-loss rates in the red-giant stage | agree |  |
| 5 | 1979ApJ...232..409H | Studies of luminous stars in nearby galaxies. III. Comments on the evolution of  | A exclude EX-NOMOL; B exclude EX-NOMOL | An empirical comparison of the observed H-R diagrams for the supergiants in our region of the Galaxy and the Large Magellanic Cloud reveals comparable distribut | agree |  |
| 6 | 1979ApJ...234..154L | Iron and the formation of astrophysical dust grains. | A exclude EX-THEORY; B exclude EX-THEORY | Condensation of metallic iron or the iron carbide cohenite Fe3C is proposed as the source of the approximately 1000 K dust condensate | agree |  |
| 7 | 1979MNRAS.186..831F | Spectral types of red supergiants in Magellanic Cloud clusters. | A exclude EX-PHOT; B exclude EX-PHOT | The NGC 330 stars show some evidence for a metal deficiency (CN weak, H strong). | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (9)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 8 | 1979ApJ...227L..89R | Stellar OH masers and magnetic fields: VLBI observations of U Orionis and IRC +1 | **maser** A exclude EX-MASER; B exclude EX-MASER | single-antenna and VLBI interferometric observations of the unusual stellar hydroxyl masers U Ori and IRC +10420 | agree |  |
| 9 | 1979ApJ...228..771M | High resolution OH maser observations of IRC +10420. | **maser** A exclude EX-MASER; B exclude EX-MASER | The 1612-MHz hydroxyl maser emission of the infrared star IRC + 10420 was studied over a 10-month period | agree |  |
| 10 | 1979ApJ...229L..87B | The spatial structure of a new OH maser feature in IRC +10420. | **maser** A exclude EX-MASER; B exclude EX-MASER | A new feature has recently appeared in the 1612-MHz OH maser emission from the supergiant star IRC +10420. | agree |  |
| 11 | 1979ApJ...230L..47G | The 8 micron band of silicon monoxide in the expanding cloud around VY Canis Maj | A include IN; B include IN | Observations of vibration-rotation transitions of silicon monoxide in VY CMa show that the lines originate in accelerating, expanding, and cool (about 600 K) la | agree |  |
| 12 | 1979ApJ...231L..67M | VLBI observations of SiO masers at a wavelength of 7 millimeters in late-type st | **maser** A exclude EX-MASER; B exclude EX-MASER | VLBI observations (75 km baseline, minimum fringe spacing of 0.02 arcsec) of emission from the v = 1, J = 1 - 0 transition of SiO at 43 GHz in the M supergiant  | agree |  |
| 13 | 1979ApJ...233..119B | Multibaseline VLBI observations of the 1612 MHz OH masers toward NML Cygni and V | **maser** A exclude EX-MASER; B exclude EX-MASER | High-resolution observations of the 1612-MHz OH maser emission from the OH/IR stars NML Cygni and VY Canis Majoris | agree |  |
| 14 | 1979ApJ...233L.135B | Observations of CO circumstellar absorption in the 4.6 micron spectrum of Alpha  | A include IN; B include IN | First observations of circumstellar absorption lines of the 1-0 vibration rotation band of CO in the 4.6-micron spectrum of the M supergiant Alpha Orionis are r | agree |  |
| 15 | 1979MNRAS.186...21M | Narrow-band polarimetry of the Mira variable R Tri and the semi-regular variable | **split** A maybe MAYBE; B exclude EX-PHOT | Variations in degree of linear polarization and position angle occur accross the stronger molecular (TiO) absorption bands in the yellow and red spectral region | agree |  |
| 16 | 1979MNRAS.186..197C | Time variations of stellar water masers. | **maser** A exclude EX-MASER; B exclude EX-MASER | The 22-GHz H2O spectra of the stars RS Vir, RT Vir, R Aql, W Hya, U Her, S Cr B, Rx Boo, R Crt, and VY CMa were observed | agree |  |

### Excluded by both screeners: sample top-up, 3 more for 9 of 9 (seed 1979)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 17 | 1979A&A....73..346Y | TiH in M type stars and sunspots. | A exclude EX-PHOT; B exclude EX-PHOT | The TiH molecular spectrum is identified in Delta Vir, and strong features are observed in spectra of Alpha Sco and Alpha Ori. | agree |  |
| 18 | 1979A&A....79..306B | The role of plasma effects in generating high-velocity and symmetric spectral fe | A exclude EX-THEORY; B exclude EX-THEORY | The role of plasma effects in originating of w0 + w, maser emission satellites is discussed. | agree |  |
| 19 | 1979ApJ...227..489F | Carbon monoxide emission and the eta Carinae stage of nova NQ Vulpculae. | A exclude EX-TARGET; B exclude EX-TARGET | The detection of first-overtone vibration-rotation emission bands of CO at 2.3 microns from Nova NQ Vul is reported. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (1)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 20 | 1979EExSc...3..161K | The reddest stars in the Two Micron Sky Survey. | **split** **maser** A exclude EX-TARGET; B exclude EX-MASER | Both the frequency of detections of maser emission and photometry of these stars in the range 2-20 microns | agree | |

### Excluded by both screeners: sample top-up, 1 more for 10 of 10 (seed 1979)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 21 | 1979Ap&SS..62..451M | On the Influence of Mass Loss and Convective Overshooting on the Evolution of Ma | A exclude EX-THEORY; B exclude EX-THEORY | On the Influence of Mass Loss and Convective Overshooting on the Evolution of Massive Stars | agree |  |
