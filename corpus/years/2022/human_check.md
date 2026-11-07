# Human check of screening, 2022

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (10): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2022A&A...660A..94G | ATOMIUM: ALMA tracing the origins of molecules in dust forming oxygen rich M-typ | A include IN; B include IN | understand the dynamics and the gas phase and dust formation chemistry in the winds of evolved asymptotic giant branch (AGB) and red supergiant (RSG) stars | agree |  |
| 2 | 2022A&A...667A...4C | Forbidden hugs in pandemic times. III. Observations of the luminous red nova AT  | **split** A maybe MAYBE; B exclude EX-TARGET | late-time spectra show a very red continuum (T<SUB>BB</SUB> ≈ 2050 K) with molecular features (e.g., TiO) resembling those of M-type stars | overturn | probably not relevant |
| 3 | 2022AJ....164..219D | High-resolution Linear Spectropolarimetry of Red Supergiant VY CMa: Identificati | A include IN; B include IN | The optical spectrum of VY CMa contains numerous emission features that are mainly due to molecular bands of TiO, ScO, and VO. | agree |  |
| 4 | 2022AJ....164..230S | The Arizona Radio Observatory 1 mm Spectral Survey of the Hypergiant Star NML Cy | A include IN; B include IN | 104 emission lines were observed, arising from 17 different molecules and 4 unidentified features | agree |  |
| 5 | 2022ApJ...939L..30B | First Detection of Silicon-bearing Molecules in η Car | A include IN; B include IN | We report SiO J = 5 → 4, SiS J = 12 → 11, and SiN N = 5 → 4 emission in the equatorial region of the Homunculus nebula | agree |  |
| 6 | 2022AstBu..77...84K | Results of Selected Stellar Spectroscopy Programs at the 6-m Telescope of the Sp | A maybe MAYBE; B maybe MAYBE | We have studied luminous blue variables (LBVs) near the Eddington limit; hot supergiants exhibiting B[e] phenomenon | overturn | no molecular detections |
| 7 | 2022BAAA...63...65K | Molecular environment of the yellow hypergiant star HD 269953 | A include IN; B include IN | we detect emission from the <SUP>12</SUP>CO and <SUP>13</SUP>CO molecular bands | agree |  |
| 8 | 2022MNRAS.509.3395C | A multiwavelength study of the H II region G347.600 + 00.211 and its effects on  | **split** A exclude EX-ISM; B maybe MAYBE | Both the cluster and the WR stars are not only within the ring-like structure, but are also located near the two spots of very heightened emission | overturn | ISM emission in stellar nursery |
| 9 | 2022MNRAS.510..383A | Multiple components in the molecular outflow of the red supergiant NML Cyg | A include IN; B include IN | We used the Onsala 20m telescope to perform a spectral survey at 3 and 4 mm (68-116 GHz) of the red supergiant NML Cyg, alongside the yellow hypergiant IRC + 10 | agree  |  |
| 10 | 2022NatAs...6.1308L | Nested dust shells around the Wolf-Rayet binary WR 140 observed with JWST | A maybe MAYBE; B maybe MAYBE | MIRI medium-resolution spectroscopy of the second dust shell and Imager detections of over 17 shells | overturn | dust features imaged with JWST, no info on molecules |

