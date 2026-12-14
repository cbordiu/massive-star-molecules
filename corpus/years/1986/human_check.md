# Human check of screening, 1986

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (2): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1986Ap&SS.121..357L | Nebular Complex in the Region of CASSIOPEIA-OB2 Association - Ring Nebula SH157 | **split** A maybe MAYBE; B exclude EX-TARGET | Nebular Complex in the Region of CASSIOPEIA-OB2 Association - Ring Nebula SH157 | agree |  |
| 2 | 1986JRASC..80..268U | The implications of the composition and physical state of Wolf-Rayet atmospheres | A maybe MAYBE; B maybe MAYBE | The implications of the composition and physical state of Wolf-Rayet atmospheres. | agree |  |

## Excluded by both screeners: random sample of 9 of 9 (seed 1986)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 3 | 1986A&A...154..336G | Interstellar molecular carbon in distant supergiants. | A exclude EX-ISM; B exclude EX-ISM | The results of a search for interstellar C<SUB>2</SUB> lines in the spectrum of southern reddened supergiants are reported. | agree |  |
| 4 | 1986A&AS...63..417W | An atlas of high resolution IUE ultraviolet spectra of 14 Wolf-Rayet stars. | A exclude EX-NOMOL; B exclude EX-NOMOL | an atlas of high resolution (∆λ = 0.1 - 0.2 Å) IUE ultraviolet spectra of 14 galactic Wolf-Rayet stars (9 WN and 5 WC) | agree |  |
| 5 | 1986AJ.....91..808H | The luminosities of M supergiants and the distances to M 101, NGC 2403, and M 81 | A exclude EX-PHOT; B exclude EX-NOMOL | Near-infrared (JHK) photometry of candidate red supergiants in NOC 2403, M81, and M101 plus far-red spectroscopy of a few stars in M101 | agree |  |
| 6 | 1986ARA&A..24.....B | Annual review of astronomy and astrophysics. Volume 24 | A exclude EX-TYPE; B exclude EX-CITED | Annual review of astronomy and astrophysics. Volume 24 | agree |  |
| 7 | 1986ApJ...304..695P | Nucleosynthesis and Evolution of Massive Stars with Mass Loss and Overshooting | A exclude EX-THEORY; B exclude EX-THEORY | The stellar models used in this study include: (1) mass loss formalism for O, Of, and W-R stars | agree |  |
| 8 | 1986KFNT....2...18M | Fast variations in the eclipsing binary V444 Cygni spectra. | A exclude EX-TARGET; B exclude EX-TARGET | The 2 Pi 3/2 (J = 5/2 yields 3/2 + yields - parity) transition of OH was detected in comet Halley at 119.44 microns. | agree |  |
| 9 | 1986MNRAS.219..895C | The velocity structure of the core of the giant HII region NGC 3603. | A exclude EX-NOMOL; B exclude EX-NOMOL | Hα and [N II] line profiles have been obtained along two lines across the core of the giant H II region NGC 3603. | agree |  |
| 10 | 1986MNRAS.220P..33H | CO in the planetary nebulae NGC 2346 and 6720. | A exclude EX-TARGET; B exclude EX-TARGET | We report detection of the CO (2-1) line in the planetary nebulae NGC 2346 and 6720 (the Ring Nebula). | agree |  |
| 11 | 1986PASP...98...33S | Connection between nonradial pulsations and stellar winds in massive stars. II - | A exclude EX-NOMOL; B exclude EX-NOMOL | It appears now that nearly all chemically normal and 'unveiled' stars, and possibly some Wolf-Rayets, exhibit NRP. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (12)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 12 | 1986A&A...159..166G | Time variation of the H2O and SiO masers in late-type stars. | **maser** A exclude EX-MASER; B exclude EX-MASER | The results of six years of monitoring of the 22-GHz H2O maser, and less extensive monitoring of the 43-GHz SiO line | agree |  |
| 13 | 1986A&A...161L..15M | Comments on the hotspots model for the polarization of alpha Orionis. | **split** A maybe MAYBE; B exclude EX-THEORY | cannot account for the observational data on molecular bands polarization in Alpha Ori if the scattering layer is outside the stellar atmosphere | overturn | models and theory |
| 14 | 1986A&A...164..101W | Titanium oxide emission in the spectrum of VY Canis Majoris in December 1983. | A include IN; B include IN | The author reports resolved rotational structure in emission of the γarcmin system of TiO in the λ6185 - 6240 Å region on echelle spectra of VY CMa. | agree |  |
| 15 | 1986AJ.....92..416S | Monitoring observations of selected SIO maser sources at 7mm wavelength : 1977-1 | **maser** A exclude EX-MASER; B exclude EX-MASER | High-spectral-resolution SiO maser observations at 7 mm wavelength were made for 13 circumstellar objects and Ori A | agree |  |
| 16 | 1986ApJ...302L..23L | New OH Observations of the Supergiant IRC +10420 | **maser** A exclude EX-MASER; B exclude EX-MASER | The current intensity of the object's +55 km/s feature in the 1612 and 1665 MHz lines is discussed. | agree |  |
| 17 | 1986ApJ...304..394Z | Carbon Monoxide Emission from Stars in the IRAS and Revised AFGL Catalogs. I. Ma | A include IN; B include IN | Broad lines were detected in 39 objects not previously see in CO emission, including the unusual supergiant VY CMa | agree |  |
| 18 | 1986ApJ...306L..81W | Detection of an OH/IR Star in the Large Magellanic Cloud | **maser** A exclude EX-MASER; B exclude EX-MASER | The results of a search for 1.612-GHz OH maser emission in a group of LMC objects | agree |  |
| 19 | 1986ApJ...310..838A | Physical conditions near red giant and supergiant stars : an interpretation of S | **maser** A exclude EX-MASER; B exclude EX-MASER | VLBI maps of VX Sgr establish that the particle density in the SiO masers is very high | agree |  |
| 20 | 1986MNRAS.220..377H | Interpretation of delta V = 2 carbon monoxide lines in the spectrum of alpha Her | **split** A maybe MAYBE; B exclude EX-PHOT | the star does not have an extended cool envelope | agree | needs full text assessment |
| 21 | 1986MNRAS.220..513C | MERLIN observations of the circumstellar envelope of VX Sagittarius. | **maser** A exclude EX-MASER; B exclude EX-MASER | MERLIN maps of the H2O and OH maser emission from the circumstellar envelope of the supergiant star VX Sagittarius are presented. | agree |  |
| 22 | 1986PAZh...12..361I | An unusual radio flare in the OH maser source VY Canis Majoris | **maser** A exclude EX-MASER; B exclude EX-MASER | the VY CMa source was observed in the 1665-, 1667-MHz principal OH maser emission lines with the RATAN-600 radio telescope | agree |  |
| 23 | 1986PAZh...12..361Y | Unusual burst of OH maser emission in the source VY CMa. | **maser** A exclude EX-MASER; B exclude EX-MASER | Results of observations of the source VY CMa, made from May 1983 to April 1985 with the RATAN-600 radio telescope in the main lines of the OH maser emission 166 | agree |  |

