# Human check of screening, 2016

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (12): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2016A&A...588A..92V | Herschel observations of the nebula M1-67 around the Wolf-Rayet star WR 124 | A maybe MAYBE; B maybe MAYBE | A photodissociation region is revealed from the infrared spectroscopic analysis. | agree |  |
| 2 | 2016A&A...589A..74D | <SUP>28</SUP>SiO v = 0 J = 1-0 emission from evolved stars | A include IN; B include IN | including O-rich, C-rich, and S-type Mira-type variables, OH/IR stars, semiregular long-period variables, red supergiants and one yellow hypergiant | agree |  |
| 3 | 2016A&A...591A..26G | Measuring the stellar wind parameters in IGR J17544-2619 and Vela X-1 constrains | **split** A exclude EX-NOMOL; B maybe MAYBE | We use archival infrared, optical and ultraviolet observations, and analyze them with the non-local thermodynamic equilibrium (NLTE) Potsdam Wolf-Rayet model at | overturn | no molecular detections |
| 4 | 2016A&A...592A..51Q | A λ 3 mm and 1 mm line survey toward the yellow hypergiant IRC +10420. N-rich ch | A include IN; B include IN | We have identified 106 molecular emission lines from 22 molecular species. | agree | |
| 5 | 2016A&A...592A..76D | ALMA-resolved salt emission traces the chemical footprint and inner wind morphol | A include IN; B include IN | We analyse high spatial resolution (~0.̋24×0.̋13) ALMA science verification (SV) data in band 7, in which four thermal emission lines of gaseous sodium chloride | agree |  |
| 6 | 2016A&A...593A.112K | Inhomogeneous molecular ring around the B[e] supergiant LHA 120-S 73 | A include IN; B include IN | The spectra cover the diagnostic emission lines from [Ca II] and [O I], as well as the CO bands. | agree |  |
| 7 | 2016Ap.....59..256G | Two Interesting Southern Objects | **split** A maybe MAYBE; B exclude EX-TARGET | Two Interesting Southern Objects | overturn | no massive stars |
| 8 | 2016ApJ...825...16N | Wide Field CO Mapping in the Region of IRAS 19312+1950 | A include IN; B include IN | the central SiO/H<SUB>2</SUB>O/OH maser source is a red supergiant rather than an asymptotic giant branch (AGB) star or post-AGB star | agree |  |
| 9 | 2016ApJ...826...27D | Star-formation Activity in the Neighborhood of W-R 1503-160L Star in the Mid-inf | A include IN; B include IN | We have used <SUP>13</SUP>CO line data to trace an expanding shell surrounding the W-R star containing about five condensations | agree |  |
| 10 | 2016ApJ...833...48L | Spatial Distribution and Kinematics of the Molecular Material Associated with et | A include IN; B include IN | we present 5″-resolution interferometric observations of the 1\to 0 rotational transition of hydrogen cyanide (HCN) toward this star obtained with the Australia | agree |  |
| 11 | 2016BAAA...58...70K | Probing the structure and dynamics of B[e] supergiant stars' disks | **split** A include IN; B exclude EX-CITED | While first-overtone bands of carbon monoxide (CO) mark the hot, inner rim of the molecular disk | overturn | no original observations |
| 12 | 2016MNRAS.462.2995M | The mass-loss rates of red supergiants at low metallicity: detection of rotation | A include IN; B include IN | Multiple rotational CO emission lines (J = 6-5 to 15-14) and 15 H<SUB>2</SUB>O lines were detected from IRAS 05280-6910, and one CO line was detected from WOH G | agree |  |

