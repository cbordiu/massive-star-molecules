# Human check of screening, 2011

Screeners: A = claude-sonnet-5-5, B = gpt-6.1-sol, deciding independently (docs/protocol.md, v5).

Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.
Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).

## Passed by either screener (8): confirm each

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 1 | 2011A&A...525A..56R | Observational evidence for the shrinking of bright maser spots | **maser** A exclude EX-MASER; B exclude EX-MASER | Highly sensitive radio interferometry images made using MERLIN spatially and spectrally resolve water maser clouds around evolved stars. | agree |  |
| 2 | 2011A&A...529A.163O | Imaging the dynamical atmosphere of the red supergiant Betelgeuse in the CO firs | A include IN; B include IN | We reconstructed for the first time one-dimensional images in the individual CO first overtone lines. | agree |  |
| 3 | 2011A&A...530A.151C | A 10-h period revealed in optical spectra of the highly variable WN8 Wolf-Rayet  | **split** A exclude EX-NOMOL; B maybe MAYBE | In June-August 2003 we obtained a series of high signal-to-noise, mid-resolution spectra from several sites in the λλ 4000-6940 Å domain. | overturn | no molecular detections |
| 4 | 2011A&A...531A.117K | The close circumstellar environment of Betelgeuse. II. Diffraction-limited spect | **split** A exclude EX-NOMOL; B maybe MAYBE | Our images show a bright, extended and complex circumstellar envelope at all wavelengths. | overturn | no molecular detections |
| 5 | 2011A&A...533A..25I | VLT/X-shooter observations of the low-metallicity blue compact dwarf galaxy PHL  | **split** A exclude EX-ISM; B maybe MAYBE | For the LBV star in PHL 293B we find broad emission with P Cygni profiles in several Balmer hydrogen emission lines | overturn | ISM material, not directly related to LBV star |
| 6 | 2011AJ....142..191G | Wind Structure and Luminosity Variations in the Wolf-Rayet/Luminous Blue Variabl | **split** A exclude EX-NOMOL; B maybe MAYBE | In this paper we analyze a collection of UV and optical spectra obtained between 1979 and 2009 | overturn | no molecular detections |
| 7 | 2011BSRSL..80..440W | Gone with the wind: Nebulae around LBVs | A maybe MAYBE; B maybe MAYBE | Deep images and echelle spectra of this nebula show it to be much larger in size as known so far | overturn | no molecular detections |
| 8 | 2011MNRAS.415.2844C | A multifrequency study of the active star-forming complex NGC 6357 - I. Interste | A maybe MAYBE; B maybe MAYBE | The action of the WR star HD 157504 on the surrounding gas was also investigated. | agree | needs full text check |

## Excluded by both screeners: random sample of 21 of 21 (seed 2011)

