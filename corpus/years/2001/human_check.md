# Human check of screening, 2001

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (10): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2001A&A...366..146R | On the history of the interplay between HD 56925 and NGC 2359 | A include IN; B include IN | mapping the nebula in the J= 1 -&gt; 0 and the J= Hig\ lines of CO | agree |  |
| 2 | 2001A&A...368..950V | Circumstellar masers in the Magellanic Clouds | **maser** A exclude EX-MASER; B exclude EX-MASER | H_2O maser emission was detected in the red supergiants IRAS 04553-6825 and IRAS 05280-6910 | agree |  |
| 3 | 2001A&A...377..868B | Mass, linear momentum and kinetic energy of bipolar flows in protoplanetary nebu | A maybe MAYBE; B include IN | together with the two yellow hypergiants emitting in CO and one young PN | agree | needs full text assessment |
| 4 | 2001AJ....121..267K | Hubble Space Telescope STIS Observations of the Wolf-Rayet Star HD 5980 in the S | **split** A exclude EX-ISM; B maybe MAYBE | Observations of the interstellar and circumstellar absorption components obtained with the Hubble Space Telescope Space Telescope Imaging Spectrograph (STIS) | agree | needs full text assessment |
| 5 | 2001AJ....121.2664C | CO Observations of NGC 2359: The Molecular Clouds Revisited | A include IN; B include IN | the distribution of molecular material associated with the Wolf-Rayet ring nebula NGC 2359 has been determined | agree |  |
| 6 | 2001ARep...45..517P | Wolf-Rayet Stars and Cosmic Gamma-ray Bursts | **split** A exclude EX-NOMOL; B maybe MAYBE | Wolf-Rayet Stars and Cosmic Gamma-ray Bursts | overturn | no molecular detections |
| 7 | 2001ApJ...553L.181R | Shocked Ammonia in the Wolf-Rayet Nebula NGC 2359 | A include IN; B include IN | We report the detection of the (1, 1) and (2, 2) metastable lines of ammonia (NH<SUB>3</SUB>) in the molecular cloud associated with the Wolf-Rayet (W-R) nebula | agree |  |
| 8 | 2001ApJ...556..408J | What Next for the Likely Presupernova HD 179821? | A include IN; B include IN | obtain a map of the J=1--&gt;0 CO emission from the circumstellar shell around HD 179821 | agree |  |
| 9 | 2001ApJ...563..875M | First Detections of Molecular Gas Associated with the Wolf-Rayet Ring Nebula NGC | A include IN; B include IN | first observations of the molecules HCN, HCO<SUP>+</SUP>, CN, and HNC seen in any Wolf-Rayet ring nebula | agree |  |
| 10 | 2001MNRAS.328..301G | OH maser mapping of the evolved star HD 179821: evidence for interacting outflow | **maser** A exclude EX-MASER; B exclude EX-MASER | We have mapped the OH maser emission around HD 179821 in the 1612- and 1667-MHz lines with the MERLIN interferometer array | agree |  |

