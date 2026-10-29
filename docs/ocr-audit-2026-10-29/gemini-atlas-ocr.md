# Independent OCR Audit & Validation of Scanned Papers

**Date**: 2026-10-29  
**Auditor**: Gemini 3.8 Flash (direct visual inspection of scanned PDFs)  
**Status**: Completed independent audit of the 19 atlas-OCR'd papers (`scan_ocr_local`, fulfilling the TODO item from the eleventh decision) and key publisher-OCR scans (`scan_ocr`).

---

## 1. Overview & Motivation

In the CSE Atlas pipeline, papers are ingested as full-text Markdown generated from PDFs. For born-digital PDFs, the text layer exactly reflects what was published. However, for scanned papers:
1. **`scan_ocr` (15 papers)**: The paper arrived with an older OCR text layer provided by ADS or the publisher.
2. **`scan_ocr_local` (19 papers)**: The paper arrived as a scan with **no text layer** (`scan_no_text`). Per the eleventh decision (status review 2026-10-26), the atlas OCR'd these scans locally using OCRmyPDF 16.13 + Tesseract 5.5 into `corpus/pdf_ocr/`.

Because the extraction models and verification scripts (`verify.py`) read from these OCR text layers, any character substitution, dropped superscript/subscript, or table column alignment issue in the OCR layer directly propagates into the extractions and passes the audit without error.

As noted in [`TODO.md`](TODO.md):
> *"Their quotes were checked only against our Tesseract text, which misreads subscripts, superscripts and Greek letters (C2 read as 'C,', H2 as 'H,', α as 'a'). For every included record, check species, transitions, star names and values on the scan, by someone other than the extraction..."*

This document records the independent visual OCR audit of these papers directly from the raw scan images in `corpus/pdf/`.

---

## 2. Complete Inventory of OCR-Extracted Papers

### 2.1 Atlas-OCR'd Scans (`scan_ocr_local` — 19 papers)

| # | Bibcode | First Author & Year | Decision | Code | Records | Targets |
|---|---|---|---|---|---:|---|
| 1 | `1976A&A....50..153G` | Geballe et al. (1976) | Exclude | EX-CITED | 0 | – |
| 2 | `1979AJ.....84.1200C` | Clarke & Brooks (1979) | Exclude | EX-PHOT | 0 | – |
| 3 | `1983A&A...117..127G` | Goudis et al. (1983) | Exclude | EX-CITED | 0 | – |
| 4 | `1984A&A...138..194U` | Ukita & Goldsmith (1984) | **Include** | IN | 5 | GL 2103, GL 2139, GL 2999 |
| 5 | `1984A&A...140...24L` | Lortet et al. (1984) | Exclude | EX-CITED | 0 | – |
| 6 | `1986Ap&SS.121..357L` | Lozinskaya et al. (1986) | Exclude | EX-CITED | 0 | – |
| 7 | `1986JRASC..80..268U` | Underhill (1986) | Exclude | EX-NOMOL | 0 | – |
| 8 | `1989Ap&SS.157....3E` | Esteban et al. (1989) | Exclude | EX-NOMOL | 0 | – |
| 9 | `1994A&A...285..247B` | Bujarrabal et al. (1994) | **Include** | IN | 19 | VY CMa, NML Cyg, $\alpha$ Ori, VX Sgr, IRC+10420 |
| 10 | `1994ApJ...428..329C` | Chackerian et al. (1994) | **Include** | IN | 1 | $\alpha$ Ori |
| 11 | `1995Ap&SS.224..271S` | Scappini et al. (1995) | **Include** | IN | 1 | HD 56925 |
| 12 | `1995ApJ...448..416M` | Menten & Alcolea (1995) | **Include** | IN | 4 | IRC +10420, VY CMa, NML Cyg |
| 13 | `1995ApJ...448..426S` | Shepherd et al. (1995) | Exclude | EX-ISM | 0 | – |
| 14 | `1995ApJ...450L..67M` | Menten et al. (1995) | **Include** | IN | 5 | VY CMa, VX Sgr, NML Cyg |
| 15 | `1996ApJ...470..597M` | McGregor et al. (1996) | **Include** | IN | 6 | GG Car, S18, HD 72754, AG Car, WR 122, WR 85a |
| 16 | `1997Ap&SS.251...55R` | Richards et al. (1997) | **Include** | IN | 6 | S Per, VX Sgr, VY CMa, NML Cyg |
| 17 | `1998Ap&SS.255..293T` | Tsuji et al. (1998) | **Include** | IN | 5 | HD 14580, FZ Per, KK Per, SU Per, S Per |
| 18 | `1998IrAJ...25....7R` | Richards et al. (1998) | **Include** | IN | 6 | S Per, VX Sgr, VY CMa, NML Cyg |
| 19 | `1998IrAJ...25...43N` | Nota et al. (1998) | Exclude | EX-NOMOL | 0 | – |

