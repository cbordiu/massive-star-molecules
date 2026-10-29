# Brief: independent audit of the publisher-OCR scans

For: Gemini. From: the CSE Atlas integration (2026-10-29).

## What this is and why

The CSE Atlas records molecular detections and non-detections around evolved massive stars,
extracted paper by paper by a language model (`claude-opus-5-5`). Twelve included papers are old scans
whose text comes from the publisher's/ADS OCR (`text_source: scan_ocr`). The extractor read that OCR
text, and our quote check (`pipeline/verify.py`) matches quotes against the same OCR text. So
nothing has yet compared these 55 records with what is actually printed on the page.

Your previous audit of the atlas-OCR'd papers (`OCR-Gemini-validation.md`) found real errors: two
13CO lines stored as CO, and an SiO upper limit missing from a table. Both were confirmed on the
scans and corrected. It also contained slips (η Per given as HD 18391 instead of HD 17506, wrong
author names, a value paired with the wrong OCR string), so every finding will be checked on the
scan before anything changes. Please make your report easy to check: transcribe what you see, and
give the page for everything.

## Your task

Audit the 55 records listed below, in the 12 papers, against the scan images in
`corpus/pdf/<bibcode>.pdf`. For each record, check on the scan:

1. **Target**: the star the paper means (a name garbled by OCR, e.g. Greek letters, counts as fine
   if the star is right; star names were reviewed separately, so only report a record attached to
   the wrong star).
2. **Species**: the exact molecule and isotopologue (watch for lost superscripts: 13CO, C18O, 29SiO,
   and lost subscripts: H2O, C2, C3, TiO2).
3. **Status**: detected / tentative / not_detected, as the paper states it (e.g. "probably",
   "possible", "marginal" means tentative). For maser-only records, check that the line is a maser.
4. **Transitions**: as printed.
5. **Every value**: number, exponent, sign of the limit (< or >), uncertainty and unit, against the
   printed table cell or sentence. Exponents and minus signs are the most common OCR casualties.
6. **Omissions**: for every table or sentence that gives values for an atlas target (the targets
   listed per paper), list each value printed for that target and say whether a record carries it.
   Also report any molecule the paper reports for a listed target (detected, tentative or searched
   for and not found) that has no record at all. The atlas keeps one record per species per target,
   with headline values only (a summary value, a min–max range, or an upper limit for a
   non-detection); it does not want per-line intensities of detected lines.

Page numbers below are 1-based page indices of the PDF file (page 1 is the first page of
`corpus/pdf/<bibcode>.pdf`), not the journal's printed page numbers. Please give both in your
report (e.g. "PDF p. 6 = printed p. 189").

### Also: one open question on 1994AJ....107..747G

The five non-detections in this paper rest on one sentence (PDF p. 4, "none of the program stars
shows unam[biguous] …"). But p. 4 also says something like "…Vel and η Per) there is no strong
evidence for the consistency between bands seen in α Ori". Transcribe both passages in full from
the scan and say whether the paper presents λ Vel and η Per as non-detections, or as
tentative/inconclusive.

## Rules

- **Transcribe, don't paraphrase.** For every discrepancy, quote what the scan prints (up to ~300
  characters), with the PDF page and location (table/row/column, or section and paragraph).
- **No identifications from memory.** Do not add catalogue numbers, author names, rest
  frequencies or spectral types unless they are printed on the page you cite. If you rely on outside
  knowledge (e.g. a line frequency), say so explicitly.
- **Say when you are unsure.** If a cell is illegible on the scan, write "illegible", not a guess.
- **Only write your report.** Do not edit any file in the repository (extractions, overrides,
  site, docs) and do not commit. Write the report to `OCR-Gemini-validation-publisher.md` in the
  repository root.
- Skip star-name recommendations and anything outside these 55 records, except omissions as above.

## Report format

1. A table with **one row per record and per value**, with these columns:
   `bibcode | record # | field | extraction says | scan says (transcribed) | PDF p. / printed p. | location | verdict`.
   Verdict is one of `match`, `mismatch`, `illegible`, or `unsure`.
   A record with no values still gets rows for target, species, status and transitions.
