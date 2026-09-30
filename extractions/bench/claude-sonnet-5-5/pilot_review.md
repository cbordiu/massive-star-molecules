# Pilot extraction review: contract of 2026-09-30, claude-sonnet-5-5

Run 2026-09-30 with `pipeline/benchmark.py` (Claude Code, no tools, default effort). One attempt per paper, no tool attempts.
Usage: 2022ApJ...939L..30B 64,828 tokens ($0.27 list-price equivalent); 2012ApJ...749L...4L 31,992 tokens ($0.16).

## Findings so far (to be confirmed or extended by the author)

1. **Ranges across components not applied.** 2022 paper: Table 2 gives column densities per clump for SiO, SiS, SiN, 13CO and 13CN, and the text states no summary value, so rule 2 of the prompt asks for a min–max range with `evidence_max`. None was extracted; 13CO and 13CN have no quantities at all.
2. **A ratio stated in the text was missed.** 2022 paper, p. 6: "the [SiO/SiS] ratio has an average value of 0.6".
3. **Explicit non-detection kept in the notes only.** 2022 paper: the non-detection of the SiC2 10(0,10)–9(0,9) line at 220.773 GHz is stated in the text but is not a record.
4. **Quote too short.** 2012 paper, 13CO record: the evidence quote is just "13 CO" (audit: not found, too short).
5. **Sensitivity empty in both papers.** Neither text states a numerical rms, so this looks correct.
6. **Correct:** every value given matches the paper; searches recorded with coverage and beam (2022: the four spectral windows; 2012: the tuned lines, since no ranges are given); per-line intensities dropped as the contract asks.

Please mark anything else wrong or missing below, especially for 2022ApJ...939L..30B.

## 2022ApJ...939L..30B

Notes: ALMA Band 6 ALMAGAL serendipitous data toward eta Car; first detection of SiO, SiS, SiN, plus 13CO and 13CN; SO2 upper limit and SiC2 non-detection noted.

**Searches**

| # | Facility | Coverage | Sensitivity | Beam | Quote |
|---|---|---|---|---|---|
| 0 | ALMA Band 6 (ALMAGAL) | 217.00..218.87 and 219.08..220.95 GHz (wide windows); 218.08..218.55 and 220.38.220.85 GHz (narrow windows) | — | 0.38 × 0.31 arcsec | exact |

**Records**

