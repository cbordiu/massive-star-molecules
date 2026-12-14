# Human check of screening, 2003

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (5): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2003A&A...407..609K | Mass loss and rotational CO emission from Asymptotic Giant Branch stars | A include IN; B include IN | We present submillimeter observations of rotational transitions of carbon monoxide from J = 2 -&gt; 1 up to 7 -&gt; 6 for a sample of Asymptotic Giant Branch st | agree |  |
| 2 | 2003A&A...411..465R | Shocked gas layers surrounding the WR nebula NGC 2359 | A include IN; B include IN | We present the results derived from CO and <SUP>13</SUP>CO fully sampled maps of the molecular material with angular resolutions up to 12arcsec . | agree |  |
| 3 | 2003A&A...412..185C | Dusty ring nebulae around new candidate  Luminous Blue Variables | **split** A exclude EX-NOMOL; B maybe MAYBE | Near-IR spectroscopy of both objects reveal rich emission line spectra dominated by H I, He I and low excitation metals | overturn | no molecular detections |
| 4 | 2003ApJ...583..923L | High-Resolution Spectroscopy of the Yellow Hypergiant ρ Cassiopeiae from 1993 th | A include IN; B include IN | We observe TiO absorption bands in high-resolution near-IR spectra obtained with the Utrecht Echelle Spectrograph during the summer of 2000. | agree |  |
| 5 | 2003MNRAS.344....1M | The radially expanding molecular outflow of VX Sagittarii | **maser** A exclude EX-MASER; B exclude EX-MASER | We used MERLIN to observe 22-GHz H<SUB>2</SUB>O maser emission from the red supergiant VX Sgr in 1994 and 1999. | agree |  |

