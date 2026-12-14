# Human check of screening, 2018

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (9): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2018A&A...609A..67K | The close circumstellar environment of Betelgeuse. V. Rotation velocity and mole | A include IN; B include IN | Using a solid body rotation model of the <SUP>28</SUP>SiO(ν= 2, J = 8-7) line emission, we show that the supergiant is rotating | agree |  |
| 2 | 2018A&A...612A.113T | Resolving the clumpy circumstellar environment of the B[e] supergiant LHA 120-S  | A include IN; B include IN | In the infrared, we detect variations in the intensity of the H I emission lines as well as in the emission of the CO band-heads. | agree |  |
| 3 | 2018A&A...618A...2C | An updated stellar census of the Quintuplet cluster | **split** A maybe MAYBE; B exclude EX-NOMOL | we present Hubble Space Telescope/NICMOS+WFC3 photometry and Very Large Telescope/SINFONI+KMOS spectroscopy for ∼100 and 71 cluster members | overturn | no molecular detections |
| 4 | 2018A&A...618A.143N | PACS and SPIRE range spectroscopy of cool, evolved stars | A include IN; B include IN | We present the community with a catalogue of AGB stars and red supergiants (RSGs) with PACS and/or SPIRE spectra reduced according to the current state of the a | agree |  |
| 5 | 2018ARep...62...19K | The Problem of Spectral Mimicry of Supergiants | A maybe MAYBE; B maybe MAYBE | Examples of spectral mimicry are analyzed using uniform, high-quality spectral material obtained on the 6-m telescope of the Special Astrophysical Observatory | overturn | no molecular detections |
| 6 | 2018ApJ...859...14X | The Parallax of the Red Hypergiant VX Sgr with Accurate Tropospheric Delay Calib | **maser** A exclude EX-MASER; B exclude EX-MASER | VLBI phase-referencing observations of 22 GHz H<SUB>2</SUB>O masers emission toward the red hypergiant VX Sgr | agree |  |
| 7 | 2018MNRAS.479..536D | Extended Dust Emission from Nearby Evolved Stars | **split** A exclude EX-TARGET; B maybe MAYBE | In combination with results from CO line emission, we determined the dust-to-gas mass ratio for all the sources in our sample. | overturn | continuum observations |
| 8 | 2018MNRAS.480..320M | Resolving the kinematics of the discs around Galactic B[e] supergiants | A include IN; B include IN | we obtained high-resolution optical and near-infrared (near-IR) spectra for eight selected Galactic B[e] supergiants, for which CO emission has been detected | agree |  |
| 9 | 2018MNRAS.480.3706K | On the evolutionary state of massive stars in transition phases in M33 | A include IN; B include IN | Two stars were found to display CO emission, which was modelled to emerge from a circumstellar or circumbinary Keplerian disc/ring. | agree |  |

