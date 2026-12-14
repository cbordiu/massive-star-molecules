# Human check of screening, 2006

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (13): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2006A&A...447..311V | Amorphous alumina in the extended atmosphere of α Orionis | A include IN; B include IN | we find that α Orionis has only a very low density water layer close above the photosphere | agree |  |
| 2 | 2006A&A...454L.107M | Submillimeter vibrationally excited water emission from the peculiar red supergi | A include IN; B include IN | Two vibrationally excited H2O lines were detected, a third one could not be found. | agree |  |
| 3 | 2006A&A...456..549D | Probing the mass-loss history of AGB and red supergiant stars from CO rotational | A include IN; B include IN | The model is applied to the well-studied case of <ASTROBJ>VY CMa</ASTROBJ>. We show that both the observed integrated line strengths as the spectral structure p | agree |  |
| 4 | 2006A&A...458..225V | The present status of four luminous variables in M 33 | **split** A exclude EX-NOMOL; B maybe MAYBE | Our observations confirm that Var A probably is an intermediate type hypergiant star surrounded by an expanding envelope | overturn | no molecular detections |
| 5 | 2006A&AT...25..399P | Water masers in red supergiants | **maser** A exclude EX-MASER; B exclude EX-MASER | Results of long-term monitoring of circumstellar water maser sources in red supergiants are reviewed. | agree |  |
| 6 | 2006AJ....131..603S | The Circumstellar Environments of NML Cygni and the Cool Hypergiants | **maser** A exclude EX-MASER; B maybe MAYBE | coincident with the distribution of its H<SUB>2</SUB>O vapor masers | agree |  |
| 7 | 2006AJ....132.1890B | A Spitzer Space Telescope Infrared Spectrograph Spectral Atlas of Luminous 8 μm  | A maybe MAYBE; B maybe MAYBE | We determine the chemistry of the circumstellar envelope from the mid-IR continuum and spectral features and classify the spectral types of the stars. | agree | needs full text assessment |
| 8 | 2006ApJ...636.1033C | An Ultraviolet to Mid-Infrared Study of the Physical and Wind Properties of HD 1 | **split** A exclude EX-NOMOL; B maybe MAYBE | A quantitative analysis of the UV, optical, near-, and mid-IR spectra of HD 164270 is presented, allowing for line blanketing and wind clumping | overturn | no molecular detections |
| 9 | 2006ApJ...645..652R | Water Vapor on Supergiants: The 12 μm TEXES Spectra of μ Cephei | A include IN; B include IN | Here we present high-resolution spectroscopic data of pure rotational lines of water vapor at 12 μm for the supergiant μ Cep. | agree |  |
| 10 | 2006ApJ...645.1448T | Infrared Spectra and Visibilities as Probes of the Outer Atmospheres of Red Supe | A include IN; B include IN | column densities of CO and H<SUB>2</SUB>O molecules N<SUB>col</SUB>~3.0×10<SUP>20</SUP> cm<SUP>-2</SUP> | agree |  |
| 11 | 2006ApJ...645L..41S | Cleaning Up η Carinae: Detection of Ammonia in the Homunculus Nebula | A include IN; B include IN | We report the first detection of ammonia in the Homunculus Nebula around η Carinae | agree |  |
| 12 | 2006ApJ...647L.139N | SiO Masers in a Scutum Massive Star Cluster of Red Supergiants | **maser** A exclude EX-MASER; B exclude EX-MASER | We have detected five objects toward a Scutum massive star cluster of red supergiants in the SiO J=1-0, v=1 or v=2 transitions. | agree |  |
| 13 | 2006ApJ...651.1130G | On the CO Near-Infrared Band and the Line-splitting Phenomenon in the Yellow Hyp | A include IN; B include IN | We report on multiepoch optical and near-infrared spectroscopy around the first-overtone rovibrational band of CO in the pulsating yellow hypergiant ρ Cas | agree |  |