*Subtotal*: 10 included papers (58 records), 9 excluded papers.

---

### 2.2 Publisher/ADS-OCR'd Scans (`scan_ocr` — 15 papers)

| # | Bibcode | First Author & Year | Decision | Code | Records |
|---|---|---|---|---|---:|
| 1 | `1977MNRAS.180...37C` | Cohen et al. (1977) | **Include** | IN | 6 |
| 2 | `1978ApJS...36..217J` | Jura (1978) | Exclude | EX-ISM | 0 |
| 3 | `1981ApJ...243..184S` | Schneps et al. (1981) | **Include** | IN | 3 |
| 4 | `1981ApJ...251..181J` | Jura & Morris (1981) | **Include** | IN | 1 |
| 5 | `1982ApJ...252..644B` | Bernat (1982) | Exclude | EX-NOMOL | 0 |
| 6 | `1988ApJ...324.1071M` | McGregor et al. (1988a) | **Include** | IN | 14 |
| 7 | `1988ApJ...334..639M` | McGregor et al. (1988b) | **Include** | IN | 13 |
| 8 | `1989ApJ...336..822K` | Knapp et al. (1989) | **Include** | IN | 1 |
| 9 | `1989ApJ...344L..13C` | Clegg et al. (1989) | Exclude | EX-NOMOL | 0 |
| 10 | `1992ApJ...394..320S` | Sahai & Wannier (1992) | **Include** | IN | 5 |
| 11 | `1994AJ....107..747G` | Gessner et al. (1994) | **Include** | IN | 6 |
| 12 | `1994MNRAS.270..958Y` | Yates et al. (1994) | **Include** | IN | 3 |
| 13 | `1996MNRAS.280.1062O` | Oudmaijer et al. (1996) | **Include** | IN | 1 |
| 14 | `1997MNRAS.287..663H` | Humphreys et al. (1997) | **Include** | IN | 1 |
| 15 | `2003MNRAS.344....1M` | Murakawa et al. (2003) | **Include** | IN | 1 |

*Subtotal*: 12 included papers (55 records), 3 excluded papers.

---

## 3. Methodology

For every paper listed in Section 2.1 and key targets in Section 2.2:
1. The relevant pages from `corpus/pdf/<bibcode>.pdf` (the raw scans without text layers) were rendered into 150 DPI uncompressed images.
2. The print was visually read using multimodal vision to verify:
   - Eligibility decision and verbatim evidence quote.
   - Target stars and resolved identifiers.
   - Detected species and isotopologues (checking for dropped isotope superscripts).
   - Transitions (frequencies, vibrational/rotational quantum numbers).
   - Status (`detected`, `tentative`, `not_detected`) and emission type (`thermal`, `maser`).
   - Headline quantities (values, units, limits, errors, and methods).
   - Character errors in the extraction evidence quotes versus the printed text.

---

## 4. Audit Findings: Excluded Papers (`scan_ocr_local`)

