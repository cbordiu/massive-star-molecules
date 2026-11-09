# Human check of screening, 1998

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (8): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1998A&A...337..141V | Discovery of H_2O maser emission from the red supergiant IRAS04553-6825 in the L | **maser** A exclude EX-MASER; B exclude EX-MASER | We report the detection of 22 GHz H_2O maser emission from the red supergiant IRAS04553-6825 in the Large Magellanic Cloud. | agree |  |
| 2 | 1998A&A...340..483H | An optical and near-IR spectroscopic study of the extreme P Cygni-type supergian | **split** A exclude EX-NOMOL; B maybe MAYBE | based on high quality optical (AAT, MSO, CTIO) and near-IR (UKIRT, CFHT, CTIO) spectroscopy | overturn | no molecular detections |
| 3 | 1998A&AS..129..541O | High resolution spectroscopy of the post-red supergiant IRC+10420. I. The data | **split** A exclude EX-NOMOL; B maybe MAYBE | The spectrum is shown, and an identification list of lines in the spectrum is provided. | overturn | no molecular detections |
| 4 | 1998AJ....115.2475S | Molecular Hydrogen Emission in the Wolf-Rayet Nebula NGC 2359 | A include IN; B include IN | We report the first direct detection of molecular hydrogen emission in the interstellar medium in the vicinity of a Wolf-Rayet (W-R) star. | agree |  |
| 5 | 1998Ap&SS.255..293T | Molecules of Non-Photospheric Origin in Red Giants and Supergiants Revealed by t | A maybe MAYBE; B include IN | Molecules of Non-Photospheric Origin in Red Giants and Supergiants Revealed by the ISO SWS | agree |  |
| 6 | 1998ApJ...508..831L | On Water Masers in Circumstellar Shells | **maser** A exclude EX-MASER; B exclude EX-MASER | Detection rates for 22 GHz water masers from O-rich circumstellar shells are always less than 100%. | agree |  |
| 7 | 1998IrAJ...25....7R | Maser Mapping of Dust-Driven Winds from Red Supergiants | **maser** A exclude EX-MASER; B exclude EX-MASER | High resolution MERLIN maps of water and OH masers in the circumstellar envelopes of red supergiant stars reveal complex velocity gradients. | agree |  |
| 8 | 1998IrAJ...25...43N | The WO Stars: A Late Stage of Stellar Evolution | A maybe MAYBE; B maybe MAYBE | We have performed an extensive spectroscopic study of various members of the WO Wolf-Rayet class and of their nebulae. | agree |  |

