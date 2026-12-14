# Human check of screening, 1995

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (6): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1995A&A...293..172C | Fundamental parameters of Wolf-Rayet stars. I. Ofpe/WN9 stars. | **split** A exclude EX-NOMOL; B maybe MAYBE | using new high S/N spectroscopy and archive UV and near-IR spectroscopy. | overturn | no molecular detections  |
| 2 | 1995Ap&SS.224..271S | Detection of H<SUB>2</SUB> emission towards the wolf-rayet nebula NGC 2359 | A include IN; B include IN | Detection of H<SUB>2</SUB> emission towards the wolf-rayet nebula NGC 2359 | agree |  |
| 3 | 1995ApJ...438..950C | On the Wind-powered Nebula NGC 2359 and the WN Star HD 56925 | **split** A maybe MAYBE; B exclude EX-THEORY | In case B the bow shock may be powered by another star and collide with the eastern molecular clouds. | overturn | no molecular detections |
| 4 | 1995ApJ...448..416M | Detection of Ammonia Emission toward Oxygen-rich Evolved Stars | A include IN; B include IN | discovered emission in the (J, K) = (1, 1) and (2, 2) inversion transitions of ammonia (NH<SUB>3</SUB>) toward the circumstellar envelopes of the Mira variable  | agree |  |
| 5 | 1995ApJ...448..426S | High-Velocity Gas Associated with the Massive, Evolved Star G25.5+0.2 | **split** A include IN; B exclude EX-ISM | From the <SUP>12</SUP>CO line profile, we find no evidence for an interaction between G25.5+0.2 and any molecular material. | agree |  |
| 6 | 1995ApJ...450L..67M | Discovery of Strong Vibrationally Excited Water Masers at 658 GHz Toward Evolved | **maser** A exclude EX-MASER; B exclude EX-MASER | we detect strong maser emission in this line, which has a frequency near 658 GHz, toward a diverse sample of oxygen-rich red giant and supergiant stars | agree |  |

## Excluded by both screeners: random sample of 10 of 27 (seed 1995)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 7 | 1995A&A...294..529H | The distance to the Wolf-Rayet star HD 50896. | A exclude EX-NOMOL; B exclude EX-NOMOL | high-resolution observations (R=~10^5^) of the interstellar Na I D lines in the spectra of 23 stars which are close to HD 50896 | agree |  |
| 8 | 1995A&A...300..237N | Chemical composition of Wolf-Rayet stars. II. Hydrogen-to-helium ratio. | A exclude EX-NOMOL; B exclude EX-NOMOL | The formation of HeII, HeI and HI lines in the winds of some representative WN stars of different spectral subtypes has been modeled. | agree |  |
| 9 | 1995AJ....110..116K | Aperture Synthesis Observations of Molecular and Atomic Gas in the Wolf- Rayet S | A exclude EX-TARGET; B exclude EX-TARGET | We present aperture synthesis observations of the atomic (H I) and molecular (CO) gas in the Wolf-Rayet starburst galaxy Henize 2-10 (He 2- 10). | agree |  |
| 10 | 1995ApJ...439..604G | The Starburst Galaxy NGC 7714 | A exclude EX-TARGET; B exclude EX-TARGET | Narrowband Hα imaging and long-slit optical and near-infrared spectroscopy are analyzed in a study of the starburst galaxy NGC 7714. | agree |  |
| 11 | 1995ApJ...450..111D | Near-Infrared Imaging and Spectroscopy of the Bright IRAS Galaxy VV 114 | A exclude EX-TARGET; B exclude EX-TARGET | Near-Infrared Imaging and Spectroscopy of the Bright IRAS Galaxy VV 114 | agree |  |
| 12 | 1995ApJ...454..623K | The Central Region in M100: Observations and Modeling | A exclude EX-TARGET; B exclude EX-TARGET | We present new high-resolution observations of the central region in the late-type spiral galaxy M100 (NGC 4321) | agree |  |
| 13 | 1995ApJ...455..125W | The Star Formation Histories and Efficiencies of Two Giant H II Regions in M33 | A exclude EX-TARGET; B exclude EX-TARGET | We have used UBV photometry to re-identify the OB associations which power the two most luminous H II regions in M33, NGC 604 and NGC 595. | agree |  |
| 14 | 1995MNRAS.276.1101A | The nebular spectrum of BD+303639, 0.36-1.05 mum | A exclude EX-TARGET; B exclude EX-TARGET | The dusty young low-excitation planetary nebula BD +303639, denoted as `Campbell's hydrogen envelope star' | agree |  |
| 15 | 1995PASP..107.1130G | On the Relationship between Star Formation and Activity in Galaxies | A exclude EX-TARGET; B exclude EX-TARGET | On the Relationship between Star Formation and Activity in Galaxies | agree |  |
| 16 | 1995PThPh..94..663H | Supernova Nucleosynthesis in Massive Stars | A exclude EX-THEORY; B exclude EX-TARGET | Presupernova models and nucleosynthesis in massive stars are reviewd in the context of supernovae. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (7)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 17 | 1995A&A...293..594B | Accurate radio positions of SiO masers. | **maser** A exclude EX-MASER; B exclude EX-MASER | Highly accurate radio positions of the v=1, J=2-1 SiO maser sources observed with the IRAM interferometer toward 13 late-type stars | agree |  |
| 18 | 1995A&A...299..583C | The molecular gas content of the Keyhole nebula. | A include IN; B include IN | We report the detection of molecular gas emission associated with the Keyhole nebula located near Eta Carinae. | overturn | not massive star related |
| 19 | 1995Ap&SS.224..281H | The Physical and Chemical Properties of Circumstellar Envelopes | **split** A maybe MAYBE; B exclude EX-TARGET | The Physical and Chemical Properties of Circumstellar Envelopes | agree | needs full text assessment |
| 20 | 1995Ap&SS.224..469G | The SiO Masers and Dust Shell of VX SGR | **maser** A maybe MAYBE; B exclude EX-MASER | The SiO Masers and Dust Shell of VX SGR | agree |  |
| 21 | 1995Ap&SS.224..521M | Mid-Infrared Imaging Polarimetry and Circumstellar Magnetic Fields | **split** A exclude EX-NOMOL; B maybe MAYBE | Mid-Infrared Imaging Polarimetry and Circumstellar Magnetic Fields | overturn | no molecular detections |
| 22 | 1995ApJ...449..365G | Interferometric Observations of the SiO Masers and Dust Shell of VX Sagittarii | **maser** A exclude EX-MASER; B exclude EX-MASER | VLBI observations at 7 mm wavelength of the SiO maser emission (J = 1 → 0, υ = 1) in the circumstellar envelope of the late-type variable star VX Sagittarii | agree |  |
| 23 | 1995MNRAS.277L..67G | Detection of SiO J=7-6 maser emission | **split** **maser** A exclude EX-MASER; B exclude EX-TARGET | The first detections of the v=1 and v=2, J=7-6 SiO maser transitions at 300 GHz are reported. | overturn | not massive star related |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (1)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 24 | 1995A&A...302..137R | IRAS 17423-1755: a massive post-AGB star evolving into the planetary nebula stag | **split** **maser** A exclude EX-MASER; B exclude EX-TARGET | The characteristics of the OH maser emission found in IRAS 17423-1755 are consistent with the presence of an equatorial disk of neutral material | agree |  |
