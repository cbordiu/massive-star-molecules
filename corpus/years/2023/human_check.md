# Human check of screening, 2023

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v4).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (9): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2023A&A...669A..56Q | History of two mass loss processes in VY CMa. Fast outflows carving older ejecta | A include IN; B include IN | Here we present high angular resolution interferometric ALMA maps of VY CMa continuum and molecular emission, which resolve the structure of the ejecta with unp | agree |  |
| 2 | 2023A&A...669A..76G | The effect of winds on atmospheric layers of red supergiants. I. Modelling for i | A include IN; B include IN | The synthetic visibilities reproduce observed drops in the CO, SiO, and water layers that are not shown in visibilities based on MARCS models alone. | agree |  |
| 3 | 2023A&A...670A..13L | V838 Mon: A slow waking up of Sleeping Beauty? | A maybe MAYBE; B maybe MAYBE | a steady decrease in the strength and width of molecular absorption bands in our low-resolution spectra | agree | Cool supergiant |
| 4 | 2023A&A...671A..96M | The VLT/SPHERE view of the ATOMIUM cool evolved star sample. I. Overview: Sample | A maybe MAYBE; B include IN | Only for three sources do we note a correlation between the ALMA CO υ = 0, J = 2‒1 and SiO υ = 0, J = 5‒4 lines, which trace the gas density, and the DoLP, whic | overturn | polarization observations |
| 5 | 2023A&A...674A.125B | ATOMIUM: Probing the inner wind of evolved O-rich stars with new, highly excited | A include IN; B include IN | in gas layers close to the extended atmosphere in a sample of asymptotic giant branch stars (AGBs) and red supergiants (RSGs) | agree |  |
| 6 | 2023A&A...678A..55R | The rich molecular environment of the luminous blue variable star AFGL 2298 | A include IN; B include IN | We report the detection of several carbon- and nitrogen-bearing species (CO, 13CO, C18O, C17O, HCO+, HCN, HNC, H13CO+, CN, N2H+, and C2H) in the surroundings of | agree |  |
| 7 | 2023ApJ...954L...1S | ALMA Reveals Hidden Morphologies in the Molecular Envelope of VY Canis Majoris | A include IN; B include IN | The J = 2 → 1 transition of CO near 230 GHz and the J = 3 → 2 line of HCN at 265 GHz have been imaged in the envelope of the red hypergiant star, VY Canis Major | agree |  |
| 8 | 2023BAAA...64..124B | Linking massive stars to their natal molecular clouds: a preliminary analysis | **split** A maybe MAYBE; B exclude EX-ISM | we make use of CO~(J~=~1-0) data cubes obtained from the Five College Radio Astronomical Observatory survey to study the distribution of the molecular gas emiss | overturn | ISM, low resolution |
| 9 | 2023Galax..11...76K | Dense Molecular Environments of B[e] Supergiants and Yellow Hypergiants | A include IN; B include IN | The CO band emission detected from the B[e]SGs LHA 120-S 12 and LHA 120-S 134 suggests that these stars are surrounded by stable rotating molecular rings. | agree |  |

## Excluded by both screeners: random sample of 10 of 31 (seed 2023)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 10 | 2023A&A...680A.101S | The impact of convective criteria on the properties of massive stars | A exclude EX-THEORY; B exclude EX-THEORY | Models with initial masses between 7 and 120 M<SUB>☉</SUB> at solar metallicity (Z = 0.014) | agree |  |
| 11 | 2023ApJ...943...18O | Cool, Luminous, and Highly Variable Stars in the Magellanic Clouds. II. Spectros | A exclude EX-TARGET; B exclude EX-NOMOL | classify them as either Thorne-Żytkow objects (TŻOs; red supergiants with a neutron star cores) or super-asymptotic giant branch (sAGB) stars | agree |  |
| 12 | 2023ApJ...952...76M | Chemical Abundances of a Sample of Oxygen-dominated Galaxies | A exclude EX-TARGET; B exclude EX-TARGET | We spectroscopically analyzed a sample of 85 Sloan Digital Sky Survey compact, oxygen-dominated galaxies | agree |  |
| 13 | 2023ApJS..265...10Y | Simultaneous Time-monitoring Observations of H<SUB>2</SUB>O and SiO Masers towar | A exclude EX-MASER; B exclude EX-MASER | simultaneous monitoring observations of the 22.2 GHz H<SUB>2</SUB>O and 43.1/42.8/86.2/129.3 GHz SiO masers toward the red supergiant VX Sagittarii | overturn | relevant paper |
| 14 | 2023ApJS..268...51L | Grids of Wolf-Rayet Stars Using MESA with the k - ω Model: From 25 to 120 M <SUB | A exclude EX-THEORY; B exclude EX-THEORY | we computed a grid of stellar models, both rotating and nonrotating, with the k - ω model at Z = 0.02, covering a mass range of 25-120 M <SUB>☉</SUB> | agree |  |
| 15 | 2023FaDi..245..609Z | Predicting observable infrared signatures of nanosilicates in the diffuse inters | A exclude EX-THEORY; B exclude EX-TARGET | Here we employ quantum chemical calculations to obtain the mid-infrared (IR) optical properties of a library of Mg-end member silicate nanoparticles | agree |  |
| 16 | 2023MNRAS.518.1543W | Chemical evolution of fluorine in the Milky Way | A exclude EX-THEORY; B exclude EX-TARGET | we investigate which sources are the dominant contributors to the galactic fluorine by comparing chemical evolution models to observations of fluorine abundance | agree |  |
| 17 | 2023MNRAS.524.1529S | Very massive stars and pair-instability supernovae: mass-loss framework for low  | A exclude EX-THEORY; B exclude EX-THEORY | We present a MESA grid covering Z<SUB>☉</SUB>/2 to Z<SUB>☉</SUB>/100. | agree |  |
| 18 | 2023MNRAS.526.4335W | Evolutionary tracks of massive stars with different rotation and metallicity in  | A exclude EX-THEORY; B exclude EX-THEORY | We study the neutrino luminosity of stars ranging from 20 to 90 $\rm M_{\odot }$ from Zero Age Main Sequence to Fe Core Collapse (FeCC) | agree |  |
| 19 | 2023TJAA....4S.138K | Formation and Evolution of Super Massive Stars | A exclude EX-THEORY; B exclude EX-TARGET | high-resolution evolution models of the formation and evolution of supermassive stars (SMS) were obtained | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Excluded by both screeners: sample top-up, 1 more for 10 of 30 (seed 2023)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 20 | 2023ApJ...953..146D | Origin of Low-26Al/27Al Corundum/Hibonite Inclusions in Meteorites | A exclude EX-TARGET; B exclude EX-TARGET | We present a detailed astrophysical model for LAACHI formation in which they derive their Al from presolar corundum, spinel, or hibonite grains | agree |  |
