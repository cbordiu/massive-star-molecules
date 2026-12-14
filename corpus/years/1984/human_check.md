# Human check of screening, 1984

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (2): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1984A&A...138..194U | New SiO maser sources : red-supergiants in the vicinity of molecular clouds. | **maser** A exclude EX-MASER; B exclude EX-MASER | A search for SiO maser emission has been made toward H2O/infrared objects | agree |  |
| 2 | 1984A&A...140...24L | Optical study of the galactic nebula NGC 6357 and of its stellar content, Pis 24 | **split** A exclude EX-NOMOL; B maybe MAYBE | The WC 6 star and its progenitor are not wholly responsible for the formation and expansion of the large outer shell. | agree |  |

## Excluded by both screeners: random sample of 8 of 8 (seed 1984)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 3 | 1984AdSpR...4b....K | Particle acceleration processes, shockwaves, nucleosynthesis and cosmic rays; Pr | A exclude EX-TYPE; B exclude EX-TARGET | Proceedings of the Sixth and Eighth Symposia, Graz, Austria, June 25-July 7, 1984 | agree |  |
| 4 | 1984Ap&SS.104...83H | The post-RLOF structure of the secondary components in close binary systems, wit | A exclude EX-THEORY; B exclude EX-THEORY | The post-RLOF structure of the secondary components in close binary systems, with an application to masses of Wolf-Rayet stars | agree |  |
| 5 | 1984ApJ...285..674H | Oxygen isotopic abundances in the atmospheres of seven red giant stars. | A exclude EX-TARGET; B exclude EX-TARGET | The present investigation is concerned with an extension of this analysis to seven other red giants of lower mass. | agree |  |
| 6 | 1984ApJ...287..840K | Nitrogen and helium enrichment in four Wolf-Rayet ring nebulae. | A exclude EX-NOMOL; B exclude EX-NOMOL | Spectrophotometry is reported of four additional ring nebulae around Population I Wolf-Rayet stars | agree |  |
| 7 | 1984MNRAS.210..641M | On the main-sequence evolution of massive stars with mass loss | A exclude EX-THEORY; B exclude EX-TARGET | An analytical model of a massive mass-losing star is presented and compared with evolutionary calculations. | agree |  |
| 8 | 1984MNRAS.211...15C | The origin of the infrared luminosity in violent star formation regions. | A exclude EX-PHOT; B exclude EX-TARGET | A deep CO index in two of the objects shows that the cool evolved stars detected in them are red supergiants. | agree |  |
| 9 | 1984PAZh...10..723S | Why are there no type II supernovae in irregular galaxies? | A exclude EX-THEORY; B exclude EX-TARGET | The conclusion is drawn that the reason for an absence of type II supernovae explosions in irregular galaxies is their peculiar chemical composition. | agree |  |
| 10 | 1984PhR...105..329I | Single star evolution I. Massive stars and early evolution of low and intermedia | A exclude EX-THEORY; B exclude EX-THEORY | We survey the results of those model calculations of the early evolution of single stars | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (4)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 11 | 1984A&A...132..370S | The polarization of alpha Orionis. I. Interpretation of broadband measures. | **split** A maybe MAYBE; B exclude EX-PHOT | Polarization changes across molecular absorption bands of TiO can be accounted for in terms of the changes in limb darkening that occur within these features. | agree | needs full text assessment |
| 12 | 1984A&A...138..359Z | A geometrical model of VY Canis Majoris for SiO maser lines. | **split** **maser** A exclude EX-MASER; B exclude EX-THEORY | three-peaked spectra of transitions υ = 1,2 J = 1-0 of SiO maser emission | agree | needs full text assessment |
| 13 | 1984ApJ...279..350B | VLA observations of 1612 and 1667 MHz OH masers associated with IRC +10420. | **maser** A exclude EX-MASER; B exclude EX-MASER | simultaneous Very Large Array (VLA) observations of the ground-state rotational transitions of OH maser emission at 1612 and 1667 MHz | agree |  |
| 14 | 1984MNRAS.207..611D | MERLIN observations of the asymmetrical OH envelope around NML Cygnus. | **maser** A exclude EX-MASER; B exclude EX-MASER | The 1612 MHz OH maser emission from the supergiant star NML Cyg has been mapped with MERLIN in its spectral-line mode. | agree |  |

### Excluded by both screeners: sample top-up, 4 more for 12 of 12 (seed 1984)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 15 | 1984A&A...132..375C | The polarization of alpha Orionis. II. Interpretation of narrowband measures. | A exclude EX-PHOT; B exclude EX-PHOT | show significant changes across several TiO bands as well as a general variation with wavelength | agree |  |
| 16 | 1984ApJ...284..223L | Carbon, nitrogen and oxygen abundances in Betelgeuse. | A exclude EX-PHOT; B exclude EX-PHOT | The discussion is based on previous data on weak CO second-overtone V-R lines near 1.6 micron, the NH fundamental V-R 1-0 and 2-1 bands between 3 and 4 microns | agree |  |
| 17 | 1984ApJS...54..177R | An atlas of late-type stellar spectra, 2400-2778 inverse centimeters. | A exclude EX-PHOT; B exclude EX-PHOT | Molecular identifications are given for OH, CH, NH, SiO, CS, and HCl. | agree |  |
| 18 | 1984PASA....5..562N | A search for OH emission from symbiotic stars. | A exclude EX-TARGET; B exclude EX-TARGET | A search for OH emission from symbiotic stars. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (1)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 19 | 1984MNRAS.209P..33R | OH 32.8-0.3 A second source with absorption features of pure water ice. | **split** A maybe MAYBE; B exclude EX-TARGET | attributed to relatively pure water ice formed in the outflow from an evolved star | agree |  |
