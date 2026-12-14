# Human check of screening, 1987

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (1): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1987Ap&SS.139..149B | The Wolf-Rayet Mass Luminosity Relation | **split** A exclude EX-NOMOL; B maybe MAYBE | The Wolf-Rayet Mass Luminosity Relation | overturn | no molecular detections |

## Excluded by both screeners: random sample of 10 of 10 (seed 1987)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 2 | 1987A&A...171L...1L | The origin of the different Wolf-Rayet subtypes. | A exclude EX-THEORY; B exclude EX-THEORY | A theoretical explanation of the origin of the different Wolf-Rayet subtypes is worked out. | agree |  |
| 3 | 1987A&A...173..247M | Changes of surface chemistry for standard massive star evolution : cartography i | A exclude EX-THEORY; B exclude EX-THEORY | The time evolution of surface abundances in stars of initial mass 15, 20, 25, 40, and 60 solar mass is investigated by means of numerical simulations | agree |  |
| 4 | 1987A&A...182..243M | Grids of evolutionary models of massive stars with mass loss and overshooting -  | A exclude EX-THEORY; B exclude EX-THEORY | An attempt is made to establish a reference grid of massive star models, following the evolution of stars | agree |  |
| 5 | 1987AJ.....93.1137W | High-Resolution CCD Spectra of Stars in Globular Clusters. III. M4, M13, and M22 | A exclude EX-TARGET; B exclude EX-TARGET | The authors have used spectra of 0.3 and 0.6 Å resolution of stars in M4, M13, and M22 to derive abundances of various atomic species and the CN molecule. | agree |  |
| 6 | 1987AJ.....94.1538M | The Spectra of Extra-Galactic Wolf-Rayet Stars | A exclude EX-NOMOL; B exclude EX-NOMOL | we discuss spectrophotometry of 93 WR stars in these Local Group galaxies | agree |  |
| 7 | 1987ARA&A..25.....B | Annual Review of Astronomy and Astrophysics, Volume 25, 1987. | A exclude EX-TYPE; B exclude EX-CITED | Selected topics in astronomy and astrophysics are discussed in reviews of recent theoretical and observational investigations. | agree |  |
| 8 | 1987ARA&A..25..113A | Wolf-rayet stars. | A exclude EX-NOMOL; B exclude EX-CITED | The authors consider the properties and evolutionary status of W-R stars both from the observable data and from the theoretical models | agree |  |
| 9 | 1987ApJ...317..163R | On the Chemical Homogeneity of the 30 Doradus H II Region and a Local Enrichment | A exclude EX-NOMOL; B exclude EX-NOMOL | Emission-line strengths have been obtained at 10 positions in the outer regions of the 30 Dor nebula and analyzed in the standard way. | agree |  |
| 10 | 1987ApJ...321L.151C | Optical Spectroscopy of IRAS Sources with Infrared Emission Bands: IRAS 21282+50 | A exclude EX-TARGET; B exclude EX-TARGET | shows an O7(f)-[WC 11] planetary nebula nucleus suffering an extinction of 5.7 mag | agree |  |
| 11 | 1987QJRAS..28..217W | Wolf-Rayet stars : current status and major questions. | A exclude EX-CITED; B exclude EX-CITED | This review outlines the current status of knowledge of WR stars and the uncertainties in basic WR parameters | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (7)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 12 | 1987A&A...174...95D | Interferometric observations of the H2O and OH maser emission from S Persei. | **maser** A exclude EX-MASER; B exclude EX-MASER | Maps of the H2O and OH masers were derived and compared in terms of velocity and position. | agree |  |
| 13 | 1987A&A...179..322D | Optical and radio astrometry of four late-type stars with maser emission. | **maser** A exclude EX-MASER; B exclude EX-MASER | Comparison of the optical position of the stars with those of the OH and H2O masers | overturn | no molecular detections, astrometry work |
| 14 | 1987ApJ...312..290F | Infrared Spectroscopy of IRC +10420 | A include IN; B include IN | The fundamental band lines of <SUP>12</SUP>CO and <SUP>13</SUP>CO have P Cygni profiles. | agree |  |
| 15 | 1987ApJ...313..400H | CO in the Circumstellar Envelope of Alpha Orionis | A include IN; B include IN | New observations are reported of the 1.3 mm emission lines of C-12O and C-13O in the circumstellar envelope of Alpha Ori. | agree |  |
| 16 | 1987ApJ...323..749J | High-Excitation SiO Masers in Evolved Stars | **maser** A exclude EX-MASER; B exclude EX-MASER | The authors report the detection of SiO maser lines from highly excited rotational states, including the υ = 1, J = 6 - 5 transition in R Leo | agree |  |
| 17 | 1987MNRAS.225..491C | Narrow polarized components in the OH 1612-MHz maser emission from supergiant OH | **maser** A exclude EX-MASER; B exclude EX-MASER | High-resolution OH 1612-MHz spectra are presented of the supergiant OH-IR sources VY CMa, VX Sgr, IRC 10420 and NML Cyg. | agree |  |
| 18 | 1987PASP...99..839P | TiO molecular emission in the spectrum of VY Canis Majoris. | A include IN; B include IN | Relative line strengths in the rotational structure of the (0-0) band of the gamma-prime system of TiO seen in emission in the spectrum of VY CMa yields a rotat | agree |  |

### Excluded by both screeners: sample top-up, 2 more for 12 of 12 (seed 1987)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 19 | 1987A&A...188..131M | A model for the intrinsic linear polarization of cool giant and supergiant stars | A exclude EX-THEORY; B exclude EX-THEORY | A model for the intrinsic linear polarization of cool giant and supergiant stars is developed. | agree |  |
| 20 | 1987ApJ...315..305B | Detection of H i Emission from the Circumstellar Envelope of Alpha Orionis | A exclude EX-NOMOL; B exclude EX-CITED | Detection of H i Emission from the Circumstellar Envelope of Alpha Orionis | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Excluded by both screeners: sample top-up, 2 more for 14 of 14 (seed 1987)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 21 | 1987AJ.....94.1280D | A Radio Continuum Survey of the Coolest M and C Giants | A exclude EX-NOMOL; B exclude EX-NOMOL | The authors present the results of a sensitive VLA continuum survey of 22 cool M and C type giants and supergiants | agree |  |
| 22 | 1987ApJ...319L..57W | Nitrogen Abundances in the Amorphous Galaxy NGC 5253 | A exclude EX-TARGET; B exclude EX-TARGET | The central complex of ionized gas in the amorphous galaxy NGC 5253 was scanned with the slit of the RGO spectrograph | agree |  |