2. A table of **omissions**: `bibcode | target | species | what the scan prints | PDF p. / printed p. | location`.
3. The **1994AJ answer**, with both transcriptions.
4. Below the tables, a short list of the mismatches and omissions you consider certain, and those you
   consider likely.

## The 12 papers and their 55 records

Each value shows: kind = value (limit) unit [page, location]. The page is the PDF page the extractor
cited for that value.

### 1977MNRAS.180...37C — 6 records, 8 PDF pages

Targets as extracted: Ve 2-45, AS 320, MR 82

| # | Target | Species | Status | Transitions | Values (kind = value, limit, unit) | Evidence (page, location) |
|---|---|---|---|---|---|---|
| 0 | Ve 2-45 | C2 | not_detected | — | — | p. 7, Sect. 4.2 |
| 1 | Ve 2-45 | C3 | not_detected | — | — | p. 7, Sect. 4.2 |
| 2 | AS 320 | C2 | not_detected | — | — | p. 7, Sect. 4.2 |
| 3 | AS 320 | C3 | not_detected | — | — | p. 7, Sect. 4.2 |
| 4 | MR 82 | C2 | not_detected | — | — | p. 7, Sect. 4.2 |
| 5 | MR 82 | C3 | not_detected | — | — | p. 7, Sect. 4.2 |

### 1981ApJ...243..184S — 3 records, 13 PDF pages

Targets as extracted: HD 56925

| # | Target | Species | Status | Transitions | Values (kind = value, limit, unit) | Evidence (page, location) |
|---|---|---|---|---|---|---|
| 0 | HD 56925 | CO | detected | J=1-0 | mass = 900 (lower) M_sun [p. 12, Sect. V]; excitation_temperature = 9.0 - 12.0 (range) K [p. 6, Table 1]; column_density = 11.2e16 - 23.0e16 (range) cm-2 [p. 6, Table 1]; isotopic_ratio = 40 (none) [CO]/[13CO] [p. 6, Sect. IIIb] | p. 3, Sect. IIIb |
| 1 | HD 56925 | 13CO | detected | J=1-0 | excitation_temperature = 9.0 - 12.0 (range) K [p. 6, Table 1] | p. 6, Sect. IIIb |
| 2 | HD 56925 | H2O | not_detected (maser) | 22.23508 GHz | integrated_intensity = 3.4 (upper) Jy [p. 3, Sect. IIc] | p. 3, Sect. IIc |

### 1981ApJ...251..181J — 1 record, 9 PDF pages

Targets as extracted: a Ori

| # | Target | Species | Status | Transitions | Values (kind = value, limit, unit) | Evidence (page, location) |
|---|---|---|---|---|---|---|
| 0 | a Ori | CO | detected | J=2-1, J=1-0 | abundance = 2.5e-5 (none) n(CO)/n(H2) [p. 6, Sect. IV]; other = 7e39 (none) s-1 (CO loss rate) [p. 5, Sect. IV]; kinetic_temperature = 70 (none) K [p. 4, Sect. IV]; other = 4e-11 (none) s-1 (unshielded CO photodissociation rate I0(CO), best fit, approximate) [p. 5, Sect. IV] | p. 5, Sect. IV |

### 1988ApJ...324.1071M — 14 records, 28 PDF pages

Targets as extracted: HR Car, CPD -52°9243, CPD -57°2874, GG Car, He 3-1359, BI Cru, AG Car

