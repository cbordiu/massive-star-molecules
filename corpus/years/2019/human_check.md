# Human check of screening, 2019

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (9): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2019A&A...627A.114K | Massive dust clumps in the envelope of the red supergiant VY Canis Majoris | A include IN; B include IN | Gas seen against the resolved continuum emission of clump C produces a molecular spectrum in absorption, in lines of mainly sulfur-bearing species. | agree |  |
| 2 | 2019ApJ...874L..26H | The Unexpected Spectrum of the Innermost Ejecta of the Red Hypergiant VY CMa | A include IN; B include IN | The observations also confirm VO as a circumstellar molecule. | agree |  |
| 3 | 2019ApJ...876..116Q | Hints of the Existence of C-rich Massive Evolved Stars | A include IN; B include IN | we have obtained single-dish line profiles and interferometric maps of the CO J = 1-0 and J = 2-1 emission lines for both objects. | agree |  |
| 4 | 2019ApJ...885...68B | Influence of Wolf-Rayet Stars on Surrounding Star-forming Molecular Clouds | A include IN; B include IN | Analysis of <SUP>13</SUP>CO line data reveals that these W-R stars have developed gas-deficient cavities in addition to molecular shells with expansion velociti | overturn | needs detailed review |
| 5 | 2019Galax...7...79M | The History Goes On: Century Long Study of Romano's Star | A maybe MAYBE; B maybe MAYBE | extensive photometric and spectroscopic observations of the star: the structure and chemical composition of its wind and its evolution over time | overturn | no molecules  |
| 6 | 2019MNRAS.482.1651B | A slowly expanding torus associated with the candidate LBV MGE 042.0787+00.5084 | A include IN; B include IN | We report the first detection of molecular emission associated with this source, tracing a structure with an evident circumstellar distribution. | agree |  |
| 7 | 2019MNRAS.483.3792K | A new outburst of the yellow hypergiant star ρ Cas | **split** A maybe MAYBE; B exclude EX-PHOT | During the outburst, TiO bands appear together with many low excitation metallic atmospheric lines characteristic for a later spectral type. | overturn | spectroscopic monitoring, no mol. |
| 8 | 2019MNRAS.485.2417M | NOEMA maps the CO J = 2 - 1 environment of the red supergiant μ Cep | A include IN; B include IN | We have observed the emission from the CO J = 2 - 1 line from the red supergiant star μ Cep with the NOEMA interferometer. | agree |  |
| 9 | 2019MNRAS.489.2595H | A CO-multilayer outer atmosphere for eight evolved stars revealed with VLTI/AMBE | A include IN; B include IN | including the red supergiant α Scorpii | agree |  |

## Excluded by both screeners: random sample of 10 of 22 (seed 2019)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 10 | 2019A&A...627A.151S | The Wolf-Rayet binaries of the nitrogen sequence in the Large Magellanic Cloud.  | A exclude EX-NOMOL; B exclude EX-NOMOL | Spectroscopy was performed using the Potsdam Wolf-Rayet (PoWR) code and cross-correlation techniques. | agree |  |
| 11 | 2019A&A...629A.117O | Stellar population astrophysics (SPA) with the TNG. GIANO-B spectroscopy of red  | A exclude EX-PHOT; B exclude EX-PHOT | we were able to measure several hundreds of atomic and molecular lines that are suitable for chemical abundance determinations | agree |  |
| 12 | 2019A&A...631A..48V | Pulsations, eruptions, and evolution of four yellow hypergiants | A exclude EX-NOMOL; B exclude EX-NOMOL | We tackled multi-colour and visual photometric data sets, looked for photometric indications betraying eruptions or enhanced mass-loss episodes | agree |  |
| 13 | 2019ApJ...872..103G | Background Infrared Sources for Studying the Galactic Center’s Interstellar Gas | A exclude EX-ISM; B exclude EX-ISM | suitable for near- and mid-infrared absorption spectroscopy of the Galactic center’s interstellar gas | agree |  |
| 14 | 2019ApJ...887....4D | Carnegie Supernova Project-II: Near-infrared Spectroscopic Diversity of Type II  | A exclude EX-TARGET; B exclude EX-TARGET | We present 81 near-infrared (NIR) spectra of 30 Type II supernovae (SNe II) from the Carnegie Supernova Project-II (CSP-II) | agree |  |
| 15 | 2019M&PS...54.1647K | Refractory inclusions in carbonaceous chondrites: Records of early solar system  | A exclude EX-TARGET; B exclude EX-TARGET | Refractory inclusions in carbonaceous chondrites: Records of early solar system processes | agree |  |
| 16 | 2019MNRAS.482.3803P | Optical spectroscopy of star-forming regions in dwarf Wolf-Rayet galaxies | A exclude EX-TARGET; B exclude EX-TARGET | We present here spatially resolved optical spectroscopic observations of four nearby dwarf Wolf-Rayet (WR) galaxies. | agree |  |
| 17 | 2019MNRAS.483..887D | The surface abundances of red supergiants at core collapse | A exclude EX-THEORY; B exclude EX-THEORY | Using existing and new evolutionary calculations for red supergiants (RSGs), we show that the predictions for the terminal surface [C/N] ratio is correlated wit | agree |  |
| 18 | 2019MNRAS.489.4497Y | Chemical evolution of HC<SUB>3</SUB>N in dense molecular clouds | A exclude EX-TARGET; B exclude EX-TARGET | We investigated the chemical evolution of HC<SUB>3</SUB>N in six dense molecular clouds | agree |  |
| 19 | 2019NatAs...3..434F | A hybrid envelope-stripping mechanism for massive stars from supernova nebular s | A exclude EX-TARGET; B exclude EX-TARGET | an analysis of late-time nebular spectra of SESNe is presented | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (1)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 20 | 2019MNRAS.490.1570B | The peculiar chemistry of the inner ejecta of Eta Carina | A include IN; B include IN | We investigated continuum and molecular line emission of four species (CO, HCN, H<SUP>13</SUP>CN, and HCO<SUP>+</SUP>) at 0.8 mm in the inner region around η Ca | agree |  |
