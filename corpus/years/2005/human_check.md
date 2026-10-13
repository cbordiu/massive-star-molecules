# Human check of screening, 2005

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (8): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2005A&A...436..155C | H I bubbles surrounding southern optical ring nebulae: Anon (WR 23) and RCW 52 | A include IN; B include IN | The analysis of the distribution of emission in the far infrared and in the CO(1-0) molecular line in the environs of WR 23 and LSS 1887 reveals that there are  | agree |  |
| 2 | 2005A&A...443..163M | VLT L-band mapping of the Galactic center IRS 3-IRS 13 region. Evidence for new  | A maybe MAYBE; B maybe MAYBE | Maps of the water ice and hydrocarbon absorption line strength were then derived. | overturn | no molecular detections |
| 3 | 2005AJ....130.1635K | A <SUP>12</SUP>CO J = 4--&gt;3 High-Velocity Cloud in the Large Magellanic Cloud | A maybe MAYBE; B maybe MAYBE | We detected strong <SUP>12</SUP>CO J=4--&gt;3 emission toward R140, a multiple system of Wolf-Rayet stars | agree |  |
| 4 | 2005ApJ...628..758K | An Unusual System of H I Filaments near WR 5 and HD 17603 | **split** A exclude EX-NOMOL; B maybe MAYBE | We report the discovery of a system of unusual H I filaments that appear to be associated with molecular clouds in the Perseus spiral arm of our Galaxy. | agree |  |
| 5 | 2005ApJ...629.1034V | Discovery of CH and OH in the -513 km s<SUP>-1</SUP> Ejecta of η Carinae | A include IN; B include IN | The molecules H<SUB>2</SUB>, CH, and most likely OH have been identified in the -513 km s<SUP>-1</SUP> absorption spectrum. | agree |  |
| 6 | 2005BAAA...48..308D | 12CO (J=1-0) images of the surroundings of three galactic Wolf-Rayet stars | A include IN; B include IN | We present 12CO (J=1-0) images of the surroundings of three galactic Wolf-Rayet stars. | agree |  |
| 7 | 2005MNRAS.362..681V | An HI interstellar bubble surrounding WR85 and RCW118 | A maybe MAYBE; B include IN | The carbon monoxide (CO) emission distribution depicts a region lacking CO coincident in position and velocity with the HI structure. | agree |  |
| 8 | 2005PASJ...57L..25D | Detection of SiO Maser Emission in V838 Mon | **maser** A exclude EX-MASER; B exclude EX-MASER | We report on the detection of 43GHz SiO maser emission in V838 Mon | agree |  |

