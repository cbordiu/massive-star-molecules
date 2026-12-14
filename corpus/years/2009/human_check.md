# Human check of screening, 2009

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (10): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2009A&A...498..127V | The dust condensation sequence in red supergiant stars | A include IN; B maybe MAYBE | a lack of strong water bands | agree | needs to check full text |
| 2 | 2009A&A...503..183O | Spatially resolving the inhomogeneous structure of the dynamical atmosphere of B | A include IN; B include IN | the AMBER data are consistent with the presence of warm molecular layers (so-called MOLsphere) extending to 1.4-1.5 R<SUB>star</SUB> with a CO column density of | agree |  |
| 3 | 2009A&A...504..115K | The close circumstellar environment of Betelgeuse. Adaptive optics spectro-imagi | A include IN; B include IN | The CN molecule provides an excellent match to the 1.09 μm bandhead in absorption in front of the stellar photosphere | agree |  |
| 4 | 2009A&A...508..759C | Unveiling the molecular environment of the ring nebula RCW 78 | A include IN; B include IN | We report the detection of molecular gas having velocities in the range -56 to -33 km s<SUP>-1</SUP> associated with the western region of RCW 78. | agree |  |
| 5 | 2009AJ....137.3558S | Red Supergiants as Potential Type IIn Supernova Progenitors: Spatially Resolved  | A include IN; B include IN | We present high-resolution 4.6 μm CO spectra of the circumstellar environments of two red supergiants (RSGs) | agree |  |
| 6 | 2009ApJ...694..697U | The Dusty Nebula Surrounding HR Car: A Spitzer View | A maybe MAYBE; B maybe MAYBE | Our observations reveal a rich mid-IR spectrum of the inner nebula showing both solid state and atomic gas signatures. | overturn | no molecular detections  |
| 7 | 2009ApJ...695.1604Z | Carbon Chemistry in the Envelope of VY Canis Majoris: Implications for Oxygen-Ri | A include IN; B include IN | Observations of the carbon-bearing molecules CO, HCN, CS, HNC, CN, and HCO<SUP>+</SUP> have been conducted toward the circumstellar envelope of the oxygen-rich  | agree |  |
| 8 | 2009ApJ...697..409D | Probing the Mass-Loss History of the Yellow Hypergiant IRC+10420 | A include IN; B include IN | We have used the submillimeter array to image the molecular envelope around the yellow hypergiant IRC+10420. | agree |  |
| 9 | 2009BAAA...52..139D | Gas molecular en la nebulosa anillo alrededor de WR 16 | A include IN; B include IN | Using NANTEN 12 CO (J=1 0) observations, the distribution of the molec- ular gas towards the multiple ring nebula sorrounding the star WR 16 has been analysed. | agree |  |
| 10 | 2009MNRAS.395.2045V | Multifrequency study of the ring nebula SG13 | A include IN; B include IN | molecular observations of the <SUP>12</SUP>CO (J = 1 -&gt; 0) line at 115 GHz from the Five College Radio Astronomy Observatory | agree |  |