## Excluded by both screeners: random sample of 23 of 23 (seed 2003)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 6 | 2003A&A...400..223N | Infrared observations of NGC 3603. II. A 11.9 mu m and 18 mu m survey | A exclude EX-NOMOL; B exclude EX-NOMOL | Towards the center of the OB cluster we observe mid infrared emission arising from the three Wolf-Rayet stars WR 43abc | agree |  |
| 7 | 2003A&A...401..599D | Water ice growth around evolved stars | A exclude EX-THEORY; B exclude EX-THEORY | We present a model of the growth of water ice on silicate grains in the circumstellar envelopes of Asymptotic Giant Branch (AGB) stars and Red Super Giants. | agree |  |
| 8 | 2003A&A...402..653R | XMM-Newton high-resolution X-ray spectroscopy  of the Wolf-Rayet object WR 25 in | A exclude EX-NOMOL; B exclude EX-NOMOL | The spectrum exhibits bright emission lines of the H- and He-like ions of Ne, Mg, Si and S, as well as Fe XVII i to Fe XX and Fe XXV lines. | agree |  |
| 9 | 2003A&A...404..975M | Stellar evolution with rotation. X. Wolf-Rayet star populations at solar metalli | A exclude EX-THEORY; B exclude EX-TARGET | We examine the properties of Wolf-Rayet (WR) stars predicted by models of rotating stars | agree |  |
| 10 | 2003A&A...407..237T | A molecular line survey of the candidate massive Class 0 protostar IRAS 23385+60 | A exclude EX-TARGET; B exclude EX-TARGET | A molecular line survey of the candidate massive Class 0 protostar IRAS 23385+6053 | agree |  |
| 11 | 2003A&A...408..171N | WR bubbles and He II emission | A exclude EX-NOMOL; B exclude EX-NOMOL | We present the very first high quality images of the He Ii lambda 4686 emission in three high excitation nebulae of the Magellanic Clouds. | agree |  |
| 12 | 2003A&A...409..969H | The central star of the planetary nebula N 66 in the Large Magellanic Cloud:  A  | A exclude EX-TARGET; B exclude EX-TARGET | The central star of the planetary nebula N 66 (alias WS 35, SMP 83 and HV 5967) in the Large Magellanic Cloud enhanced its brightness dramatically in 1993 and 1 | agree |  |
| 13 | 2003AJ....125..260B | WeBo 1: A Young Barium Star Surrounded by a Ringlike Planetary Nebula | A exclude EX-TARGET; B exclude EX-TARGET | WeBo 1 (PN G135.6+01.0), a previously unrecognized planetary nebula with a remarkable thin-ring morphology | agree |  |
| 14 | 2003AJ....126.1305C | Fluorine Abundances in the Large Magellanic Cloud and ω Centauri: Evidence for N | A exclude EX-TARGET; B exclude EX-TARGET | a sample of red giants in the Large Magellanic Cloud (LMC), as well the Galactic globular cluster ω Centauri | agree |  |
| 15 | 2003AJ....126.2867M | The Evolution of Massive Stars. I. Red Supergiants in the Magellanic Clouds | A exclude EX-PHOT; B exclude EX-PHOT | the effect that metallicity has on the appearance on the TiO lines is probably sufficient to account for this effect | agree |  |
| 16 | 2003ApJ...594..605L | The Predictable Collateral Consequences of Nucleosynthesis by Spallation Reactio | A exclude EX-TARGET; B exclude EX-TARGET | Here we present model calculations for the second scenario, the production of the relatively short-lived radionuclides by solar energetic particle events at the | agree |  |
| 17 | 2003ApJ...595..935M | GRB 021004: A Possible Shell Nebula around a Wolf-Rayet Star Gamma-Ray Burst Pro | A exclude EX-NOMOL; B exclude EX-NOMOL | The chemical abundance ratios indicate that the nebula is overabundant in carbon and silicon. | agree |  |
| 18 | 2003ApJS..144...21R | Synthetic High-Resolution Line Spectra of Star-forming Galaxies below 1200 Å | A exclude EX-TARGET; B exclude EX-TARGET | The spectral libraries were implemented into the LavalSB and Starburst99 packages and used to compute a standard set of synthetic spectra of star-forming galaxi | agree |  |
| 19 | 2003ApJS..147..265M | The Complete Far Ultraviolet Spectroscopic Explorer Spectrum of the Small Magell | A exclude EX-ISM; B exclude EX-ISM | model the far-UV absorption lines of the ISM in the Galaxy and SMC | agree |  |
| 20 | 2003KFNTS...4..197C | Wolf-Rayet stars, neutron stars, and black holes in binary systems | A exclude EX-THEORY; B exclude EX-THEORY | Distribution of final masses of carbon-oxygen (CO) cores of WR-stars in binary systems has been analysed. | agree |  |
| 21 | 2003MNRAS.338..973D | Chemical enrichment by Wolf-Rayet and asymptotic giant branch stars | A exclude EX-THEORY; B exclude EX-THEORY | We present theoretical models of Wolf-Rayet (WR) stars for two different sets of mass-loss rates. | agree |  |
| 22 | 2003MNRAS.341..299D | Chemical enrichment by Wolf-Rayet stars: non-solar metallicities | A exclude EX-THEORY; B exclude EX-THEORY | we present theoretical models of Wolf-Rayet (WR) stars for non-solar metallicities from Z= 0.03 to 0.0001 by mass fraction | agree |  |
| 23 | 2003MNRAS.341..961P | More Wolf-Rayet central stars of planetary nebulae identified on the AAO/UKST Hα | A exclude EX-TARGET; B exclude EX-TARGET | Wolf-Rayet central stars of planetary nebulae | agree |  |
| 24 | 2003MNRAS.342....8B | Sub-au imaging of water vapour clouds around four asymptotic giant branch stars | A exclude EX-TARGET; B exclude EX-TARGET | We present MERLIN maps of the 22-GHz H<SUB>2</SUB>O masers around four low-mass late-type stars (IK Tau, U Ori, RT Vir and U Her) | agree |  |
| 25 | 2003MNRAS.345..111C | Theoretical light curves of Type II-P supernovae and applications to cosmology | A exclude EX-THEORY; B exclude EX-TARGET | we have studied the light curves of core collapse supernovae, their application to cosmology and their evolutionary effects with redshift | agree |  |
| 26 | 2003MNRAS.345..365G | Very high resolution profiles of four diffuse interstellar bands | A exclude EX-ISM; B exclude EX-ISM | observed towards the reddened supergiant HD 24398, a line of sight free of Doppler splitting | agree |  |
| 27 | 2003PASP..115..170S | Molecular Hydrogen in the Ring Nebula: Clumpy Photodissociation Regions | A exclude EX-TARGET; B exclude EX-TARGET | Comparison of the Ring Nebula H<SUB>2</SUB> emission with a younger PN, NGC 2346, and an older PN, the Helix Nebula | agree |  |
| 28 | 2003PASP..115..342S | The Mysterious Ring in the Open Cluster NGC 3572: Planetary Nebula or Photoevapo | A exclude EX-TARGET; B exclude EX-TARGET | it is either a strange planetary nebula or (more probably) a young photoevaporating globule left over from the molecular cloud that formed the cluster | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (3)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 29 | 2003A&A...412..767R | Search for molecular emission from V838 Monocerotis | **split** A maybe MAYBE; B exclude EX-TARGET | We present a search for <SUP>12</SUP>CO and SiO emission in V838 Mon. | agree |  |
| 30 | 2003AsUAI...2...65D | Sorveglianza spettroscopica di stelle variabili luminose | **split** A exclude EX-PHOT; B maybe MAYBE | we systematically study γ Cas, β Lyr and α Ori between 400 and 1000 nm. | overturn | no molecular detections |
| 31 | 2003MNRAS.343.1054E | V838 Mon: an L supergiant? | **split** A maybe MAYBE; B exclude EX-PHOT | with deep water bands and other spectral signatures normally associated with very late L and T brown dwarfs | agree | needs full text assessment |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (1)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 32 | 2003PASJ...55L..57H | First Fringe Detection with VERA's Dual-Beam System and Its Phase-Referencing Ca | **split** **maser** A exclude EX-TARGET; B exclude EX-MASER | fringes of the H<SUB>2</SUB>O maser lines at 22GHz were successfully detected. | overturn | no massive star |