| # | Target | Species | Status | Transitions | Values (kind = value, limit, unit) | Evidence (page, location) |
|---|---|---|---|---|---|---|
| 0 | HR Car | CO | detected | v=2-0, v=3-1, v=4-2, second overtone (1.6 um), not detected | mass = 8.4e-10 - 1.4e-9 (range) M_sun [p. 21, Table 11]; other = 2000 - 5000 (range) K (vibrational temperature) [p. 15, Sect. III c(iv)]; excitation_temperature = 3000 (none) K [p. 15, Sect. III c(iv)]; other = 1e-7 - 2e-7 (range) M_sun (gas mass associated with CO emission) [p. 21, Table 11] | p. 15, Sect. III c(iv) |
| 1 | CPD -52°9243 | CO | detected | v=2-0, v=3-1, v=4-2, second overtone (1.6 um), not detected | mass = 1.2e-8 - 1.4e-8 (range) M_sun [p. 21, Table 11]; rotational_temperature = 3000 (lower) K [p. 15, Sect. III c(iv)]; other = 2000 - 5000 (range) K (vibrational temperature) [p. 15, Sect. III c(iv)]; excitation_temperature = 3000 (none) K [p. 15, Sect. III c(iv)]; other = 1e-6 - 2e-6 (range) M_sun (gas mass associated with CO emission) [p. 21, Table 11] | p. 14, Sect. III c(iv) |
| 2 | CPD -57°2874 | CO | detected | v=2-0, v=3-1, v=4-2, second overtone (1.6 um), not detected | mass = 6.9e-9 (lower) M_sun [p. 21, Table 11]; rotational_temperature = 3000 (lower) K [p. 15, Sect. III c(iv)]; other = 2000 - 5000 (range) K (vibrational temperature) [p. 15, Sect. III c(iv)]; excitation_temperature = 3000 (none) K [p. 15, Sect. III c(iv)]; other = 8e-7 (lower) M_sun (gas mass associated with CO emission) [p. 21, Table 11] | p. 14, Sect. III c(iv) |
| 3 | GG Car | CO | detected | v=2-0, v=3-1, v=4-2, second overtone (1.6 um), not detected | mass = 2.9e-9 (none) M_sun [p. 21, Table 11]; other = 2000 - 5000 (range) K (vibrational temperature) [p. 15, Sect. III c(iv)]; excitation_temperature = 3000 (none) K [p. 15, Sect. III c(iv)]; other = 3e-7 (none) M_sun (gas mass associated with CO emission) [p. 21, Table 11] | p. 14, Sect. III c(iv) |
| 4 | He 3-1359 | CO | detected | v=2-0, v=3-1, v=4-2, second overtone (1.6 um), not detected | rotational_temperature = 3000 (lower) K [p. 15, Sect. III c(iv)]; other = 2000 - 5000 (range) K (vibrational temperature) [p. 15, Sect. III c(iv)] | p. 14, Sect. III c(iv) |
| 5 | BI Cru | CO | detected | v=2-0, v=3-1, v=4-2, second overtone (1.6 um), not detected | mass = 8.1e-9 (none) M_sun [p. 21, Table 11]; rotational_temperature = 3000 (lower) K [p. 15, Sect. III c(iv)]; other = 2000 - 5000 (range) K (vibrational temperature) [p. 15, Sect. III c(iv)]; excitation_temperature = 3000 (none) K [p. 15, Sect. III c(iv)]; other = 1e-6 (none) M_sun (gas mass associated with CO emission) [p. 21, Table 11] | p. 14, Sect. III c(iv) |
| 6 | AG Car | H2 | not_detected | S(1) | integrated_intensity = 6e-19 (upper) W cm-2 [p. 16, Sect. III c(vi)] | p. 16, Sect. III c(vi) |
| 7 | HR Car | H2 | not_detected | S(1) | — | p. 16, Sect. III c(vi) |
| 8 | CPD -52°9243 | H2 | not_detected | S(1) | — | p. 16, Sect. III c(vi) |
| 9 | CPD -57°2874 | H2 | not_detected | S(1) | — | p. 16, Sect. III c(vi) |
| 10 | GG Car | H2 | not_detected | S(1) | — | p. 16, Sect. III c(vi) |
| 11 | He 3-1359 | H2 | not_detected | S(1) | — | p. 16, Sect. III c(vi) |
| 12 | BI Cru | H2 | not_detected | S(1) | — | p. 16, Sect. III c(vi) |
| 13 | BI Cru | H2O | not_detected | near-IR absorption bands | — | p. 26, Appendix (BI Cru) |

### 1988ApJ...334..639M — 13 records, 18 PDF pages

Targets as extracted: HD 268835, Hen S12, HD 38489, HD 37836, HD 269953, HD 269723, HD 35343, HD 269858f, HD 269006, HD 34664, HD 269217, HD 37974, HD 269599s

