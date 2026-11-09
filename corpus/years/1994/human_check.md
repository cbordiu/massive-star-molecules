# Human check of screening, 1994

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (7): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1994A&A...285..247B | Molecular observations of O- and C-rich circumstellar envelopes | A include IN; B include IN | The studied sources are mainly O- and C-rich standard AGB stars, as well as O-rich red supergiants, S-type stars, protoplanetary nebulae and detached envelopes. | agree |  |
| 2 | 1994AJ....107..747G | Search for CO Absorption Bands in IUE Far-Ultraviolet Spectra of Cool Stars | A include IN; B include IN | well-defined CO absorption features are seen only in the alpha Ori spectra | agree |  |
| 3 | 1994Ap&SS.216...55M | First wavelet analysis of emission line variations in Wolf-Rayet stars: Turbulen | **split** A exclude EX-NOMOL; B maybe MAYBE | First wavelet analysis of emission line variations in Wolf-Rayet stars: Turbulence in Hot-Star Outflows | overturn | no molecular detections |
| 4 | 1994Ap&SS.216..281M | An Evolutionary Model for the Wolf Rayet Nebula NGC 2539 | **split** A maybe MAYBE; B exclude EX-THEORY | An Evolutionary Model for the Wolf Rayet Nebula NGC 2539 | overturn | no molecular detections |
| 5 | 1994Ap&SS.221..137R | Optical Spectroscopy of Inhomogeneities in the Winds of Wolf-Rayet Stars | **split** A exclude EX-NOMOL; B maybe MAYBE | Optical Spectroscopy of Inhomogeneities in the Winds of Wolf-Rayet Stars | overturn | no molecular detections |
| 6 | 1994ApJ...428..329C | GHRS Observations of Cool, Low-Gravity Stars. I. The Far-Ultraviolet Spectrum of | A include IN; B include IN | Modeling of this CO absorption indicates that it originates in the circumstellar shell in material characterized by T = 500 K, N(CO) = 1.0 x 10<SUP>18</SUP> per | agree |  |
| 7 | 1994MNRAS.270..958Y | Circumstellar envelope structure of late-type stars as revealed by MERLIN observ | **maser** A exclude EX-MASER; B exclude EX-MASER | We present MERLIN data of 22-GHz H2O maser emission from the inner circumstellar envelopes of two Mira variables, one semiregular variable star and three red su | agree |  |

## Excluded by both screeners: random sample of 10 of 28 (seed 1994)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 8 | 1994A&A...281..184H | Non-LTE spectral analyses of Wolf-Rayer stars : the nitrogen spectrum of the WN6 | A exclude EX-NOMOL; B exclude EX-NOMOL | A detailed fit to the observed spectrum of WR 136 alias HD 192163 (subtype WN6) is performed | agree |  |
| 9 | 1994ApJ...421..101D | A Near-Infrared Spectroscopic Study of the Luminous Merger NGC 3256. I. Constrai | A exclude EX-TARGET; B exclude EX-TARGET | Near-infrared spectroscopy of the central regions of the merger galaxy NGC 3256 is presented. | agree |  |
| 10 | 1994ApJ...425...72K | Near-Infrared Spectral Imaging of NGC 1808: Probing the Starburst | A exclude EX-TARGET; B exclude EX-TARGET | We report 1.8" resolution imaging of 2.17 micron H I Brγ and 2.12 micron H_2_ 1-0 S(1) line emission and 2.15 micron continuum emission toward the nuclear regio | agree |  |
| 11 | 1994ApJ...426..366L | Cosmic-Ray Isotopic Composition of C, N, O, Ne, Mg, SI Nuclei in the Energy Rang | A exclude EX-TARGET; B exclude EX-TARGET | The isotopic composition of C, N, O, Ne, Mg, Si cosmic ray nuclei has been measured in the energy range 50-200 MeV per nucleon | agree |  |
| 12 | 1994ApJ...429..710B | On the X-Ray Spectrum of Kepler's Supernova Remnant | A exclude EX-TARGET; B exclude EX-TARGET | We have calculated the ionization structure and X-ray emission for a two-dimensional numerical hydrodynamical simulation for the remnant of Kepler's supernova | agree |  |
| 13 | 1994ApJ...430..667B | The Cosmic Abundance of 3He. III. Improved Line Parameters for Selected Sources | A exclude EX-TARGET; B exclude EX-TARGET | observations of the 8.665 GHz hyperfine line of (3)He(+) in H II regions | agree |  |
| 14 | 1994ApJ...430..870H | Carbon, Nitrogen, Magnesium, Silicon, and Titanium Isotopic Compositions of Sing | A exclude EX-TARGET; B exclude EX-TARGET | Seven hundred and twenty SiC grains from the Murchison CM2 chondrite, ranging in size from 1 to 10 micrometers, were analyzed by ion microprobe mass spectrometr | agree |  |
| 15 | 1994Icar..112..303A | Kupier Prize Lecture: Sources of Solar-System Carbon | A exclude EX-TARGET; B exclude EX-TARGET | We have tried to deconvolve Solar-System carbon into its sources, on the basis of C <SUP>12</SUP>/C <SUP>13</SUP> ratios | agree |  |
| 16 | 1994MNRAS.268..821L | Infrared spectroscopy of Wolf-Rayet galaxies. | A exclude EX-TARGET; B exclude EX-TARGET | the molecular hydrogen emission in NGC 5253 is dominated by a low-density photodissociation region | agree |  |
| 17 | 1994Metic..29Q.512N | Dust from Oxygen-rich Stars | A exclude EX-TARGET; B exclude EX-TARGET | We have previously reported the identification of eight presolar Al- rich oxide grains, out of 2000 measured in an acid residue of the Tieschitz ordinary chondr | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (5)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 18 | 1994A&A...281..451L | A search for SiO, OH, CO and HCN radio emission from silicate-carbon stars. | A include IN; B include IN | only the M supergiant VX Sgr was detected in CO | agree |  |
| 19 | 1994ApJ...422..626H | High-Resolution 6450--24500 Angstrom Spectra of eta Carinae | A include IN; B include IN | excludes the lower ionization required for Fe I, the CO band heads, and the infrared Ca II triplet, which are not detected | agree |  |
| 20 | 1994ApJ...428L..29M | Circular and Linear Polarization of the SiO Masers in VY Canis Majoris | **maser** A exclude EX-MASER; B exclude EX-MASER | The circular and linear polarization parameters of the SiO masers in VY CMa have been measured in the v = 1, J = 2 - 1 (86 GHz) and v = 1, J = 1 - 0 (43 GHz) tr | agree |  |
| 21 | 1994ApJS...92..189B | VLA Positions and Distributions of H 2O Masers Associated with 15 Mira and Semir | **split** **maser** A exclude EX-TARGET; B exclude EX-MASER | Results of VLA observations of 22 GHz H2O masers associated with 15 Mira and semiregular variables are reported. | agree |  |
| 22 | 1994JKAS...27..133L | Time Variation of SiO(v = 1, J = 2-1) Masers of Long Period Variables | **maser** A exclude EX-MASER; B exclude EX-MASER | We have detected a SiO maser line(v = 1, J = 2-1) for 15 stars out of about 80 long period variables | agree |  |