## Excluded by both screeners: random sample of 22 of 22 (seed 1998)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 9 | 1998A&A...330L...5W | ISOCAM images at 6.75mu M and 15mu m: the circumnuclear region of NGC4321 (M100) | A exclude EX-TARGET; B exclude EX-TARGET | the circumnuclear region of NGC4321 (M100) | agree |  |
| 10 | 1998A&A...334..845S | The relationship between the WR classification and stellar models. II. The WN st | A exclude EX-NOMOL; B exclude EX-NOMOL | we consider: FWHM of HeII 4686 vs. v_infty ; hydrogen content by direct inspection vs. hydrogen content by modelling | agree |  |
| 11 | 1998A&A...335..573M | On some properties of very metal-rich stars | A exclude EX-THEORY; B exclude EX-TARGET | An analysis of some properties of stellar models as a function of metallicity Z (and helium content Y) is presented | agree |  |
| 12 | 1998A&A...337...39I | Young massive stellar populations in M 33 | A exclude EX-NOMOL; B exclude EX-TARGET | we estimate the ratio OB stars to red supergiants (OB/R) as a function of the distance from the centre of M 33 | agree |  |
| 13 | 1998A&A...337..261S | ISO-SWS observations of infrared absorption bands of the diffuse interstellar me | A exclude EX-ISM; B exclude EX-ISM | The spectra show a number of absorption features that can be ascribed to interstellar dust and gas. | agree |  |
| 14 | 1998A&A...337..866P | Galactic planetary nebulae with Wolf-Rayet nuclei. I. Objects with [WC]-early ty | A exclude EX-TARGET; B exclude EX-TARGET | Spatially resolved long-slit spectrophotometric data for the planetary nebulae PB 6, NGC 2452, NGC 2867, NGC 6905 and He 2-55 are presented. | agree |  |
| 15 | 1998A&A...339..173A | N 105 in the Large Magellanic Cloud: a newly evolved H II complex | A exclude EX-NOMOL; B exclude EX-TARGET | The detailed radial velocity field of the H ii region N 105, in the Large Magellanic Cloud, has been obtained for the Hα and [O iii]5007 lines | agree |  |
| 16 | 1998A&ARv...9...63V | Massive stars | A exclude EX-TARGET; B exclude EX-TARGET | Massive stars | agree |  |
| 17 | 1998AJ....115..472R | Young Red Supergiants and the Near-Infrared Light Appearance of Disk Galaxies | A exclude EX-TARGET; B exclude EX-TARGET | This index measures the strength of the absorption bands of molecular CO in stellar atmospheres and is strong in cool, low surface gravity stars, reaching the l | agree |  |
| 18 | 1998ARep...42..453L | Analysis of the ionized-hydrogen motions in the direction of the Cyg OB1 and Cyg | A exclude EX-TARGET; B exclude EX-TARGET | Analysis of the ionized-hydrogen motions in the direction of the Cyg OB1 and Cyg OB3 associations | agree |  |
| 19 | 1998AcApS..18..209S | CO line emission observations of bright IRAS sources. | A exclude EX-TARGET; B exclude EX-TARGET | all the 27 sources are associated with molecular clouds and related to the formation or early evolution of massive stars | agree |  |
| 20 | 1998ApJ...498L..27O | Molecular Gas Superwind from the Face-On Wolf-Rayet Galaxy Markarian 1259 | A exclude EX-TARGET; B exclude EX-TARGET | CO (J=1-0) mapping observations of the Wolf-Rayet starburst galaxy Markarian 1259 | agree |  |
| 21 | 1998ApJ...500L..55K | Determination of Mass-Loss Rates of PG 1159 Stars from Far-Ultraviolet Spectrosc | A exclude EX-TARGET; B exclude EX-TARGET | four hot, low-gravity PG 1159 stars that are regarded as immediate descendants of Wolf-Rayet central stars of planetary nebulae | agree |  |
| 22 | 1998ApJ...502..265H | The Anatomy of the Perseus Spiral Arm: <SUP>12</SUP>CO and IRAS Imaging Observat | A exclude EX-TARGET; B exclude EX-TARGET | Panoramic images of <SUP>12</SUP>CO J = 1-0 and thermal dust emissions from the W3-W4-W5 region of the outer Galaxy are presented. | agree |  |
| 23 | 1998ApJ...503..278S | Ejected Nebulae as Probes of the Evolution of Massive Stars in the Large Magella | A exclude EX-NOMOL; B exclude EX-NOMOL | We have used the optical HST/FOS spectra to determine reddenings, electron temperatures and densities, and N and O abundances for the three nebulae. | agree |  |
| 24 | 1998ApJ...505L.131L | On the Multiplicity of η Carinae | A exclude EX-NOMOL; B exclude EX-NOMOL | The spectrum is very similar to those of the LBV star P Cygni and of WN9/Ofpe stars. | agree |  |
| 25 | 1998ApJS..118..455O | A Large-Scale CO Survey of the Galactic Center | A exclude EX-TARGET; B exclude EX-TARGET | The boisterous molecular gas kinematics there may be a result of violent release of kinetic energy by a number of supernova explosions and/or Wolf-Rayet stellar | agree |  |
| 26 | 1998MNRAS.296..367C | Quantitative classification of WC and WO stars | A exclude EX-NOMOL; B exclude EX-NOMOL | We present a quantitative classification scheme for carbon and oxygen sequence Wolf-Rayet stars. | agree |  |
| 27 | 1998MNRAS.297.1060G | CCD images and long-slit spectroscopy of the ring nebula around theta MUS | A exclude EX-NOMOL; B exclude EX-NOMOL | The CCD images obtained through narrow-band filters centred at [Oiii] and Hα show that the nebula has a filamentary structure | agree |  |
| 28 | 1998MNRAS.298..131B | The 10-μm profile of molecular-cloud and diffuse ISM silicate dust | A exclude EX-ISM; B exclude EX-ISM | towards the heavily reddened supergiant Cyg OB2 no. 12 | agree |  |
| 29 | 1998MNRAS.299..625O | Red supergiants in the LMC - II. Spectrophotometry and model atmospheres | A exclude EX-PHOT; B exclude EX-PHOT | The molecular bands of the member stars are often rather weak, i.e. many of these are not M- but K-type supergiants. | agree |  |
| 30 | 1998PASP..110..637D | Gamma-Ray Line Emission from Radioactive Isotopes in Stars and Galaxies | A exclude EX-NOMOL; B exclude EX-TARGET | the absence of gamma-rays from the closest Wolf-Rayet star, WR 11, in the Vela region is puzzling | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (5)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 31 | 1998ApJ...494..400D | VLBI Imaging of the 86 GHz SiO Maser Emission in the Circumstellar Envelope of V | **maser** A exclude EX-MASER; B exclude EX-MASER | VLBI Imaging of the 86 GHz SiO Maser Emission in the Circumstellar Envelope of VX Sagittarii | agree |  |
| 32 | 1998ApJ...507..384Z | Rapid Fluctuations of Water Maser Emission in VY Canis Majoris | **maser** A exclude EX-MASER; B exclude EX-MASER | short timescale monitoring of the 22 GHz water maser emission in VY CMa | agree |  |
| 33 | 1998MNRAS.297..497T | The circumstellar magnetic field of VX Sagittarii | **maser** A exclude EX-MASER; B exclude EX-MASER | OH maser emission from the circumstellar envelope of the M-type supergiant VX Sagittarii has been mapped at 1612 MHz | agree |  |
| 34 | 1998MNRAS.299..319R | MERLIN observations of water maser proper motions in VY Canis Majoris | **maser** A exclude EX-MASER; B exclude EX-MASER | MERLIN observations of the 22-GHz water masers in the circumstellar envelope of the supergiant VY CMa | agree |  |
| 35 | 1998Sci...279..844J | Water in Betelgeuse and Antares | A maybe MAYBE; B maybe MAYBE | Water in Betelgeuse and Antares | agree |  |