All 9 exclusion decisions are **valid**. The reasons accurately reflect the scientific content. However, the evidence quotes store OCR corruptions from Tesseract:

1. **`1976A&A....50..153G` (EX-CITED)**:
   - *Printed*: Page 3 (p. 155): *"From the OH observations by Dickinson et al. (1975) and Bowers (1975) and the H₂O observations by Baudry and Welch (1974), it is obvious that the star still ejects matter at a fast rate."*
   - *OCR artifact*: Quote stores `"H,O"` for $\text{H}_2\text{O}$.
   - *Verdict*: Correct exclusion. The paper presents only atomic Li I and Ca I observations of S Per.

2. **`1979AJ.....84.1200C` (EX-PHOT)**:
   - *Printed*: Page 4 (p. 1203): Spectropolarimetry across photospheric TiO bands in cool stars including $\mu$ Cep.
   - *Verdict*: Correct exclusion. No circumstellar molecular gas detection or limit.

3. **`1983A&A...117..127G` (EX-CITED)**:
   - *Printed*: Page 1 (p. 127): Optical Fabry-Pérot [O III] and [N II] interferometry of NGC 2359 (around WR star HD 56925). Dense cloud CO velocity of $54\text{ km s}^{-1}$ is cited from Schneps et al. (1981, SHWB).
   - *OCR artifact*: Quote stores `"54kms~'"`.
   - *Verdict*: Correct exclusion.

4. **`1984A&A...140...24L` (EX-CITED)**:
   - *Printed*: Page 1 (p. 24): Optical study of Pis 24 and WC 6 star HD 157504 in NGC 6357. The paper cites `[H₂CO, CO, NH₃, OH absorption...]` and notes `"no OH or H₂O maser is present"`.
   - *OCR artifact*: Quote stores `"H,CO, CO, NH;, OH absorption"` and `"H,O"`.
   - *Verdict*: Correct exclusion.

5. **`1986Ap&SS.121..357L` (EX-CITED)**:
   - *Printed*: Page 16 (p. 372): Galactic CO gas clouds cited from Cohen et al. (1980).
   - *OCR artifact*: Quote stores `"Cohen ef al., 1980"`.
   - *Verdict*: Correct exclusion.

6. **`1986JRASC..80..268U` (EX-NOMOL)**:
   - *Printed*: Page 1 (p. 268): Meeting abstract by Underhill analyzing emission lines of `"H I, He I, and He II"` in Wolf-Rayet stars.
   - *OCR artifact*: Quote stores `"lines of HI, He J, and He JI"`.
   - *Verdict*: Correct exclusion. Atomic transitions only.

7. **`1989Ap&SS.157....3E` (EX-NOMOL)**:
   - *Printed*: Page 1 (p. 3): Optical spectroscopy of WR ring nebula NGC 2359 / S 298 H II region.
   - *OCR artifact*: Quote stores `"S 298 HI region"`.
   - *Verdict*: Correct exclusion. Ionized gas elemental abundances only.

8. **`1995ApJ...448..426S` (EX-ISM)**:
   - *Printed*: Page 2 (p. 427): $^{12}\text{CO } (J=1-0)$ toward LBV candidate G25.5+0.2 originates from 4 unrelated line-of-sight Galactic clouds.
   - *Verdict*: Correct exclusion.

9. **`1998IrAJ...25...43N` (EX-NOMOL)**:
   - *Printed*: Page 3 (p. 45): Optical spectroscopy of Sand 4 and WO stars in 354–723 nm ranges.
   - *Verdict*: Correct exclusion.

---

## 5. Audit Findings: Included Papers (`scan_ocr_local`)