| # | Target | Species | Status | Transitions | Values (kind = value, limit, unit) | Evidence (page, location) |
|---|---|---|---|---|---|---|
| 0 | HD 268835 | CO | detected | (2-0), (3-1), (4-2) | excitation_temperature = 3000 - 5000 (range) K [p. 14, Sect. IV b]; mass = 4e-9 - 3e-8 (range) M_sun [p. 14, Sect. IV b] | p. 4, Sect. III |
| 1 | Hen S12 | CO | detected | (2-0), (3-1), (4-2) | excitation_temperature = 3000 - 5000 (range) K [p. 14, Sect. IV b]; mass = 4e-9 - 3e-8 (range) M_sun [p. 14, Sect. IV b] | p. 4, Sect. III |
| 2 | HD 38489 | CO | detected | (2-0), (3-1), (4-2) | excitation_temperature = 3000 - 5000 (range) K [p. 14, Sect. IV b]; mass = 4e-9 - 3e-8 (range) M_sun [p. 14, Sect. IV b] | p. 4, Sect. III |
| 3 | HD 37836 | CO | detected | (2-0), (3-1), (4-2) | excitation_temperature = 3000 - 5000 (range) K [p. 14, Sect. IV b]; mass = 4e-9 - 3e-8 (range) M_sun [p. 14, Sect. IV b] | p. 4, Sect. III |
| 4 | HD 269953 | CO | detected | (2-0), (3-1), (4-2) | excitation_temperature = 3000 - 5000 (range) K [p. 14, Sect. IV b]; mass = 4e-9 - 3e-8 (range) M_sun [p. 14, Sect. IV b] | p. 4, Sect. III |
| 5 | HD 269723 | CO | detected | (2-0), (3-1), (4-2) | excitation_temperature = 3000 - 5000 (range) K [p. 14, Sect. IV b]; mass = 4e-9 - 3e-8 (range) M_sun [p. 14, Sect. IV b] | p. 4, Sect. III |
| 6 | HD 35343 | CO | not_detected | (2-0), (3-1), (4-2) | — | p. 15, Sect. V |
| 7 | HD 269858f | CO | not_detected | (2-0), (3-1), (4-2) | — | p. 15, Sect. V |
| 8 | HD 269006 | CO | not_detected | (2-0), (3-1), (4-2) | integrated_intensity = 3e-21 (upper) W cm-2 [p. 4, Sect. III] | p. 15, Sect. V |
| 9 | HD 34664 | CO | not_detected | (2-0), (3-1), (4-2) | — | p. 15, Sect. IV c |
| 10 | HD 269217 | CO | not_detected | (2-0), (3-1), (4-2) | — | p. 15, Sect. IV c |
| 11 | HD 37974 | CO | not_detected | (2-0), (3-1), (4-2) | — | p. 15, Sect. IV c |
| 12 | HD 269599s | CO | not_detected | (2-0), (3-1), (4-2) | — | p. 15, Sect. IV c |

### 1989ApJ...336..822K — 1 record, 10 PDF pages

Targets as extracted: VX Sgr

| # | Target | Species | Status | Transitions | Values (kind = value, limit, unit) | Evidence (page, location) |
|---|---|---|---|---|---|---|
| 0 | VX Sgr | CO | detected | J=2-1 | other = 1.5e-5 (none) mass-loss rate (M_sun yr-1) [p. 8, Sect. III.c.i]; abundance = 3e-4 (none) n(CO)/n(H2) [p. 5, Sect. III.a] | p. 8, Sect. III.c.i |

### 1992ApJ...394..320S — 5 records, 20 PDF pages

Targets as extracted: VY CMa, IRC +10420

