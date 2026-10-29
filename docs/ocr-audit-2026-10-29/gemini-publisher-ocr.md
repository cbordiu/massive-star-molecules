# Independent Audit of Publisher-OCR Scans (`scan_ocr`)

**Date**: 2026-10-29  
**Auditor**: Gemini 3.8 Flash (direct visual inspection of scanned PDFs)  
**Scope**: 55 records across 12 included papers with `text_source: scan_ocr` in `corpus/pdf/<bibcode>.pdf`.

---

## 1. Audit of the 55 Records and Their Values

Columns: `bibcode | record # | field | extraction says | scan says (transcribed) | PDF p. / printed p. | location | verdict`

| bibcode | record # | field | extraction says | scan says (transcribed) | PDF p. / printed p. | location | verdict |
|---|---|---|---|---|---|---|---|
| `1977MNRAS.180...37C` | 0 | target | Ve 2-45 | Ve 2-45 | PDF p. 7 / p. 43 | Sect. 4.2, para. 1 & 2 | match |
| `1977MNRAS.180...37C` | 0 | species | C2 | C2 | PDF p. 7 / p. 43 | Sect. 4.2, para. 2 | match |
| `1977MNRAS.180...37C` | 0 | status | not_detected | "(The optical scanner spectra of these stars, however, contain no direct evidence for the presence of C2 or C3 molecules, the logical precursors of graphite grains.)" | PDF p. 7 / p. 43 | Sect. 4.2, para. 2 | match |
| `1977MNRAS.180...37C` | 0 | transitions | — | — | PDF p. 7 / p. 43 | Sect. 4.2 | match |
| `1977MNRAS.180...37C` | 1 | target | Ve 2-45 | Ve 2-45 | PDF p. 7 / p. 43 | Sect. 4.2, para. 1 & 2 | match |
| `1977MNRAS.180...37C` | 1 | species | C3 | C3 | PDF p. 7 / p. 43 | Sect. 4.2, para. 2 | match |
| `1977MNRAS.180...37C` | 1 | status | not_detected | "contain no direct evidence for the presence of C2 or C3 molecules" | PDF p. 7 / p. 43 | Sect. 4.2, para. 2 | match |
| `1977MNRAS.180...37C` | 1 | transitions | — | — | PDF p. 7 / p. 43 | Sect. 4.2 | match |
| `1977MNRAS.180...37C` | 2 | target | AS 320 | AS 320 | PDF p. 7 / p. 43 | Sect. 4.2, para. 1 & 2 | match |
| `1977MNRAS.180...37C` | 2 | species | C2 | C2 | PDF p. 7 / p. 43 | Sect. 4.2, para. 2 | match |
| `1977MNRAS.180...37C` | 2 | status | not_detected | "contain no direct evidence for the presence of C2 or C3 molecules" | PDF p. 7 / p. 43 | Sect. 4.2, para. 2 | match |
| `1977MNRAS.180...37C` | 2 | transitions | — | — | PDF p. 7 / p. 43 | Sect. 4.2 | match |
| `1977MNRAS.180...37C` | 3 | target | AS 320 | AS 320 | PDF p. 7 / p. 43 | Sect. 4.2, para. 1 & 2 | match |
| `1977MNRAS.180...37C` | 3 | species | C3 | C3 | PDF p. 7 / p. 43 | Sect. 4.2, para. 2 | match |
| `1977MNRAS.180...37C` | 3 | status | not_detected | "contain no direct evidence for the presence of C2 or C3 molecules" | PDF p. 7 / p. 43 | Sect. 4.2, para. 2 | match |
| `1977MNRAS.180...37C` | 3 | transitions | — | — | PDF p. 7 / p. 43 | Sect. 4.2 | match |
| `1977MNRAS.180...37C` | 4 | target | MR 82 | MR 82 | PDF p. 7 / p. 43 | Sect. 4.2, para. 1 & 2 | match |
| `1977MNRAS.180...37C` | 4 | species | C2 | C2 | PDF p. 7 / p. 43 | Sect. 4.2, para. 2 | match |
| `1977MNRAS.180...37C` | 4 | status | not_detected | "contain no direct evidence for the presence of C2 or C3 molecules" | PDF p. 7 / p. 43 | Sect. 4.2, para. 2 | match |
| `1977MNRAS.180...37C` | 4 | transitions | — | — | PDF p. 7 / p. 43 | Sect. 4.2 | match |
| `1977MNRAS.180...37C` | 5 | target | MR 82 | MR 82 | PDF p. 7 / p. 43 | Sect. 4.2, para. 1 & 2 | match |
| `1977MNRAS.180...37C` | 5 | species | C3 | C3 | PDF p. 7 / p. 43 | Sect. 4.2, para. 2 | match |
| `1977MNRAS.180...37C` | 5 | status | not_detected | "contain no direct evidence for the presence of C2 or C3 molecules" | PDF p. 7 / p. 43 | Sect. 4.2, para. 2 | match |
| `1977MNRAS.180...37C` | 5 | transitions | — | — | PDF p. 7 / p. 43 | Sect. 4.2 | match |
| `1981ApJ...243..184S` | 0 | target | HD 56925 | HD 56925 | PDF p. 3 / p. 186 | Sect. IIIa | match |
| `1981ApJ...243..184S` | 0 | species | CO | CO | PDF p. 3 / p. 186 | Sect. IIIb | match |
| `1981ApJ...243..184S` | 0 | status | detected | "These observations are the first CO detections toward a stellar wind shell nebula." | PDF p. 3 / p. 186 | Sect. IIIb | match |
| `1981ApJ...243..184S` | 0 | transitions | J=1-0 | 12CO line parameters (J=1-0 implied, 115 GHz) | PDF p. 6 / p. 189 | Table 1 | match |
| `1981ApJ...243..184S` | 0 | value: mass | 900 (lower) M_sun | "The mass of the region is apparently dominated by the molecular clouds (≥ 900 M_sun)." | PDF p. 12 / p. 195 | Sect. V, right col., para. 3 | match |
| `1981ApJ...243..184S` | 0 | value: excitation_temperature | 9.0 - 12.0 (range) K | T10 (K): 12.0, 10.8, 11.0, 9.0 (range 9.0 to 12.0 K across the 4 offsets) | PDF p. 6 / p. 189 | Table 1 | match |
| `1981ApJ...243..184S` | 0 | value: column_density | 11.2e16 - 23.0e16 (range) cm-2 | N(CO) (10^16 cm^-2): 23.0, 11.2, 13.1, <1.35 (detected range 11.2 to 23.0 × 10^16 cm^-2) | PDF p. 6 / p. 189 | Table 1 | match |
| `1981ApJ...243..184S` | 0 | value: isotopic_ratio | 40 (none) [CO]/[13CO] | "assuming a [CO]/[13CO] isotope ratio of 40." | PDF p. 6 / p. 189 | Sect. IIIb, text below Table 1 | match |
| `1981ApJ...243..184S` | 1 | target | HD 56925 | HD 56925 | PDF p. 3 / p. 186 | Sect. IIIa | match |
| `1981ApJ...243..184S` | 1 | species | 13CO | 13CO | PDF p. 6 / p. 189 | Table 1 | match |
| `1981ApJ...243..184S` | 1 | status | detected | TA*(13CO) (K): 1.83, 1.10, 0.28 detected at (3,5), (2,5), (0,0) | PDF p. 6 / p. 189 | Table 1 | match |
| `1981ApJ...243..184S` | 1 | transitions | J=1-0 | 13CO line parameters (J=1-0 implied) | PDF p. 6 / p. 189 | Table 1 | match |
| `1981ApJ...243..184S` | 1 | value: excitation_temperature | 9.0 - 12.0 (range) K | T10 (K): 12.0, 10.8, 11.0, 9.0 (derived jointly from 12CO and 13CO model) | PDF p. 6 / p. 189 | Table 1 | match |
| `1981ApJ...243..184S` | 2 | target | HD 56925 | HD 56925 | PDF p. 3 / p. 186 | Sect. IIc | match |
| `1981ApJ...243..184S` | 2 | species | H2O | H2O | PDF p. 3 / p. 186 | Sect. IIc | match |
| `1981ApJ...243..184S` | 2 | status | not_detected (maser) | "In all cases no H2O maser emission was detected to a limit of 3.4 Jy." | PDF p. 3 / p. 186 | Sect. IIc | match |
| `1981ApJ...243..184S` | 2 | transitions | 22.23508 GHz | "22.23508 GHz" (Sect. IIc, line rest frequency) | PDF p. 2 / p. 185 | Sect. IIc | match |
| `1981ApJ...243..184S` | 2 | value: integrated_intensity | 3.4 (upper) Jy | "In all cases no H2O maser emission was detected to a limit of 3.4 Jy." | PDF p. 3 / p. 186 | Sect. IIc | match |
| `1981ApJ...251..181J` | 0 | target | a Ori | α Ori | PDF p. 4 / p. 184 | Sect. IV | match |
| `1981ApJ...251..181J` | 0 | species | CO | CO | PDF p. 4 / p. 184 | Sect. IV | match |
| `1981ApJ...251..181J` | 0 | status | detected | "detection of the J = 2-1 line with an antenna temperature, TA*, of 1.3 ± 0.3 K" | PDF p. 4 / p. 184 | Sect. IV | match |
| `1981ApJ...251..181J` | 0 | transitions | J=2-1, J=1-0 | J = 2-1 (detected); J = 1-0 (upper limit TA* ≤ 0.10 K) | PDF p. 4 / p. 184 | Sect. IV | match |
| `1981ApJ...251..181J` | 0 | value: abundance | 2.5e-5 (none) n(CO)/n(H2) | "f = n(CO)/n(H2) = 2.5 × 10^-5" and Fig. 2 caption "[CO]/[H2] = 2.5 × 10^-5" | PDF p. 6 & 4 / p. 186 & 184 | Sect. IV & Fig. 2 | match |
| `1981ApJ...251..181J` | 0 | value: other | 7e39 (none) s-1 (CO loss rate) | "observed intensity of the J = 2-1 emission from CO requires N_dot(CO) = 7 × 10^39 s^-1" | PDF p. 5 / p. 185 | Sect. IV, left col. | match |
| `1981ApJ...251..181J` | 0 | value: kinetic_temperature | 70 (none) K | "temperature equals 70 K at 2.4 × 10^16 cm from the star." | PDF p. 4 / p. 184 | Sect. IV, right col. | match |
| `1981ApJ...251..181J` | 0 | value: other | 4e-11 (none) s-1 (I0(CO)) | "I0(CO) = ~ 4 × 10^-11 s^-1" and Fig. 2 caption "I0(CO) = 4 × 10^-11 s^-1" | PDF p. 5 & 4 / p. 185 & 184 | Sect. IV & Fig. 2 | match |
| `1988ApJ...324.1071M` | 0 | target | HR Car | HR Car | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 0 | species | CO | 12CO | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 0 | status | detected | "First-overtone CO emission is present in the spectra of HR Car..." | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 0 | transitions | v=2-0, v=3-1, v=4-2, second overtone (1.6 um), not detected | "12CO 2-0 band head (2.294 µm)", "equal strengths of the 2-0, 3-1, and 4-2 bands", "Second-overtone CO emission is not detected in the 1.6 µm region." | PDF p. 14, 15 / p. 1084, 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 0 | value: mass | 8.4e-10 - 1.4e-9 (range) M_sun | M_CO (M_sun): 1.4 × 10^-9 (1984 Mar), 8.4 × 10^-10 (1984 Jun) | PDF p. 21 / p. 1091 | Table 11 | match |
| `1988ApJ...324.1071M` | 0 | value: other | 2000 - 5000 (range) K (vibrational temperature) | "crude vibrational temperatures in the range 2000 K ≤ Tvib ≤ 5000 K." | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 0 | value: excitation_temperature | 3000 (none) K | "if the CO gas is optically thin and in LTE at T_CO = 3000 K" | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 0 | value: other | 1e-7 - 2e-7 (range) M_sun (gas mass) | M_H (M_sun): 2. × 10^-7 (1984 Mar), 1. × 10^-7 (1984 Jun) | PDF p. 21 / p. 1091 | Table 11 | match |
| `1988ApJ...324.1071M` | 1 | target | CPD -52°9243 | CPD -52°9243 | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 1 | species | CO | 12CO | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 1 | status | detected | "First-overtone CO emission is present in the spectra of ... CPD -52°9243" | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 1 | transitions | v=2-0, v=3-1, v=4-2, second overtone (1.6 um), not detected | "12CO 2-0 band head (2.294 µm)", "2-0, 3-1, and 4-2 bands", "Second-overtone CO emission is not detected in the 1.6 µm region." | PDF p. 14, 15 / p. 1084, 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 1 | value: mass | 1.2e-8 - 1.4e-8 (range) M_sun | M_CO (M_sun): 1.4 × 10^-8 (1984 Jul), 1.2 × 10^-8 (1985 Apr) | PDF p. 21 / p. 1091 | Table 11 | match |
| `1988ApJ...324.1071M` | 1 | value: rotational_temperature | 3000 (lower) K | "rotational temperatures roughly in excess of Trot = 3000 K are required" | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 1 | value: other | 2000 - 5000 (range) K (vibrational temperature) | "2000 K ≤ Tvib ≤ 5000 K." | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 1 | value: excitation_temperature | 3000 (none) K | "T_CO = 3000 K" | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 1 | value: other | 1e-6 - 2e-6 (range) M_sun (gas mass) | M_H (M_sun): 2. × 10^-6 (1984 Jul), 1. × 10^-6 (1985 Apr) | PDF p. 21 / p. 1091 | Table 11 | match |
| `1988ApJ...324.1071M` | 2 | target | CPD -57°2874 | CPD -57°2874 | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 2 | species | CO | 12CO | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 2 | status | detected | "First-overtone CO emission is present in the spectra of ... CPD -57°2874" | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 2 | transitions | v=2-0, v=3-1, v=4-2, second overtone (1.6 um), not detected | "12CO 2-0 band head (2.294 µm)", "2-0, 3-1, and 4-2 bands", "Second-overtone CO emission is not detected in the 1.6 µm region." | PDF p. 14, 15 / p. 1084, 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 2 | value: mass | 6.9e-9 (lower) M_sun | M_CO (M_sun): > 5.5 × 10^-9 (1985 Mar), > 6.9 × 10^-9 (1985 Apr) | PDF p. 21 / p. 1091 | Table 11 | match |
| `1988ApJ...324.1071M` | 2 | value: rotational_temperature | 3000 (lower) K | "rotational temperatures roughly in excess of Trot = 3000 K are required" | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 2 | value: other | 2000 - 5000 (range) K (vibrational temperature) | "2000 K ≤ Tvib ≤ 5000 K." | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 2 | value: excitation_temperature | 3000 (none) K | "T_CO = 3000 K" | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 2 | value: other | 8e-7 (lower) M_sun (gas mass) | M_H (M_sun): > 7. × 10^-7 (1985 Mar), > 8. × 10^-7 (1985 Apr) | PDF p. 21 / p. 1091 | Table 11 | match |
| `1988ApJ...324.1071M` | 3 | target | GG Car | GG Car | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 3 | species | CO | 12CO | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 3 | status | detected | "First-overtone CO emission is present in the spectra of ... GG Car" | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 3 | transitions | v=2-0, v=3-1, v=4-2, second overtone (1.6 um), not detected | "12CO 2-0 band head (2.294 µm)", "2-0, 3-1, and 4-2 bands", "Second-overtone CO emission is not detected in the 1.6 µm region." | PDF p. 14, 15 / p. 1084, 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 3 | value: mass | 2.9e-9 (none) M_sun | M_CO (M_sun): 2.9 × 10^-9 (1984 Apr), 1.2 × 10^-9 (1985 Jan). Extractor reported single epoch value rather than range 1.2e-9 - 2.9e-9. | PDF p. 21 / p. 1091 | Table 11 | match |
| `1988ApJ...324.1071M` | 3 | value: other | 2000 - 5000 (range) K (vibrational temperature) | "2000 K ≤ Tvib ≤ 5000 K." | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 3 | value: excitation_temperature | 3000 (none) K | "T_CO = 3000 K" | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 3 | value: other | 3e-7 (none) M_sun (gas mass) | M_H (M_sun): 3. × 10^-7 (1984 Apr), 1. × 10^-7 (1985 Jan). Extractor reported single epoch value rather than range 1e-7 - 3e-7. | PDF p. 21 / p. 1091 | Table 11 | match |
| `1988ApJ...324.1071M` | 4 | target | He 3-1359 | He 3-1359 | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 4 | species | CO | 12CO | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 4 | status | detected | "First-overtone CO emission is present in the spectra of ... He 3-1359" | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 4 | transitions | v=2-0, v=3-1, v=4-2, second overtone (1.6 um), not detected | "12CO 2-0 band head (2.294 µm)", "2-0, 3-1, and 4-2 bands", "Second-overtone CO emission is not detected in the 1.6 µm region." | PDF p. 14, 15 / p. 1084, 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 4 | value: rotational_temperature | 3000 (lower) K | "rotational temperatures roughly in excess of Trot = 3000 K are required" | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 4 | value: other | 2000 - 5000 (range) K (vibrational temperature) | "2000 K ≤ Tvib ≤ 5000 K." | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 5 | target | BI Cru | BI Cru | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 5 | species | CO | 12CO | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 5 | status | detected | "First-overtone CO emission is present in the spectra of ... BI Cru" | PDF p. 14 / p. 1084 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 5 | transitions | v=2-0, v=3-1, v=4-2, second overtone (1.6 um), not detected | "12CO 2-0 band head (2.294 µm)", "2-0, 3-1, and 4-2 bands", "Second-overtone CO emission is not detected in the 1.6 µm region." | PDF p. 14, 15 / p. 1084, 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 5 | value: mass | 8.1e-9 (none) M_sun | M_CO (M_sun) = 8.1 × 10^-9 (1984 Jun) | PDF p. 21 / p. 1091 | Table 11 | match |
| `1988ApJ...324.1071M` | 5 | value: rotational_temperature | 3000 (lower) K | "rotational temperatures roughly in excess of Trot = 3000 K are required" | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 5 | value: other | 2000 - 5000 (range) K (vibrational temperature) | "2000 K ≤ Tvib ≤ 5000 K." | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 5 | value: excitation_temperature | 3000 (none) K | "T_CO = 3000 K" | PDF p. 15 / p. 1085 | Sect. III c(iv) | match |
| `1988ApJ...324.1071M` | 5 | value: other | 1e-6 (none) M_sun (gas mass) | M_H (M_sun) = 1. × 10^-6 (1984 Jun) | PDF p. 21 / p. 1091 | Table 11 | match |
| `1988ApJ...324.1071M` | 6 | target | AG Car | AG Car | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 6 | species | H2 | H2 | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 6 | status | not_detected | "no H2 S(1) line emission was seen to a 3 σ upper limit of 6 × 10^-19 W cm^-2." | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 6 | transitions | S(1) | S(1) | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 6 | value: integrated_intensity | 6e-19 (upper) W cm-2 | "3 σ upper limit of 6 × 10^-19 W cm^-2." | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 7 | target | HR Car | HR Car | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 7 | species | H2 | H2 | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 7 | status | not_detected | "This emission is not seen in any of our spectra." | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 7 | transitions | S(1) | S(1) implied from survey setup | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 8 | target | CPD -52°9243 | CPD -52°9243 | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 8 | species | H2 | H2 | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 8 | status | not_detected | "This emission is not seen in any of our spectra." | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 8 | transitions | S(1) | S(1) implied from survey setup | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 9 | target | CPD -57°2874 | CPD -57°2874 | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 9 | species | H2 | H2 | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 9 | status | not_detected | "This emission is not seen in any of our spectra." | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 9 | transitions | S(1) | S(1) implied from survey setup | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 10 | target | GG Car | GG Car | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 10 | species | H2 | H2 | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 10 | status | not_detected | "This emission is not seen in any of our spectra." | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 10 | transitions | S(1) | S(1) implied from survey setup | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 11 | target | He 3-1359 | He 3-1359 | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 11 | species | H2 | H2 | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 11 | status | not_detected | "This emission is not seen in any of our spectra." | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 11 | transitions | S(1) | S(1) implied from survey setup | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 12 | target | BI Cru | BI Cru | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 12 | species | H2 | H2 | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 12 | status | not_detected | "This emission is not seen in any of our spectra." | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 12 | transitions | S(1) | S(1) implied from survey setup | PDF p. 16 / p. 1086 | Sect. III c(vi) | match |
| `1988ApJ...324.1071M` | 13 | target | BI Cru | BI Cru | PDF p. 26 / p. 1096 | Appendix | match |
| `1988ApJ...324.1071M` | 13 | species | H2O | H2O | PDF p. 26 / p. 1096 | Appendix | match |
| `1988ApJ...324.1071M` | 13 | status | not_detected | "there is no evidence (such as H2O or CO absorption) for..." | PDF p. 26 / p. 1096 | Appendix (BI Cru) | match |
| `1988ApJ...324.1071M` | 13 | transitions | near-IR absorption bands | near-IR absorption bands | PDF p. 26 / p. 1096 | Appendix | match |
| `1988ApJ...334..639M` | 0 | target | HD 268835 | HD 268835 | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 0 | species | CO | 12CO | PDF p. 4, 14 / p. 642, 652 | Sect. III & IVb | match |
| `1988ApJ...334..639M` | 0 | status | detected | "Six stars in our sample of 63 LMC objects do show this emission (Fig. 1). These are HD 268835..." | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 0 | transitions | (2-0), (3-1), (4-2) | "(2-0), (3-1), and (4-2) bands" | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 0 | value: excitation_temperature | 3000 - 5000 (range) K | "Vibrational temperatures of 3000-5000 K are required... in LTE at a temperature of ~ 3000 K." | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 0 | value: mass | 4e-9 - 3e-8 (range) M_sun | "These CO masses are in the range 4 × 10^-9 to 3 × 10^-8 M_sun" | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 1 | target | Hen S12 | Hen S12 | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 1 | species | CO | 12CO | PDF p. 4, 14 / p. 642, 652 | Sect. III & IVb | match |
| `1988ApJ...334..639M` | 1 | status | detected | "These are HD 268835, Hen S12..." | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 1 | transitions | (2-0), (3-1), (4-2) | "(2-0), (3-1), and (4-2) bands" | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 1 | value: excitation_temperature | 3000 - 5000 (range) K | "Vibrational temperatures of 3000-5000 K... ~ 3000 K." | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 1 | value: mass | 4e-9 - 3e-8 (range) M_sun | "range 4 × 10^-9 to 3 × 10^-8 M_sun" | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 2 | target | HD 38489 | HD 38489 | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 2 | species | CO | 12CO | PDF p. 4, 14 / p. 642, 652 | Sect. III & IVb | match |
| `1988ApJ...334..639M` | 2 | status | detected | "These are ... HD 38489..." | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 2 | transitions | (2-0), (3-1), (4-2) | "(2-0), (3-1), and (4-2) bands" | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 2 | value: excitation_temperature | 3000 - 5000 (range) K | "Vibrational temperatures of 3000-5000 K... ~ 3000 K." | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 2 | value: mass | 4e-9 - 3e-8 (range) M_sun | "range 4 × 10^-9 to 3 × 10^-8 M_sun" | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 3 | target | HD 37836 | HD 37836 | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 3 | species | CO | 12CO | PDF p. 4, 14 / p. 642, 652 | Sect. III & IVb | match |
| `1988ApJ...334..639M` | 3 | status | detected | "These are ... HD 37836..." | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 3 | transitions | (2-0), (3-1), (4-2) | "(2-0), (3-1), and (4-2) bands" | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 3 | value: excitation_temperature | 3000 - 5000 (range) K | "Vibrational temperatures of 3000-5000 K... ~ 3000 K." | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 3 | value: mass | 4e-9 - 3e-8 (range) M_sun | "range 4 × 10^-9 to 3 × 10^-8 M_sun" | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 4 | target | HD 269953 | HD 269953 | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 4 | species | CO | 12CO | PDF p. 4, 14 / p. 642, 652 | Sect. III & IVb | match |
| `1988ApJ...334..639M` | 4 | status | detected | "These are ... HD 269953..." | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 4 | transitions | (2-0), (3-1), (4-2) | "(2-0), (3-1), and (4-2) bands" | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 4 | value: excitation_temperature | 3000 - 5000 (range) K | "Vibrational temperatures of 3000-5000 K... ~ 3000 K." | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 4 | value: mass | 4e-9 - 3e-8 (range) M_sun | "range 4 × 10^-9 to 3 × 10^-8 M_sun" | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 5 | target | HD 269723 | HD 269723 | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 5 | species | CO | 12CO | PDF p. 4, 14 / p. 642, 652 | Sect. III & IVb | match |
| `1988ApJ...334..639M` | 5 | status | detected | "These are ... and HD 269723." | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 5 | transitions | (2-0), (3-1), (4-2) | "(2-0), (3-1), and (4-2) bands" | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 5 | value: excitation_temperature | 3000 - 5000 (range) K | "Vibrational temperatures of 3000-5000 K... ~ 3000 K." | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 5 | value: mass | 4e-9 - 3e-8 (range) M_sun | "range 4 × 10^-9 to 3 × 10^-8 M_sun" | PDF p. 14 / p. 652 | Sect. IVb | match |
| `1988ApJ...334..639M` | 6 | target | HD 35343 | HD 35343 (S Dor) | PDF p. 15 / p. 653 | Sect. V | match |
| `1988ApJ...334..639M` | 6 | species | CO | CO | PDF p. 15 / p. 653 | Sect. V | match |
| `1988ApJ...334..639M` | 6 | status | not_detected | "HD 35343 (S Dor) and HD 269858f (R127)... show only H I Brγ emission and featureless blue continua" | PDF p. 15 / p. 653 | Sect. V | match |
| `1988ApJ...334..639M` | 6 | transitions | (2-0), (3-1), (4-2) | First overtone band heads (survey setup) | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 7 | target | HD 269858f | HD 269858f (R127) | PDF p. 15 / p. 653 | Sect. V | match |
| `1988ApJ...334..639M` | 7 | species | CO | CO | PDF p. 15 / p. 653 | Sect. V | match |
| `1988ApJ...334..639M` | 7 | status | not_detected | "HD 269858f (R127)... show only H I Brγ emission and featureless blue continua" | PDF p. 15 / p. 653 | Sect. V | match |
| `1988ApJ...334..639M` | 7 | transitions | (2-0), (3-1), (4-2) | First overtone band heads | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 8 | target | HD 269006 | HD 269006 (R71) | PDF p. 15 / p. 653 | Sect. V | match |
| `1988ApJ...334..639M` | 8 | species | CO | CO | PDF p. 15 / p. 653 | Sect. V | match |
| `1988ApJ...334..639M` | 8 | status | not_detected | "while the third LMC S Doradus variable, HD 269006 (R71), lacks 2 µm line emission and shows only a blue continuum." | PDF p. 15 / p. 653 | Sect. V | match |
| `1988ApJ...334..639M` | 8 | transitions | (2-0), (3-1), (4-2) | First overtone band heads | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 8 | value: integrated_intensity | 3e-21 (upper) W cm-2 | "Approximate 2 σ limits range from 3 × 10^-21 W cm^-2 for the brighter stars (K ~ 9 mag) to 1 × 10^-21 W cm^-2 for the faintest stars" | PDF p. 4 / p. 642 | Sect. III, right col. | match |
| `1988ApJ...334..639M` | 9 | target | HD 34664 | HD 34664 | PDF p. 15 / p. 653 | Sect. IVc | match |
| `1988ApJ...334..639M` | 9 | species | CO | CO | PDF p. 15 / p. 653 | Sect. IVc | match |
| `1988ApJ...334..639M` | 9 | status | not_detected | "Several B[e] stars in our sample lack detectable CO emission..." | PDF p. 15 / p. 653 | Sect. IVc | match |
| `1988ApJ...334..639M` | 9 | transitions | (2-0), (3-1), (4-2) | First overtone band heads | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 10 | target | HD 269217 | HD 269217 | PDF p. 15 / p. 653 | Sect. IVc | match |
| `1988ApJ...334..639M` | 10 | species | CO | CO | PDF p. 15 / p. 653 | Sect. IVc | match |
| `1988ApJ...334..639M` | 10 | status | not_detected | "Several B[e] stars in our sample lack detectable CO emission..." | PDF p. 15 / p. 653 | Sect. IVc | match |
| `1988ApJ...334..639M` | 10 | transitions | (2-0), (3-1), (4-2) | First overtone band heads | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 11 | target | HD 37974 | HD 37974 | PDF p. 15 / p. 653 | Sect. IVc | match |
| `1988ApJ...334..639M` | 11 | species | CO | CO | PDF p. 15 / p. 653 | Sect. IVc | match |
| `1988ApJ...334..639M` | 11 | status | not_detected | "Several B[e] stars in our sample lack detectable CO emission..." | PDF p. 15 / p. 653 | Sect. IVc | match |
| `1988ApJ...334..639M` | 11 | transitions | (2-0), (3-1), (4-2) | First overtone band heads | PDF p. 4 / p. 642 | Sect. III | match |
| `1988ApJ...334..639M` | 12 | target | HD 269599s | HD 269599s | PDF p. 15 / p. 653 | Sect. IVc & V | match |
| `1988ApJ...334..639M` | 12 | species | CO | CO | PDF p. 15 / p. 653 | Sect. IVc & V | match |
| `1988ApJ...334..639M` | 12 | status | not_detected | "Several B[e] stars in our sample lack detectable CO emission..." | PDF p. 15 / p. 653 | Sect. IVc & V | match |
| `1988ApJ...334..639M` | 12 | transitions | (2-0), (3-1), (4-2) | First overtone band heads | PDF p. 4 / p. 642 | Sect. III | match |
| `1989ApJ...336..822K` | 0 | target | VX Sgr | VX Sgr | PDF p. 8 / p. 829 | Sect. III.c.i | match |
| `1989ApJ...336..822K` | 0 | species | CO | CO | PDF p. 8 / p. 829 | Sect. III.c.i | match |
| `1989ApJ...336..822K` | 0 | status | detected | "The mass-loss rate found from the CO emission (1.5 × 10^-5 M_sun yr^-1; Table 3)" | PDF p. 8 / p. 829 | Sect. III.c.i | match |
| `1989ApJ...336..822K` | 0 | transitions | J=2-1 | J = 2-1 (Table 1, p. 824) | PDF p. 3 / p. 824 | Table 1 | match |
| `1989ApJ...336..822K` | 0 | value: other | 1.5e-5 (none) M_sun yr-1 | "mass-loss rate found from the CO emission (1.5 × 10^-5 M_sun yr^-1; Table 3)" | PDF p. 8 / p. 829 | Sect. III.c.i | match |
| `1989ApJ...336..822K` | 0 | value: abundance | 3e-4 (none) n(CO)/n(H2) | "f = 3 × 10^-4. For many of the stars in our sample, the chemical type is known... from the presence of an OH maser" | PDF p. 5 / p. 826 | Sect. IIIa | match |
| `1992ApJ...394..320S` | 0 | target | VY CMa | VY CMa | PDF p. 10 / p. 329 | Sect. 3.3.8 | match |
| `1992ApJ...394..320S` | 0 | species | SO | SO | PDF p. 10 / p. 329 | Sect. 3.3.8 | match |
| `1992ApJ...394..320S` | 0 | status | detected | "The 6_5-5_4 and 8_8-7_7 lines were detected (Fig. 7)." | PDF p. 10 / p. 329 | Sect. 3.3.8 | match |
| `1992ApJ...394..320S` | 0 | transitions | 6(5)-5(4), 8(8)-7(7) | 6_5-5_4, 8_8-7_7 | PDF p. 10 / p. 329 | Sect. 3.3.8 | match |
| `1992ApJ...394..320S` | 0 | value: excitation_temperature | 35-50 (range) K | "Taking an excitation temperature, Tex ≈ 35-50 K, as indicated by the 8_8-7_7 to 6_5-5_4 line intensity ratio" | PDF p. 11 / p. 330 | Sect. 3.3.8 | match |
| `1992ApJ...394..320S` | 0 | value: abundance | 3e-6 - 3e-5 (range) relative to H2 | "we find that 3 × 10^-5 ≳ f_SO ≳ 3 × 10^-6" and Table 3 "f_SO (10^-6) = 3-30" | PDF p. 11 & 6 / p. 330 & 325 | Sect. 3.3.8 & Table 3 | match |
| `1992ApJ...394..320S` | 1 | target | VY CMa | VY CMa | PDF p. 10 / p. 329 | Fig. 7 caption | match |
| `1992ApJ...394..320S` | 1 | species | SiO | SiO | PDF p. 10 / p. 329 | Fig. 7 caption | match |
| `1992ApJ...394..320S` | 1 | status | detected | "The relatively intense signal... comes from the SiO (v = 0) J = 8-7 line, simultaneously detected in the image sideband." | PDF p. 10 / p. 329 | Fig. 7 caption | match |
| `1992ApJ...394..320S` | 1 | transitions | J=5-4 v=0, J=8-7 v=0 | J = 5-4 (v = 0) in Sect. 3.3.8 text; J = 8-7 (v = 0) in Fig. 7 caption | PDF p. 10 / p. 329 | Sect. 3.3.8 & Fig. 7 | match |
| `1992ApJ...394..320S` | 2 | target | IRC +10420 | IRC +10420 | PDF p. 13 / p. 332 | Sect. 3.3.15 | match |
| `1992ApJ...394..320S` | 2 | species | SO | SO | PDF p. 13 / p. 332 | Sect. 3.3.15 | match |
| `1992ApJ...394..320S` | 2 | status | detected | "The CSE around this F supergiant was detected in the 4_3-3_2 line with the IRAM telescope (Fig. 13)" | PDF p. 13 / p. 332 | Sect. 3.3.15 | match |
| `1992ApJ...394..320S` | 2 | transitions | 4(3)-3(2), 6(5)-5(4) | 4_3-3_2 (detected); 6_5-5_4 (upper limit) | PDF p. 13 / p. 332 | Sect. 3.3.15 | match |
| `1992ApJ...394..320S` | 2 | value: excitation_temperature | 10-30 (range) K | "For Tex = 10-30 K" and Table 3 "Tex (K) = 20 ± 10" | PDF p. 14 & 6 / p. 333 & 325 | Sect. 3.3.15 & Table 3 | match |
| `1992ApJ...394..320S` | 2 | value: abundance | 0.5e-6 - 3e-6 (range) relative to H2 | "we find f_SO = (3-0.5) × 10^-6" and Table 3 "f_SO (10^-6) = 0.5-3" | PDF p. 14 & 6 / p. 333 & 325 | Sect. 3.3.15 & Table 3 | match |
| `1992ApJ...394..320S` | 3 | target | IRC +10420 | IRC +10420 | PDF p. 13 / p. 332 | Sect. 3.3.15 | match |
| `1992ApJ...394..320S` | 3 | species | SiO | SiO | PDF p. 13 / p. 332 | Sect. 3.3.15 | match |
| `1992ApJ...394..320S` | 3 | status | detected | "simultaneously with the SiO J = 3-2 (v = 0) line" | PDF p. 13 / p. 332 | Sect. 3.3.15 | match |
| `1992ApJ...394..320S` | 3 | transitions | J=3-2 v=0, J=5-4 v=0 | **J = 3-2 (v = 0)** is printed and detected. **J = 5-4 (v = 0)** was observed only in VY CMa (p. 329), not in IRC +10420! | PDF p. 13 / p. 332 | Sect. 3.3.15 & Table 1B | mismatch |
| `1992ApJ...394..320S` | 4 | target | IRC +10420 | IRC +10420 | PDF p. 15 / p. 334 | Sect. 4.2 | match |
| `1992ApJ...394..320S` | 4 | species | SO2 | SO2 | PDF p. 15 / p. 334 | Sect. 4.2 & Table 1D | match |
| `1992ApJ...394..320S` | 4 | status | detected | Table 1D lists SO2 3_1,3 - 2_0,2 area = 4.9 K km s^-1 (from Guilloteau et al. 1986); Sect. 4.2 cites this previous detection. | PDF p. 4, 15 / p. 323, 334 | Table 1D & Sect. 4.2 | match |
| `1992ApJ...394..320S` | 4 | transitions | 3(1,3)-2(0,2) | 3_1,3 - 2_0,2 (in Table 1D) | PDF p. 4 / p. 323 | Table 1D | match |
| `1994AJ....107..747G` | 0 | target | a Ori | α Ori | PDF p. 2 / p. 748 | Table 1 | match |
| `1994AJ....107..747G` | 0 | species | CO | CO | PDF p. 4 / p. 750 | Sect. 3 & 4 | match |
| `1994AJ....107..747G` | 0 | status | detected | "only α Ori shows clear evidence of superposed CO absorption." | PDF p. 4 / p. 750 | Sect. 4 | match |
| `1994AJ....107..747G` | 0 | transitions | fourth-positive A-X (n,0) bands (n=0,...,9) | "CO 4th Positive A-X system Absorption", "CO Bandheads 8,0 7,0 6,0 5,0 4,0 3,0 2,0 1,0 0,0" | PDF p. 2 / p. 748 | Fig. 1 | match |
| `1994AJ....107..747G` | 1 | target | o 1 CMa | o¹ CMa (Omicron CMa) | PDF p. 2, 4 / p. 748, 750 | Table 1 & Fig. 4 | match |
| `1994AJ....107..747G` | 1 | species | CO | CO | PDF p. 4 / p. 750 | Sect. 3 | match |
| `1994AJ....107..747G` | 1 | status | not_detected | "aside from α Ori, none of the program stars shows unambiguous evidence of CO in its circumstellar shell." | PDF p. 4 / p. 750 | Sect. 3 | match |
| `1994AJ....107..747G` | 1 | transitions | fourth-positive A-X bands | fourth-positive A-X bands | PDF p. 4 / p. 750 | Sect. 3 | match |
| `1994AJ....107..747G` | 2 | target | ePeg | ε Peg (Epsilon Peg) | PDF p. 2, 4 / p. 748, 750 | Table 1 & Fig. 4 | match |
| `1994AJ....107..747G` | 2 | species | CO | CO | PDF p. 4 / p. 750 | Sect. 3 | match |
| `1994AJ....107..747G` | 2 | status | not_detected | "none of the program stars shows unambiguous evidence of CO" | PDF p. 4 / p. 750 | Sect. 3 | match |
| `1994AJ....107..747G` | 2 | transitions | fourth-positive A-X bands | fourth-positive A-X bands | PDF p. 4 / p. 750 | Sect. 3 | match |
| `1994AJ....107..747G` | 3 | target | rj Per | η Per (Eta Per) | PDF p. 2, 4 / p. 748, 750 | Table 1 & Fig. 4 | match |
| `1994AJ....107..747G` | 3 | species | CO | CO | PDF p. 4 / p. 750 | Sect. 3 | match |
| `1994AJ....107..747G` | 3 | status | not_detected | **"While several stars show indications of absorption in several of the bands (e.g., λ Vel and η Per) there is no strong evidence for the consistency between bands seen in α Ori"** — paper distinguishes η Per as showing indications of absorption (tentative/inconclusive), not a flat non-detection. | PDF p. 4 / p. 750 | Sect. 3 | mismatch |
| `1994AJ....107..747G` | 3 | transitions | fourth-positive A-X bands | fourth-positive A-X bands | PDF p. 4 / p. 750 | Sect. 3 | match |
| `1994AJ....107..747G` | 4 | target | A Vel | λ Vel (Lambda Vel) | PDF p. 2, 4 / p. 748, 750 | Table 1 & Fig. 4 | match |
| `1994AJ....107..747G` | 4 | species | CO | CO | PDF p. 4 / p. 750 | Sect. 3 | match |
| `1994AJ....107..747G` | 4 | status | not_detected | **"While several stars show indications of absorption in several of the bands (e.g., λ Vel and η Per) there is no strong evidence for the consistency between bands seen in α Ori"** — paper distinguishes λ Vel as showing indications of absorption (tentative/inconclusive), not a flat non-detection. | PDF p. 4 / p. 750 | Sect. 3 | mismatch |
| `1994AJ....107..747G` | 4 | transitions | fourth-positive A-X bands | fourth-positive A-X bands | PDF p. 4 / p. 750 | Sect. 3 | match |
| `1994AJ....107..747G` | 5 | target | <rCMa | σ CMa (Sigma CMa) | PDF p. 2, 4 / p. 748, 750 | Table 1 & Fig. 4 | match |
| `1994AJ....107..747G` | 5 | species | CO | CO | PDF p. 4 / p. 750 | Sect. 3 | match |
| `1994AJ....107..747G` | 5 | status | not_detected | "none of the program stars shows unambiguous evidence of CO" | PDF p. 4 / p. 750 | Sect. 3 | match |
| `1994AJ....107..747G` | 5 | transitions | fourth-positive A-X bands | fourth-positive A-X bands | PDF p. 4 / p. 750 | Sect. 3 | match |
| `1994MNRAS.270..958Y` | 0 | target | S Per | S Per | PDF p. 12 / p. 969 | Fig. 10 | match |
| `1994MNRAS.270..958Y` | 0 | species | H2O | H2O | PDF p. 13 / p. 970 | Fig. 11 caption | match |
| `1994MNRAS.270..958Y` | 0 | status | detected (maser) | 22-GHz H2O maser detected (Fig. 10, Table 4) | PDF p. 12 / p. 969 | Fig. 10 & Table 4 | match |
| `1994MNRAS.270..958Y` | 0 | transitions | 616-523 | 6_16 - 5_23 22-GHz | PDF p. 1 / p. 958 | Sect. 1 | match |
| `1994MNRAS.270..958Y` | 0 | value: abundance | 4e-4 (none) relative to H2 | **"assumed H2O:H2 abundance of 4 × 10^-4"** from Cooke & Elitzur (1985) model curve plotted on Fig. 11; NOT a measurement for S Per. Maser records should carry no quantities. | PDF p. 13 / p. 970 | Fig. 11 caption | mismatch |
| `1994MNRAS.270..958Y` | 1 | target | VY CMa | VY CMa | PDF p. 3 / p. 960 | Table 1 | match |
| `1994MNRAS.270..958Y` | 1 | species | H2O | H2O | PDF p. 13 / p. 970 | Fig. 11 caption | match |
| `1994MNRAS.270..958Y` | 1 | status | detected (maser) | 22-GHz H2O maser detected (Sect. 3, Table 1, Fig. 11) | PDF p. 3, 13 / p. 960, 970 | Table 1 & Fig. 11 | match |
| `1994MNRAS.270..958Y` | 1 | transitions | 616-523 | 6_16 - 5_23 22-GHz | PDF p. 1 / p. 958 | Sect. 1 | match |
| `1994MNRAS.270..958Y` | 1 | value: abundance | 4e-4 (none) relative to H2 | **"assumed H2O:H2 abundance of 4 × 10^-4"** from Cooke & Elitzur (1985) model curve plotted on Fig. 11; NOT a measurement for VY CMa. Maser records should carry no quantities. | PDF p. 13 / p. 970 | Fig. 11 caption | mismatch |
| `1994MNRAS.270..958Y` | 2 | target | NML Cyg | NML Cyg | PDF p. 13 / p. 970 | Fig. 11 | match |
| `1994MNRAS.270..958Y` | 2 | species | H2O | H2O | PDF p. 13 / p. 970 | Fig. 11 caption | match |
| `1994MNRAS.270..958Y` | 2 | status | detected (maser) | 22-GHz H2O maser detected (Table 4, Fig. 11, Table A6) | PDF p. 13, 19 / p. 970, 976 | Fig. 11 & Table A6 | match |
| `1994MNRAS.270..958Y` | 2 | transitions | 616-523 | 6_16 - 5_23 22-GHz | PDF p. 1 / p. 958 | Sect. 1 | match |
| `1994MNRAS.270..958Y` | 2 | value: abundance | 4e-4 (none) relative to H2 | **"assumed H2O:H2 abundance of 4 × 10^-4"** from Cooke & Elitzur (1985) model curve plotted on Fig. 11; NOT a measurement for NML Cyg. Maser records should carry no quantities. | PDF p. 13 / p. 970 | Fig. 11 caption | mismatch |
| `1996MNRAS.280.1062O` | 0 | target | IRC +10420 | IRC + 10420 | PDF p. 1 / p. 1062 | Title & Abstract | match |
| `1996MNRAS.280.1062O` | 0 | species | 12CO | CO (unspecified isotopologue in paper, implicitly 12CO) | PDF p. 5 / p. 1066 | Table 3 | match |
| `1996MNRAS.280.1062O` | 0 | status | detected | Detections in J=1-0, 2-1, 3-2, 4-3 in Table 3 | PDF p. 5 / p. 1066 | Table 3 | match |
| `1996MNRAS.280.1062O` | 0 | transitions | J=1-0, J=2-1, J=3-2, J=4-3 | J1-0, J2-1, J3-2, J4-3 | PDF p. 5 / p. 1066 | Table 3 | match |
| `1996MNRAS.280.1062O` | 0 | value: abundance | 4e-4 (none) relative to H2 | "a CO abundance relative to H2 of 4 × 10^-4" (assumed input for mass-loss rate formula) | PDF p. 5 / p. 1066 | Sect. 3.2 | match |
| `1996MNRAS.280.1062O` | 0 | value: other | 5e-4 (none) mass-loss rate, M_sun yr-1 | "mass-loss rate of IRC + 10420... is found to be of the order of 5 × 10^-4 M_sun yr^-1 for a distance of 3.5 kpc." | PDF p. 8 / p. 1069 | Sect. 6 (iv) | match |
| `1997MNRAS.287..663H` | 0 | target | VY CMa | VY CMa | PDF p. 1 / p. 663 | Abstract | match |
| `1997MNRAS.287..663H` | 0 | species | SiO | SiO | PDF p. 1 / p. 663 | Abstract | match |
| `1997MNRAS.287..663H` | 0 | status | detected (maser) | Detections of v=1 and 2, J=8-7, 7-6, 6-5 maser lines | PDF p. 1, 3 / p. 663, 665 | Abstract & Sect. 4.1 | match |
| `1997MNRAS.287..663H` | 0 | transitions | v=1 J=8-7, v=2 J=8-7, v=1 J=7-6, v=2 J=7-6, v=1 J=6-5 | v=1 J=8-7 (344.917 GHz), v=2 J=8-7 (342.504 GHz, 3σ tentative), v=1 J=7-6 (301.815 GHz), v=2 J=7-6 (299.704 GHz), v=1 J=6-5 (258.707 GHz) | PDF p. 3 / p. 665 | Sect. 4.1 | match |
| `2003MNRAS.344....1M` | 0 | target | VX Sgr | VX Sgr | PDF p. 1 / p. 1 | Abstract | match |
| `2003MNRAS.344....1M` | 0 | species | H2O | H2O | PDF p. 1 / p. 1 | Abstract | match |
| `2003MNRAS.344....1M` | 0 | status | detected (maser) | "We used MERLIN to observe 22-GHz H2O maser emission from the red supergiant VX Sgr in 1994 and 1999." | PDF p. 1 / p. 1 | Abstract & Sect. 3.1 | match |
| `2003MNRAS.344....1M` | 0 | transitions | 6i6-523 | **6_16 - 5_23** (extraction has OCR typo `"6i6-523"`, reading `1` as `i`) | PDF p. 1 / p. 1 | Sect. 1 | mismatch |