## Excluded by both screeners: random sample of 10 of 27 (seed 2006)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 14 | 2006A&A...445.1099P | Quantitative spectroscopy of BA-type supergiants | A exclude EX-NOMOL; B exclude EX-NOMOL | Elemental abundances are determined for over 20 chemical species, with many of the astrophysically most interesting in non-LTE (H, He, C, N, O, Mg, S, Ti, Fe). | agree |  |
| 15 | 2006A&A...447..623M | The early star generations: the dominant effect of rotation on the CNO yields | A exclude EX-THEORY; B exclude EX-THEORY | The models include the same physics, which was applied successfully at the solar Z and for the SMC | agree |  |
| 16 | 2006A&A...450L...5K | Chemical self-enrichment of HII regions by the Wolf-Rayet phase of an 85 M☉ star | A exclude EX-THEORY; B exclude EX-THEORY | we analyzed our models of radiative and wind bubbles of an isolated 85 M<SUB>☉</SUB> star with solar metallicity | agree |  |
| 17 | 2006ApJ...637..774C | Pixie Dust: The Silicate Features in the Diffuse Interstellar Medium | A exclude EX-ISM; B exclude EX-TARGET | interstellar silicate absorption features along the line of sight toward four heavily extincted galactic WC-type Wolf-Rayet (WR) stars | agree |  |
| 18 | 2006ApJ...642..330L | Colliding Clouds: The Star Formation Trigger of the Stellar Cluster around BD +4 | A exclude EX-TARGET; B exclude EX-TARGET | We present BIMA and SCUBA observations of the young cluster associated with BD +40 4124 in the dense molecular gas tracer CS J=2--&gt;1 | agree |  |
| 19 | 2006AstL...32..257D | Accretion of helium and metal-rich gas onto neutron stars and black holes at hig | A exclude EX-THEORY; B exclude EX-TARGET | Accretion of helium and metal-rich gas onto neutron stars and black holes at high luminosities | agree |  |
| 20 | 2006MNRAS.371...38W | The interplay between star formation and the nuclear environment of our Galaxy:  | A exclude EX-ISM; B exclude EX-TARGET | We also report on a complementary mapping of the dense molecular gas near the Arches cluster made with the Owens Valley Millimeter Array. | agree |  |
| 21 | 2006NewAR..50..484M | <SUP>26</SUP>Al production from γ <SUP>2</SUP>-Velorum: Point source or diffuse  | A exclude EX-THEORY; B exclude EX-THEORY | Based on a simple model considering the formation of a bubble at 20 pc around γ<SUP>2</SUP>-Velorum | agree |  |
| 22 | 2006PNAS..10312274Z | Interstellar Chemistry Special Feature: The chemistry in circumstellar envelopes | A exclude EX-CITED; B exclude EX-CITED | recent studies of VY Canis Majoris have resulted in the identification of HCO<SUP>+</SUP>, SO<SUB>2</SUB>, and even NaCl in this object | agree |  |
| 23 | 2006RvMA...19..101H | Stellar evolution of massive stars at very low metallicities (With 10 Figures) | A exclude EX-THEORY; B exclude EX-THEORY | we computed pre--supernova evolution models, explosion models and the related nucleosynthesis | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (4)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 24 | 2006ApJ...637.1040R | Water Vapor on Betelgeuse as Revealed by TEXES High-Resolution 12 μm Spectra | A include IN; B include IN | The spectra clearly show absorption features of water vapor and OH. | agree |  |
| 25 | 2006ApJ...640..982C | Inward Motions of the Compact SiO Masers around VX Sagittarii | **maser** A exclude EX-MASER; B exclude EX-MASER | VLBA) observations of 43 GHz v=1, J=1-0 SiO masers in the circumstellar envelope of the M-type semiregular variable star VX Sgr | agree |  |
| 26 | 2006ApJ...644.1151S | The Structure of the Homunculus. I. Shape and Latitude Dependence from H<SUB>2</ | A include IN; B include IN | resolving the nebula into a very thin outer shell seen in H<SUB>2</SUB> and a warmer, thicker inner layer seen in [Fe II] | agree |  |
| 27 | 2006ApJS..165..360K | Time Monitoring Observations of SiO J = 2-1 and J = 3-2 Maser Emission toward La | **maser** A exclude EX-MASER; B exclude EX-MASER | Time Monitoring Observations of SiO J = 2-1 and J = 3-2 Maser Emission toward Late-Type Stars | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (1)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 28 | 2006ApJS..163..173G | Eta Carinae across the 2003.5 Minimum: The Character and Variability of the Ejec | A maybe MAYBE; B maybe MAYBE | narrow absorption lines formed in multiple circumstellar shells, superimposed on the broad P Cygni stellar wind features | agree |  |