| Species | Status | Transitions | Quantity | Method | Evidence (page) | Audit |
|---|---|---|---|---|---|---|
| SiO | detected | J=5-4 | abundance < 6.7e-9 relative to H2 | average column density over clumps, N(H2)=3.0e22 cm-2 (Smith | “rive [SiO/H2 ] = 6.7×10−9 , [SiS/H2 ] = 1.2×10−8 and” (p. 8) | exact, number in quote |
| SiS | detected | J=12-11 | abundance < 1.2e-8 relative to H2 | average column density over clumps, N(H2)=3.0e22 cm-2 | “rive [SiO/H2 ] = 6.7×10−9 , [SiS/H2 ] = 1.2×10−8 and” (p. 8) | exact, number in quote |
| SiN | detected | N=5-4, J=9/2-7/2; N=5-4, J=11/2-9/2 | abundance < 3.6e-8 relative to H2 | average column density over clumps, N(H2)=3.0e22 cm-2 | “[SiN/H2 ] = 3.6×10−8 .” (p. 8) | exact, number in quote |
| 13CO | detected | J=2-1 | — | — | “we identified emission from five molecules, namely SiO, SiS, SiN,” (p. 3) | exact |
| 13CN | detected | N=2-1, J=3/2-1/2; N=2-1, J=5/2-3/2 | — | — | “we identified emission from five molecules, namely SiO, SiS, SiN,” (p. 3) | exact |
| SO2 | not_detected |  | column_density < 1e18 cm-2 | 3σ, eight transitions, LTE assumptions of Sect. 3.3 | “N (SO2 )<1018 cm−2 following the assumptions” (p. 9) | exact, number in quote |

## 2012ApJ...749L...4L

Notes: APEX FLASH and CHAMP+ submillimetre observations of eta Car detect CO, 13CO, CN, HCO+, HCN, H13CN, HNC and N2H+ from the central Homunculus. LTE column densities and abundances are taken from Table 2. No noise levels or frequency ranges are given, so the tuned lines are used as coverage.

**Searches**

| # | Facility | Coverage | Sensitivity | Beam | Quote |
|---|---|---|---|---|---|
| 0 | APEX FLASH (345 and 460 GHz bands) | CO(3-2) 345795.9899 MHz; CO(4-3) 460148.8125 MHz; 13CO(3-2) 330587.9653 MHz; CN(3-2), HCO+(4-3), HCN(4-3), H13CN(4-3), HNC(4-3), N2H+(4-3) at 340-373 GHz | — | 17.5" (345 GHz), 13.3" (460 GHz) | exact |
| 1 | APEX CHAMP+ (690 GHz band) | CO(6-5) 691473.0763 MHz; 13CO(6-5) 661067.2766 MHz | — | 9.0" | exact |

**Records**

| Species | Status | Transitions | Quantity | Method | Evidence (page) | Audit |
|---|---|---|---|---|---|---|
| CO | detected | J=3-2; J=4-3; J=6-5 | column_density 6.5e18 cm-2 | LTE, myXCLASS, four velocity components | “CO        6.5 × 1018 2.2 × 10−4              1” (p. 8) | exact, number in quote |
|  |  |  | abundance 2.2e-4 relative to H2 | assuming N(H2) = 3e22 cm-2 | “CO        6.5 × 1018 2.2 × 10−4              1” (p. 8) | exact, number in quote |
|  |  |  | excitation_temperature 70 K | CO and 13CO lines, source size ~1 arcsec | “excitation temperature of order 70 K” (p. 6) | exact, number in quote |
|  |  |  | isotopic_ratio 5 [CO]/[13CO] |  | “ratio is of order 5.” (p. 8) | exact, number in quote |
| 13CO | detected | J=3-2; J=6-5 | column_density 1.4e18 cm-2 | LTE, myXCLASS | “13 CO     1.4 × 10 18  4.7 × 10 −5 2.2 × 10 −1” (p. 8) | exact, number in quote |
|  |  |  | abundance 4.7e-5 relative to H2 | assuming N(H2) = 3e22 cm-2 | “13 CO     1.4 × 10 18  4.7 × 10 −5 2.2 × 10 −1” (p. 8) | exact, number in quote |
| CN | detected | N=3-2 | column_density 9.0e15 cm-2 | LTE, myXCLASS | “CN        9.0 × 10 15  3.0 × 10 −7 1.4 × 10−3” (p. 8) | exact, number in quote |
|  |  |  | abundance 3.0e-7 relative to H2 | assuming N(H2) = 3e22 cm-2 | “CN        9.0 × 10 15  3.0 × 10 −7 1.4 × 10−3” (p. 8) | exact, number in quote |
| HCO+ | detected | J=4-3 | column_density 1.7e15 cm-2 | LTE, myXCLASS | “HCO+ 1.7 × 1015 5.7 × 10−8 2.6 × 10−4” (p. 8) | exact, number in quote |
|  |  |  | abundance 5.7e-8 relative to H2 | assuming N(H2) = 3e22 cm-2 | “HCO+ 1.7 × 1015 5.7 × 10−8 2.6 × 10−4” (p. 8) | exact, number in quote |
| HCN | detected | J=4-3 | column_density 5.5e15 cm-2 | LTE, myXCLASS | “HCN       5.5 × 1015 1.8 × 10−7 8.5 × 10−4” (p. 8) | exact, number in quote |
|  |  |  | abundance 1.8e-7 relative to H2 | assuming N(H2) = 3e22 cm-2 | “HCN       5.5 × 1015 1.8 × 10−7 8.5 × 10−4” (p. 8) | exact, number in quote |
|  |  |  | isotopic_ratio 2 [HCN]/[H13CN] |  | “The [HCN]/[H13 CN] ratio is estimated to be about 2” (p. 8) | exact, number in quote |
| H13CN | detected | J=4-3 | column_density 3.1e15 cm-2 | LTE, myXCLASS | “H13 CN 3.1 × 1015 1.0 × 10−7 4.8 × 10−4” (p. 8) | exact, number in quote |
|  |  |  | abundance 1.0e-7 relative to H2 | assuming N(H2) = 3e22 cm-2 | “H13 CN 3.1 × 1015 1.0 × 10−7 4.8 × 10−4” (p. 8) | exact, number in quote |
| HNC | detected | J=4-3 | column_density 2.1e15 cm-2 | LTE, myXCLASS | “HNC       2.1 × 1015 7.0 × 10−8 3.2 × 10−4” (p. 8) | exact, number in quote |
|  |  |  | abundance 7.0e-8 relative to H2 | assuming N(H2) = 3e22 cm-2 | “HNC       2.1 × 1015 7.0 × 10−8 3.2 × 10−4” (p. 8) | exact, number in quote |
| N2H+ | detected | J=4-3 | column_density 6.1e15 cm-2 | LTE, myXCLASS | “N2 H+     6.1 × 1015 2.0 × 10−7 9.4 × 10−4” (p. 8) | exact, number in quote |
|  |  |  | abundance 2.0e-7 relative to H2 | assuming N(H2) = 3e22 cm-2 | “N2 H+     6.1 × 1015 2.0 × 10−7 9.4 × 10−4” (p. 8) | exact, number in quote |
