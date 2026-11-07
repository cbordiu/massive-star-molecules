# Human check of screening, 2020

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (8): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2020A&A...635A.160C | VLTI-PIONIER imaging of the red supergiant V602 Carinae | A include IN; B include IN | The interferometric data are compatible with an overall spherical disk of angular diameter 4.4 ± 0.2 mas, and an extended molecular layer. | agree |  |
| 2 | 2020A&A...638A..19B | Submillimetre water masers at 437, 439, 471, and 474 GHz towards evolved stars.  | A include IN; B include IN | We used the Atacama Pathfinder Experiment (APEX<SUP>1</SUP>) to observe submillimetre water transitions and the CO (4-3) line towards 11 evolved stars. | agree |  |
| 3 | 2020ApJ...892L..23M | CO, Water, and Tentative Methanol in η Carinae Approaching Periastron | A include IN; B include IN | Here we report the first potential detection of methanol around a highly evolved high-mass star, while using the Atacama Large Millimeter Array to investigate m | agree |  |
| 4 | 2020ApJ...901...22S | A Search for Light Hydrides in the Envelopes of Evolved Stars | A include IN; B include IN | we report their upper limit abundances in each source and discuss how they influence the current understanding of hydride chemistry in dense circumstellar media | agree |  |
| 5 | 2020ApJ...904..110D | Rotational Spectra of Vibrationally Excited AlO and TiO in Oxygen-rich Stars | A include IN; B include IN | vibrationally excited AlO was observed toward the red supergiant VY CMa with the SMA | agree |  |
| 6 | 2020MNRAS.493.4308K | Evidence of an evolved nature of MWC 349A | A include IN; B include IN | We find no signatures of SiO band emission, but detect CO band emission with considerably lower intensity and CO gas temperature compared to previous observatio | agree |  |
| 7 | 2020MNRAS.495..417C | The ISM local to the runaway star WR16 | A include IN; B include IN | combining archival multiwavelength data with new molecular observations obtained with the Atacama Submillimeter Telescope Experiment (ASTE) | agree |  |
| 8 | 2020MNRAS.496..870A | Three generations of stars: a possible case of triggered star formation | **split** A exclude EX-ISM; B include IN | Analysis of the interstellar medium on a larger spatial scale shows that the H II region complex lies on the north-western border of an extended H<SUB>2</SUB> s | overturn | not relevant |

## Excluded by both screeners: random sample of 10 of 32 (seed 2020)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 9 | 2020A&A...642A..67T | Three-dimensional modeling from the onset of the SN to the full-fledged SNR. Rol | A exclude EX-THEORY; B exclude EX-TARGET | We performed three-dimensional magneto-hydrodynamical simulations starting soon after the SN event | agree |  |
| 10 | 2020ApJ...890...44B | ALMA Observations Reveal No Preferred Outflow-filament and Outflow-magnetic Fiel | A exclude EX-TARGET; B exclude EX-TARGET | we explore outflows in a sample of 11 protoclusters in H II regions | agree |  |
| 11 | 2020ApJ...893...37R | Fluorine in the Solar Neighborhood: The Need for Several Cosmic Sources | A exclude EX-TARGET; B exclude EX-TARGET | We determine the abundances from HF lines in infrared K-band spectra ( $\sim 2.3\,\mu {\rm{m}}$ ) of cool giants | agree |  |
| 12 | 2020ApJ...898...80Y | Distances and Statistics of Local Molecular Clouds in the First Galactic Quadran | A exclude EX-TARGET; B exclude EX-TARGET | We present an analysis of local molecular clouds ( $-6\lt {V}_{\mathrm{LSR}}\lt 30$ km s<SUP>-1</SUP>, i.e., &lt;1.5 kpc) in the first Galactic quadrant | agree |  |
| 13 | 2020ApJ...900..138A | Analysis of Red Supergiants in VDBH 222 | A exclude EX-PHOT; B exclude EX-NOMOL | We present the first [Fe/H] measurement (-0.07 ± 0.02) for the YMC VdBH 222 through analysis of its RSGs using Very Large Telescope/X-shooter spectra. | agree |  |
| 14 | 2020ApJ...903...71E | High-level Ab Initio Studies of the Spectroscopic Properties of Triatomic [Al, S | A exclude EX-THEORY; B exclude EX-THEORY | Highly reliable molecular properties have been computed for the [Al, S, O]<SUP>x</SUP> (x = 0, +1) molecular system. | agree |  |
| 15 | 2020FrASS...7...70B | Asteroseismology of high-mass stars: new insights of stellar interiors with spac | A exclude EX-TYPE; B exclude EX-TARGET | In this review, I provide a historical overview of the progress made using ground-based and early space missions | agree |  |
| 16 | 2020MNRAS.494...97S | On the early evolution of massive star clusters: the case of cloud D1 and its em | A exclude EX-TARGET; B exclude EX-TARGET | young stellar cluster highly obscured by the molecular cloud D1 in the nearby dwarf spheroidal galaxy NGC 5253 | agree |  |
| 17 | 2020MNRAS.496L.122G | Thermodynamics of dust condensation around the dimming Betelgeuse | A exclude EX-THEORY; B exclude EX-THEORY | we have performed detailed thermodynamical equilibrium and non-equilibrium calculations of the condensation of dust grains around the cooling envelope of Betelg | agree |  |
| 18 | 2020Natur.587..387H | A blue ring nebula from a stellar merger several thousand years ago | A exclude EX-TARGET; B exclude EX-TARGET | the spectrum of TYC 2597-735-1 and its proximity to the Galactic plane suggest that it is an old star | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (1)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 19 | 2020MNRAS.499.5269G | Eta carinae and the homunculus: far infrared/submillimetre spectral lines detect | A include IN; B include IN | We have identified transitions from [O I], H I, and 18 separate light C- and O-bearing molecules including CO, CH, CH<SUP>+</SUP>, and OH | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (2)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 20 | 2020A&A...638A..17O | SiO maser astrometry of the red transient V838 Monocerotis | **split** **maser** A exclude EX-MASER; B exclude EX-TARGET | multiepoch observations with the Very Long Baseline Array of SiO maser emission in the v = 1, J = 1-0 transition at 43 GHz from the remnant of the red nova V838 | agree |  |
| 21 | 2020RAA....20..192S | Observational characteristics of SiO masers around VX Sgr | **maser** A exclude EX-MASER; B exclude EX-MASER | SiO maser VLBA observations toward VX Sgr are performed at five epochs, and lots of maser spots are obtained. | agree |  |