---

## 2. Omissions Found on Scans

Values and molecular observations for atlas targets printed on the scan that are missing from the structured extractions:

| bibcode | target | species | what the scan prints | PDF p. / printed p. | location |
|---|---|---|---|---|---|
| `1992ApJ...394..320S` | IRC +10420 | SO2 | Derived envelope abundance **$f_{\text{SO}_2} = 3.3 \times 10^{-6}$** relative to $\text{H}_2$ ($f_{\text{SO}_2} (10^{-6}) = 3.3$ in Table 3) | PDF p. 6 / p. 325 | Table 3, col. 3 |
| `1992ApJ...394..320S` | IRC +10420 | SiO | The transition list in extraction Record 3 contains `J=5-4 v=0`. On the scan, **only $J=3-2\ (v=0)$** was observed/detected toward IRC +10420 (Table 1B & Sect. 3.3.15). Transition $J=5-4\ (v=0)$ belongs only to VY CMa. | PDF p. 4, 13 / p. 323, 332 | Table 1B & Sect. 3.3.15 |
| `1988ApJ...324.1071M` | GG Car | CO | Table 11 lists CO masses at two epochs: **$M_\text{CO} = 2.9 \times 10^{-9}\ M_\odot$, $M_\text{H} = 3. \times 10^{-7}\ M_\odot$** (1984 Apr) and **$M_\text{CO} = 1.2 \times 10^{-9}\ M_\odot$, $M_\text{H} = 1. \times 10^{-7}\ M_\odot$** (1985 Jan). The extraction omitted the second epoch, reporting only the single 1984 value instead of the range $1.2 \times 10^{-9} - 2.9 \times 10^{-9}\ M_\odot$ (as was done for HR Car and CPD -52°9243). | PDF p. 21 / p. 1091 | Table 11 |

