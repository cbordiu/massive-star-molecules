# Human check of screening, 1982

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (1): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1982ApJ...252..644B | International ultraviolet explorer observations of alf Sco. | A maybe MAYBE; B maybe MAYBE | These lines arise from matter being lost by the red supergiant primary, Alpha-1 Sco M1.5 Iab, which is passing in front of the B star. | agree | needs full text assessment |

## Excluded by both screeners: random sample of 10 of 10 (seed 1982)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 2 | 1982Ap&SS..85...17N | Stochastic Mass Loss Rate Fluctuations and Evolution of Massive Stars | A exclude EX-THEORY; B exclude EX-THEORY | Stochastic Mass Loss Rate Fluctuations and Evolution of Massive Stars | agree |  |
| 3 | 1982ApJ...254..287S | The evolution of massive stars losing mass angular momentum - Origin of Wolf-Ray | A exclude EX-THEORY; B exclude EX-THEORY | Evolutionary computations of massive Population I star models of mass ranging from 30 to 100 solar masses are reported. | agree |  |
| 4 | 1982ApJ...255...79C | Ring nebulae associated with Wolf-Rayet stars in the Large Magellanic Cloud. II  | A exclude EX-NOMOL; B exclude EX-NOMOL | Velocities were mapped by the use of the CTIO pressure-scanned Fabry-Perot interferometer at the forbidden O III line | agree |  |
| 5 | 1982ApJ...263..207B | Mass loss rates for Wolf-rayet stars from radio continuum observations. | A exclude EX-NOMOL; B exclude EX-NOMOL | measuring free-free emission at radio wavelengths | agree |  |
| 6 | 1982ApJS...48..145W | An atlas of interstellar CA II and NA I profiles in the Carina nebula. | A exclude EX-NOMOL; B exclude EX-TARGET | Optical interstellar absorption line profiles in the spectra of 22 stars within the Carina Nebula | agree |  |
| 7 | 1982ApJS...49..447B | The evolution of massive stars. II. The influence of initial composition and mas | A exclude EX-THEORY; B exclude EX-THEORY | The evolution of 15, 30, and 40 solar-mass stars with compositions Y = 0.28 and Z = 0.01, 0.001, and 0.0002 | agree |  |
| 8 | 1982JenRv..27..118K | The National Observatory of the Bulgarian People's Republic | A exclude EX-TARGET; B exclude EX-TARGET | The National Observatory is in the Rozen massif of the Rhodope mountain range at a latitude of 42 deg. | agree |  |
| 9 | 1982MNRAS.199P..15F | Ultraviolet spectra of planetary nebulae. VIII. The C/O abundance ratio in the r | A exclude EX-TARGET; B exclude EX-TARGET | The Ring nebula (NGC 6720) has been observed with the International Ultraviolet Explorer satellite. | agree |  |
| 10 | 1982MNRAS.201..451S | The carbon and nitrogen abundances in WN and WC Wolf-rayet stars. | A exclude EX-NOMOL; B exclude EX-NOMOL | New ultraviolet spectroscopy obtained with the IUE satellite of helium, carbon and nitrogen lines in six WN and four WC stars | agree |  |
| 11 | 1982PASP...94..789T | Berkeley 87, a heavily-obscured young cluster associated with the ON2star-format | A exclude EX-NOMOL; B exclude EX-ISM | UBV photometry is given for 39 photoelectrically observed and 66 photographically observed stars lying in the open cluster Berkeley 87. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (6)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 12 | 1982A&A...115..253B | The angular diameter of Betelgeuse. | **split** A maybe MAYBE; B exclude EX-PHOT | The TiO related diameter variations evidenced are not consistent with the effective temperature of 3900 K | agree | needs full text assessment |
| 13 | 1982ApJ...252..616K | Mass loss from evolved stars. I. Observations of 17 stars in the CO(2-1) line. | A include IN; B include IN | Four of the stars (R Leo, R LMi, RX Boo, and Alpha Ori) are detected as CO sources for the first time. | agree |  |
| 14 | 1982ApJ...253..199B | VLBI observations of the main line OH masers in VY CMa. | **maser** A exclude EX-MASER; B exclude EX-MASER | A series of VLBI observations of the VY CMa 1665 MHz and 1667 MHz main line OH masers was conducted | agree |  |
| 15 | 1982ApJ...256L..55S | Nearly simultaneous observations of vibrationally excited J=1-O, J=2-1,J=3-2, an | **maser** A exclude EX-MASER; B exclude EX-MASER | Nearly simultaneous observations of vibrationally excited J=1-O, J=2-1,J=3-2, and J=4-3 SiO masers. | agree |  |
| 16 | 1982ApJ...262..201R | Observations of the first-overtone silicon monoxide bands in late-type stars. | **split** A include IN; B exclude EX-PHOT | The highly luminous supergiants S Per and RW Cep may have the SiO bands in emission, while VY CMa, VX Sgr, and NML Cyg have featureless spectra at the resolutio | agree |  |
| 17 | 1982ApJ...263..153C | Stokes polarimetry of main-line OH emission from stellar masers. | **maser** A exclude EX-MASER; B exclude EX-MASER | Eight stars were observed in all four Stokes parameters at one or both of the main lines of OH maser emission. | agree | needs full text assessment |

### Excluded by both screeners: sample top-up, 4 more for 14 of 14 (seed 1982)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 18 | 1982A&A...108..412H | An HII region near NML Cygnus. | A exclude EX-NOMOL; B exclude EX-NOMOL | an extended continuum radio source near NML Cygnus has been detected at 21 cm | agree |  |
| 19 | 1982Afz....18..375B | The atmosphere of Canopus. I - Model of the atmosphere and distribution of the m | A exclude EX-NOMOL; B exclude EX-NOMOL | lines of the ions Ti II, Cr II, and Fe II lead to higher values of the microturbulence velocity than the Fe I lines | agree |  |
| 20 | 1982ApJ...256..189L | Lithium in late-type giants. II. 31 M giants and supergiants. | A exclude EX-PHOT; B exclude EX-PHOT | A spectrum-synthesis technique accounting for TiO line blanketing and extracting Li abundances was developed | agree |  |
| 21 | 1982MNRAS.198..385L | The light and spectrum variations of VX Sgr, an exctremely cool supergiant. | A exclude EX-PHOT; B exclude EX-PHOT | The spectral type from near-IR bands of TiO and VO ranges from M5.5 at maximum light to M9.8 at minimum | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Excluded by both screeners: sample top-up, 1 more for 15 of 15 (seed 1982)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 22 | 1982MNRAS.201..281R | Double-shell circumstellar dust shells. | A exclude EX-THEORY; B exclude EX-THEORY | Models are presented for high optical depth Type II OH-IR sources with deep silicate absorption. | agree |  |