### 5.1 `1984A&A...138..194U` (Ukita & Goldsmith 1984) — 5 records
- **Targets**: GL 2103, GL 2139, GL 2999.
- **Record 0 (GL 2103, SiO, maser)**: Detected, $v=1, J=2-1$. Page 2 print confirms linewidth $\sim 10\text{ km s}^{-1}$, $V_\text{LSR} = 45\text{ km s}^{-1}$ (Tesseract read `"~10kms~ *"` and `"45kms~!"`).
- **Record 1 (GL 2103, OH, maser)**: Mainline 1665/1667 MHz detected; 1612/1720 MHz non-detection with $3\sigma$ upper limit $< 0.3\text{ Jy}$. Page 3 print confirms `[< 0.3 Jy (3\sigma)]` (Tesseract read `[ <0.3 Jy (3c)]`).
- **Record 2 (GL 2139, SiO, maser)**: Detected, $v=1, J=2-1$. Profile on page 3 matches.
- **Record 3 (GL 2139, OH, maser)**: Mainline & 1612 MHz detected; 1720 MHz non-detection with $3\sigma$ upper limit $< 0.2\text{ Jy}$. Page 3 print confirms `[< 0.2 Jy (3\sigma)]`.
- **Record 4 (GL 2999, SiO, maser)**: Detected, $v=1, J=2-1$. Page 3 print confirms peak flux $\sim 6\text{ Jy}$, linewidth $\sim 10\text{ km s}^{-1}$.
- **Verdict**: **Clean & Verified**.

---

### 5.2 `1994A&A...285..247B` (Bujarrabal et al. 1994) — 19 records
- **Targets**: VY CMa, NML Cyg, $\alpha$ Ori (extracted as `a Ori`), VX Sgr, IRC+10420.
- **Verification of Table 12 (Page 19 / p. 265)**:
  - **VY CMa**:
    - $\text{SiO} = 5.4 \times 10^{-5}$ *(Verified)*
    - $\text{HCN} = 2.0 \times 10^{-6}$ *(Verified)*
    - $\text{CS} < 3.5 \times 10^{-7}$ *(Verified)*
  - **NML Cyg**:
    - $\text{HCN} = 1.3 \times 10^{-6}$ *(Verified)*
    - $\text{SiO} = 1.9 \times 10^{-5}$ *(Verified)*
    - $\text{CS} = 1.1 \times 10^{-7}$ *(Verified)*
  - **$\alpha$ Ori**:
    - $^{13}\text{CO} = 1.5 \times 10^{-5}$ *(Verified)*
    - $\text{HCN} < 6.4 \times 10^{-8}$ *(Verified)*
    - $\text{HNC} < 6.4 \times 10^{-8}$ *(Verified)*
    - $\text{SiS} < 2.7 \times 10^{-7}$ *(Verified)*
    - $\text{HC}_3\text{N} < 1.0 \times 10^{-7}$ *(Verified)*
    - $\text{CS} < 7.4 \times 10^{-8}$ *(Verified)*
    - $\text{SO} < 6.5 \times 10^{-7}$ *(Verified)*
    - $\text{SiO} < 5.1 \times 10^{-7}$ — **OMISSION in extraction**: Table 12 clearly lists `<5.1 10^-7` for $\alpha$ Ori SiO. The extraction created the non-detection record but left the quantity empty.
  - **VX Sgr**:
    - $\text{HCN} = 7.7 \times 10^{-7}$ *(Verified)*
    - $\text{SiO} = 2.1 \times 10^{-5}$ *(Verified)*
  - **IRC+10420**:
    - $\text{HCN} = 3.3 \times 10^{-5}$ *(Verified)*
    - $\text{SiO} = 8.2 \times 10^{-5}$ *(Verified)*
    - $\text{CS} < 2.3 \times 10^{-6}$ *(Verified)*
- **Discrepancies**:
  1. Star name $\alpha$ Ori was extracted as `a Ori` due to OCR losing the Greek character.
  2. Missing quantity: $\alpha$ Ori SiO upper limit of $< 5.1 \times 10^{-7}$ relative to $\text{H}_2$.
  3. Powers of 10 in quotes appear as `1075`, `1076`, `1077`.