## Excluded by both screeners: random sample of 10 of 29 (seed 2016)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 13 | 2016A&A...586A..46C | Red supergiants and the past of Cygnus OB2 | A exclude EX-PHOT; B exclude EX-NOMOL | Near-infrared spectroscopy is presented of the remaining seven candidates, including four that have been already classified as M supergiants in the literature. | agree |  |
| 14 | 2016A&A...587A..12W | Near-infrared spectro-interferometry of Mira variables and comparisons to 1D dyn | A exclude EX-TARGET; B exclude EX-TARGET | Near-infrared spectro-interferometry of Mira variables and comparisons to 1D dynamic model atmospheres and 3D convection simulations | agree |  |
| 15 | 2016Ap&SS.361...61D | Chemical abundances in high-redshift galaxies: a powerful new emission line diag | A exclude EX-TARGET; B exclude EX-TARGET | Chemical abundances in high-redshift galaxies: a powerful new emission line diagnostic | agree |  |
| 16 | 2016Ap&SS.361..220L | KOSMA <SUP>12</SUP>CO(2─1) and (3─2) observations toward Infrared Dark Clouds | A exclude EX-TARGET; B exclude EX-TARGET | KOSMA <SUP>12</SUP>CO(2─1) and (3─2) observations toward Infrared Dark Clouds | agree |  |
| 17 | 2016ApJ...822L...5M | Discovery of an Extraordinary Number of Red Supergiants in the Inner Galaxy | A exclude EX-PHOT; B exclude EX-PHOT | large equivalent widths of the CO-band at 2.293 μm (EW > 45 Å) | agree |  |
| 18 | 2016AstL...42..393U | Spectroscopic studies of the classical Cepheid ζ Gem: Analysis of the velocity f | A exclude EX-TARGET; B exclude EX-TARGET | Spectroscopic studies of the classical Cepheid ζ Gem | agree |  |
| 19 | 2016MNRAS.458..491M | On the nature of high reddening of Cygnus OB2 #12 hypergiant | A exclude EX-NOMOL; B exclude EX-NOMOL | This shell absorbs 1 mag, but its chemical composition and temperature are unclear. | agree |  |
| 20 | 2016MNRAS.458.3968P | Chemistry and kinematics of red supergiant stars in the young massive cluster NG | A exclude EX-PHOT; B exclude EX-NOMOL | Stellar parameters including metallicity are estimated using the J-band analysis technique | agree |  |
| 21 | 2016MNRAS.459.2992K | Spatially resolved integral field spectroscopy of the ionized gas in IZw18 | A exclude EX-TARGET; B exclude EX-TARGET | We present a detailed 2D study of the ionized ionized interstellar medium (ISM) of IZw18 using new Potsdam Multi-Aperture Spectrophotometer-integral field unit  | agree |  |
| 22 | 2016NewA...48....1S | Very low probability of detection of TiH<SUB>2</SUB> molecule in a cosmic object | A exclude EX-THEORY; B exclude EX-TARGET | we have discussed that the probability of detection of TiH<SUB>2</SUB> in a cosmic object is very low | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (3)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 23 | 2016A&A...596A..96E | On the properties of dust and gas in the environs of V838 Monocerotis | **split** A maybe MAYBE; B exclude EX-TARGET | We fit the far-infrared lines of CO arising from the point source, from an extended environment around V838 Mon. | agree |  |
| 24 | 2016BAAA...58..120T | Exploring the circumstellar disk-like structure of the B[e] supergiant LHA 120-S | A include IN; B include IN | the first-overtone bands of CO for the inner border of the molecular disk | agree |  |
| 25 | 2016MNRAS.461.2309R | Simultaneous VLBA polarimetric observations of the v = {1,2} J = 1-0 and v = 1,  | **maser** A exclude EX-MASER; B exclude EX-MASER | component-level comparison of the polarized v = 1 J = 1-0, v = 2 J = 1-0 and v = 1 J = 2-1 SiO maser emission towards the supergiant star VY CMa | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (1)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 26 | 2016A&A...594A..94M | Tracing back the evolution of the candidate LBV HD 168625 | A maybe MAYBE; B maybe MAYBE | We have obtained far-infrared Herschel/PACS imaging and spectroscopic observations of the nebula surrounding the candidate LBV HD 168625. | agree |  |