### Excluded by both screeners: sample top-up, 2 more for 11 of 11 (seed 1986)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 24 | 1986ApJ...307..261D | On the Polarization of Alpha Orionis | A exclude EX-THEORY; B exclude EX-THEORY | The transfer of polarized continuum radiation in cool model atmospheres has been treated fully. | agree |  |
| 25 | 1986ApJ...310L..83N | Refractory Grain Processing in Circumstellar Shells: Diagnostic Infrared Signatu | A exclude EX-THEORY; B exclude EX-THEORY | Stochastic heating events might provide sufficient energy to produce hydrated silicates from orginally amorphous grains | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (1)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 26 | 1986ApJ...302..675E | Two Supergiants in the Large Magellanic Cloud with Thick Dust Shells | **split** A maybe MAYBE; B exclude EX-NOMOL | Ground-based observations from 0.6 to 20 microns have identified two luminous, evolved stars surrounded by thick dust shells | overturn | no molecular detections |

### Excluded by both screeners: sample top-up, 1 more for 12 of 12 (seed 1986)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 27 | 1986ApJ...310L..39J | Detection of 12 Micron MG i and OH Lines in Stellar Spectra | A exclude EX-PHOT; B exclude EX-PHOT | The OH equivalent widths are sensitive to the temperature structure of the upper photosphere of Alpha Ori | agree |  |