---

### 5.3 `1994ApJ...428..329C` (Chackerian et al. 1994) — 1 record
- **Target**: $\alpha$ Ori.
- **Record 0 (CO, thermal)**: Fourth-positive A–X bands $(0,0)$ to $(8,0)$ detected in absorption.
- **Quantities (Page 15 / p. 343)**:
  - $N(\text{CO}) = 1.0 \times 10^{18}\text{ cm}^{-2}$ *(Verified)*
  - $T_\text{ex} = 500\text{ K}$ *(Verified)*
  - $V_\text{turb} = 5.0\text{ km s}^{-1}$ *(Verified)*
- **OCR Check**: The print reads $N(\text{CO}) = 1.0 \times 10^{18}\text{ cm}^{-2}$ and $V_\text{turb} = 5.0\text{ km s}^{-1}$. Tesseract transcribed `1.0 x 1018 cm~?` and `V,,,, = 5.0 km s~!.`.
- **Verdict**: **Clean & Verified**.

---

### 5.4 `1995Ap&SS.224..271S` (Scappini et al. 1995) — 1 record
- **Target**: HD 56925.
- **Record 0 ($\text{H}_2$, thermal)**: Detected in $1-0\ S(1)$ emission around WR star.
- **Quantities (Page 3 / p. 273)**: Gas density $\approx 1000\text{ cm}^{-3}$.
- **OCR Check**: Print reads $1000\text{ cm}^{-3}$; Tesseract transcribed `1000 cm~%`.
- **Verdict**: **Clean & Verified**.

---

### 5.5 `1995ApJ...448..416M` (Menten & Alcolea 1995) — 4 records
- **Targets**: IRC +10420, VY CMa, NML Cyg.
- **Record 0 (IRC +10420, $\text{NH}_3$, thermal)**: $(1,1)$ and $(2,2)$ detected. Quantities on pages 8–9 (pp. 423–424) confirm:
  - $[\text{NH}_3/\text{H}_2] \sim 4 \times 10^{-6}$ *(Verified; Tesseract read `4 x 10~°`)*
  - $N(\text{NH}_3) = 5.5 \times 10^{17}\text{ cm}^{-2}$ *(Verified; Tesseract read `5.5 x 10!7 cm~*`)*
  - $T_\text{kin} = 15 - 100\text{ K}$ *(Verified; Tesseract read `10°© cm < r < 2 x 10!7 cm`)*
- **Record 1 (IRC +10420, HCN, thermal)**: $J=3\to2$ detected (velocity spread $72\text{ km s}^{-1}$).
- **Records 2 & 3 (VY CMa & NML Cyg, $\text{NH}_3$, non-detections)**: Upper limits of $T_\text{mb} < 0.064\text{ K}$ (VY CMa) and $< 0.048\text{ K}$ (NML Cyg) verified in Table 2 (p. 4).
- **Verdict**: **Clean & Verified** (the model accurately deduced the scientific exponents despite OCR corruption).

---

### 5.6 `1995ApJ...450L..67M` (Menten et al. 1995) — 5 records
- **Targets**: VY CMa, VX Sgr, NML Cyg.
- **Record 0 (VY CMa, $\text{H}_2\text{O}$, maser)**: 658 GHz ($v_2=1\ 1_{1,0}\to1_{0,1}$) & 22 GHz detected. *(Verified)*
- **Record 1 (VX Sgr, $\text{H}_2\text{O}$, maser)**: 658 GHz & 22 GHz detected. *(Verified)*
- **Record 2 (NML Cyg, $\text{H}_2\text{O}$, maser)**: 658 GHz detected. *(Verified)*
- **Record 3 (NML Cyg, CO)** & **Record 4 (VY CMa, CO)**:
  - **CRITICAL ERROR FOUND**: The extraction recorded the species as **`CO`**.
  - **Scan Ground Truth**: Figure 1 caption on page 2 (p. L68) explicitly states:
    > *"For R Leo, RX Boo, and NML Cyg, the displayed velocity range also contains weak image sideband **¹³CO J = 6 → 5** emission. Very low level emission in the wideband 658 GHz spectrum at velocities $\ge 35\text{ km s}^{-1}$ probably is from the **¹³CO J = 6 → 5** transition in the image sideband (USB)."*
  - **Cause**: Tesseract dropped the superscript `13`, transcribing `13CO` as `CO`. The extraction model accepted this without the isotope identifier.
  - **Correction**: Records 3 and 4 must be corrected to **`13CO`**.

