# Human check of screening, 2021

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (11): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2021A&A...650A.171O | The peculiar nebula Simeis 57. II. Distance, nature and excitation | A maybe MAYBE; B include IN | One of these coincides with both the optical nebula and a second CO cloud at the nebular velocity V<SUB>LSR</SUB> ≈‒10 km<SUP>‒1</SUP>. | overturn | ISM material |
| 2 | 2021A&A...650L..17K | Atmosphere of Betelgeuse before and during the Great Dimming event revealed by t | A maybe MAYBE; B maybe MAYBE | This resulted in a sudden increase in molecular opacity in the cooler upper atmosphere of Betelgeuse | overturn | no molecular detections  |
| 3 | 2021A&A...651A..37G | MOLsphere and pulsations of the Galactic Center's red supergiant GCIRS 7 from VL | A include IN; B include IN | The narrow-band uniform-disk diameter increases above 2.3 μm, with a clear correlation with the CO band heads in the spectrum. | agree |  |
| 4 | 2021A&A...653A.134B | The luminous red nova AT 2018bwo in NGC 45 and its binary yellow supergiant prog | **split** A maybe MAYBE; B exclude EX-TARGET | Toward the end of the plateau, optical spectra showed a reddened continuum with strong molecular absorption bands. | overturn | not evolved massive star  |
| 5 | 2021A&A...655A..32K | V838 Monocerotis as seen by ALMA: A remnant of a binary merger in a triple syste | **split** A include IN; B exclude EX-TARGET | rotational lines of simple molecules, including CO, SiO, SO, SO<SUB>2</SUB>, AlOH, and H<SUB>2</SUB>S | agree |  |
| 6 | 2021AJ....161...98H | The Mass-loss History of the Red Hypergiant VY CMa | A maybe MAYBE; B maybe MAYBE | Imaging and spectroscopy of the knots, clumps, and extended arcs in the complex ejecta of VY CMa confirm a record of high mass-loss events over the past few hun | overturn | does not report new detections |
| 7 | 2021ApJ...907...42N | Terahertz Water Masers. II. Further SOFIA/GREAT Detections Toward Circumstellar  | **maser** A exclude EX-MASER; B exclude EX-MASER | we report two further detections of water maser emission at frequencies above 1 THz | agree |  |
| 8 | 2021ApJ...920L..38S | Molecules and Outflows in NML Cygni: New Insights from a 1 mm Spectral Line Surv | A include IN; B include IN | Over 100 spectral lines were detected, arising from 17 different molecules, including the carbon-bearing species CO, HCN, HCO<SUP>+</SUP>, CN, and HNC | agree |  |
| 9 | 2021AstBu..76..286C | On the "Sociality" of Several White Hypergiants | A maybe MAYBE; B maybe MAYBE | On the "Sociality" of Several White Hypergiants | overturn | no molecular detections |
| 10 | 2021MNRAS.500.5500B | A warm molecular ring in AG Car: composing the mass-loss puzzle | A include IN; B include IN | We present APEX observations of CO J = 3 → 2 and ALMA observations of CO J = 2 → 1, <SUP>13</SUP>CO J = 2 → 1, and continuum towards the Galactic luminous blue  | agree |  |
| 11 | 2021MNRAS.501.5350S | New insights into the WR nebula M1-67 with SITELLE | **split** A exclude EX-NOMOL; B maybe MAYBE | We present a detailed study of M1-67, a well-known nebula around the population I Wolf-Rayet star WR 124 (WNh 8) | overturn | no molecular detections  |

## Excluded by both screeners: random sample of 10 of 29 (seed 2021)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 12 | 2021A&A...645A..54K | It has to be cool: Supergiant progenitors of binary black hole mergers from comm | A exclude EX-THEORY; B exclude EX-THEORY | we compute envelope binding energies from detailed massive stellar models at different evolutionary stages and metallicities | agree |  |
| 13 | 2021A&A...650A.128G | Blue supergiants as tests for stellar physics | A exclude EX-THEORY; B exclude EX-THEORY | We computed state-of-the-art stellar evolution models with either the Schwarzschild or the Ledoux criterion for convection. | agree |  |
| 14 | 2021A&A...651A..35O | Heavy-element Rydberg transition line emission from the post-giant-evolution sta | A exclude EX-TARGET; B exclude EX-TARGET | post-giant and most likely post-common-envelope star HD 101584 | agree |  |
| 15 | 2021ApJ...908..241G | Stromlo Stellar Tracks: Non-solar-scaled Abundances for Massive Stars | A exclude EX-THEORY; B exclude EX-TARGET | a set of stellar evolutionary tracks, computed by modifying the Modules for Experiments in Stellar Astrophysics (MESA) 1D stellar evolution package | agree |  |
| 16 | 2021ApJ...911..101D | Prospects for Multimessenger Observations of Thorne-Żytkow Objects | A exclude EX-THEORY; B exclude EX-THEORY | We present a model for gravitational wave detector confirmation of TŻOs and demonstrate that these objects should be detectable with Advanced LIGO. | agree |  |
| 17 | 2021ApJ...922..177M | Testing Evolutionary Models with Red Supergiant and Wolf-Rayet Populations | A exclude EX-PHOT; B exclude EX-PHOT | in order to agree with the Levesque TiO effective temperature scale | agree |  |
| 18 | 2021FrASS...7..119Z | The Study of Key Reactions Shaping the Post-Main Sequence Evolution of Massive S | A exclude EX-THEORY; B exclude EX-THEORY | The present contribution is aimed to discuss the state of the art for some selected key processes of post-main sequence stellar phases | agree |  |
| 19 | 2021MNRAS.502L..40F | Is GW190521 the merger of black holes from the first stellar generations? | A exclude EX-THEORY; B exclude EX-TARGET | We present a series of new stellar evolution models at zero and low metallicity computed with the GENEVA and MESA stellar evolution codes | agree |  |
| 20 | 2021NatAs...5.1240F | The ramp-up of interstellar medium enrichment at z &gt; 4 | A exclude EX-TARGET; B exclude EX-TARGET | we report the detection of HF (signal-to-noise ratio of 8) in absorption in a gravitationally lensed dusty star-forming galaxy at redshift z = 4.4 | agree |  |
| 21 | 2021PASJ...73S.201F | Massive star formation in the Carina nebula complex and Gum 31. I. the Carina ne | A exclude EX-ISM; B exclude EX-ISM | We focused on massive-star-forming regions associated with the CNC including the three star clusters Tr 14, Tr 15, and Tr 16, and the isolated WR-star HD 92740. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (1)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 22 | 2021ApJ...914..117T | SOFIA FEEDBACK Survey: Exploring the Dynamics of the Stellar Wind-Driven Shell o | A maybe MAYBE; B include IN | making the Wolf-Rayet star WR 20a a likely candidate responsible for the shell's reacceleration | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (2)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 23 | 2021BAAA...62..104A | High-resolution, near-infrared observations of B[e] supergiants | A include IN; B include IN | we present GEMINI/IGRINS spectra of CD-57 3107 and HD 62 623 and the physical parameters of their molecular disks obtained from detailed modeling of their CO ba | agree |  |
| 24 | 2021MNRAS.505..963D | Spectroscopic signatures of the vanishing natural coronagraph of Eta Carinae | **split** A exclude EX-NOMOL; B maybe MAYBE | The coronagraph primarily suppresses the stellar continuum, to a lesser extent the wind lines, and not the circumstellar emission lines. | overturn | no molecular detections |