## Excluded by both screeners: random sample of 10 of 29 (seed 2018)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 10 | 2018A&A...611A..75S | Wolf-Rayet stars in the Small Magellanic Cloud as testbed for massive star evolu | A exclude EX-THEORY; B exclude EX-THEORY | We used the MESA stellar evolution code to construct two grids of stellar models with SMC metallicity. | agree |  |
| 11 | 2018A&A...616A.124A | NGC 3105: a young open cluster with low metallicity | A exclude EX-NOMOL; B exclude EX-NOMOL | We obtained spectra with classification purposes for 14 blue stars and high-resolution spectroscopy for an in-depth analysis of the six other evolved stars. | agree |  |
| 12 | 2018A&A...617A..45S | Anatomy of the massive star-forming region S106. The [O I] 63 μm line observed w | A exclude EX-TARGET; B exclude EX-TARGET | The central area (40″ × 40″) of the bipolar nebula S106 was mapped in the [O I] line at 63.2 μm (4.74 THz) | agree |  |
| 13 | 2018ApJ...856..129D | Seeing Red in NGC 1978, NGC 55, and NGC 3109 | A exclude EX-TARGET; B exclude EX-TARGET | Spectra of the intermediate-age star cluster NGC 1978 and the dwarf irregular galaxies NGC 55 and NGC 3109 are discussed. | agree |  |
| 14 | 2018ApJ...863..139T | Is AlOH the Astrochemical Reservoir Molecule of AlO?: Insights from Excited Elec | A exclude EX-THEORY; B exclude EX-THEORY | we used state-of-the-art quantum chemical calculations with proven high accuracy to compute the lowest singlet and triplet electronic states of the AlOH and HAl | agree |  |
| 15 | 2018BSRSL..87..108K | Research at the Institute of Astronomy and Astrophysics of the Université Libre  | A exclude EX-TARGET; B exclude EX-TARGET | Over the years, a coherent research strategy has developed in the field of stellar physics at the Institute of Astronomy and Astrophysics (IAA). | agree |  |
| 16 | 2018MNRAS.473.3863L | Progenitors of low-luminosity Type II-Plateau supernovae | A exclude EX-THEORY; B exclude EX-TARGET | Here, we model the SN radiation arising from the low-energy explosion of RSG stars of 12, 25 and 27 M<SUB>☉</SUB> on the main sequence | agree |  |
| 17 | 2018MNRAS.473.4566P | Tidal interaction, star formation and chemical evolution in blue compact dwarf g | A exclude EX-TARGET; B exclude EX-TARGET | The optical spectroscopic and radio interferometric H I 21 cm-line observations of the blue compact dwarf galaxy Mrk 22 are presented. | agree |  |
| 18 | 2018MNRAS.476.3793K | O/H-N/O: the curious case of NGC 4670 | A exclude EX-TARGET; B exclude EX-TARGET | integral field spectroscopic (IFS) observations from Gemini Multi-Object Spectrograph North (GMOS-N) of a group of four H II regions | agree |  |
| 19 | 2018MNRAS.477.1086H | Circumnuclear star formation in Mrk 42 mapped with Gemini Near-infrared Integral | A exclude EX-TARGET; B exclude EX-TARGET | Circumnuclear star formation in Mrk 42 mapped with Gemini Near-infrared Integral Field Spectrograph | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (7)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 20 | 2018A&A...609A..25B | Vibrationally excited water emission at 658 GHz from evolved stars | A include IN; B include IN | Five Asymptotic Giant Branch (AGB) stars and one supergiant (AH Sco) are new detections. | agree |  |
| 21 | 2018A&A...612A..48W | Circumstellar ammonia in oxygen-rich evolved stars | A include IN; B include IN | We detected NH<SUB>3</SUB> inversion and rotational emission in all four targets. | agree |  |
| 22 | 2018ApJ...853...42S | Dynamics of SiO Masers around VX Sgr | **maser** A exclude EX-MASER; B exclude EX-MASER | We performed Very Long Baseline Array (VLBA) observations of SiO masers (v=1,v=2,J=1\to 0) toward VX Sgr from 2006 July to 2008 August. | agree |  |
| 23 | 2018ApJ...856..169Z | New Circumstellar Sources of PO and PN: The Increasing Role of Phosphorus Chemis | A include IN; B include IN | A similar set of lines has been observed toward the supergiant NML Cyg | agree |  |
| 24 | 2018ApJ...869..157C | The Advanced Spectral Library (ASTRAL): Reference Spectra for Evolved M Stars | A maybe MAYBE; B include IN | It includes identifications of the significant atomic and molecular emission and absorption features | agree | needs full text assessment |
| 25 | 2018MNRAS.474.4988S | A disrupted molecular torus around Eta Carinae as seen in <SUP>12</SUP>CO with A | A include IN; B include IN | We present Atacama Large Millimeter Array (ALMA) observations of <SUP>12</SUP>CO 2-1 emission from circumstellar material around the massive star Eta Carinae (η | agree |  |
| 26 | 2018NatCo...9.2534Y | Astrometrically registered maps of H<SUB>2</SUB>O and SiO masers toward VX Sagit | **maser** A exclude EX-MASER; B exclude EX-MASER | Astrometrically registered maps of H<SUB>2</SUB>O and SiO masers toward VX Sagittarii | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (2)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 27 | 2018CoSka..48..187V | Magnetic fields around evolved stars | **split** A maybe MAYBE; B exclude EX-NOMOL | There has long been evidence of magnetic fields in the extended envelopes of asymptotic giant branch (AGB) and red supergiant (RSG) stars. | overturn | no molecular detections |
| 28 | 2018MNRAS.473.3835G | A dearth of OH/IR stars in the Small Magellanic Cloud | **maser** A exclude EX-MASER; B exclude EX-MASER | targeted observations and a survey of 1612-, 1665- and 1667-MHz circumstellar OH maser emission from asymptotic giant branch (AGB) stars and red supergiants (RS | agree |  |
