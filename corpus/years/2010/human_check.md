# Human check of screening, 2010

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (14): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2010A&A...511A..51C | VLTI/AMBER spectro-interferometric imaging of VX Sagittarii's inhomogenous outer | A include IN; B include IN | The H<SUB>2</SUB>O molecule seems to be the dominant absorber in the molecular layers. | agree |  |
| 2 | 2010A&A...518L.145R | PACS and SPIRE spectroscopy of the red supergiant VY CMa | A include IN; B include IN | In total, we have identified 13 different molecules and some of their isotopologues. | agree |  |
| 3 | 2010A&A...523A..18D | Probing the mass-loss history of AGB and red supergiant stars from CO rotational | A include IN; B include IN | These expressions are applied to our extensive CO data set to estimate the mass-loss rates of 47 sample stars. | agree |  |
| 4 | 2010AJ....139...68V | A Spitzer Space Telescope Far-Infrared Spectral Atlas of Compact Sources in the  | A include IN; B maybe MAYBE | the shock between the supernova ejecta and ISM is revealed in spectacular fashion by its strong [O I] λ63 μm emission and possibly water vapor | agree |  |
| 5 | 2010AJ....139.1553V | A Spitzer Space Telescope Far-infrared Spectral Atlas of Compact Sources in the  | **split** A exclude EX-TARGET; B maybe MAYBE | These comprise nine young stellar objects (YSOs), the compact H II region N 81 and a similar object within N 84, and two red supergiants (RSGs). | agree | needs full text assessment |
| 6 | 2010ApJ...712L..93T | Exotic Metal Molecules in Oxygen-rich Envelopes: Detection of AlOH (X<SUP>1</SUP | A include IN; B include IN | A new interstellar molecule, AlOH, has been detected toward the envelope of VY Canis Majoris (VY CMa), an oxygen-rich red supergiant. | agree |  |
| 7 | 2010ApJ...713..429J | Multiple Shells Around G79.29+0.46 Revealed from Near-IR to Millimeter Data | A include IN; B include IN | new CO J = 2 → 1 and 4 → 3 maps obtained with the IRAM 30 m radio telescope and the Submillimeter Telescope | agree |  |
| 8 | 2010ApJ...721..267A | Distance and Proper Motion Measurement of the Red Supergiant, S Persei, with VLB | **maser** A exclude EX-MASER; B exclude EX-MASER | We have conducted Very Long Baseline Array phase-referencing monitoring of H<SUB>2</SUB>O masers around the red supergiant, S Persei, for six years. | agree |  |
| 9 | 2010ApJS..191..301A | The Spitzer Atlas of Stellar Spectra (SASS) | A maybe MAYBE; B maybe MAYBE | Several Luminous Blue Variables and other transition stars are present in the Atlas and show very diverse spectra, dominated by circumstellar gas and dust featu | agree | needs full text assessment |
| 10 | 2010BAAA...53..123M | Unveiling the evolutionary phase of B[e] supergiants | A include IN; B include IN | We obtained medium resolution K-band spectra for two B[e] supergiants and one yellow hypergiant (YHG) in the Large Magellanic Cloud (LMC) | agree |  |
| 11 | 2010MNRAS.403..387C | The radio and infrared counterparts of the ring nebula around HD211564 | A include IN; B include IN | The region of the nebula is almost free of molecular gas. Only four small clumps were detected, with a total molecular mass of 790M<SUB>solar</SUB>. | agree |  |
| 12 | 2010MNRAS.405.1976V | Ionized gas, molecules and dust in Sh2-132 | A maybe MAYBE; B include IN | The distribution of the CO emission shows molecular gas bordering the ionized nebula and interacting with it. | agree |  |
| 13 | 2010MNRAS.408L...6L | The <SUP>13</SUP>Carbon footprint of B[e] supergiants | A include IN; B include IN | Both stars clearly show the <SUP>13</SUP>CO band emission, whose strength implies a strong enhancement of <SUP>13</SUP>C | agree |  |
| 14 | 2010PASJ...62..391D | SiO and H<SUB>2</SUB>O Maser Observations of Red Supergiants in Star Clusters Em | **maser** A exclude EX-MASER; B exclude EX-MASER | We detected one red supergiant at the center of Stephenson's #2 and three in a southwest aggregation in the SiO maser line | agree |  |

## Excluded by both screeners: random sample of 10 of 24 (seed 2010)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 15 | 2010A&A...515A..83T | The central star of the planetary nebula PB 8: a Wolf-Rayet-type wind of an unus | A exclude EX-TARGET; B exclude EX-TARGET | The central star of the planetary nebula PB 8: a Wolf-Rayet-type wind of an unusual WN/WC chemical composition | agree |  |
| 16 | 2010A&A...516A..39G | New groups of planetary nebulae with peculiar dust chemistry towards the Galacti | A exclude EX-TARGET; B exclude EX-TARGET | We investigate Galactic bulge planetary nebulae without emission-line central stars | agree |  |
| 17 | 2010A&A...517A..56F | Class I and Class II methanol masers in high-mass star-forming regions | A exclude EX-TARGET; B exclude EX-TARGET | Class I and Class II methanol masers in high-mass star-forming regions | agree |  |
| 18 | 2010A&A...517A..85L | Massive star formation in Wolf-Rayet galaxies. IV. Colours, chemical-composition | A exclude EX-TARGET; B exclude EX-TARGET | We have performed a comprehensive multiwavelength analysis of a sample of 20 starburst galaxies that show a substantial population of very young massive stars | agree |  |
| 19 | 2010A&A...518L.137V | Herschel images of NGC 6720: H<SUB>2</SUB> formation on dust grains | A exclude EX-TARGET; B exclude EX-TARGET | This is an evolved planetary nebula with a central star that is currently on the cooling track | agree |  |
| 20 | 2010ApJ...709..597G | Origin of the Galactic Center S-Stars: Gravitational Torques from Lin-Shu-Type S | A exclude EX-TARGET; B exclude EX-TARGET | A model is proposed to explain the S-stars. | agree |  |
| 21 | 2010ApJ...710..706M | Near-infrared Counterparts to Chandra X-ray Sources Toward the Galactic Center.  | A exclude EX-NOMOL; B exclude EX-NOMOL | We have spectroscopically confirmed 16 new massive stellar counterparts to the X-ray population, including nitrogen-type (WN) and carbon-type (WC) Wolf-Rayet st | agree |  |
| 22 | 2010ApJ...714.1015S | A Multiwavelength Study of Star Formation in the Vicinity of Galactic H II Regio | A exclude EX-TARGET; B exclude EX-TARGET | star formation in Sh 2-100 region might have been induced by an expanding H I shell | agree |  |
| 23 | 2010ApJ...714L..26T | A Runaway Wolf-Rayet Star as the Origin of <SUP>26</SUP>Al in the Early Solar Sy | A exclude EX-THEORY; B exclude EX-THEORY | We then show that this SLR likely originated in a Wolf-Rayet star that escaped from its parent cluster and interacted with a neighboring molecular cloud. | agree |  |
| 24 | 2010MNRAS.407..133S | Star clusters in the Sh2-132 complex: clues about the connection between embedde | A exclude EX-NOMOL; B exclude EX-TARGET | Finally, we have searched for star clusters around the two known Wolf-Rayet stars in the complex. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (7)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 25 | 2010A&A...510A..80P | The ISO Long Wavelength Spectrometer line spectrum of VY Canis Majoris and other | A include IN; B include IN | We present line fluxes for the unblended H<SUB>2</SUB>O and CO lines, and present detections of several possible ν<SUB>2</SUB>=1 vibrationally excited water lin | agree |  |
| 26 | 2010A&A...521L...7M | Herschel/HIFI deepens the circumstellar NH<SUB>3</SUB> enigma | A include IN; B include IN | toward VY CMa, OH 26.5+0.6, IRC+10420, and IK Tau | agree |  |
| 27 | 2010A&A...521L..51H | Polarisation observations of VY Canis Majoris H<SUB>2</SUB>O 5<SUB>32</SUB>-4<SU | **maser** A exclude EX-MASER; B include IN | We report the first astronomical detection to date of H<SUB>2</SUB>O maser emission at 620.701 GHz. | agree |  |
| 28 | 2010A&A...524A..99S | Outburst OH maser activity in the envelopes of S Persei and VX Sagittarii * | **maser** A exclude EX-MASER; B exclude EX-MASER | Full-polarization spectra at 1612 and 1667 MHz were obtained with the Nançay radio telescope | agree |  |
| 29 | 2010Ap&SS.328..113M | Investigating the semi-regular light variations of the bright M5 supergiant: α H | **split** A maybe MAYBE; B exclude EX-NOMOL | Investigating the semi-regular light variations of the bright M5 supergiant: α Herculis | overturn | no molecular detections |
| 30 | 2010ApJ...720L.102T | Comparative Spectra of Oxygen-rich Versus Carbon-rich Circumstellar Shells: VY C | A include IN; B include IN | In VY CMa, 128 emission features were detected arising from 18 different molecules | agree |  |
| 31 | 2010ApJS..190..348T | The Arizona Radio Observatory 1 mm Spectral Survey of IRC +10216 and VY Canis Ma | A include IN; B include IN | In VY CMa, 130 distinct molecular lines were detected, 14 of which cannot be identified | agree |  |
