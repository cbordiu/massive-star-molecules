# Human check of screening, 2008

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (13): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2008A&A...477..185M | A multi-transition submillimeter water maser study of evolved stars. Detection o | **maser** A exclude EX-MASER; B exclude EX-MASER | Maser action is observed in all but one line for which it was theoretically predicted. | agree |  |
| 2 | 2008A&A...482..215M | M1-78: a nitrogen-rich Galactic compact H II region beyond the Perseus arm | A include IN; B include IN | Finally, we detect H2 emission that extends over a large (~30́́) area around the ionized nebula. | agree |  |
| 3 | 2008A&A...484..371O | Spatially resolved dusty torus toward the red supergiant WOH G64 in the Large Ma | A include IN; B include IN | We also identify the H2O absorption features at 2.7 and 6 μm in the spectra obtained with the Infrared Space Observatory and the Spitzer Space Telescope. | agree |  |
| 4 | 2008A&A...486..971B | Two extremely luminous WN stars in the Galactic center with circumstellar emissi | A include IN; B include IN | we have detected lines of pure-rotational transitions of molecular hydrogen in a massive-star nebula | agree |  |
| 5 | 2008A&A...487.1055V | Molecules and dust production in the Magellanic Clouds | A include IN; B include IN | Emission from silicon monoxide seen in some oxygen-rich AGB stars and red supergiants in the SMC suggests that these metal-poor stars are able to drive strong p | agree |  |
| 6 | 2008A&A...488..203Q | The structure and chemistry of the massive shell around AFGL 2343: ^29SiO and HC | A include IN; B include IN | We obtained interferometric maps of the rotational lines 29SiO J= 2-1, HCN J= 1-0 and SO J_K= 2_2-1 towards AFGL 2343. | agree |  |
| 7 | 2008Ap&SS.313..201O | The study of evolved stars with ALMA | A maybe MAYBE; B maybe MAYBE | The study of evolved stars with ALMA | overturn | review paper, no original detections |
| 8 | 2008ApJ...676.1016D | The Cool Supergiant Population of the Massive Young Star Cluster RSGC1 | **maser** A exclude EX-MASER; B exclude EX-MASER | We present new high-resolution near-IR spectroscopy and OH maser observations | agree |  |
| 9 | 2008ApJ...681..355R | Discovery of Warm and Dense Molecular Gas Surrounding the Ring Nebula G79.29+0.4 | A include IN; B include IN | we have carried out CO J = 2→ 1, J = 3→ 2, and <SUP>13</SUP>CO J = 2→ 1 line observations in a 4<SUP>'</SUP> × 4<SUP>'</SUP> field around the ring nebula G79.29 | agree |  |
| 10 | 2008BAAA...51..171P | Massive stars and the Canadian Galactic Plane Survey | **split** A exclude EX-TARGET; B maybe MAYBE | including some results related more specifically to massive stars (O and Wolf-Rayet stars, supernova remnants). | overturn | no molecular detections |
| 11 | 2008BAAA...51..181C | Molecular gas related to the ring nebula RCW 78 around HD 117688 | A include IN; B include IN | We report the detection of molecular gas having velocities in the range [-56,-33] km/s associated with the western section of RCW 78. | agree |  |
| 12 | 2008PASJ...60.1007C | Distance to VY Canis Majoris with VERA | **maser** A exclude EX-MASER; B exclude EX-MASER | We report on astrometric observations of H<SUB>2</SUB>O masers around the red supergiant VY Canis Majoris carried out with VLBI Exploration of Radio Astrometry  | agree |  |
| 13 | 2008PASJ...60.1069N | H<SUB>2</SUB>O Maser Outflow from the Red Supergiant Star NML Cygni Observed wit | **maser** A exclude EX-MASER; B exclude EX-MASER | We present the proper motions of H<SUB>2</SUB>O masers in NML Cygni, observed with the Japanese VLBI Network at three epochs spanning 455d. | agree |  |

