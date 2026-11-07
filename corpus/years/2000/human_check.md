# Human check of screening, 2000

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (4): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2000A&A...362..236V | Spectroscopy of the candidate luminous blue variable at the center of the ring n | **split** A exclude EX-ISM; B maybe MAYBE | A few prominent infrared lines are unidentified. | overturn | no molecular detections |
| 2 | 2000AJ....120.1963C | A Search for Interstellar Bubbles surrounding Massive Stars in Perseus OB1 | **split** A exclude EX-TARGET; B maybe MAYBE | Some of these features also have infrared and/or molecular counterparts. | overturn | large scale structures |
| 3 | 2000ApJ...538..801T | Water on the Early M Supergiant Stars α Orionis and μ Cephei | A include IN; B include IN | The observed spectra can best be interpreted by the water gas with the column density of the order of 10<SUP>20</SUP> cm<SUP>-2</SUP> and temperature about 1500 | agree |  |
| 4 | 2000ApJ...543..868M | Mid-Infrared Interferometry on Spectral Lines. III. Ammonia and Silane around IR | A include IN; B include IN | For VY CMa, a combination of interferometric and spectral observations suggest that NH<SUB>3</SUB> is forming near the termination of the gas acceleration phase | agree |  |

## Excluded by both screeners: random sample of 10 of 37 (seed 2000)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 5 | 2000A&A...355..176M | Synthesis of <SUP>19</SUP>F in Wolf-Rayet stars | A exclude EX-THEORY; B exclude EX-THEORY | These yields are calculated on grounds of detailed stellar evolutionary sequences for an extended range of initial masses | agree |  |
| 6 | 2000A&A...357..572C | Dust formation in carbon-rich Wolf-Rayet stars. I. Chemistry of small carbon clu | A exclude EX-THEORY; B exclude EX-THEORY | develop for the first time non-equilibrium, chemical kinetic routes to nucleating dust precursors in the outflow | agree |  |
| 7 | 2000A&A...359..138T | Chemical composition of HD 179821 (IRAS 19114+0002) | A exclude EX-TARGET; B exclude EX-TARGET | HD 179821 is a low mass post-AGB carbon-poor supergiant and not a population I massive red supergiant | agree |  |
| 8 | 2000A&A...362..310C | Mid-infrared imaging and spectrophotometry of N 66 in the SMC with ISOCAM | A exclude EX-TARGET; B exclude EX-TARGET | Finally several stars have been detected at 6.75 mu m. Two are red supergiants; the other stars are blue and the IR emission is due to circumstellar matter | agree |  |
| 9 | 2000A&A...363..130B | Infrared photometry of the Local Group dwarf irregular galaxy IC 10 | A exclude EX-TARGET; B exclude EX-TARGET | We present near infrared JHK photometry for the central area of the irregular dwarf galaxy IC 10. | agree |  |
| 10 | 2000AJ....120.2383H | The Star Clusters in the Starburst Irregular Galaxy NGC 1569 | A exclude EX-PHOT; B exclude EX-TARGET | The presence of the red supergiant stars in clusters A and B is also verified in near-infrared spectra, where we find strong stellar CO absorption features. | agree |  |
| 11 | 2000ApJ...540.1041S | A Clue to the Extent of Convective Mixing Inside Massive Stars: The Surface Hydr | A exclude EX-THEORY; B exclude EX-THEORY | According to our stellar model calculations, most LBVs are post-red-supergiant objects in a late blue phase of dynamical instability | agree |  |
| 12 | 2000ApJ...545..205S | The Young Starburst Nucleus of the Wolf-Rayet LINER Galaxy NGC 6764 | A exclude EX-TARGET; B exclude EX-TARGET | Near-infrared (NIR) K-band imaging spectroscopy of the central 8" (1.3 kpc) in the Wolf-Rayet LINER galaxy NGC 6764 | agree |  |
| 13 | 2000KFNT...16..195G | Wolf-Rayet galaxies | A exclude EX-TARGET; B exclude EX-TARGET | The modern state of the investigations of the Wolf-Rayet galaxies is reviewed. | agree |  |
| 14 | 2000MNRAS.318...77H | The optical spectrum of the planetary nebula NGC 6543 | A exclude EX-TARGET; B exclude EX-TARGET | The optical spectrum of the planetary nebula NGC 6543 | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (3)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 15 | 2000ApJ...540L..99T | Water in Emission in the Infrared Space Observatory Spectrum of the Early M Supe | A include IN; B include IN | We report a detection of water in emission in the spectrum of the M2 supergiant star μ Cephei (M2 Ia) observed by the Short-Wavelength Spectrometer on board Inf | agree |  |
| 16 | 2000ApJ...545L.149B | Rotation in the Envelope of an Evolved Star: Observations of the SIO Masers Towa | **maser** A exclude EX-MASER; B exclude EX-MASER | We present the first images of the SiO masers toward NML Cyg observed using the Very Long Baseline Array. | agree |  |
| 17 | 2000MNRAS.319...95B | Unlocking the Keyhole: H<SUB>2</SUB> and PAH emission from molecular clumps in t | A include IN; B include IN | we have made images of the region in H<SUB>2</SUB> 1-0 S(1) (2.122-μm) emission and polycyclic aromatic hydrocarbon (PAH) emission at 3.29μm | overturn | no massive stars |