---

## 3. The 1994AJ....107..747G Question

### 3.1 Verbatim Transcriptions from PDF p. 4 (printed p. 750)

**Passage 1 (Section 3, Observations and Reduction, right-hand column, lines 4–15)**:
> *"While several stars show indications of absorption in several of the bands (e.g., $\lambda$ Vel and $\eta$ Per) there is no strong evidence for the consistency between bands seen in $\alpha$ Ori, and we conclude that, aside from $\alpha$ Ori, none of the program stars shows unambiguous evidence of CO in its circumstellar shell. […]"*

**Passage 2 (Section 4, Summary, right-hand column, lines 26–32)**:
> *"Among the cool, low-gravity stars […] only $\alpha$ Ori shows clear evidence of superposed CO absorption. […]"*

### 3.2 Evaluation of Detection Status for $\lambda$ Vel and $\eta$ Per

1. **How the paper presents them**:
   - The authors explicitly partition their sample into three distinct observational outcomes:
     - **Definite detection**: $\alpha$ Ori alone shows *"pronounced absorption features at these wavelengths"* and *"clear evidence of superposed CO absorption"* consistent across all $(n, 0)$ band heads ($n = 0, \dots, 9$).
     - **Indications of absorption / Inconclusive**: $\lambda$ Vel and $\eta$ Per *"show indications of absorption in several of the bands"*, but lack the full band-to-band consistency seen in $\alpha$ Ori because emission lines and noise artifacts crowd the low-resolution IUE spectra.
     - **No evidence / Definite non-detections**: The other program stars ($o^1\text{ CMa}$, $\epsilon\text{ Peg}$, $\sigma\text{ CMa}$) show no absorption features above the continuum.
