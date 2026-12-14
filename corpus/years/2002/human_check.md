# Human check of screening, 2002

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (7): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2002A&A...384..965B | CO 1st overtone spectra of cool evolved stars: Diagnostics for hydrodynamic atmo | **split** A maybe MAYBE; B exclude EX-PHOT | The sample comprises 8 M supergiants, 5 M giants, 3 S stars, 6 carbon stars, and 2 RV Tauri variables. | agree | needs full text assessment |
| 2 | 2002A&A...389..874C | On the massive star contents of Cygnus OB2 | A include IN; B maybe MAYBE | We also present spectra of three luminous stars with CO overtone emission, one of them having also intense H<SUB>2</SUB> emission and being associated with comp | agree |  |
| 3 | 2002A&A...392..653C | Stellar and wind properties of LMC WC4 stars. A metallicity dependence for Wolf- | **split** A exclude EX-NOMOL; B maybe MAYBE | optical/IR ground-based (2.3 m MSSSO, NTT) spectroscopy to determine the physical parameters of six WC4-type Wolf-Rayet stars in the Large Magellanic Cloud. | overturn | no molecular detections |
| 4 | 2002AJ....124.1625P | Multiwavelength Study of the Nebula Associated with the Galactic LBV Candidate H | A maybe MAYBE; B include IN | polycyclic aromatic hydrocarbon emission is detected from its caps, i.e., the lobes seen in the ISO images | agree |  |
| 5 | 2002AJ....124.2920N | Detection of <SUP>12</SUP>CO J=1--&gt;0 and J=2--&gt;1 Emission from the Luminou | A include IN; B include IN | We present the first detection of <SUP>12</SUP>CO J=2--&gt;1 and J=1--&gt;0 emission from the luminous blue variable AG Carinae. | agree |  |
| 6 | 2002ApJ...572..288E | An Infrared Ring Nebula around MSX5C G358.5391+00.1305: The True Nature of Suspe | A maybe MAYBE; B maybe MAYBE | Wray 17-96 is more likely a candidate to be a luminous blue variable (LBV) surrounded by a large spherical ejecta shell | overturn | no molecular detections |
| 7 | 2002ApJ...579L..91C | The Infrared Emission Features in the Spectrum of the Wolf-Rayet star WR 48a | A maybe MAYBE; B include IN | we attribute the emission features to large carbonaceous molecules or amorphous carbon dust grains in the circumstellar environment of WR 48a | agree | needs full text assessment |