## Excluded by both screeners: random sample of 22 of 22 (seed 2005)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 9 | 2005A&A...429..581M | Stellar evolution with rotation. XI. Wolf-Rayet star populations at different me | A exclude EX-THEORY; B exclude EX-THEORY | Grids of models of massive stars (M ≥ 20 M<SUB>☉</SUB>) with rotation are computed for metallicities Z ranging from that of the Small Magellanic Cloud (SMC) to  | agree |  |
| 10 | 2005A&A...432..985R | The spectrum of the very massive binary system WR 20a (WN6ha + WN6ha): Fundament | A exclude EX-NOMOL; B exclude EX-NOMOL | We analyse the optical spectrum of the very massive binary system WR 20a (WN6ha + WN6ha). | agree |  |
| 11 | 2005A&A...433..797O | A new infrared view of evolved stars in IZw 18 | A exclude EX-PHOT; B exclude EX-PHOT | the latter which cover strong molecular absorption features in cool stars | agree |  |
| 12 | 2005A&A...434..181H | Molecular hydrogen kinematics in the ring-like planetary nebula NGC 6781 | A exclude EX-TARGET; B exclude EX-TARGET | Molecular hydrogen kinematics in the ring-like planetary nebula NGC 6781 | agree |  |
| 13 | 2005A&A...435..247P | Which massive stars are gamma-ray burst progenitors? | A exclude EX-THEORY; B exclude EX-THEORY | We study current massive star evolution models of solar metallicity to determine which massive star physics is capable of producing these ingredients. | agree |  |
| 14 | 2005A&A...442..587V | On the metallicity dependence of Wolf-Rayet winds | A exclude EX-THEORY; B exclude EX-THEORY | We have performed a pilot study of mass loss predictions for late-type Wolf-Rayet (WR) stars as a function of metal abundance | agree |  |
| 15 | 2005A&A...443..643Y | Evolution of rapidly rotating metal-poor massive stars towards gamma-ray bursts | A exclude EX-THEORY; B exclude EX-THEORY | We demonstrate this by calculating evolutionary models of massive stars with various metallicities | agree |  |
| 16 | 2005A&A...444..837V | Constraints on gamma-ray burst and supernova progenitors through circumstellar a | A exclude EX-THEORY; B exclude EX-THEORY | we first simulate the hydrodynamic evolution of the circumstellar medium around a 40 {M}_☉ star | agree |  |
| 17 | 2005AJ....130..126W | Hubble Space Telescope Imaging of the WR 38/WR 38a Cluster | A exclude EX-NOMOL; B exclude EX-NOMOL | We present astrometric measurements and photometry in the wide-band F336W (U), F439W (B), and F555W (V) filter system for the cluster and nearby stars. | agree |  |
| 18 | 2005AJ....130.1778S | The [O III] Veil: Astropause of η Carinae's Wind? | A exclude EX-NOMOL; B exclude EX-NOMOL | We present narrowband images of η Carinae in the light of [O III] λ5007 obtained with the Hubble Space Telescope (HST) Wide Field Planetary Camera 2 | agree |  |
| 19 | 2005ApJ...619..884F | Far Ultraviolet Spectroscopic Explorer Measurements of Interstellar Fluorine | A exclude EX-ISM; B exclude EX-TARGET | Absorption from interstellar F I is seen in spectra of HD 208440 and HD 209339A acquired with the Far Ultraviolet Spectroscopic Explorer. | agree |  |
| 20 | 2005ApJ...628..973L | The Effective Temperature Scale of Galactic Red Supergiants: Cool, but Not As Co | A exclude EX-PHOT; B exclude EX-PHOT | We find we can achieve excellent matches between the observations and the reddened model fluxes and molecular transitions | agree |  |
| 21 | 2005ApJ...628L.123K | Early-Time Spitzer Observations of the Type II Plateau Supernova SN 2004dj | A exclude EX-TARGET; B exclude EX-TARGET | We present mid-infrared observations with the Spitzer Space Telescope of the nearby Type II-P supernova SN 2004dj at epochs of 89-129 days. | agree |  |
| 22 | 2005ApJ...629..482P | Bulk Velocities, Chemical Composition, and Ionization Structure of the X-Ray Sho | A exclude EX-NOMOL; B exclude EX-NOMOL | Chandra grating observations were made when the X-rays were at their peak, making WR 140 the brightest hot-star X-ray source in the sky | agree |  |
| 23 | 2005ApJ...631L..61Z | Fluorine Abundances in Planetary Nebulae | A exclude EX-TARGET; B exclude EX-TARGET | We have determined fluorine abundances from the [F II] λ4789 and [F IV] λ4060 nebular emission lines for a sample of planetary nebulae (PNe). | agree |  |
| 24 | 2005ApJS..157...30B | Comparison of Star Clusters With and Without Wolf-Rayet Stars in Wolf-Rayet Gala | A exclude EX-TARGET; B exclude EX-TARGET | We compare the properties of young star clusters with and without Wolf-Rayet (W-R) stars in W-R galaxies using optical, near-infrared imagery and optical spectr | agree |  |
| 25 | 2005ChJAA...5..363Z | Evidence of Evolution in the Dense Cores in Massive Star Forming Regions | A exclude EX-TARGET; B exclude EX-TARGET | Evidence of Evolution in the Dense Cores in Massive Star Forming Regions | agree |  |
| 26 | 2005JRASC..99Q.131M | Canada's Little Space Telescope That Could: Another Year of Scientific Surprises | A exclude EX-NOMOL; B exclude EX-NOMOL | new perspectives on massive stars like zeta Oph and the Wolf-Rayet star WR 123 | agree |  |
| 27 | 2005MNRAS.363..405H | Millimetre continuum observations of southern massive star formation regions - I | A exclude EX-TARGET; B exclude EX-TARGET | 1.2-mm continuum emission survey toward 131 star-forming complexes suspected of undergoing massive star formation | agree |  |
| 28 | 2005NuPhA.758..234H | Rotating massive stars: Pre-SN models and stellar yields at solar metallicity | A exclude EX-THEORY; B exclude EX-THEORY | We present a new set of stellar yields obtained from rotating stellar models at solar metallicity covering the massive star range (9-120 M<SUB>☉</SUB>). | agree |  |
| 29 | 2005NuPhA.758..324R | The Evolution of Fluorine in Galactic Systems | A exclude EX-THEORY; B exclude EX-TARGET | We present a model for the chemical evolution of fluorine in the Milky Way using a semi-analytic multi-zone chemical evolution model. | agree |  |
| 30 | 2005SSRv..119..215B | Late Stages of Stellar Evolution | A exclude EX-TARGET; B exclude EX-TARGET | Many molecular and solid state features, including crystalline silicates and the rotational lines of water vapour, were detected for the first time in the spect | agree |  |
