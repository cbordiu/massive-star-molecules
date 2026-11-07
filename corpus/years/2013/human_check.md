# Human check of screening, 2013

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (14): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2013A&A...549A...6K | Aluminium oxide in the optical spectrum of VY Canis Majoris | A include IN; B include IN | We report the first identification of the optical bands of the B <SUP>2</SUP>Σ<SUP> + </SUP>-X <SUP>2</SUP>Σ<SUP> + </SUP> system of AlO in the red supergiant V | agree |  |
| 2 | 2013A&A...549A..28K | Molecular emission from GG Carinae's circumbinary disk | A include IN; B include IN | Based on medium- and high-resolution near-infrared spectra we analyzed the CO-band emission detected from GG Car. | agree |  |
| 3 | 2013A&A...551A..71D | Carbon monoxide in the environs of the star WR 16 | A include IN; B include IN | We study the molecular gas in a region in size using CO J = 1 → 0 and 13CO J = 1 → 0 line data obtained with the 4-m NANTEN telescope. | agree |  |
| 4 | 2013A&A...551A.113K | Pure rotational spectra of TiO and TiO<SUB>2</SUB> in VY Canis Majoris | A include IN; B include IN | We report the first detection of pure rotational transitions of TiO and TiO<SUB>2</SUB> at (sub-)millimeter wavelengths towards the red supergiant VY CMa. | agree |  |
| 5 | 2013A&A...554A..76A | The atmospheric structure and fundamental parameters of the red supergiants AH S | A include IN; B include IN | In our visibility data, we observe molecular layers of water and CO in extended atmospheres. | agree |  |
| 6 | 2013A&A...554A.104F | Integral field spectroscopy of M1-67. A Wolf-Rayet nebula with luminous blue var | A maybe MAYBE; B maybe MAYBE | we obtained and analysed infrared spectroscopic data and the MIPS 24 μm image of M1-67 from Spitzer. | overturn  | no molecular detections |
| 7 | 2013A&A...555A..24O | High spectral resolution imaging of the dynamical atmosphere of the red supergia | A include IN; B include IN | there is an outer atmosphere (MOLsphere) extending to 1.2-1.4 R<SUB>⋆</SUB> with CO column densities of (0.5-1) × 10<SUP>20</SUP> cm<SUP>-2</SUP> | agree |  |
| 8 | 2013A&A...557A..20V | Herschel imaging and spectroscopy of the nebula around the luminous blue variabl | **split** A maybe MAYBE; B exclude EX-NOMOL | The far-infrared spectrum of the main nebula revealed forbidden emission lines coming from ionized and neutral gas. | overturn | no molecular detections |
| 9 | 2013A&A...558A..17O | Probing the ejecta of evolved massive stars in transition. A VLT/SINFONI K-band  | A include IN; B include IN | CO emission features are found in 13 of our targets, with first time detections for MWC 137, LHA 120-S 35, and LHA 115-S 65. | agree |  |
| 10 | 2013A&A...559A..93A | HIFISTARS Herschel/HIFI observations of VY Canis Majoris. Molecular-line invento | A include IN; B include IN | We detected the J = 6-5, J = 10-9, and J = 16-15 lines of 12CO and 13CO | agree |  |
| 11 | 2013A&A...559L...8P | Silicon isotopic abundance toward evolved stars and its application for presolar | A include IN; B include IN | we were able to obtain the <SUP>29</SUP>Si/<SUP>30</SUP>Si ratios for a total of 15 evolved stars inferred from their optically thin <SUP>29</SUP>SiO and <SUP>3 | agree |  |
| 12 | 2013A&A...560L...2Q | Detection of circumstellar nitric oxide. Enhanced nitrogen abundance in IRC +104 | A include IN; B include IN | We have detected NO in a circumstellar envelope for the first time, along with a variety of N-rich molecules | agree |  |
| 13 | 2013ApJ...774..107K | Distance and Proper Motion Measurement of the Red Supergiant, PZ Cas, in Very Lo | **maser** A exclude EX-MASER; B exclude EX-MASER | We present the very long baseline interferometry H<SUB>2</SUB>O maser monitoring observations of the red supergiant, PZ Cas, at 12 epochs from 2006 April to 200 | agree |  |
| 14 | 2013ApJS..209...38K | An Interferometric Spectral Line and Imaging Survey of VY Canis Majoris in the 3 | A include IN; B include IN | Two hundred twenty-three spectral features from 19 molecules (not counting isotopic species of some of them) were observed, including the rotational spectra of  | agree |  |

