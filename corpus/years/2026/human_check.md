# Human check of screening, 2026

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (11): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2026A&A...706A.309C | New constraints on the binary system HD 327083 and its gaseous and dusty environ | A include IN; B include IN | It is surrounded by warm CO and SiO molecular rings, which are enclosed by an elliptical dust structure. | agree |  |
| 2 | 2026A&A...707A.253A | X-Shooting ULLYSES: Massive stars at low metallicity: XIV. Properties of SMC lat | **split** A exclude EX-NOMOL; B maybe MAYBE | Spectroscopic modelling of UV and optical data from ULLYSES and XShootU was performed using the radiative transfer code CMFGEN. | overturn | no molecular detections |
| 3 | 2026A&A...709A..83K | Spatial and spectral constraints on resolved mass loss of the massive post-red s | **split** A include IN; B exclude EX-NOMOL | lacking the pronounced CO absorption seen in IRC+10420 | agree | needs full text assessment |
| 4 | 2026A&A...711A.259J | VLTI-GRAVITY measurements of cool evolved stars: II. Pulsation properties and ma | A include IN; B include IN | We determined the angular diameter as a function of time for the continuum (photosphere) and selected atomic and molecular bands, i.e., lines of Ti I and Sc I a | agree |  |
| 5 | 2026AJ....172..130N | Overview of the SDSS-V Magellanic Genesis Survey | **split** A exclude EX-TARGET; B maybe MAYBE | The survey further includes APOGEE and BOSS observations of ∼300 evolved massive stars | overturn | no molecular detections |
| 6 | 2026ApJ...999L..25D | Fading into Darkness: A Weak Mass Ejection and Low-efficiency Fallback Accompany | **split** A include IN; B exclude EX-TARGET | strong blueshifted absorption from molecular gas (CO, CO<SUB>2</SUB>, H<SUB>2</SUB>O, SO<SUB>2</SUB>) and deep silicate dust features | agree | needs full text assessment |
| 7 | 2026ApJ..1000L..49A | High-resolution Near-Infrared Spectroscopy of the B[e] Supergiant LHA 115-S 18:  | A include IN; B include IN | we report the first detection of hot water vapor emission in a B[e] supergiant | agree |  |
| 8 | 2026ApJ..1002...80H | HST-STIS Spectra of Antares (α Scorpii: M1.5 Iab)—Type II Supernova Progenitor a | A include IN; B include IN | The Antares FUV STIS spectra reveal CO electronic Fourth-Positive absorption bands formed exterior to the chromosphere. | agree |  |
| 9 | 2026ApJ..1005L..34B | Discovery of Sulfur Oxides in the Ejecta of a B[e] Supergiant | A include IN; B include IN | we report the detection of chemically rich molecular gas surrounding the B[e] supergiant HD 87643, using Atacama Large Millimeter/submillimeter Array observatio | agree |  |
| 10 | 2026MNRAS.546ag012V | A phoenix rises from the ashes: WOH G64 is still a red supergiant, for now | A include IN; B include IN | Molecular absorption bands from TiO are seen at all times. | agree |  |
| 11 | 2026NatAs..10..290S | Discovery of a transitional type of evolved massive star with a hard ionizing fl | A maybe MAYBE; B maybe MAYBE | Discovery of a transitional type of evolved massive star with a hard ionizing flux | agree | needs full text assessment |

