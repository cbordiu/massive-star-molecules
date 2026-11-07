# Human check of screening, 1980

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (1): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 1980AcASn..21..211Z | An investigation of the maser radiation from NML Cyg at OH 1612 MHz. | **maser** A maybe MAYBE; B exclude EX-MASER | It is concluded that the SiO nonmaser radiation is a good indicator of the radial velocity and of the airflow velocity field of the circumstellar envelope | agree |  |

## Excluded by both screeners: random sample of 7 of 7 (seed 1980)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 2 | 1980A&A....87L...7S | On the structure and composition of the Wolf-Rayet atmospheres . | A exclude EX-NOMOL; B exclude EX-THEORY | It is further suggested that the extended envelope in a Wolf-Rayet star is a sort of stellar corona with two regions of maximum electron temperature | agree |  |
| 3 | 1980A&A....88..230V | On the binary frequency distribution and evolution of Wolf-Rayet stars . | A exclude EX-NOMOL; B exclude EX-NOMOL | observations of absorption lines indicating the probable presence of OB companions to less than 40% of the galactic and LMC WR stars | agree |  |
| 4 | 1980A&A....90L..17M | The numbers of red supergiants and WR stars in galaxies : an extremely sensitive | A exclude EX-NOMOL; B exclude EX-TARGET | the ratio N<SUB>R</SUB>/N<SUB>WR</SUB> of the numbers of red supergiants to the number of WR stars varies very strongly with galactocentric distance | agree |  |
| 5 | 1980A&A....92..101M | The most massive stars in the Galaxy and the LMC - Quasi-homogeneous evolution,  | A exclude EX-THEORY; B exclude EX-THEORY | Numerical models are used to study the evolution of massive stars in the range 15-240 solar masses | agree |  |
| 6 | 1980Ap&SS..67...61C | Type-I and Type-II Supernovae and the Neutrino Mechanism of Thermonuclear Explos | A exclude EX-THEORY; B exclude EX-TARGET | Type-I and Type-II Supernovae and the Neutrino Mechanism of Thermonuclear Explosion of Degenerate Carbon / Oxygen Stellar Cores | agree |  |
| 7 | 1980EnTR.....Q...1. | The evolution of massive stars and the origin of the elements | A exclude EX-THEORY; B exclude EX-THEORY | Models of 15 and 25 solar masses are examined with regard to pre-supernova evolution and structure, core collapse, and shock-wave formation. | agree |  |
| 8 | 1980MNRAS.193..333L | Spectra of red supergiant variables in the SMC. | A exclude EX-PHOT; B exclude EX-PHOT | Spectra of eight bright red variables in the SMC show that five are M stars, one shows no strong molecular bands, and two are carbon stars. | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (5)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 9 | 1980AJ.....85....9A | First observations with the Effelsberg radio telescope at 7mm wavelength. I - Te | A maybe MAYBE; B include IN | Spectra of J 1 0 transitions of SiO from the supergiant VX Sgr are presented to illustrate the capabilities of the telescope. | agree |  |
| 10 | 1980AJ.....85..724M | A study of broad-line OH emission sources : OH 231.8+4.2, VY CMa and M1-92. | **maser** A exclude EX-MASER; B include IN | A study of broad-line OH emission sources : OH 231.8+4.2, VY CMa and M1-92. | agree |  |
| 11 | 1980ApJ...240L.159M | Infrared observations of circumstellar ammonio in OH/IR supergiants. | A include IN; B include IN | Ammonia has been detected in the circumstellar envelopes of VY Canis Majoris, VX Sagittarii, and IRC +10420 | agree |  |
| 12 | 1980ApJ...242L..25K | Detection of CO emission at 1.3 millimeters from the Betelgeuse circumstellar sh | A include IN; B include IN | Detection of CO emission at 1.3 millimeters from the Betelgeuse circumstellar shell. | agree |  |
| 13 | 1980PASP...92..183W | Additional radial velocities of maser stars and related M supergiants. | A maybe MAYBE; B maybe MAYBE | radial velocities of the K I resonance lines on 4 A/mm spectrograms strengthen the correlation between the circumstellar absorption lines and the violet edge of | overturn | no molecular detections |