## Excluded by both screeners: random sample of 10 of 21 (seed 2008)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 14 | 2008A&A...477L..21M | The large scale dust lanes of the Galactic bar | A exclude EX-TARGET; B exclude EX-TARGET | The large scale dust lanes of the Galactic bar | agree |  |
| 15 | 2008A&A...478..371P | Heating of blue compact dwarf galaxies: gas distribution and photoionization by  | A exclude EX-TARGET; B exclude EX-TARGET | Photoionization models so far are unable to account for the high electron temperature T_e([O III]) | agree |  |
| 16 | 2008A&A...478..769V | The circumstellar medium around a rapidly rotating, chemically homogeneously evo | A exclude EX-THEORY; B exclude EX-THEORY | We present numerical simulations of the evolution of the circumstellar medium around a rapidly rotating 20 {M}_☉ star at a metallicity of Z = 0.001. | agree |  |
| 17 | 2008A&A...479..849S | Quantitative spectroscopy of Deneb | A exclude EX-NOMOL; B exclude EX-NOMOL | The stellar wind properties are derived from Hα line-profile fitting using line-blanketed hydrodynamic non-LTE models. | agree |  |
| 18 | 2008A&A...482..945G | Mass loss from late-type WN stars and its Z-dependence. Very massive stars appro | A exclude EX-THEORY; B exclude EX-THEORY | We present the first fully self-consistent atmosphere/wind models for late-type WN stars. | agree |  |
| 19 | 2008A&A...486..165L | Near-infra-red spectroscopic ages of massive star clusters in M 82 | A exclude EX-TARGET; B exclude EX-TARGET | Near-infra-red spectroscopic ages of massive star clusters in M 82 | agree |  |
| 20 | 2008ApJ...672L..77H | The Submillimeter Spectrum of MnH and MnD (X<SUP>7</SUP>Σ<SUP>+</SUP>) | A exclude EX-THEORY; B exclude EX-THEORY | has been measured in the laboratory using direct absorption techniques | agree |  |
| 21 | 2008ApJS..174..158S | The Abundances of Light Neutron-Capture Elements in Planetary Nebulae. II. s-Pro | A exclude EX-TARGET; B exclude EX-TARGET | We present the results of a large-scale survey of neutron(n)-capture elements in Galactic planetary nebulae (PNe) | agree |  |
| 22 | 2008MNRAS.386.1464R | A deep X-ray observation of M82 with XMM-Newton | A exclude EX-TARGET; B exclude EX-TARGET | A deep X-ray observation of M82 with XMM-Newton | agree |  |
| 23 | 2008NewAR..52..419V | Mass loss and the evolution of massive stars | A exclude EX-THEORY; B exclude EX-THEORY | We present the results of mass-loss predictions for hot stars. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (6)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 24 | 2008A&A...487..413P | First VLTI infrared spectro-interferometry on GCIRS 7. Characterizing the prime  | A maybe MAYBE; B maybe MAYBE | the photosphere of the supergiant is enshrouded by a molecular and dusty envelope | agree | needs full text assessment |
| 25 | 2008Ap&SS.313..235A | New Plateau de Bure observations of M 1─92; unveiling the core | **split** A exclude EX-TARGET; B maybe MAYBE | New Plateau de Bure observations of M 1─92; unveiling the core | overturn | no massive star |
| 26 | 2008ApJ...681.1574C | VLBI Observations of SiO Masers around AH Scorpii | **maser** A exclude EX-MASER; B exclude EX-MASER | first Very Long Baseline Array (VLBA) observations of v = 1, J = 1-0 SiO masers at 43 GHz in the circumstellar envelope of the M-type semiregular supergiant var | agree |  |
| 27 | 2008ApJ...684..618M | Constraining Phosphorus Chemistry in Carbon- and Oxygen-Rich Circumstellar Envel | A include IN; B include IN | PN was also observed toward VY Canis Majoris (VY CMa), an oxygen-rich supergiant star. | agree |  |
| 28 | 2008PASJ...60.1051U | Japanese VLBI Network Observations of SiO Masers in the M-Type Giant IRC -10414 | **maser** A exclude EX-MASER; B exclude EX-MASER | We present two-epoch maps of SiO masers (v = 1 and v = 2, J = 1--0) associated with the M-type star IRC-10414 | agree |  |
| 29 | 2008PASJ...60.1057M | A Bipolar Outflow of the M-Type Giant IRC -10414 Traced by H<SUB>2</SUB>O Maser  | **maser** A exclude EX-MASER; B exclude EX-MASER | We report on results of five-epoch VLBI observations of H<SUB>2</SUB>O maser emission in the M-type star IRC -10414 | agree |  |