`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here means the prompt or criteria are fixed and the year is re-screened.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 9 | 2011A&A...530L..14B | The VLT-FLAMES Tarantula Survey. III. A very massive star in apparent isolation  | A exclude EX-NOMOL; B exclude EX-NOMOL | we model optical spectra from the VLT-FLAMES Tarantula Survey with the non-LTE stellar atmosphere code cmfgen | agree |  |
| 10 | 2011A&A...531A..28C | A VLT/FLAMES survey for massive binaries in Westerlund 1. III. The WC9d binary W | A exclude EX-NOMOL; B exclude EX-NOMOL | The presence of a near-IR excess characteristic of hot (~1300 K) dust at every epoch | agree |  |
| 11 | 2011A&A...532A..54S | The mass-loss return from evolved stars to the Large Magellanic Cloud. V. The GR | A exclude EX-TARGET; B exclude EX-TARGET | In this paper we present the carbon-rich AGB model grid and compare our results with photometry and spectra of Large Magellanic Cloud (LMC) carbon stars | agree |  |
| 12 | 2011A&A...532A.141P | Integral field spectroscopy of nitrogen overabundant blue compact dwarf galaxies | A exclude EX-TARGET; B exclude EX-TARGET | Integral field spectroscopy of nitrogen overabundant blue compact dwarf galaxies | agree |  |
| 13 | 2011A&A...533A...9M | The two components of the evolved massive binary LZ Cephei. Testing the effects  | A exclude EX-NOMOL; B exclude EX-NOMOL | We analyzed a set of high-resolution, high signal-to-noise ratio optical spectra obtained over the orbital period of the system to perform a spectroscopic disen | agree |  |
| 14 | 2011A&A...535A..22C | Radiative hydrodynamics simulations of red supergiant stars. IV. Gray versus non | A exclude EX-THEORY; B exclude EX-THEORY | We present a new generation of red supergiant simulations with a more sophisticated opacity treatment performed with 3D radiative-hydrodynamics code CO5BOLD. | agree |  |
| 15 | 2011A&A...535A.125K | Millimeter interferometric observations of FU Orionis-type objects in Cygnus | A exclude EX-TARGET; B exclude EX-TARGET | FU Orionis-type objects (FUors) are low-mass young eruptive stars | agree |  |
| 16 | 2011AJ....142...43S | Extended Narrow-line Emission in the Bright Seyfert 1.5 Galaxy HE 2211-3903 | A exclude EX-TARGET; B exclude EX-TARGET | Extended Narrow-line Emission in the Bright Seyfert 1.5 Galaxy HE 2211-3903 | agree |  |
| 17 | 2011AJ....142...54C | The Dust Properties of Two Hot R Coronae Borealis Stars and a Wolf-Rayet Central | A exclude EX-TARGET; B exclude EX-TARGET | two hot R Coronae Borealis (RCB) stars, one in the Galaxy, V348 Sgr, and one lying in the Large Magellanic Cloud, HV 2671 | agree |  |
| 18 | 2011ApJ...728...93S | The Mass-loss Return from Evolved Stars to the Large Magellanic Cloud. IV. Const | A exclude EX-THEORY; B exclude EX-THEORY | we have constructed a grid of models of spherically symmetric dust shells around stars with constant mass-loss rates using 2Dust | agree |  |
| 19 | 2011ApJ...732....6K | IRAS 15099-5856: Remarkable Mid-infrared Source with Prominent Crystalline Silic | A exclude EX-ISM; B exclude EX-TARGET | Molecular line observations reveal two molecular clouds around the source, but no associated dense molecular cores. | agree |  |
| 20 | 2011ApJ...733L..31M | Heterogeneous Distribution of <SUP>26</SUP>Al at the Birth of the Solar System | A exclude EX-TARGET; B exclude EX-TARGET | Here we show that micron-sized corundum condensates from <SUP>16</SUP>O-rich (∆<SUP>17</SUP>O ~ -25‰) gas of solar composition recorded heterogeneous distributi | agree |  |
| 21 | 2011ApJ...735...39U | Blue Luminous Stars in Nearby Galaxies—UIT 005: A Possible Link to the Luminous  | A exclude EX-NOMOL; B exclude EX-NOMOL | The results of our quantitative spectral analysis indicate that the star is a very luminous (log L/L <SUB>sun</SUB> ~ 5.9 dex) and massive (M ~ 50 M <SUB>sun</S | agree |  |
| 22 | 2011ApJ...739L..11U | Expanded Very Large Array Observations of the Nebula Around G79.29+0.46 | A exclude EX-NOMOL; B exclude EX-CITED | the brighter filaments in the southwest region appear to frame the shocked southwestern clump reported from CO observations | agree |  |
| 23 | 2011BSRSL..80..714P | Observational approach to the chemical evolution of high-mass binaries | A exclude EX-TARGET; B exclude EX-NOMOL | we have performed detailed abundance studies for 14 stars in eight eclipsing binary systems | agree |  |
| 24 | 2011MNRAS.411.1245R | The halo and rings of the planetary nebula NGC 40 in the mid-infrared | A exclude EX-TARGET; B exclude EX-TARGET | The halo and rings of the planetary nebula NGC 40 in the mid-infrared | agree |  |
| 25 | 2011MNRAS.411.2076L | The ionized gas at the centre of IC 10: a possible localized chemical pollution  | A exclude EX-NOMOL; B exclude EX-TARGET | analysed the extinction, physical conditions, nature of the ionization and chemical abundances of the ionized gas | agree |  |
| 26 | 2011MNRAS.412L..78Y | A progenitor for the extremely luminous Type Ic supernova 2007bi | A exclude EX-THEORY; B exclude EX-TARGET | We investigate the evolution of very massive stars with main-sequence mass M<SUB>MS</SUB>= 100-500 M<SUB>☉</SUB> and Z<SUB>0</SUB>= 0.004 | agree |  |
| 27 | 2011MNRAS.414.1667G | Carbon chemistry in Galactic bulge planetary nebulae | A exclude EX-TARGET; B exclude EX-TARGET | Galactic bulge planetary nebulae show evidence of mixed chemistry with emission from both silicate dust and polycyclic aromatic hydrocarbons (PAHs). | agree |  |
| 28 | 2011MNRAS.416.1456O | Early magnetic B-type stars: X-ray emission and wind properties | A exclude EX-TARGET; B exclude EX-TARGET | We present a comprehensive study of X-ray emission by, and wind properties of, massive magnetic early B-type stars. | agree |  |
| 29 | 2011MNRAS.418.2532S | The spectroscopic properties of the nebulae around seven Galactic and LMC Wolf-R | A exclude EX-NOMOL; B exclude EX-NOMOL | The far-red [C I] lines were detected from NGC 3199 | agree |  |

## Added after the check was filled (docs/protocol.md)

Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), or a top-up of the exclusion sample. The verdicts above are kept.

### Passed by either screener, not listed above (6)

`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.

