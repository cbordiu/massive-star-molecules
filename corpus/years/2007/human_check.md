# Human check of screening, 2007

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (12): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2007A&A...462L..37G | Probing the close environment of massive young stars with spectro-astrometry | **split** A exclude EX-TARGET; B maybe MAYBE | Archival VLT near infrared K band spectra (R= 8900) of three massive young stellar objects and one Wolf-Rayet star are examined for spectro-astrometric signatur | overturn | not evolved stars related |
| 2 | 2007A&A...465..457C | Arcsecond-resolution <SUP>12</SUP>CO mapping of the yellow hypergiants IRC +1042 | A include IN; B include IN | We have mapped the <SUP>12</SUP>CO J=2{-}1 and 1-0 emission in these YHGs with the IRAM Plateau de Bure interferometer and the 30 m telescope. | agree |  |
| 3 | 2007A&A...468..233M | Stellar and wind properties of massive stars in the central parsec of the Galaxy | **split** A exclude EX-NOMOL; B maybe MAYBE | We use non-LTE atmosphere models including winds and line-blanketing to reproduce H and K band spectra of these stars obtained with SINFONI on the ESO/VLT. | overturn | no molecular detections |
| 4 | 2007A&A...469..671J | Atmospheric dynamics and the mass loss process in red supergiant stars | A maybe MAYBE; B maybe MAYBE | We present high-resolution, visible spectroscopy of a sample of red supergiants (spectral type M I) and analyse them with a tomographic technique. | agree | need to check full text |
| 5 | 2007A&A...471..551Q | The chemical composition of the circumstellar envelopes around yellow hypergiant | A include IN; B include IN | We have performed single-dish observations of different transitions for twelve molecular species. | agree |  |
| 6 | 2007A&A...474..599P | The molecular and dusty composition of Betelgeuse's inner circumstellar environm | A include IN; B include IN | H2O (7.1 ± 4.7 × 10<SUP>19</SUP> cm<SUP>-2</SUP>), SiO (4.0 ± 1.1 × 10<SUP>20</SUP> cm<SUP>-2</SUP>), Al2O3 | agree |  |
| 7 | 2007ApJ...656.1109M | The Molecular Envelope around the Red Supergiant VY CMa | A include IN; B include IN | millimeter interferometric observations of the molecular envelope around the red supergiant VY CMa with the Submillimeter Array (SMA) | agree |  |
| 8 | 2007ApJ...670.1115S | Spitzer IRS Observations of the Galactic Center: Shocked Gas in the Radio Arc Bu | **split** A exclude EX-ISM; B include IN | We suggest that the shocks are due to the winds from the Quintuplet Cluster Wolf-Rayet stars. | overturn | not associated with specific star |
| 9 | 2007AstBu..62..217K | The evolutionary status of the semiregular variable QY Sge | **split** A exclude EX-NOMOL; B maybe MAYBE | The locations of emission-line features of NaI D lines are invariable, which point to their formation in regions that are external to the supergiant's photosphe | overturn | no molecular detections |
| 10 | 2007ChJAA...7..531C | Measuring the Distance of VX Sagittarii with SiO Maser Proper Motions | **maser** A exclude EX-MASER; B exclude EX-MASER | We report on 43 GHz v=1, J=1--0 SiO maser proper motions in the circumstellar envelope of the M-type semi-regular variable star VX Sgr | agree |  |
| 11 | 2007Natur.447.1094Z | Chemical complexity in the winds of the oxygen-rich supergiant star VY Canis Maj | A include IN; B include IN | Here we report observations of molecules in the oxygen-rich shell of the red supergiant star VY Canis Majoris (VY CMa). | agree |  |
| 12 | 2007PASJ...59..973Y | Near-Infrared Spectroscopic Monitoring Observations of Three Yellow Hypergiants  | A include IN; B include IN | those of ρ Cas showed just a series of time variation in 2.3 μm CO features from nondetection to absorption through emission during 2002-2004 | agree |  |