| # | Target | Species | Status | Transitions | Values (kind = value, limit, unit) | Evidence (page, location) |
|---|---|---|---|---|---|---|
| 0 | VY CMa | SO | detected | 6(5)-5(4), 8(8)-7(7) | excitation_temperature = 35-50 (range) K [p. 11, Sect. 3.3.8]; abundance = 3e-6 - 3e-5 (range) relative to H2 [p. 11, Sect. 3.3.8] | p. 10, Sect. 3.3.8 |
| 1 | VY CMa | SiO | detected | J=5-4 v=0, J=8-7 v=0 | — | p. 10, Fig. 7 caption |
| 2 | IRC +10420 | SO | detected | 4(3)-3(2), 6(5)-5(4) | excitation_temperature = 10-30 (range) K [p. 14, Sect. 3.3.15]; abundance = 0.5e-6 - 3e-6 (range) relative to H2 [p. 14, Sect. 3.3.15] | p. 13, Sect. 3.3.15 |
| 3 | IRC +10420 | SiO | detected | J=3-2 v=0, J=5-4 v=0 | — | p. 13, Sect. 3.3.15 |
| 4 | IRC +10420 | SO2 | detected | 3(1,3)-2(0,2) | — | p. 15, Sect. 4.2 |

### 1994AJ....107..747G — 6 records, 4 PDF pages

Targets as extracted: a Ori, o 1 CMa, ePeg, rj Per, A Vel, <rCMa

| # | Target | Species | Status | Transitions | Values (kind = value, limit, unit) | Evidence (page, location) |
|---|---|---|---|---|---|---|
| 0 | a Ori | CO | detected | fourth-positive A-X (n,0) bands (n=0,...,9) | — | p. 4, Sect. 4 |
| 1 | o 1 CMa | CO | not_detected | fourth-positive A-X bands | — | p. 4, Sect. 3 |
| 2 | ePeg | CO | not_detected | fourth-positive A-X bands | — | p. 4, Sect. 3 |
| 3 | rj Per | CO | not_detected | fourth-positive A-X bands | — | p. 4, Sect. 3 |
| 4 | A Vel | CO | not_detected | fourth-positive A-X bands | — | p. 4, Sect. 3 |
| 5 | <rCMa | CO | not_detected | fourth-positive A-X bands | — | p. 4, Sect. 3 |

### 1994MNRAS.270..958Y — 3 records, 19 PDF pages

Targets as extracted: S Per, VY CMa, NML Cyg

| # | Target | Species | Status | Transitions | Values (kind = value, limit, unit) | Evidence (page, location) |
|---|---|---|---|---|---|---|
| 0 | S Per | H2O | detected (maser) | 616-523 | abundance = 4e-4 (none) relative to H2 [p. 13, Fig. 11 caption] | p. 12, Fig. 10 caption |
| 1 | VY CMa | H2O | detected (maser) | 616-523 | abundance = 4e-4 (none) relative to H2 [p. 13, Fig. 11 caption] | p. 3, Sect. 3 |
| 2 | NML Cyg | H2O | detected (maser) | 616-523 | abundance = 4e-4 (none) relative to H2 [p. 13, Fig. 11 caption] | p. 19, Table A6 |

### 1996MNRAS.280.1062O — 1 record, 9 PDF pages

Targets as extracted: IRC +10420

| # | Target | Species | Status | Transitions | Values (kind = value, limit, unit) | Evidence (page, location) |
|---|---|---|---|---|---|---|
| 0 | IRC +10420 | 12CO | detected | J=1-0, J=2-1, J=3-2, J=4-3 | abundance = 4e-4 (none) relative to H2 [p. 5, Sect. 3.2]; other = 5e-4 (none) mass-loss rate, M_sun yr-1 (of the order of) [p. 8, Sect. 6 (iv)] | p. 1, Abstract |

### 1997MNRAS.287..663H — 1 record, 8 PDF pages

Targets as extracted: VY CMa

| # | Target | Species | Status | Transitions | Values (kind = value, limit, unit) | Evidence (page, location) |
|---|---|---|---|---|---|---|
| 0 | VY CMa | SiO | detected (maser) | v=1 J=8-7, v=2 J=8-7, v=1 J=7-6, v=2 J=7-6, v=1 J=6-5 | — | p. 3, Sect. 4.1 |

### 2003MNRAS.344....1M — 1 record, 12 PDF pages

Targets as extracted: VX Sgr

| # | Target | Species | Status | Transitions | Values (kind = value, limit, unit) | Evidence (page, location) |
|---|---|---|---|---|---|---|
| 0 | VX Sgr | H2O | detected (maser) | 6i6-523 | — | p. 3, Sect. 3.1 |