| # | Bibcode | Title | Screening | Quote | Verdict | Note |
|---|---|---|---|---|---|---|
| 30 | 2011A&A...532A.138T | High-resolution optical spectroscopy of V838 Monocerotis in 2009 | A include IN; B include IN | We argue that the most negative radial velocity components seen in the resonance atomic lines and in the low-excitation molecular bands were formed in the eject | agree |  |
| 31 | 2011AJ....141..202A | Penetrating the Homunculus—Near-Infrared Adaptive Optics Images of Eta Carinae | A include IN; B include IN | outlined by bright Brγ and H<SUB>2</SUB> emission and light scattered by dust | agree |  |
| 32 | 2011ApJ...728..149V | Magnetic Fields in Evolved Stars: Imaging the Polarized Emission of High-frequen | A include IN; B include IN | Additionally, emission from the SO 5<SUB>5</SUB>-4<SUB>4</SUB> line was imaged for both sources. | agree |  |
| 33 | 2011ApJ...743...36P | Circumstellar Ion-Molecule Chemistry: Observations of HCO<SUP>+</SUP> in the Env | A include IN; B include IN | HCO<SUP>+</SUP> was detected toward the supergiant NML Cyg and the asymptotic giant branch (AGB) stars IK Tau, TX Cam, and W Hya in at least two transitions. | agree |  |
| 34 | 2011ApJ...743L...8A | Discovery of a Giant, Highly Collimated Jet from Sanduleak's Star in the Large M | A maybe MAYBE; B maybe MAYBE | Here we report on the discovery of a giant, highly collimated jet from Sanduleak's star in the Large Magellanic Cloud (LMC). | agree |  |
| 35 | 2011JApA...32..261S | Pumping Mechanisms for SiO Masers around VX Sgr | **maser** A exclude EX-MASER; B exclude EX-MASER | Pumping Mechanisms for SiO Masers around VX Sgr | agree |  |