## Excluded by both screeners: random sample of 16 of 16 (seed 2002)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 8 | 2002A&A...386L...5L | Hydrogen infrared recombination lines as a diagnostic tool for the geometry of t | A exclude EX-NOMOL; B exclude EX-NOMOL | We have analysed the infrared hydrogen recombination lines of a sample of well studied hot massive stars observed with the Infrared Space Observatory. | agree |  |
| 9 | 2002A&A...389..162N | The mass-loss rates of Wolf-Rayet stars explained by optically thick radiation d | A exclude EX-THEORY; B exclude EX-THEORY | Observed, clumping-corrected mass-loss rates of Galactic Wolf-Rayet (WR) stars are compared with predictions of the optically thick radiation driven wind models | agree |  |
| 10 | 2002A&A...389..446D | Chemistry as a probe of the structures and evolution of massive star-forming reg | A exclude EX-TARGET; B exclude EX-TARGET | detailed thermal and gas-phase chemical models for the envelope of the massive star-forming region AFGL 2591 | agree |  |
| 11 | 2002A&A...391..979S | The evolutionary status of Sher 25 - implications for blue supergiants and the p | A exclude EX-NOMOL; B exclude EX-NOMOL | We present optical high-resolution spectra of Sher 25 and a model photosphere and unified stellar wind analysis | agree |  |
| 12 | 2002AcA....52...81N | Kinematical Structure of Wolf-Rayet Winds. I.Terminal Wind Velocity | A exclude EX-NOMOL; B exclude EX-NOMOL | based on PCyg profiles of lambda1550 CIV resonance line were derived from the archive high and low resolution IUE spectra | agree |  |
| 13 | 2002Ap.....45...32K | Ionization and Cooling of a Hot Plasma with Temperature Fluctuations | A exclude EX-TARGET; B exclude EX-TARGET | Ionization and Cooling of a Hot Plasma with Temperature Fluctuations | agree |  |
| 14 | 2002ApJ...572L.147S | On the Progenitor of the Type Ic Supernova 2002ap | A exclude EX-TARGET; B exclude EX-TARGET | This Letter presents wide-field optical and near-IR (UBVRIHαK<SUP>'</SUP>) images of the galaxy M74 | agree |  |
| 15 | 2002ApJ...574..179R | VLA Observations of H I in the Helix Nebula (NGC 7293) | A exclude EX-TARGET; B exclude EX-TARGET | We report the detection of 21 cm line emission from H I in the planetary nebula NGC 7293 (the Helix Nebula). | agree |  |
| 16 | 2002ApJ...574L..83D | Discovery of an Edge-on Dust Disk around the [WC10] Central Star CPD -56°8032 | A exclude EX-TARGET; B exclude EX-TARGET | the [WCL] planetary nebula central star CPD -56°8032 | agree |  |
| 17 | 2002ApJ...577L.107B | Discovery and Quantitative Spectral Analysis of an Ofpe/WN9 (WN11) Star in the S | A exclude EX-NOMOL; B exclude EX-NOMOL | We have performed a detailed non-LTE analysis of the stellar spectrum and have derived a chemical abundance pattern that includes H, He, C, N, O, Al, Si, and Fe | agree |  |
| 18 | 2002ApJ...578..335F | The Limiting Stellar Initial Mass for Black Hole Formation in Close Binary Syste | A exclude EX-THEORY; B exclude EX-THEORY | We present models for the complete life and death of a 60 M<SUB>solar</SUB> star evolving in a close binary system | agree |  |
| 19 | 2002ApJ...581..258F | Massive Stars in the Arches Cluster | A exclude EX-NOMOL; B exclude EX-ISM | We conclude that the most massive stars are bona fide Wolf-Rayet (W-R) stars | agree |  |
| 20 | 2002MNRAS.331..521C | Modelling methanol and hydroxyl masers in star-forming regions | A exclude EX-TARGET; B exclude EX-TARGET | Modelling methanol and hydroxyl masers in star-forming regions | agree |  |
| 21 | 2002MNRAS.332..879C | The dual dust chemistries of planetary nebulae with [WCL] central stars | A exclude EX-TARGET; B exclude EX-TARGET | The dual dust chemistries of planetary nebulae with [WCL] central stars | agree |  |
| 22 | 2002PASP..114..602D | A New Look at the Evolution of Wolf-Rayet Central Stars of Planetary Nebulae | A exclude EX-TARGET; B exclude EX-TARGET | we construct a speculative scenario for the evolution of Wolf-Rayet central stars of planetary nebulae | agree |  |
| 23 | 2002POBeo..73..181N | Red supergiants in M31: extinction, metallicities and gas-to-dust ratio | A exclude EX-ISM; B exclude EX-ISM | The derived individual extinctions and pencil beams values from three different gas maps (Westerbork HI, VLA HI and IRAM CO (1→0)-line survey) were used to obta | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (3)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 24 | 2002A&A...394..975D | A high-sensitivity OH 5-cm line survey in late-type stars | **maser** A exclude EX-MASER; B exclude EX-MASER | We have undertaken a comprehensive search for 5-cm excited OH maser emission from evolved stars | agree |  |
| 25 | 2002MNRAS.331....7S | Near-infrared and optical emission-line structure of the Keyhole Nebula in NGC 3 | A maybe MAYBE; B maybe MAYBE | Molecular clumps in the region are also discussed. | overturn | no massive stars |
| 26 | 2002MNRAS.337.1252S | Dissecting the Homunculus nebula around Eta Carinae with spatially resolved near | A include IN; B include IN | Molecular hydrogen traces cool gas and dust in the polar lobes, while [FeII] blankets their inner surfaces. | agree |  |

### Excluded by both screeners: sample top-up, 2 more for 18 of 18 (seed 2002)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 27 | 2002A&A...395..161B | Near infra-red spectroscopy of V838 Monocerotis | A exclude EX-TARGET; B exclude EX-TARGET | The spectra also show the strong presence of the first and second overtone <SUP>12</SUP>CO bands seen in the K and H bands. | agree |  |
| 28 | 2002ApJ...567..391M | Observations of H<SUB>3</SUB><SUP>+</SUP> in the Diffuse Interstellar Medium | A exclude EX-ISM; B exclude EX-ISM | Surprisingly large column densities of H<SUB>3</SUB><SUP>+</SUP> have been detected using infrared absorption spectroscopy in seven diffuse cloud sight lines | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Excluded by both screeners: sample top-up, 2 more for 20 of 20 (seed 2002)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 29 | 2002A&A...384..393M | The Sagittarius dwarf irregular galaxy: Metallicity and stellar populations | A exclude EX-TARGET; B exclude EX-TARGET | We present deep BVI observations of the dwarf irregular galaxy UKS 1927-177 in Sagittarius (SagDIG). | agree |  |
| 30 | 2002ApJ...580..928S | Magnetic Fields in Shocked Regions: Very Large Array Observations of H<SUB>2</SU | A exclude EX-TARGET; B exclude EX-TARGET | We present VLA observations of the Zeeman effect in 22 GHz H<SUB>2</SUB>O masers in several high-mass star-forming regions. | agree |  |