## Excluded by both screeners: random sample of 14 of 14 (seed 2001)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 11 | 2001A&A...367..983P | Galactic planetary nebulae with Wolf-Rayet nuclei. II. A consistent observationa | A exclude EX-TARGET; B exclude EX-TARGET | We present high resolution spectrophotometric data for a sample of 34 planetary nebulae with [WC] spectral type central stars (WRPNe) in our Galaxy. | agree |  |
| 12 | 2001A&A...374..936L | Sources of carbon and the evolution of the abundance of CNO elements | A exclude EX-THEORY; B exclude EX-TARGET | Using the standard infall model of Galactic chemical evolution, we explore the origin of carbon and calculate the abundance evolution of CNO elements | agree |  |
| 13 | 2001A&A...376..484J | A disrupted molecular ring in planetary nebula G119.3+00.3 (BV 5-1) | A exclude EX-TARGET; B exclude EX-TARGET | the molecular gas in this bipolar planetary nebula is distributed along a very inhomogeneous ring made of clumps | agree |  |
| 14 | 2001AJ....121..354B | NGC 6543: The Rings Around the Cat's Eye | A exclude EX-TARGET; B exclude EX-TARGET | NGC 6543: The Rings Around the Cat's Eye | agree |  |
| 15 | 2001ARep...45..120C | Wolf-Rayet Stars and Relativistic Objects: Distinctions between the Mass Distrib | A exclude EX-NOMOL; B exclude EX-NOMOL | Wolf-Rayet Stars and Relativistic Objects: Distinctions between the Mass Distributions in Close Binary Systems | agree |  |
| 16 | 2001Ap&SS.275..103C | Dust properties of [WCL] CSPNS | A exclude EX-TARGET; B exclude EX-TARGET | Dust properties of [WCL] CSPNS | agree |  |
| 17 | 2001Ap&SS.275..113S | PAH features in the ISO SWS01 spectra of [WR] planetary nebulae | A exclude EX-TARGET; B exclude EX-TARGET | PAH features in the ISO SWS01 spectra of [WR] planetary nebulae | agree |  |
| 18 | 2001ApJ...550L.207C | Circumstellar Carbonaceous Material Associated with Late-Type Dusty WC Wolf-Raye | A exclude EX-NOMOL; B exclude EX-NOMOL | We attribute an absorption feature at 6.2 μm in the spectra of WC stars to amorphous carbon dust. | agree |  |
| 19 | 2001ApJ...551..764L | Chemical Composition and Origin of Nebulae around Luminous Blue Variables | A exclude EX-NOMOL; B exclude EX-THEORY | We use the analysis of the heavy element abundances (C, N, O, S) in circumstellar nebulae around luminous blue variables | agree |  |
| 20 | 2001ApJ...556..121K | Theoretical Modeling of Starburst Galaxies | A exclude EX-TARGET; B exclude EX-TARGET | We have modeled a large sample of infrared starburst galaxies using both the PEGASE v2.0 and STARBURST99 codes | agree |  |
| 21 | 2001ApJ...558..133M | Far Ultraviolet Spectroscopic Explorer Observations of Interstellar Gas toward t | A exclude EX-ISM; B exclude EX-ISM | We discuss the interstellar absorption lines found in Far Ultraviolet Spectroscopic Explorer spectra of the Wolf-Rayet binary Sk 108 | agree |  |
| 22 | 2001ApJ...558L..35H | Far Ultraviolet Spectroscopic Explorer Observations of a Supernova Remnant in th | A exclude EX-ISM; B exclude EX-TARGET | The O VI λ1038 line is contaminated by H<SUB>2</SUB> absorption but is present. | agree |  |
| 23 | 2001MNRAS.325..257S | Chemical abundances and winds of massive stars in M31: a B-type supergiant and a | A exclude EX-NOMOL; B exclude EX-NOMOL | A wind analysis of this early B-type supergiant reveals a mass-loss rate of | agree |  |
| 24 | 2001MNRAS.328..527D | SwSt 1: an O-rich planetary nebula around a C-rich central star | A exclude EX-TARGET; B exclude EX-TARGET | SwSt 1: an O-rich planetary nebula around a C-rich central star | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (12)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 25 | 2001A&A...367..826J | Probing the post-AGB nature of HD 179821. A new radio study of its circumstellar | A include IN; B include IN | We present here new high sensitivity radio observations of HD 179821 in the circumstellar 12CO and 13CO lines. We also report the new detection of HCO+ in this  | agree |  |
| 26 | 2001A&A...368L..34C | SiO emission from a huge, detached shell in IRC +10420 | A include IN; B include IN | We present observations of the v=0 J=2-1 thermal emission of SiO from the very luminous evolved star IRC +10420, performed with the Plateau de Bure interferomet | agree |  |
| 27 | 2001A&A...371.1012S | Magnetic field structure in the outer OH maser envelope of VX Sagittarii | **maser** A exclude EX-MASER; B exclude EX-MASER | The OH 1612 MHz maser transition from the supergiant star VX Sgr has been imaged in all Stokes parameters using MERLIN. | agree |  |
| 28 | 2001A&A...375L...1V | Circular polarization of circumstellar water masers around S Per | **maser** A exclude EX-MASER; B exclude EX-MASER | We present the first circular polarization measurements of circumstellar H<SUB>2</SUB>O masers. | agree |  |
| 29 | 2001ApJ...551L.101S | The Shocking Near-Infrared Spectrum of the Homunculus Nebula Surrounding η Carin | A include IN; B include IN | reveal emission from molecular hydrogen for the first time in this object | agree |  |
| 30 | 2001ApJ...555..405D | Proper Motions of Dust Shells Surrounding NML Cygni | **split** **maser** A exclude EX-NOMOL; B exclude EX-MASER | Assuming the radial outflow velocity can be derived from Doppler-measured velocities of masers surrounding the star | agree |  |
| 31 | 2001ApJ...557..844H | The Infrared Continuum Spectrum of VY Canis Majoris | **split** A maybe MAYBE; B exclude EX-NOMOL | We combine spectra of VY CMa obtained with the short- and long-wavelength spectrometers, SWS and LWS, on the Infrared Space Observatory | agree |  |
| 32 | 2001CRLJ...48...31I | Stellar Evolution and Water Maser Emission | **maser** A exclude EX-MASER; B exclude EX-MASER | water masers around the supergiant star S Per and the continuum source KR 143 | agree |  |
| 33 | 2001CRLRv..47...31I | Stellar Evolution and Water Maser Emission | **maser** A exclude EX-MASER; B exclude EX-MASER | The phase-referencing technique using the fast antenna-switching method has been applied to a pair of water masers around the supergiant star S Per | agree |  |
| 34 | 2001ChPhL..18..458J | Does the Masing Gas Fall Inward VY CMa? | **maser** A exclude EX-MASER; B exclude EX-MASER | The water maser emission from the unusual supergiant, VY CMa, has been observed with the Urumqi 25 m radio telescope. | agree |  |
| 35 | 2001PASJ...53..259I | Snapshot VLBI Observations of SiO v=1 and v=2 (J=1 - 0) Maser Sources | **split** **maser** A exclude EX-MASER; B exclude EX-TARGET | We have made snapshot VLBI observations of SiO masers of the J=1-0 transition at two vibrational levels v=1 and v=2 using the Kashima-Nobeyama Interferometer (K | agree |  |
| 36 | 2001PASP..113..954W | The Spectrum of VY Canis Majoris in 2000 February | A include IN; B include IN | with low-lying atomic lines as well as the molecules TiO and ScO in emission | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (1)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 37 | 2001A&A...369..142B | Bispectrum speckle interferometry observations and radiative transfer modelling  | **split** A exclude EX-NOMOL; B maybe MAYBE | Radiative transfer calculations have been carried out to model the spectral energy distribution, given by ground-based photometry and ISO spectroscopy, and our  | overturn | no molecular detections |
