# Human check of screening, 2014

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (13): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2014A&A...561A..47O | High spectral resolution spectroscopy of the SiO fundamental lines in red giants | A include IN; B include IN | We detected P-Cyg profiles in the SiO lines in the dusty red supergiants VY CMa and VX Sgr, with the latter object being a new detection. | agree |  |
| 2 | 2014A&A...562A..93C | Spitzer observations of a circumstellar nebula around the candidate luminous blu | A include IN; B include IN | Features of C-bearing molecules or grains are not detected. | agree |  |
| 3 | 2014A&A...564A..21R | Ammonia observations in the LBV nebula G79.29+0.46. Discovery of a cold ring and | A include IN; B include IN | We report here the first coherent ring-like structure of dense NH<SUB>3</SUB> gas associated with an evolved massive star. | agree |  |
| 4 | 2014A&A...569A..80G | Dust composition and mass-loss return from the luminous blue variable R71 in the | A maybe MAYBE; B include IN | a very tiny amount of polycyclic aromatic hydrocarbon (PAH) molecules | agree |  |
| 5 | 2014A&A...572A..17M | Properties of the CO and H<SUB>2</SUB>O MOLsphere of the red supergiant Betelgeu | A include IN; B include IN | Our observations in the absorption lines are well reproduced by a molecular layer at 1.2 stellar radii containing both CO and H<SUB>2</SUB>O. | agree |  |
| 6 | 2014A&A...572L...9R | ALMA sub-mm maser and dust distribution of VY Canis Majoris | **maser** A exclude EX-MASER; B exclude EX-MASER | The 658, 321, and 325 GHz masers lie in irregular, thick shells at increasing distances from the centre of expansion. | agree |  |
| 7 | 2014AJ....147...18B | Detached Dust Shell around Wolf-Rayet Star WR60-6 in the Young Stellar Cluster V | A include IN; B include IN | the overall systemic velocity of the molecular <SUP>12</SUP>CO(3 → 2) emission of -45.7 ± 2.3 km s<SUP>-1</SUP> | agree |  |
| 8 | 2014AJ....148...34F | Palomar/TripleSpec Observations of Spitzer/MIPSGAL 24 μm Circumstellar Shells: U | A maybe MAYBE; B maybe MAYBE | We observed 14 MIPSGAL bubbles (MBs), WR149, and 2 objects in the Cygnus-X region (WR138a and BD+43 3710) | overturn | no molecular detections |
| 9 | 2014ApJ...780L..10K | Discovery of the First B[e] Supergiants in M 31 | A include IN; B include IN | based on strong CO band emission detected in their spectra | agree |  |
| 10 | 2014ApJ...784L..21P | A Luminous Blue Variable Star Interacting with a Nearby Infrared Dark Cloud | A include IN; B include IN | the kinematics and physical conditions of G79A are consistent with both shock-induced and UV radiation-induced chemistry driven by the LBV star | agree |  |
| 11 | 2014MNRAS.437..532M | Herschel SPIRE and PACS observations of the red supergiant VY CMa: analysis of t | A include IN; B include IN | Over 260 emission lines were detected in the 190-650 μm SPIRE Fourier Transform Spectrometer spectra, with one-third of the observed lines being attributable to | agree |  |
| 12 | 2014MNRAS.437..843G | IRC -10414: a bow-shock-producing red supergiant star | A include IN; B include IN | our new radio- and (sub)millimetre-wavelength molecular line observations made with the Atacama Pathfinder Experiment 12-m telescope and the Effelsberg 100-m ra | agree |  |
| 13 | 2014MNRAS.443..947L | A K-band spectral mini-survey of Galactic B[e] stars | A include IN; B include IN | The new data show the disappearance of the circumstellar CO emission around this star, previously detectable over decades. | agree |  |

