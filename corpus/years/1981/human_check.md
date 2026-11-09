# Human check of screening, 1981

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (3): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1981ApJ...243..184S | The stellar wind bubble NGC 2359. I. CO, VLA, and optical observations. | A include IN; B include IN | Three CO clouds are observed, spread in velocity over 30 km s<SUP>-1</SUP> and centered on the mean Hα velocity for the H II region. | agree |  |
| 2 | 1981ApJ...245..154K | The chemical composition and origin of the Wolf-rayet ring nebula NGC6888. | **split** A exclude EX-NOMOL; B maybe MAYBE | Spectrophotometric observations of NGC 6888, a ring nebula surrounding the Population I Wolf-Rayet star HD 192163, have been obtained | overturn | no molecular detections |
| 3 | 1981ApJ...251..181J | Model for the circumstellar gas around alpha Orionis. | **split** A maybe MAYBE; B exclude EX-THEORY | The models of the CO density and neutral atomic potassium density are calculated for the outer shell to reproduce simultaneously both the radio detection of CO  | agree | needs full text assessment |

## Excluded by both screeners: random sample of 7 of 7 (seed 1981)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 4 | 1981A&A....94L...1G | The C/N ratio and N-14 abundance as tests of the theories of Wolf-Rayet stars fo | A exclude EX-THEORY; B exclude EX-THEORY | This theory predicts strong constraints on the C/N ratio. | agree |  |
| 5 | 1981A&A....95...14H | Evolution of massive stars with low metal abundance holding for the Magellanic C | A exclude EX-THEORY; B exclude EX-THEORY | Evolutionary computations are performed for stars with masses between 20 and 100 solar masses having chemical abundances holding for the Small Magellanic Cloud | agree |  |
| 6 | 1981A&A....99...97M | The most massive stars evolving to red supergiants - Evolution with mass loss, W | A exclude EX-THEORY; B exclude EX-THEORY | three cases of evolution, with initial 60 solar masses, with and without mass loss from the MS to the end of the C-burning phase, are presented as archetypal ex | agree |  |
| 7 | 1981A&A....99..341M | Spectroscopic observations of H II regions in NGC 5128. III. Quantitative spectr | A exclude EX-TARGET; B exclude EX-TARGET | A quantitative analysis of IDS spectrograms of six bright emission nebulae from the dust disk of NGC 5128, is described. | agree |  |
| 8 | 1981ApJ...250..116M | Infrared studies of the two stellar populations in 30 Doradus. | A exclude EX-PHOT; B exclude EX-PHOT | Band strength indices for the 2.3 micron CO bands are given | agree |  |
| 9 | 1981SSRv...28..227V | The Sixth Catalogue of Galactic Wolf-Rayet Stars - Their Past and Present | A exclude EX-NOMOL; B exclude EX-NOMOL | This paper presents the Sixth Catalogue of galactic Wolf-Rayet stars (Pop. I), a short history on the five earlier WR catalogues, improved spectral classificati | agree |  |
| 10 | 1981SciAm.245b..46W | The newest stars in Orion | A exclude EX-TARGET; B exclude EX-TARGET | The newest stars in Orion | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (7)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 11 | 1981A&A....95..386C | Langmuir Scattering and High Velocity Features in Stellar Water Masers | **maser** A exclude EX-MASER; B exclude EX-MASER | Two prominent stellar water masers, VY CMa and NML Cyg, have been observed over a range of 280 MHz, centered on the 22.2 GHz water line. | agree |  |
| 12 | 1981AJ.....86..410W | Positions of OH maser sources determined with the 100-m telescope. | **maser** A exclude EX-MASER; B exclude EX-MASER | Results of determinations of the positions of 65 OH masers, primarily OH/IR sources, made with the Effelsberg 100-m telescope are reported. | agree |  |
| 13 | 1981AJ.....86..897R | Observations of stellar OH masers with the VLA. | **maser** A exclude EX-MASER; B exclude EX-MASER | Using narrowband filters, two emission features of OH masers were observed in four M-type stars with the VLA. | agree |  |
| 14 | 1981ApJ...243..769L | VLBI observations of the water vapor masers in Cepheus A, S 252 a, Gl2789, GL 21 | **split** **maser** A exclude EX-MASER; B exclude EX-TARGET | We report VLBI observations with angular resolution of 0".003 of H<SUB>2</SUB>O maser sources associated with Cepheus A, S252A, GL 2789/V645 Cyg, GL 2139, CO 59 | agree | needs full text assessment |
| 15 | 1981ApJ...248..542F | The radial velocity of IRC +10420. | **maser** A exclude EX-MASER; B exclude EX-MASER | stellar velocity inferred from spectra of the 18 cm OH maser lines | agree |  |
| 16 | 1981ApJ...248..638L | Circumstellar shells of luminous supergiants. I. Carbon monoxide in rho CAS and  | A include IN; B include IN | The new spectra show strong CO Delta-v = 2 lines of circumstellar origin at kinetic temperatures near 2000 K. | agree |  |
| 17 | 1981ChA&A...5..139Z | A study of the maser source NML CYG | **maser** A exclude EX-MASER; B include IN | In analysing Masheder's observations of the OH 1612 MHz maser source in the direction of NML Cyg | agree |  |

### Excluded by both screeners: sample top-up, 2 more for 9 of 9 (seed 1981)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 18 | 1981AZh....58..106O | The scandium abundance in M supergiants | A exclude EX-PHOT; B exclude EX-PHOT | The gamma and gamma prime system bands of TiO and the gamma system of ZrO bands are considered. | agree |  |
| 19 | 1981ApJ...250..175K | High-velocity gas in the Orion BN/KL region - Observations of the carbon monoxid | A exclude EX-TARGET; B exclude EX-TARGET | These values suggest that the source of outflowing gas is the wind of a massive O star. | agree |  |