## Excluded by both screeners: random sample of 10 of 43 (seed 2026)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 12 | 2026A&A...707A.390L | Formation of black holes from He stars | A exclude EX-THEORY; B exclude EX-THEORY | In this work, we investigate the evolution of He stars with initial masses from 5 M<SUB>⊙</SUB> to 65 M<SUB>⊙</SUB>, focusing on the presupernova (pre-SN) core  | agree |  |
| 13 | 2026A&A...708A..98B | The OWN Survey. A high-resolution spectroscopic survey of southern Galactic O an | A exclude EX-NOMOL; B exclude EX-NOMOL | High-resolution optical spectra of 212 massive stars were obtained during the ∼20 years of the OWN project, and each target was observed at least three times. | agree |  |
| 14 | 2026A&A...711A.206O | Physical characterization of the local system NGC 1313: A flattening in its chem | A exclude EX-TARGET; B exclude EX-TARGET | We investigated the local interacting system NGC 1313 by analyzing its main physical and kinematical properties | agree |  |
| 15 | 2026ApJ...999L..14T | Upper Limit on HF(1─0) Absorption in a Dusty Star-forming Galaxy at z = 6: Const | A exclude EX-TARGET; B exclude EX-TARGET | we conducted Atacama Large Millimeter/submillimeter Array Band 5 spectroscopy of the HF(1─0) absorption line toward a dusty star-forming galaxy at z = 6.024 | agree |  |
| 16 | 2026ApJ..1007..125O | Constraints on the Metallicity-dependent Explodability of Massive Stars from Gal | A exclude EX-THEORY; B exclude EX-TARGET | we implement recently proposed metallicity-dependent explodability prescriptions into a GCE framework | agree |  |
| 17 | 2026ApJ..1009..237C | On the Importance of the Intergalactic and Circumgalactic Medium Enrichment in D | A exclude EX-TARGET; B exclude EX-TARGET | We develop a chemical-evolution model that incorporates (1) enrichment of the IGM/CGM by multiple sources and (2) the observed SFHs of high-redshift galaxies. | agree |  |
| 18 | 2026ApJS..284...14L | Physics-guided Deep Learning for the Classification of Wolf─Rayet Stars in DESI | A exclude EX-NOMOL; B exclude EX-NOMOL | we conduct a systematic search for W-R stars | agree |  |
| 19 | 2026BSRSL..95...24G | A Detailed Spectroscopic Study of the WN6ha + O5 Colliding-wind Binary WR 25 | A exclude EX-NOMOL; B exclude EX-NOMOL | We acquired new high-resolution spectra of this extremely interesting object. | agree |  |
| 20 | 2026MNRAS.546f2139W | WEAVE imaging spectroscopy of NGC 6720: an iron bar in the Ring | A exclude EX-TARGET; B exclude EX-TARGET | the planetary nebula NGC 6720, the Ring Nebula | agree |  |
| 21 | 2026MNRAS.550g1077B | JWST spectroscopy of SN 2010da/NGC 300 ULX-1: a surviving star hidden by dust | A exclude EX-TARGET; B exclude EX-TARGET | we suggest the donor star may be an AGB star that has survived and is now heavily enshrouded | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (2)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 22 | 2026A&A...714A.203D | ALMA high-resolution observations of Betelgeuse: Persistent structure spanning t | A include IN; B include IN | continuum emission and lines of SiO and CO and their isotopomers were observed at 0.6--1.4 mm | agree |  |
| 23 | 2026ApJ..1010..128A | The Hot, Continuum-compact State of the Yellow Hypergiant V509 Cassiopeiae: CHAR | A include IN; B include IN | The CO first-overtone channels give a weighted mean CO-to-continuum diameter ratio of 1.011 ± 0.004, below the adopted 3σ detection criterion. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (2)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 24 | 2026ApJ..1012..188T | SiO Maser Line-width Diagnostics of Asymptotic Giant Branch Stars and Red Superg | **maser** A exclude EX-MASER; B exclude EX-MASER | We compiled 2956 detected SiO maser spectra for 1551 objects and constructed reference samples of 1068 O-rich AGB stars and 36 RSGs. | agree |  |
| 25 | 2026ApJ..1012..203R | Aluminum Chemistry in the Envelope of VY Canis Majoris: An ALMA Perspective | A include IN; B include IN | have been imaged at 1.2 mm in the envelope of hypergiant star VY Canis Majoris (VY CMa) using the Atacama Large Millimeter Array (ALMA) | agree |  |