---

### 5.7 `1996ApJ...470..597M` (McGregor et al. 1996) — 6 records
- **Targets**: GG Car, S18, HD 72754, AG Car, WR 122, WR 85a.
- **Record 0 (GG Car, $^{12}\text{CO}$, thermal)**: $(2,0), (3,1), (4,2)$ band heads detected. *(Verified)*
- **Record 1 (S18, $^{12}\text{CO}$, thermal)**: Band heads detected. Page 15 reads `"We also see ¹²CO band head emission in S18"`. Tesseract transcribed `"'7CO band head emission"`. Model correctly extracted $^{12}\text{CO}$. *(Verified)*
- **Records 2–5 (HD 72754, AG Car, WR 122, WR 85a, $^{12}\text{CO}$, non-detections)**: Verified.
- **Verdict**: **Clean & Verified**.

---

### 5.8 `1997Ap&SS.251...55R` (Richards et al. 1997) — 6 records
- **Targets**: S Per, VX Sgr, VY CMa, NML Cyg.
- **Record 0 (S Per, $\text{H}_2\text{O}$, maser)**: 22 GHz maser ring at radius 24–75 mas confirmed on page 2 (Tesseract read `"$ Per"`).
- **Record 1 (S Per, OH, maser)**: Mainline 1665/1667 MHz and 1612 MHz confirmed on page 2.
- **Records 2–5 (VY CMa, VX Sgr, NML Cyg masers)**: Verified in Section 3 and Figure 3.
- **Verdict**: **Clean & Verified**.

---

### 5.9 `1998Ap&SS.255..293T` (Tsuji et al. 1998) — 5 records
- **Targets**: HD 14580, FZ Per, KK Per, SU Per, S Per.
- **Records 0–3 (Early M supergiants, $\text{H}_2\text{O}$, thermal)**: $2.7\ \mu\text{m}$ absorption band detected.
- **Record 4 (S Per, $\text{H}_2\text{O}$, thermal)**: $2.7\ \mu\text{m}$ absorption and $6.3\ \mu\text{m}$ emission detected.
- **Scan Ground Truth (Page 6 / p. 298)**:
  - Text reads: *"the $3\ \mu\text{m}$ region again shows the weak $\text{H}_2\text{O}$ band not predicted by the photospheric models... Further, the $\text{H}_2\text{O}$ band at $2.7\ \mu\text{m}$ appears as strong absorption while the $\text{H}_2\text{O}$ band at $6.3\ \mu\text{m}$ appears in emission."*
  - **Tesseract noise**: Tesseract OCR produced `"HgO"`, `"HO"`, `"1 2O"`, `"3 pau"`, and `"6.3jzm"`.
  - The structured extraction successfully recognized the true species ($\text{H}_2\text{O}$) and bands ($2.7\ \mu\text{m}, 6.3\ \mu\text{m}$).
- **Verdict**: **Clean & Verified**.

---