## Excluded by both screeners: random sample of 10 of 24 (seed 2014)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 14 | 2014A&A...562A..17E | Optical and near-infrared observations of SN 2011dh - The first 100 days | A exclude EX-TARGET; B exclude EX-TARGET | We present optical and near-infrared (NIR) photometry and spectroscopy of the Type IIb supernova (SN) 2011dh for the first 100 days. | agree |  |
| 15 | 2014A&A...569A..20M | Massive stars in the giant molecular cloud G23.3-0.3 and W41 | A exclude EX-NOMOL; B exclude EX-NOMOL | We present a stellar spectroscopic survey in the direction of the giant molecular cloud G23.3-0.3. | agree |  |
| 16 | 2014AJ....148...62K | The HD 5980 Multiple System: Masses and Evolutionary Status | A exclude EX-NOMOL; B exclude EX-NOMOL | Two distinct components of the N V 4944 Å line are detected in emission and their radial velocity variations are used to derive masses of 61 and 66 M <SUB>☉</SU | agree |  |
| 17 | 2014ApJ...785..100M | The Trace of the CNO Cycle in the Ring Nebula NGC 6888 | A exclude EX-NOMOL; B exclude EX-NOMOL | The data are based on deep spectroscopical observations taken with the High Dispersion Spectrograph at the 8.2 m Subaru Telescope. | agree |  |
| 18 | 2014ApJ...789...94W | An Optical-Near-IR Study of a Triplet of Super Star Clusters in the Starburst Co | A exclude EX-TARGET; B exclude EX-TARGET | the weakness of red supergiant CO absorption features (appearing at ~6 Myr) in the NIFS H-band spectra, the ages of A2 and A3 are 4.5 ± 1.0 Myr | agree |  |
| 19 | 2014AstL...40..800U | Spectroscopic studies of Cepheids in Circinus (AV Cir, BP Cir) and Triangulum Au | A exclude EX-TARGET; B exclude EX-TARGET | Spectroscopic studies of Cepheids in Circinus (AV Cir, BP Cir) and Triangulum Australe (R TrA, S TrA, U TrA, LR TrA) | agree |  |
| 20 | 2014MNRAS.438.3443H | Chemical abundances associated with gamma-ray bursts: nucleosynthesis in aftergl | A exclude EX-THEORY; B exclude EX-TARGET | Here, we study possible changes in chemical abundances in the GRB afterglow processes of Wolf-Rayet (WR) star wind environments (Case A) and constant density su | agree |  |
| 21 | 2014MNRAS.439..157K | Photometric and spectroscopic studies of star-forming regions within Wolf-Rayet  | A exclude EX-TARGET; B exclude EX-TARGET | We present a study of the properties of star-forming regions within a sample of seven Wolf-Rayet (WR) galaxies. | agree |  |
| 22 | 2014MNRAS.441..964R | Feedback from winds and supernovae in massive stellar clusters - II. X-ray emiss | A exclude EX-THEORY; B exclude EX-TARGET | The X-ray emission from a simulated massive stellar cluster is investigated. | agree |  |
| 23 | 2014RAA....14..979D | The influences of convective overshooting and semiconvection on the chemical evo | A exclude EX-THEORY; B exclude EX-THEORY | The influences of the turbulent diffusion process on chemical evolution and other quantities of the stellar structure are shown in the present paper. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (4)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 24 | 2014ApJ...787L...8P | Light Echoes from η Carinae's Great Eruption: Spectrophotometric Evolution and t | A include IN; B include IN | the spectra show strong molecular transitions of CN at &gt;~ 6800 Å | agree |  |
| 25 | 2014ApJ...794...41C | An HST COS "SNAPshot" Spectrum of the K Supergiant λ Vel (K4Ib-II) | A include IN; B include IN | The λ Vel spectrum shows fluorescent Fe II, Cr II, and H<SUB>2</SUB> emission similar to that observed in the M supergiant α Ori, but more numerous well-defined | agree |  |
| 26 | 2014JApA...35..539S | Outward Motions of SiO Masers around VX Sgr | **maser** A exclude EX-MASER; B exclude EX-MASER | Outward Motions of SiO Masers around VX Sgr | agree |  |
| 27 | 2014MNRAS.442.3316S | The three-dimensional structure of the Eta Carinae Homunculus | A include IN; B include IN | new ESO Very Large Telescope/X-Shooter observations of the H<SUB>2</SUB> λ = 2.121 25 μm emission line | agree |  |
