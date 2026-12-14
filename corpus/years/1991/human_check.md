# Human check of screening, 1991

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (2): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1991A&A...252..590P | Evidence of an interacting stellar wind and possible high energy emissionin the  | **split** A exclude EX-NOMOL; B maybe MAYBE | Optical spectroscopy and imaging of the cluster support this hypothesis. | overturn | no molecular detections |
| 2 | 1991A&AS...91..273N | Chemical composition of Wolf-Rayet stars. I. Line intensities in 7 galactic WR s | **split** A exclude EX-NOMOL; B maybe MAYBE | Equivalent widths and FWHM of almost all lines in the optical region are measured | overturn | no molecular detections |

## Excluded by both screeners: random sample of 16 of 16 (seed 1991)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 3 | 1991A&A...242...93M | The relative numbers of Wolf-Rayet stars in galaxies with active with active sta | A exclude EX-THEORY; B exclude EX-TARGET | Evolutionary models of massive stars at metallicities z = 0.002, 0.005, 0.020 and 0.040 are used to derive the minimum mass for WR star formation | agree |  |
| 4 | 1991A&A...243L...9Z | IRAS 07027-7934 : the link between OH/IR stars and carbon-rich planetary nebulae | A exclude EX-TARGET; B exclude EX-TARGET | IRAS 07027 - 7934, a young planetary nebula with a (WC11) central star | agree |  |
| 5 | 1991A&A...245..548B | Evolution of massive stars with variable initial compositions | A exclude EX-THEORY; B exclude EX-THEORY | Evolutionary models are presented for stars of masses M = 10, 12, 15, 20 and 30 solar masses with Z = 0.001, 0.0001 and 10 to the -6th. | agree |  |
| 6 | 1991A&A...248..531L | Wolf-Rayet stars of type WN/WC and mixing processes during core helium burning o | A exclude EX-THEORY; B exclude EX-THEORY | Numerical models including the effect of slow-down or prevention of convective mixing due to molecular weight gradients are presented | agree |  |
| 7 | 1991A&A...252..669L | Evolution of massive stars in the Large Magellanic Cloud : models with semiconve | A exclude EX-THEORY; B exclude EX-THEORY | We have computed two grids of models for the mass range 7M_sun_&lt;= M_ZAMS&lt;= 32M_sun_ and with a metallicity of Z = 0.005 | agree |  |
| 8 | 1991AJ....101.1663W | OB Associations in the Inner Two Kiloparsecs of M33 | A exclude EX-TARGET; B exclude EX-TARGET | UBV CCD photometry for the inner 7X10^arcmin^ of the Local Group spiral galaxy M33 is used to identify the OB associations and to study their properties. | agree |  |
| 9 | 1991Ap&SS.176....9G | Planetary Nebula with a Peculiar Spectrum in the Ultraviolet - CN:3-1 | A exclude EX-TARGET; B exclude EX-TARGET | Planetary Nebula with a Peculiar Spectrum in the Ultraviolet - CN:3-1 | agree |  |
| 10 | 1991ApJ...366..198A | On the O/Fe versus Fe/H Relationship and the Progenitors of Type I Supernovae | A exclude EX-THEORY; B exclude EX-TARGET | The new observational O/Fe versus Fe/H abundance relationship for halo stars is studied in terms of several models of chemical evolution for the solar neighborh | agree |  |
| 11 | 1991ApJ...371..621F | New Clues to the Cassiopeia A Supernova Progenitor | A exclude EX-NOMOL; B exclude EX-TARGET | Optical spectra of filaments in Cas A's northeastern ejecta jet reveal one knot which exhibits the H-alpha and forbidden N II emissions | agree |  |
| 12 | 1991ApJ...372...67E | The Molecular Interstellar Medium and the Near-Infrared Continuum of the Barred  | A exclude EX-TARGET; B exclude EX-TARGET | We report measurements of isotopic CO line emission and J, H, K near- infrared continuum emission of the barred spiral NGC 6764. | agree |  |
| 13 | 1991ApJ...374..516T | Infrared Fluorescence of H 2 in NGC 6240: A Starburst Origin for the H 2 Luminos | A exclude EX-TARGET; B exclude EX-TARGET | The highly luminous galaxy-merger system NGC 6240 exhibits strong emission lines of vibrationally excited molecular hydrogen in the near-infrared. | agree |  |
| 14 | 1991ApJ...379..596B | IUE Observations of NGC 1068: The Extremely Luminous Starburst Knots | A exclude EX-TARGET; B exclude EX-TARGET | We present a complete study of the UV characteristics of the starburst knots in the inner 3 kpc region of NGC 1068 mapped by the International Ultraviolet Explo | agree |  |
| 15 | 1991ApJ...380..167B | High-Mass Stars with Degenerate Neutron Cores | A exclude EX-THEORY; B exclude EX-THEORY | Two related models of rp burning (rapid, direct addition of protons onto nuclei) in such a star are constructed. | agree |  |
| 16 | 1991IrAJ...20...60R | The Chemical Composition of the Magellanic Clouds from Stellar Studies | A exclude EX-TARGET; B exclude EX-NOMOL | Results obtained from stellar studies of the chemical composition in the Magellanic Clouds are discussed. | agree |  |
| 17 | 1991QJRAS..32..217M | Massive stars in galaxies. | A exclude EX-CITED; B exclude EX-CITED | Recent observational evidence regarding the evolution of massive stars is reviewed in terms of its implications on understanding the stellar sequence. | agree |  |
| 18 | 1991RMxAA..22..197G | The nuclear ring of the barred galaxy NGC 1326. | A exclude EX-TARGET; B exclude EX-TARGET | The nuclear ring of the barred galaxy NGC 1326. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (3)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 19 | 1991A&A...249..465L | S Persei : optical and water maser variability - 1984 to 1990. | **maser** A exclude EX-MASER; B exclude EX-MASER | The dozen H2O maser features show complex variations in intensity with many of the features varying independently of one another. | agree |  |
| 20 | 1991ApJ...377..647M | 321 GHz Submillimeter Water Masers around Evolved Stars | **maser** A exclude EX-MASER; B exclude EX-MASER | Maser action is almost certainly involved in all the cases | agree |  |
| 21 | 1991JRASC..85..191F | Detection of a new submillimetre water maser transition toward the supergiant VY | **maser** A exclude EX-MASER; B exclude EX-MASER | Detection of a new submillimetre water maser transition toward the supergiant VY CMa. | agree |  |