2. **Atlas Status Assignment**:
   - Marking $\lambda$ Vel (Record 4) and $\eta$ Per (Record 3) as `not_detected` misrepresents the paper's explicit qualification.
   - The paper itself refused to set upper limits (*"No attempt has been made to be more quantitative than this, as, e.g., establishing upper limits to the column density of CO"*).
   - Therefore, the paper presents $\lambda$ Vel and $\eta$ Per as **tentative / inconclusive**, not clear non-detections. Their status in the atlas should be amended from `not_detected` to **`tentative`**.

---

## 4. Summary of Mismatches and Omissions

### Certain Mismatches & Omissions
1. **`1994MNRAS.270..958Y` (Records 0, 1, 2 — S Per, VY CMa, NML Cyg)**:
   - The value `abundance = 4e-4 relative to H2` is **not a measured stellar abundance**. It is an assumed parameter of the Cooke & Elitzur (1985) theoretical collisional quenching model plotted as a reference dashed line in Figure 11. Per atlas protocol, maser-only records carry no quantities. These three quantity entries should be removed.
2. **`1992ApJ...394..320S` (Record 4 — IRC +10420 $\text{SO}_2$)**:
   - **Omission**: Table 3 (PDF p. 6 / p. 325) lists a derived envelope abundance of **$f_{\text{SO}_2} = 3.3 \times 10^{-6}$** relative to $\text{H}_2$. This headline value is missing from the extraction.