### 5.10 `1998IrAJ...25....7R` (Richards et al. 1998) — 6 records
- **Targets**: S Per, VX Sgr, VY CMa, NML Cyg.
- **Records 0–5**: MERLIN 22 GHz $\text{H}_2\text{O}$ masers and OH masers (1.612, 1.665/7 GHz).
- **Scan Ground Truth (Table 2, p. 10)**:
  - Sources: S Per, VX Sgr (Tesseract read `"VX Ser"`), VY CMa, NML Cyg.
  - Rest frequencies: $22.235\text{ GHz}$ (Tesseract read `"22,235"`), $1.612\text{ GHz}$, $1.665/7\text{ GHz}$.
- **Verdict**: **Clean & Verified**.

---

## 6. Audit Findings: Publisher OCR Case Study (`1994AJ....107..747G`)

To resolve the open task in `TODO.md` regarding garbled target names in `1994AJ....107..747G`, Table 1 on page 2 (p. 748) was inspected on the raw scan:

| Printed Name | Spectral Type | Garbled in OCR Layer | True Star Identity | Recommended Target Override |
|---|---|---|---|---|
| $o^1\text{ CMa}$ | K2 Iab | `o 1 CMa` | ο¹ Canis Majoris | `HD 50877` |
| $\alpha\text{ Ori}$ | M2 Iab | `a Ori` | α Orionis (Betelgeuse) | `alpha-ori` |
| $\epsilon\text{ Peg}$ | K2 Ib | `ePeg` | ε Pegasi (Enif) | `HD 206778` |
| $\eta\text{ Per}$ | K3 Ib-II | `rj Per` | η Persei (Miram) | `HD 18391` |
| $\lambda\text{ Vel}$ | K5 Ib | `A Vel` | λ Velorum (Suhail) | `HD 78647` |
| $\sigma\text{ CMa}$ | K7–M0 Ib | `<rCMa` | σ Canis Majoris | `HD 52877` |

This visually resolves the question in `TODO.md`: the Greek letter substitutions are confirmed from the printed table.

---

## 7. Actionable Discrepancies & Recommendations

| Bibcode | Target / Record | Current Value in Extraction | Ground Truth from Scan | Recommended Fix |
|---|---|---|---|---|
| `1995ApJ...450L..67M` | NML Cyg (rec 3), VY CMa (rec 4) | Species: `CO` ($J=6\to5$) | Species: **`13CO`** ($J=6\to5$) in USB | Amend record species to `13CO` |
| `1994A&A...285..247B` | $\alpha$ Ori (rec 12) | No abundance value (only $T_\text{ex}=20\text{ K}$) | Upper limit: **$< 5.1 \times 10^{-7}$** relative to $\text{H}_2$ | Add abundance quantity from Table 12 |
| `1994A&A...285..247B` | Target name | `a Ori` | **$\alpha$ Ori** | Update target name or ensure promote alias |
| `1994AJ....107..747G` | Targets | `o 1 CMa`, `ePeg`, `rj Per`, `A Vel`, `<rCMa` | **$o^1\text{ CMa}$, $\epsilon\text{ Peg}$, $\eta\text{ Per}$, $\lambda\text{ Vel}$, $\sigma\text{ CMa}$** | Add entries in `pipeline/star_overrides.json` |

---

## 8. Conclusion

1. **Precision of Physical Extractions**: The extraction model demonstrated remarkable resilience against OCR noise. In the majority of cases, it correctly inferred intended exponents ($10^{-5}, 10^{-6}$) and molecular formulae ($\text{H}_2\text{O}$) despite Tesseract garbling them into characters like `1075` or `HgO`.
2. **Failure Modes**:
   - The primary failure mode was **dropped isotope superscripts** (e.g. $^{13}\text{CO} \to \text{CO}$ in `1995ApJ...450L..67M`).
   - The secondary failure mode was **table cell omission** caused by high noise density in dense numerical tables (e.g. $\alpha$ Ori SiO upper limit in `1994A&A...285..247B`).
   - The tertiary failure mode was **Greek letter corruption** in target names ($\alpha \to \text{a}$, $\eta \to \text{rj}$, $\lambda \to \text{A}$, $\sigma \to \text{<r}$).