## Excluded by both screeners: random sample of 10 of 29 (seed 2013)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 15 | 2013A&A...549A..65L | High-resolution spectra of the planetary nebula NGC 6803 | A exclude EX-TARGET; B exclude EX-TARGET | High-resolution spectra of the planetary nebula NGC 6803 | agree |  |
| 16 | 2013AdAst2013E..18P | Are Wolf-Rayet Stars Able to Pollute the Interstellar Medium of Galaxies? Result | A exclude EX-NOMOL; B exclude EX-TARGET | We investigate the spatial distribution of chemical abundances in a sample of low metallicity Wolf-Rayet (WR) galaxies selected from the SDSS. | agree |  |
| 17 | 2013ApJ...764...21C | Pre-supernova Evolution of Rotating Solar Metallicity Stars in the Mass Range 13 | A exclude EX-THEORY; B exclude EX-THEORY | We present the first set of a new generation of models of massive stars with a solar composition extending between 13 and 120 M <SUB>☉</SUB>, computed with and  | agree |  |
| 18 | 2013ApJ...764..115B | Red Supergiant Stars as Cosmic Abundance Probes. II. NLTE Effects in J-band Sili | A exclude EX-THEORY; B exclude EX-THEORY | detailed non-LTE (NLTE) calculations are presented to investigate the influence of NLTE on the formation of silicon lines in the J-band spectra of red supergian | agree |  |
| 19 | 2013ApJ...764..166D | The Rotation Rates of Massive Stars: The Role of Binary Interaction through Tide | A exclude EX-THEORY; B exclude EX-TARGET | we simulate a massive binary-star population typical for our Galaxy assuming continuous star formation | agree |  |
| 20 | 2013ApJ...766...91J | The Origin and Optical Depth of Ionizing Radiation in the "Green Pea" Galaxies | A exclude EX-TARGET; B exclude EX-TARGET | The Origin and Optical Depth of Ionizing Radiation in the "Green Pea" Galaxies | agree |  |
| 21 | 2013ApJ...767L..15C | Enhanced Nitrogen in Morphologically Disturbed Blue Compact Galaxies at 0.20 &lt | A exclude EX-TARGET; B exclude EX-TARGET | We present a study of correlations between the elemental abundances and galaxy morphologies of 91 blue compact galaxies (BCGs) at z = 0.20-0.35 with Sloan Digit | agree |  |
| 22 | 2013MNRAS.432.2731K | Uncovering multiple Wolf-Rayet star clusters and the ionized ISM in Mrk 178: the | A exclude EX-TARGET; B exclude EX-TARGET | New integral field spectroscopy (IFS) has been obtained for the nearby metal-poor Wolf-Rayet (WR) galaxy Mrk 178 | agree |  |
| 23 | 2013MNRAS.432L..61R | e-MERLIN resolves betelgeuse at λ 5cm: hotspots at 5 r{sstarf}. | A exclude EX-NOMOL; B exclude EX-CITED | We imaged the red supergiant Betelgeuse at 0.06-0.18 arcsec resolution, using e-Multi-Element Radio-Linked Interferometer Network (e-MERLIN) at 5.5-6.0 GHz | agree |  |
| 24 | 2013PASP..125..335L | Indicators of Mass in Spherical Stellar Atmospheres | A exclude EX-THEORY; B exclude EX-THEORY | We computed spherical model atmospheres for red giants and for red supergiants holding L<SUB>⋆</SUB> and R<SUB>⋆</SUB> constant | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (3)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 25 | 2013ApJ...777...89S | The Parsec-scale Environment and the Evolutionary Status of MWC 349A | **split** A maybe MAYBE; B exclude EX-ISM | One of the related objects is an elongated, cold molecular cloud, ~1 pc in size, adjacent to MWC 349A in projection and having the same radial velocity | agree | needs full text assessment |
| 26 | 2013ApJ...778...22A | Sulfur Chemistry in the Envelope of VY Canis Majoris: Detailed Analysis of SO an | A include IN; B include IN | The spectra were primarily obtained from the Arizona Radio Observatory (ARO) 1 mm spectral survey of VY CMa, conducted with the Submillimeter Telescope | agree |  |
| 27 | 2013MNRAS.436.1708R | Simultaneous VLBA polarimetric observations of the v = {1,2} J = 1-0 and v =1, J | **maser** A exclude EX-MASER; B exclude EX-MASER | milliarcsecond-scale comparison of the polarized component-level v = 1 J = 1-0, v = 2 J = 1-0 and v = 1 J = 2-1 SiO maser emission towards the supergiant star V | agree |  |
