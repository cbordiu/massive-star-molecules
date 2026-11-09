# Human check of screening, 1989

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (3): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1989Ap&SS.157....3E | Chemical abundances of the WR-ring nebulae NGC 2359 and RCW 78 | A maybe MAYBE; B maybe MAYBE | Chemical abundances of the WR-ring nebulae NGC 2359 and RCW 78 | agree | needs full text assessment |
| 2 | 1989ApJ...336..822K | CO Emission from Evolved Stars and Proto--Planetary Nebulae | A include IN; B include IN | the supergiant OH/IR star VX Sgr; and possibly the WC10 Wolf-Rayet star CPD -56 deg 8032 | agree |  |
| 3 | 1989ApJ...344L..13C | Mid-Infrared Spectra of WC 9 Stars: The Composition of Circumstellar and Interst | **split** A maybe MAYBE; B exclude EX-NOMOL | Broad emission features at about 7.7 microns and absorption features at about 6 and 10 microns observed from the WC 9 stars AFGL 2104 and Ve 2-45 are analyzed. | agree | needs full text assessment |

## Excluded by both screeners: random sample of 12 of 12 (seed 1989)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 4 | 1989A&A...210...93L | Standard models of Wolf-Rayet stars. | A exclude EX-THEORY; B exclude EX-THEORY | A set of stellar models representing all kinds of WR stars except those of subtype WNL | agree |  |
| 5 | 1989A&A...213..127B | The homogeneous evolution of massive stars | A exclude EX-THEORY; B exclude EX-TARGET | A semi-analytic model, capable of describing the hydrogen burning phase of massive, chemically homogeneous stars, is developed. | agree |  |
| 6 | 1989A&A...215..128W | The (C-13)/(C-12) ratio in cosmic ray sources | A exclude EX-TARGET; B exclude EX-TARGET | Published measurement data on the production C-13 during interstellar propagation of cosmic rays | agree |  |
| 7 | 1989A&A...218..252B | Carbon monoxide emission from the ring nebula in Lyra. | A exclude EX-TARGET; B exclude EX-TARGET | Its 'youngness' and the moderate luminosity of its stellar progenitor during the post-AGB phase, explain why CO remains abundant in the Ring Nebula. | agree |  |
| 8 | 1989A&A...218..267M | IRAS 16455-3455 and IRAS 15154-5258 : two new southern planetary nebulae. | A exclude EX-TARGET; B exclude EX-TARGET | The identification of two new southern planetary nebulae, IRAS 16455-3455 and IRAS 15154-5258, via low resolution spectroscopy, is reported. | agree |  |
| 9 | 1989A&A...224L..17L | Blue supergiant supernova progenitors. | A exclude EX-THEORY; B exclude EX-THEORY | New stellar evolution calculations for a 20 M_sun_ star of average LMC composition (Z = A_sun_/4) are presented. | agree |  |
| 10 | 1989A&A...225..351R | Chemical evolution in the Magellanic clouds. IV. Metal abundance of astar in the | A exclude EX-NOMOL; B exclude EX-NOMOL | We present a high dispersion analysis of a red supergiant in the young globular cluster NGC 1818 in the Large Magellanic Cloud. | agree |  |
| 11 | 1989A&AS...80..317O | Spectral evolutionary synthesis models of metal-poor star forming regions. | A exclude EX-THEORY; B exclude EX-TARGET | The framework and the results of spectral evolutionary synthesis modelling of metal-poor star forming regions are presented. | agree |  |
| 12 | 1989AdSpR...9l.149S | The origin of cosmic rays as viewed from their source composition | A exclude EX-TARGET; B exclude EX-TARGET | the chemical composition of cosmic rays in their sources is similar to that of the interstellar clouds or grains | agree |  |
| 13 | 1989GeCoA..53.3273Z | Interstellar SiC in the Murchison and Murray meteorites: Isotopic composition of | A exclude EX-TARGET; B exclude EX-TARGET | Five SiC fractions were isolated from the Murray and Murchison C2 chondrites, and were examined by noble-gas and ion-probe mass spectrometry as well as by SEM-E | agree |  |
| 14 | 1989KFNT....5...15M | Space clustering of chemically peculiar stars and its connection with Wolf-Rayet | A exclude EX-NOMOL; B exclude EX-TARGET | Two Wolf-Rayet stars are spatially connected with the "rich" clusters. | agree |  |
| 15 | 1989KFNT....53..15M | Space clustering of the chemically peculiar stars and its connection with the Wo | A exclude EX-TARGET; B exclude EX-TARGET | Space clustering of the chemically peculiar stars and its connection with the Wolf-Rayet stars. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (6)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 16 | 1989A&A...210..225N | HCN emission and nitrogen-bearing molecules in oxygen-rich circumstellar envelop | A include IN; B include IN | HCN (J = 1-0) emission has been detected in four new O-rich circumstellar envelopes, IRC + 10011, NML Cyg, VY Cma, and VX Sgr. | agree |  |
| 17 | 1989A&A...215L...9B | A new circumstellar maser : 30SiO. | **maser** A exclude EX-MASER; B exclude EX-MASER | The detection of the Si-30O v = 0 J = 1-0 line in the evolved stars VY CMa, VX Sgr, IK Tau, and W Hya is reported. | agree |  |
| 18 | 1989A&A...223..237M | Emission-line stars in the Magellanic Clouds : infrared spectroscopy of Be and O | A include IN; B include IN | CO first-overtone bandhead emission is present in R4, but is not detected in either of R50 or Hen S18. | agree |  |
| 19 | 1989ApJ...340..479B | Envelope Structures and Optical/Radio Positions of Cool Stars | **maser** A exclude EX-MASER; B exclude EX-MASER | Results are presented from 18-cm VLA observations of OH masers associated with the Mira variables IK Tau, U Her, R Aql, RR Aql, and the supergiant S Per. | agree |  |
| 20 | 1989ApJ...341L..91M | Hot Water around Late-Type Stars: Detection of Two Millimeter-Wave Emission Line | A include IN; B include IN | have been discovered toward the supergiant star VY CMa | agree |  |
| 21 | 1989ChA&A..13...46Z | Maser emission of SiO isotopes from stars and the pumping mechanism | **maser** A exclude EX-MASER; B exclude EX-MASER | We report the first detection of the <SUP>29</SUP>SiO v = 0, J = 1-0 maser from the stars VY CMa, VX Sgr and U Her | agree |  |

### Excluded by both screeners: sample top-up, 3 more for 15 of 15 (seed 1989)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 22 | 1989A&A...217L..13H | Wave propagation in dusty cool stellar envelopes. | A exclude EX-THEORY; B exclude EX-THEORY | Wave propagation and dissipation in the dust-free and dusty regions in the Alpha Ori outflow are considered | agree |  |
| 23 | 1989AN....310.....G | Physics and properties of interstellar matter related to the formation and evolu | A exclude EX-TYPE; B exclude EX-TYPE | Various papers on astronomical subjects are presented. | agree |  |
| 24 | 1989PASP..101.1140L | Ten-Micron Observations of Bright Circumstellar Shells---Spectral Properties and | A exclude EX-NOMOL; B exclude EX-NOMOL | 9-14-micron spectra were obtained using novel instrumentation comprising a mosaic detector array and a prism slit spectrometer | agree |  |