### Excluded by both screeners: sample top-up, 1 more for 17 of 17 (seed 1991)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 22 | 1991ApJ...382..606R | The Temperature of the Circumstellar Envelope of Alpha Orionis | A exclude EX-THEORY; B exclude EX-THEORY | The processes that heat and cool the circumstellar envelope of Alpha Ori are analyzed and the temperature calculated as a function of distance from the star. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Excluded by both screeners: sample top-up, 3 more for 20 of 20 (seed 1991)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 23 | 1991AnPh...16..497P | Visible and infrared interferometry before and with the VLT | A exclude EX-TARGET; B exclude EX-TARGET | late type evolved stars like mira variables, protoplanetary nebulae and the supernova SN 1987a | agree |  |
| 24 | 1991ApJ...371..607S | The Interstellar C-H Stretching Band near 3.4 Microns: Constraints on the Compos | A exclude EX-ISM; B exclude EX-PHOT | The composition and history of dust in the diffuse ISM was studied using 3600-2700/cm absorption spectra of objects which have widely varying amounts of visual  | agree |  |
| 25 | 1991ApJ...382..143R | Cocoon Stars in the Large Magellanic Cloud | A exclude EX-NOMOL; B exclude EX-NOMOL | We present near-infrared (JHK) photometry of 13 of the 29 IRAS sources toward the northern LMC | agree |  |
