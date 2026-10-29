# Independent audit of the OCR'd papers (2026-10-29)

The 22 included papers whose text is OCR, 113 records in all, were read against their scans
by a model other than the extractor. The extractor was `claude-opus-5-5`, and `verify.py` matches
quotes against the same OCR text it read, so until now nothing had compared these records with
the printed page. This closes the TODO item from the status review (eleventh decision).

- **Auditor:** Gemini, reading the scans in `corpus/pdf/`. It produced two reports:
  - [`gemini-atlas-ocr.md`](gemini-atlas-ocr.md): the 10 papers OCR'd by the atlas
    (`scan_ocr_local`, 58 records);
  - [`gemini-publisher-ocr.md`](gemini-publisher-ocr.md): the 12 papers with publisher OCR
    (`scan_ocr`, 55 records). It was written from [`brief-publisher-ocr.md`](brief-publisher-ocr.md):
    one row per record and per value, transcriptions, and omissions.
- **Integration:** `claude-opus-5-5` checked every flagged item on the rendered scan, against two
  separate pieces of evidence, before any change. Changes went through `pipeline/amend.py`, which
  keeps the extractor's value and logs each change to `extractions/integration_log.jsonl`.
- **Decisions:** by cbordiu.

In the second report, two transcriptions were shortened with "[…]" to keep quotes under ~300
characters. Nothing else was edited.

## Corrections made

| Paper | Record | Change | Evidence on the scan |
|---|---|---|---|
| 1995ApJ...450L..67M | 3, 4 (NML Cyg, VY CMa) | species CO → 13CO | Fig. 1 caption and panels "13CO (USB)"; Sect. 2 gives 661.0673 GHz |
| 1994A&A...285..247B | 12 (α Ori, SiO) | added abundance < 5.1e-7 | Table 12, α Ori row, SiO column |
| 1994MNRAS.270..958Y | 0–2 (S Per, VY CMa, NML Cyg, H2O maser) | dropped abundance 4e-4 | Fig. 11 caption: an assumed value of the quenching model; maser records carry no quantities (v5) |
| 1992ApJ...394..320S | 4 (IRC +10420, SO2) | added abundance 3.3e-6 | Table 3; Sect. 4.2 (derived with the SO filled-sphere parameters) |
| 1988ApJ...324.1071M | 3 (GG Car, CO) | CO mass and gas mass → two-epoch ranges | Table 11, 1984 Apr and 1985 Jan, as for the other stars in the table |
| 2003MNRAS.344....1M | 0 (VX Sgr, H2O) | transition 6i6-523 → 616-523 | Sect. 1 prints 6₁₆–5₂₃ |
| 1994AJ....107..747G | 3, 4 (η Per, λ Vel) | status not_detected → tentative; fuller quote | Sect. 3: "indications of absorption … (e.g., λ Vel and η Per)", but no unambiguous evidence; decision by cbordiu |
| 1981ApJ...243..184S | 0, 1 (HD 56925) | T10 min/max quotes swapped back | Table 1: 9.0 K at (2,0), 12.0 K at (3,5); found in the spot-check |

## Rejected

1992ApJ...394..320S record 3: Gemini said SiO J=5–4 was not observed toward IRC +10420. It was:
Table 1A gives Vₑ = 40.5 km s⁻¹ and T_mb = 0.48 K, and Sect. 2 compares the NRAO SiO J = 5-4
intensities of IRC +10420 and χ Cyg.

## Errors in the reports (left as written)

In `gemini-atlas-ocr.md`:
- It gives η Per as HD 18391; η Per is HD 17506.
- 1995ApJ...450L..67M is Menten & Young, not Menten et al.
- 1996ApJ...470..597M is Morris et al., not McGregor et al.
- In §5.5, the OCR string shown next to T_kin is a radius expression, not that value.

In `gemini-publisher-ocr.md`, §3.2 sorts the 1994AJ stars into three outcomes, with ο¹ CMa, ε Peg
and σ CMa as "definite non-detections". That is Gemini's reading; the paper does not say so.

## Spot-check of the "match" verdicts

Every record and value in four papers was re-read on the scan: 1988ApJ...334..639M,
1981ApJ...243..184S, 1984A&A...138..194U and 1998Ap&SS.255..293T (26 records). All matched,
apart from the swapped T10 quotes listed above.

## Open questions (not OCR errors)

- **1988ApJ...334..639M:** the CO mass and T_vib are ranges over the six detected stars. The
  paper gives no value per star, so each record carries the range for the whole sample.
- **1981ApJ...243..184S:** the paper treats the CO clouds around NGC 2359 as swept-up interstellar
  material; it says the stellar-wind ejecta "contributes less than 0.1 M☉". The ≳ 900 M☉ is
  therefore not the mass of the WR star's own envelope.
- **1984A&A...138..194U:** two OH maser records carry upper limits for satellite lines that were
  not detected. Protocol v5 says maser records carry no quantities, and does not say whether such
  limits are an exception.
- **Omissions:** the risk left is in values Gemini did not flag. Its omission check found two
  (the SiO limit in 1994A&A, the SO2 abundance in 1992ApJ), but nobody re-read every table.