## Excluded by both screeners: random sample of 10 of 41 (seed 2022)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 11 | 2022A&A...658A..17S | The ionised and molecular mass of post-common-envelope planetary nebulae. The mi | A exclude EX-TARGET; B exclude EX-TARGET | investigating the ionised and molecular masses of a sample consisting of 21 post-CE PNe | agree  |  |
| 12 | 2022A&A...661A..37S | First studies of the diffuse X-ray emission in the Large Magellanic Cloud with e | A exclude EX-TARGET; B exclude EX-NOMOL | We analysed the distribution and the spectrum of the diffuse X-ray emission in the observed fields to determine the physical properties of the hot phase of the  | agree |  |
| 13 | 2022ApJ...929...24G | Fluorine Abundances in the Galactic Nuclear Star Cluster | A exclude EX-PHOT; B exclude EX-TARGET | using high-resolution infrared spectra and vibration-rotation lines of H<SUP>19</SUP>F near λ2.3 μm | agree |  |
| 14 | 2022ApJ...931...61F | Lithium Detection in Red Supergiant Stars of the Perseus Complex | A exclude EX-PHOT; B exclude EX-NOMOL | We detected the optical Li I doublet in eight out of the 27 observed K- and M-type RSGs | agree |  |
| 15 | 2022ApJ...931L..13K | The Timing of Potential Last Nucleosynthetic Injections into the Protosolar Mole | A exclude EX-TARGET; B exclude EX-TARGET | The injection time estimated from our new data depends on the stellar source-it ranges from 0.6 Ma for a Wolf-Rayet wind to 1.0 Ma for a TP-AGB star ejecta. | agree |  |
| 16 | 2022MNRAS.509..974G | Planetary nebulae with Wolf-Rayet-type central stars - III. A detailed view of N | A exclude EX-TARGET; B exclude EX-TARGET | We present a multiwavelength characterization of the planetary nebula (PN) NGC 6905 and its [Wolf-Rayet]-type ([WR]) central star (CSPN) HD 193949. | agree |  |
| 17 | 2022MNRAS.512.1658B | Deep optical study of the mixed-morphology supernova remnant G 132.7+1.3 (HB3) | A exclude EX-TARGET; B exclude EX-TARGET | We present optical CCD images of the large supernova remnant (SNR) G 132.7+1.3 (HB3) | agree |  |
| 18 | 2022MNRAS.516.4164L | A new reference catalogue for the very metal-poor Universe: +150 OB stars in Sex | A exclude EX-NOMOL; B exclude EX-NOMOL | we have assembled a low-resolution (R ~ 1000) spectroscopic collection of more than 150 OB stars in the 1/10 Z<SUB>☉</SUB> galaxy Sextans A | agree |  |
| 19 | 2022MNRAS.516.4269K | Chemical properties of the central part of the Galactic nuclear stellar disc. Ab | A exclude EX-TARGET; B exclude EX-NOMOL | This paper is a revised abundance analysis of four yellow supergiant stars Cepheids which are located in the Galactic nucleus. | agree |  |
| 20 | 2022Univ....8..465R | The C/M Ratio of AGB Stars in the Local Group Galaxies | A exclude EX-TARGET; B exclude EX-TARGET | The number ratio of carbon-rich to oxygen-rich asymptotic giant branch (AGB) stars (the so-called C/M ratio) is closely related to the evolution environment of  | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (5)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 21 | 2022ApJ...933..175G | Eta Carinae: An Evolving View of the Central Binary, Its Interacting Winds and I | A include IN; B include IN | increased ionization of the multiple shells within the Homunculus and photodestruction of H<SUB>2</SUB> | agree |  |
| 22 | 2022ApJ...935...76Z | Catching the Butterfly and the Homunculus of η Carinae with ALMA | A include IN; B include IN | Atacama Large Millimeter/submillimeter Array CO(3-2) observations with a high angular resolution (~0.″15) | agree |  |
| 23 | 2022Galax..10...41L | Follow-Up of Extended Shells around B[e] Stars | A maybe MAYBE; B maybe MAYBE | Besides imaging in Hα and selected nebular lines, we utilize long-slit and 3D spectral observations across the nebulae to derive their physical properties. | agree | needs full text assessment |
| 24 | 2022MNRAS.517...47A | Telluric absorption lines in the ALMA spectra of η Car | A include IN; B include IN | we explore three different sets of ALMA archive data of η Car, including high resolution (0.065 arcsec × 0.043 arcsec) observations recently published by our gr | agree |  |
| 25 | 2022PNAOJ..16....1T | Radial Velocity Variation of the 2.3-μm CO Band of α Orionis | A maybe MAYBE; B maybe MAYBE | radial velocity variation of the 2.3-μm (4330 cm−1) carbon monoxide absorption lines | agree | needs full text assessment |
