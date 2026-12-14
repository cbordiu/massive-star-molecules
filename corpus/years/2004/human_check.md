# Human check of screening, 2004

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (5): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2004A&A...418..675P | Interferometric observations of the supergiant stars α Orionis and α Herculis wi | A include IN; B include IN | This consistent picture can be considered strong support for the presence of a sphere of warm water vapor | agree |  |
| 2 | 2004A&A...427..839C | Triggered massive star formation in the vicinity of WR 48a | **split** **maser** A exclude EX-MASER; B exclude EX-TARGET | The presence of coincindent H<SUB>2</SUB>O, OH and methanol maser emission is suggestive of ongoing massive star formation | overturn | molecules associated with star formation |
| 3 | 2004ApJ...616..506E | Infrared Observations of the Candidate LBV 1806-20 and Nearby Cluster Stars1, | **split** A include IN; B exclude EX-ISM | an ammonia absorption feature sets yet another lower limit to the distance of greater than 5.7 kpc | agree |  |
| 4 | 2004ApJ...616L..47S | Interferometric Observation of the Highly Polarized SiO Maser Emission from the  | **maser** A exclude EX-MASER; B exclude EX-MASER | We used the Submillimeter Array to image the SiO maser emission in the v=1, J=5-4 transition associated with the peculiar red supergiant VY Canis Majoris. | agree |  |
| 5 | 2004ApJS..154..651W | An Atlas of Far-Ultraviolet Spectra of Wolf-Rayet Stars from the FUSE Satellite | **split** A exclude EX-NOMOL; B maybe MAYBE | We discuss the FUV spectral morphology of the different WR sequences, emphasizing the wide range of ions and chemical species exhibiting well-developed P Cygni  | overturn | no molecular detections |