3. **`1992ApJ...394..320S` (Record 3 — IRC +10420 SiO)**:
   - **Transition Mismatch**: Record 3 lists `J=5-4 v=0`. Table 1B and Section 3.3.15 show that only $J=3-2\ (v=0)$ was observed and detected in IRC +10420. $J=5-4\ (v=0)$ was observed only in VY CMa. `J=5-4 v=0` should be removed from IRC +10420.
4. **`2003MNRAS.344....1M` (Record 0 — VX Sgr $\text{H}_2\text{O}$)**:
   - **OCR Typo**: Transition was extracted as `6i6-523` due to publisher OCR misreading `1` as `i`. The true printed transition is **$6_{16}-5_{23}$**.
5. **`1994AJ....107..747G` (Records 3 & 4 — $\eta$ Per & $\lambda$ Vel)**:
   - **Status Mismatch**: Both stars are classified as `not_detected`, but the text specifically singles them out as showing *"indications of absorption in several of the bands"*. Their status should be **`tentative`**.

### Likely Mismatches / Minor Inconsistencies
1. **`1988ApJ...324.1071M` (Record 3 — GG Car CO mass)**:
   - Table 11 gives CO mass and gas mass at two epochs: 1984 Apr ($M_\text{CO} = 2.9 \times 10^{-9}\ M_\odot$) and 1985 Jan ($M_\text{CO} = 1.2 \times 10^{-9}\ M_\odot$). The extraction recorded only the single 1984 value (`2.9e-9 M_sun`) rather than the range `1.2e-9 - 2.9e-9 M_sun` adopted for other two-epoch stars in the same table.