## Excluded by both screeners: random sample of 10 of 23 (seed 2007)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 13 | 2007A&A...461..571H | Very low-metallicity massive stars:. Pre-SN evolution models and primary nitroge | A exclude EX-THEORY; B exclude EX-THEORY | Stellar evolution models were computed in order to explain the surface abundances observed, in particular of nitrogen. | agree |  |
| 14 | 2007A&A...465L..29C | Binary star progenitors of long gamma-ray bursts | A exclude EX-THEORY; B exclude EX-THEORY | We use a 1D hydrodynamic binary evolution code to simulate the evolution of a 16+15 M<SUB>☉</SUB> binary model | agree |  |
| 15 | 2007A&A...471..585B | The connection between gamma-ray bursts and supernovae Ib/c | A exclude EX-THEORY; B exclude EX-TARGET | We intend to test whether the hypothesis of type Ib/c SNe from different massive progenitors can reproduce the local GRB rate | agree |  |
| 16 | 2007A&A...475L..19L | Pair creation supernovae at low and high redshift | A exclude EX-THEORY; B exclude EX-TARGET | We perform stellar evolution calculations for stars of 150 {M}_☉ and 250 {M}_☉ of low metallicity (Z<SUB>☉</SUB>/5 and Z<SUB>☉</SUB>/20), and analyze their mass | agree |  |
| 17 | 2007A&A...476..745P | The chemical composition of planetary nebulae and HII regions in <ASTROBJ>NGC 31 | A exclude EX-TARGET; B exclude EX-TARGET | We present deep spectrophotometry for a sample of 8 planetary nebulae (PNe) and 12 HII regions distributed throughout the dwarf irregular galaxy NGC 3109 | agree |  |
| 18 | 2007ApJ...655.1157D | A Revised Prescription for the Tayler-Spruit Dynamo: Magnetic Angular Momentum T | A exclude EX-THEORY; B exclude EX-TARGET | we critically examine the basic heuristic assumptions in the model of the Tayler-Spruit dynamo | agree |  |
| 19 | 2007ApJ...657..308K | [Fe II] and H<SUB>2</SUB> Filaments in the Supernova Remnant G11.2-0.3: Supernov | A exclude EX-TARGET; B exclude EX-TARGET | young core-collapse supernova remnant (SNR) G11.2-0.3 | agree |  |
| 20 | 2007ApJS..168..100W | An X-Ray Census of Young Stars in the Massive Southern Star-forming Complex NGC  | A exclude EX-TARGET; B exclude EX-TARGET | We present the first high spatial resolution X-ray study of the massive star-forming region NGC 6357, obtained in a 38 ks Chandra/ACIS observation. | agree |  |
| 21 | 2007PhRvC..76b5805M | Thermal effects on nuclear symmetry energy with a momentum-dependent effective i | A exclude EX-THEORY; B exclude EX-TARGET | we calculate the symmetry energy as a function of the temperature for various values of the baryon density by applying a momentum-dependent effective interactio | agree |  |
| 22 | 2007RMxAA..43..243M | The Neutral Counterpart of an Uncatalogued Nebula and a Probable Interstellar Bu | A exclude EX-ISM; B exclude EX-ISM | CO observations at radio wavelengths, and far and mid IR data, allowed us to detect molecular gas and interstellar dust associated with the structures. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (8)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 23 | 2007A&A...467..269G | Infrared spectroscopy of carbon monoxide in V838 Monocerotis during 2002-2006 | A maybe MAYBE; B include IN | We report spectra of the overtone and fundamental bands of CO in the eruptive variable V838 Mon, which trace the recent evolution of the star and allow its ejec | agree |  |
| 24 | 2007A&A...474..229B | Multi-component absorption lines in the HST spectra of α Scorpii B | A maybe MAYBE; B maybe MAYBE | We present HST/GHRS observation of α Sco B (B2.5 V) showing numerous absorption lines that arises from matter being ejected by the supergiant primary. | agree | needs full text assessment |
| 25 | 2007A&A...474..585M | Eclipse of the B3V companion and flaring of emission lines in V838 Monocerotis | **split** A exclude EX-TARGET; B maybe MAYBE | a sharp central reversal at the same velocity as one of the CO radio emission components | overturn | no molecular detections |
| 26 | 2007A&A...475..569K | Observations of V838 Monocerotis in the CO rotational transitions | **split** A exclude EX-ISM; B maybe MAYBE | An emission has been detected at the position of the object in the <SUP>12</SUP>CO J = 2 →1 and J = 3→2 transitions. | agree |  |
| 27 | 2007ApJ...655..911S | The Structure of the Homunculus. II. Modeling the Physical Conditions in η Carin | **split** A include IN; B exclude EX-THEORY | including the stratification of infrared H<SUB>2</SUB> and [Fe II] emission seen in data obtained with the Phoenix spectrograph on Gemini South | overturn | modelling |
| 28 | 2007ApJ...666L..29T | Identification of Phosphorus Monoxide (X<SUP>2</SUP>Π<SUB>r</SUB>) in VY Canis M | A include IN; B include IN | A new interstellar molecule, PO (X<SUP>2</SUP>Π<SUB>r</SUB>), has been detected toward the envelope of the oxygen-rich supergiant star VY Canis Majoris (VY CMa) | agree |  |
| 29 | 2007ApJ...666L.101S | Excited-State OH Main-Line Masers in AU Geminorum and NML Cygni | **maser** A exclude EX-MASER; B exclude EX-MASER | We present Very Large Array (VLA) observations of the 1665, 1667, and excited-state 4750 MHz main-line OH transitions in AU Gem | agree |  |
| 30 | 2007ApJ...668L.131M | Oxygen-rich Mass Loss with a Pinch of Salt: NaCl in the Circumstellar Gas of IK  | A include IN; B include IN | Five rotational transitions of NaCl at 1 and 2 mm were detected toward VY CMa and three 1 mm lines were observed toward IK Tau | agree |  |
