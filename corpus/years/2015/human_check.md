# Human check of screening, 2015

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (9): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2015A&A...573L...1O | ALMA observations of anisotropic dust mass loss in the inner circumstellar envir | A maybe MAYBE; B include IN | Interestingly, not a single molecule in the ALMA data has emission close to the peak of this massive dust clump. | agree |  |
| 2 | 2015A&A...574A.139W | Investigating the nature of the Fried Egg nebula. CO mm-line and optical spectro | A include IN; B include IN | The CO J = 2-1 and J = 3-2 emission arises from a region within 20″ of the star and is clearly associated with the circumstellar material. | agree |  |
| 3 | 2015A&A...575A..50A | What causes the large extensions of red supergiant atmospheres?. Comparisons of  | A include IN; B include IN | the PHOENIX model visibilities do not predict the large observed extensions of molecular layers, most remarkably in the CO bands | agree |  |
| 4 | 2015A&A...583A..98V | An early detection of blue luminescence by neutral PAHs in the direction of the  | A include IN; B include IN | we suggest that this might have been caused by blue luminescence (BL), an emission feature of neutral polycyclic aromatic hydrocarbon molecules (PAHs) | agree |  |
| 5 | 2015AJ....149...13M | Evidence of the Evolved Nature of the B[e] Star MWC 137 | A include IN; B include IN | we modeled the CO molecular bands using high-resolution K-band spectra | agree |  |
| 6 | 2015ApJ...800L..20K | Discovery of SiO Band Emission from Galactic B[e] Supergiants | A include IN; B include IN | We clearly detect emission from the SiO first-overtone bands in CPD-52 9243 and indications for faint emission in HD 62623, HD 327083, and CPD-57 2874. | agree |  |
| 7 | 2015AstL...41..501U | Spectroscopic studies of yellow supergiants in the open cluster NGC 129 | A maybe MAYBE; B maybe MAYBE | Spectroscopic studies of yellow supergiants in the open cluster NGC 129 | overturn | no molecular detections |
| 8 | 2015AstL...41..660U | Spectroscopic studies of four southern-hemisphere G-K supergiants: HD 192876 (α< | A maybe MAYBE; B maybe MAYBE | Spectroscopic studies of four southern-hemisphere G-K supergiants | agree | needs full text check |
| 9 | 2015MNRAS.450.3458C | The infrared and molecular environment surrounding the Wolf-Rayet star WR 130 | A include IN; B include IN | We use <SUP>12</SUP>CO J=1-0 data from the Five College Radio Astronomy Observatory survey as tracer of the molecular gas | agree |  |

## Excluded by both screeners: random sample of 10 of 33 (seed 2015)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 10 | 2015A&A...575A..87F | Deuteration and evolution in the massive star formation process. The role of sur | A exclude EX-TARGET; B exclude EX-TARGET | Deuteration and evolution in the massive star formation process. The role of surface chemistry | agree |  |
| 11 | 2015A&A...580A..50L | A new nonlocal thermodynamical equilibrium radiative transfer method for cool st | A exclude EX-THEORY; B exclude EX-THEORY | Our objective is to develop a new method, which aims to circumvent these problems, using nonstationary numerical techniques and taking advantage of parallel com | agree |  |
| 12 | 2015ApJ...806...21D | Red Supergiants as Cosmic Abundance Probes: The Magellanic Clouds | A exclude EX-PHOT; B exclude EX-NOMOL | We have developed a technique whereby metallicities of RSGs may be extracted from a narrow spectral window around 1 μm from only moderate resolution data. | agree |  |
| 13 | 2015MNRAS.446..842D | Origins of massive field stars in the Galactic Centre: a spectroscopic study | A exclude EX-NOMOL; B exclude EX-ISM | We present a spectroscopic study of eight such stars, based on new Gemini Near-Infrared Spectrograph (GNIRS) and Near-IR Integral Field Spectrograph (NIFS) near | agree |  |
| 14 | 2015MNRAS.447.3909R | A Spitzer/IRAC characterization of Galactic AGB and RSG stars | A exclude EX-TARGET; B exclude EX-PHOT | 55 dusty long-period variables (48 asymptotic giant branch, AGB, and 6 red supergiant stars) | overturn | might need full text check |
| 15 | 2015MNRAS.452.1764R | A consistent spectral model of WR 136 and its associated bubble NGC 6888 | A exclude EX-NOMOL; B exclude EX-NOMOL | Thus, the star and the nebula are largely N- and C-enriched and O-depleted. | agree |  |
| 16 | 2015PASJ...67...90T | The Central Molecular Zone in H<SUP>13</SUP>CO<SUP>+</SUP> and thermal SiO emiss | A exclude EX-TARGET; B exclude EX-TARGET | Central Molecular Zone (CMZ) in H<SUP>13</SUP>CO<SUP>+</SUP> and thermal SiO emission lines | agree |  |
| 17 | 2015PASJ...67..116P | Constraints on the minor merging and star formation history of the Wolf-Rayet ga | A exclude EX-TARGET; B exclude EX-TARGET | Constraints on the minor merging and star formation history of the Wolf-Rayet galaxy NGC 5430 through observations | agree |  |
| 18 | 2015PKAS...30..145K | Near-Infrared Spectroscopy of Young Galactic Supernova Remnants | A exclude EX-TARGET; B exclude EX-TARGET | Young Galactic supernova remnants (SNRs) are where we can observe closely the supernova (SN) ejecta and its interaction with circumstellar/interstellar medium. | agree |  |
| 19 | 2015PKAS...30..159D | Physical and Chemical Properties of Planetary Nebulae with WR-type Nuclei | A exclude EX-TARGET; B exclude EX-TARGET | optical spectroscopic measurements of emission lines for a sample of Galactic planetary nebulae with Wolf-Rayet (WR) stars | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (2)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 20 | 2015PASJ...67...35A | The Very precise Echelle SpectroPolarimeter on the Araki telescope (VESPolA) | A include IN; B include IN | We observed polarization profiles across the Hα and He lines, as well as the TiO absorption bands, which indicate a complex spatial distribution and velocity fi | agree |  |
| 21 | 2015PASJ...67...95N | Methanol observation of IRAS 19312+1950: A possible new type of class I methanol | **split** A maybe MAYBE; B exclude EX-TARGET | detected six lines including four thermal lines and two class I maser lines | agree | needs full text assessment |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (1)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 22 | 2015A&A...580A..36D | ALMA observations of TiO<SUB>2</SUB> around VY Canis Majoris | A include IN; B include IN | We detect 15 transitions of TiO<SUB>2</SUB>, and spatially resolve the emission for the first time. | agree |  |