## Excluded by both screeners: random sample of 18 of 18 (seed 2004)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 6 | 2004A&A...419..191C | The connection between W31, SGR 1806-20, and LBV 1806-20: Distance, extinction,  | A exclude EX-ISM; B exclude EX-ISM | Based on observations of CO emission lines and NH_3 absorption features from molecular clouds along the line of sight to G10.0-0.3 | agree |  |
| 7 | 2004A&A...425..543P | AO-assisted observations of G61.48+0.09.  Massive star formation at high resolut | A exclude EX-TARGET; B exclude EX-TARGET | The characterisation of the stellar populations of ultra-compact HII (UCHII{}) regions is one of the key means of understanding the formation and evolution of m | agree |  |
| 8 | 2004A&A...425..649H | Stellar evolution with rotation. XII. Pre-supernova models | A exclude EX-THEORY; B exclude EX-THEORY | We describe the latest developments of the Geneva stellar evolution code in order to model the pre-supernova evolution of rotating massive stars. | agree |  |
| 9 | 2004A&A...427..231G | The populations of planetary nebulae in the direction of the Galactic bulge.  Ch | A exclude EX-TARGET; B exclude EX-TARGET | We have observed 44 planetary nebulae (PNe) in the direction of the Galactic bulge | agree |  |
| 10 | 2004A&A...428..425L | The tidally disturbed luminous compact blue galaxy Mkn 1087 and its surroundings | A exclude EX-TARGET; B exclude EX-TARGET | The tidally disturbed luminous compact blue galaxy Mkn 1087 and its surroundings | agree |  |
| 11 | 2004AJ....128.1196M | NGC 604, the Scaled OB Association (SOBA) Prototype. I. Spatial Distribution of  | A exclude EX-ISM; B exclude EX-TARGET | shows a very good correlation with the total CO (1--&gt;0) column, indicating that most of the dust resides in the cold molecular phase | agree |  |
| 12 | 2004ARep...48..534T | The Evolutionary Status of Ultraluminous X-ray Sources | A exclude EX-TARGET; B exclude EX-TARGET | The Evolutionary Status of Ultraluminous X-ray Sources | agree |  |
| 13 | 2004ApJ...600..986S | Processing of Presolar Grains around Post-Asymptotic Giant Branch Stars: Silicon | A exclude EX-TARGET; B exclude EX-TARGET | Processing of Presolar Grains around Post-Asymptotic Giant Branch Stars: Silicon Carbide as the Carrier of the 21 Micron Feature | agree |  |
| 14 | 2004ApJ...606..862O | Stellar and Gaseous Abundances in M82 | A exclude EX-TARGET; B exclude EX-TARGET | The near-infrared (near-IR) absorption spectra of starburst galaxies show several atomic and molecular lines from red supergiants that can be used to infer reli | agree |  |
| 15 | 2004ApJ...609..378H | Far-Ultraviolet Spectroscopic Analyses of Four Central Stars of Planetary Nebula | A exclude EX-TARGET; B exclude EX-TARGET | We analyze the far-UV/UV spectra of four central stars of planetary nebulae (CSPNs) | agree |  |
| 16 | 2004ApJ...611..452E | Evolution of Massive Stars Up to the End of Central Oxygen Burning | A exclude EX-THEORY; B exclude EX-THEORY | We present a detailed study of the evolution of massive stars of masses 15, 20, 25, and 30 M<SUB>solar</SUB> assuming solar-like initial chemical composition. | agree |  |
| 17 | 2004ApJ...615..228B | Abundances of Metal-rich H II Regions in M51 | A exclude EX-TARGET; B exclude EX-TARGET | We have obtained multiobject spectroscopy of H II regions in the spiral galaxy M51 with the Keck I telescope and the Low Resolution Imaging Spectrometer. | agree |  |
| 18 | 2004ApJS..153..243L | Massive Star Formation and Tidal Structures in HCG 31 | A exclude EX-TARGET; B exclude EX-TARGET | We find that member F hosts the youngest starburst of the group, showing a substantial population of Wolf-Rayet stars. | agree |  |
| 19 | 2004ApJS..153..429K | Strong Emission Line H II Galaxies in the Sloan Digital Sky Survey. I. Catalog o | A exclude EX-TARGET; B exclude EX-TARGET | We present the first edition of the SDSS H II galaxies with Oxygen abundances Catalog (SHOC) | agree |  |
| 20 | 2004AstL...30...65C | Type-Ia Supernovae in Dense Circumstellar Gas | A exclude EX-TARGET; B exclude EX-TARGET | Type-Ia Supernovae in Dense Circumstellar Gas | agree |  |
| 21 | 2004MNRAS.354..575R | On the origin of fluorine in the Milky Way | A exclude EX-THEORY; B exclude EX-TARGET | We present a model for the chemical evolution of fluorine in the Milky Way using a semi-analytic multizone chemical evolution model. | agree |  |
| 22 | 2004OAP....17..109V | Abundances of r-PROCESS Elements in the Photosphere of Red Supergiant Star PMMR2 | A exclude EX-NOMOL; B exclude EX-NOMOL | Detailed analysis of chemical abundances determined from high-resolution CCD-spectrogram of supergiant star PMMR23 (K5 I) in SMC is presented. | agree |  |
| 23 | 2004PASP..116.1135H | Molecular Hydrogen Kinematics and Structure in the Ring Nebula | A exclude EX-TARGET; B exclude EX-TARGET | This paper presents the radial velocity structure of the molecular hydrogen distribution in the Ring Nebula (NGC 6720). | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (10)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 24 | 2004A&A...421.1149O | Warm water vapor envelope in the supergiants α Ori and α Her and its effects on  | A include IN; B include IN | The angular diameters as well as the high-resolution spectra of α Ori and α Her obtained in the 11 μm region can be reproduced by a warm water vapor envelope | agree |  |
| 25 | 2004ApJ...607..460L | 0.8-13 Micron Spectroscopy of V838 Monocerotis and a Model for Its Emission | A maybe MAYBE; B maybe MAYBE | The later spectra showed absorption by gaseous H<SUB>2</SUB>O, CO, AlO, TiO, SiO, SO<SUB>2</SUB>, OH, VO, and SH | agree |  |
| 26 | 2004ApJ...608..480B | Ground-State SiO Maser Emission toward Evolved Stars | **maser** A exclude EX-MASER; B exclude EX-MASER | We have made the first unambiguous detection of vibrational ground-state maser emission from <SUP>28</SUP>SiO toward six evolved stars. | agree |  |
| 27 | 2004ApJ...610..427Z | Observations of Water Vapor Outflow from NML Cygnus | A include IN; B include IN | We report new observations of the far-infrared and submillimeter water vapor emission of NML Cygnus based on data gathered with the Infrared Space Observatory | agree |  |
| 28 | 2004MNRAS.348...34E | First polarimetric images of NML Cyg at 1612 and 1665 MHz | **maser** A exclude EX-MASER; B exclude EX-MASER | MERLIN interferometric observations of this object were obtained in 1993 October in full polarization, at 1612 and 1665 MHz. | agree |  |
| 29 | 2004MNRAS.351L..15S | The systemic velocity of Eta Carinae<SUP>*</SUP> | A include IN; B include IN | High-resolution spectra of molecular hydrogen in the Homunculus nebula allow for the first direct measurement of the systemic velocity of η Carinae. | agree |  |
| 30 | 2004MNRAS.355.1348M | Asymptotic giant branch superwind speed at low metallicity | **maser** A exclude EX-MASER; B exclude EX-MASER | a survey for OH maser emission at 1612 MHz from dust-enshrouded asymptotic giant branch (AGB) stars and supergiants in the Large Magellanic Cloud (LMC) and the  | agree | needs full text assessment |
| 31 | 2004PASJ...56..193N | Study of the Bipolar Nebula IRAS 19312+1950. I. Mapping Observations | **split** A include IN; B exclude EX-TARGET | We conclude that IRAS 19312+1950 is an AGB/post-AGB star that evolved from a massive progenitor. | overturn | no massive star related |
| 32 | 2004PASJ...56..475S | First mm-VLBI Observations between the TRAO 14-m and the NRO 45-m Telescopes: Ob | **maser** A exclude EX-MASER; B exclude EX-MASER | successful detections of SiO v = 1, J = 2 - 1 maser emissions from VY CMa and Orion KL in 2001 June | agree |  |
| 33 | 2004PASJ...56.1083D | Study of the Bipolar Nebula IRAS 19312+1950. II. Circumstellar Chemistry | **split** A maybe MAYBE; B exclude EX-TARGET | IRAS 19312+1950 is an exotic mass-losing evolved star embedded in a low-mass (∼ M<SUB>odot</SUB>) dark cloud | overturn | not a massive star |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (1)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 34 | 2004NewA....9..545H | Searching for radiative pumping lines of OH masers: II. The 53.3 μm absorption l | A include IN; B include IN | red supergiants (RSGs) and AGB stars tend to show strong blue-shifted filling emission in their 53.3 μm absorption line profiles | agree |  |