## Excluded by both screeners: random sample of 10 of 28 (seed 2009)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 11 | 2009A&A...496..139G | Faint recombination lines in Galactic PNe with a [WC] nucleus | A exclude EX-TARGET; B exclude EX-TARGET | We present spatially resolved high-resolution spectrophotometric data for the planetary nebulae PB 8, NGC 2867, and PB 6. | agree |  |
| 12 | 2009A&A...504..543T | The K giant star Arcturus: the hybrid nature of its infrared spectrum | A exclude EX-TARGET; B exclude EX-TARGET | The K giant star Arcturus: the hybrid nature of its infrared spectrum | agree |  |
| 13 | 2009A&A...508..355B | Scaled solar tracks and isochrones in a large region of the Z-Y plane. II. From  | A exclude EX-THEORY; B exclude EX-TARGET | Evolutionary tracks and isochrones are computed for initial masses 2.50-20~M<SUB>☉</SUB> for a grid of 37 chemical compositions | agree |  |
| 14 | 2009A&A...508.1539M | Low-temperature gas opacity. ÆSOPUS: a versatile and quick computational tool | A exclude EX-THEORY; B exclude EX-TARGET | We introduce a new tool - ÆSOPUS: Accurate Equation of State and OPacity Utility Software - for computing the equation of state and the Rosseland mean (RM) opac | agree |  |
| 15 | 2009Ap&SS.324..321M | Westerlund 1: bound or unbound? | A exclude EX-NOMOL; B exclude EX-TARGET | Westerlund 1: bound or unbound? | agree |  |
| 16 | 2009ApJ...696.1854G | <SUP>26</SUP>Al and the Formation of the Solar System from a Molecular Cloud Con | A exclude EX-THEORY; B exclude EX-TARGET | We calculated the Galactic distribution of <SUP>26</SUP>Al/<SUP>27</SUP>Al ratios that arise from such contamination | agree |  |
| 17 | 2009ApJ...696.2014D | Chemical Abundance Patterns in the Inner Galaxy: The Scutum Red Supergiant Clust | A exclude EX-PHOT; B exclude EX-NOMOL | we present a study of the RSG's surface abundances using a combination of high-resolution Keck/NIRSPEC H-band spectroscopy and spectral synthesis analysis | agree |  |
| 18 | 2009ApJ...697.1180K | A Young Super Star Cluster in the Nuclear Region of NGC 253 | A exclude EX-TARGET; B exclude EX-TARGET | We present observations of a massive star cluster near the nuclear region of the nearby starburst galaxy NGC 253. | agree |  |
| 19 | 2009ApJ...698.1852B | Near-IR Integral Field Spectroscopy Study of the Star Formation and AGN of the L | A exclude EX-TARGET; B exclude EX-TARGET | Near-IR Integral Field Spectroscopy Study of the Star Formation and AGN of the LIRG NGC 5135 | agree |  |
| 20 | 2009ApJ...703..420M | Red Supergiants in the Andromeda Galaxy (M31) | A exclude EX-PHOT; B exclude EX-PHOT | We find that there is a saturation effect in the model TiO band strengths with metallicities higher than solar. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (7)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 21 | 2009A&A...503..899T | An analysis of a spectrum of V838 Monocerotis in October 2005 | **split** A maybe MAYBE; B exclude EX-TARGET | Our analysis of the molecular bands and the P-Cyg profiles of atomic lines shows that the object loses matter with a velocity of up to 215 km s<SUP>-1</SUP> | agree | needs full text assessment |
| 22 | 2009AJ....137.4744L | The Physical Properties of the Red Supergiant WOH G64: The Largest Star Known? | **split** A exclude EX-PHOT; B maybe MAYBE | Finally, we describe the star's unusual nebula emission spectrum; the gas is nitrogen-rich and shock-heated | overturn | no molecular detections |
| 23 | 2009ApJ...690..837M | Circumstellar <SUP>12</SUP>C/<SUP>13</SUP>C Isotope Ratios from Millimeter Obser | A include IN; B include IN | Ratios of <SUP>12</SUP>C/<SUP>13</SUP>C ~ 3-14 are found for the supergiant stars, with the exception of VY CMa, where the values lie in the range 25-46. | agree |  |
| 24 | 2009ApJ...692..154M | Evidence for Stable v = 0, j = 1 → 0 SiO Maser Emission from VY Canis Majoris | **maser** A exclude EX-MASER; B exclude EX-MASER | Observations of the SiO v = 0, J = 1 → 0 spectra from VY CMa from 2003 through 2006 indicate an unusually long-lived, highly linearly polarized maser emission | agree |  |
| 25 | 2009ApJ...694L..59T | Millimeter Detection of AlO (X <SUP>2</SUP>Σ<SUP>+</SUP>): Metal Oxide Chemistry | A include IN; B include IN | A new circumstellar molecule, the radical AlO (X 2Σ+), has been detected toward the envelope of the oxygen-rich supergiant star VY Canis Majoris (VY CMa) | agree |  |
| 26 | 2009ApJS..181..473N | Eta Carinae Across the 2003.5 Minimum: Analysis in the Visible and Near-Infrared | A include IN; B include IN | enables equivalent width measurements of atomic and molecular absorption lines for elements with no transitions at the shorter wavelengths | agree |  |
| 27 | 2009PhST..134a4002N | Eta Carinae: an Astrophysical Laboratory | A include IN; B include IN | multiple narrow absorption lines are observed from environments with densities around 10<SUP>7</SUP> cm<SUP>- 3</SUP> and temperatures ranging from 60 to 7000 K | agree | needs full text asssessment |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (2)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 28 | 2009ApJ...695L.154B | The 2008 Luminous Optical Transient in the Nearby Galaxy NGC 300 | **split** A exclude EX-NOMOL; B maybe MAYBE | We conclude that the NGC 300 OT was a heavily dust-enshrouded luminous star, of ~10-15 M <SUB>sun</SUB>, which experienced an eruption that cleared the surround | overturn | no molecular detections |
| 29 | 2009ApJ...699.1423S | Imaging the Cool Hypergiant NML Cygni's Dusty Circumstellar Envelope with Adapti | **split** A maybe MAYBE; B exclude EX-NOMOL | deep 10 μm silicate dust absorption feature | agree | needs full text assessment |
