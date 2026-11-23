# Independent audit of the remaining OCR'd papers (2026-11-18)

This audit covers the 96 included papers whose text is OCR and that the
[2026-10-29 audit](../ocr-audit-2026-10-29/README.md) did not cover: 198 records. Until now these
records had been checked only against the same OCR text the extractor read.

- **Auditor:** Gemini, reading the scans in `corpus/pdf/`. Its brief is [`prompt.md`](prompt.md).
  The records it checked are in `records-batch1.md` to `records-batch6.md`, generated from the
  extractions (16 papers per batch, in year order). Its reports are `gemini-batch1.md` to
  `gemini-batch6.md`, left as written.
- **Integration:** `claude-opus-5-5` checked every flagged item on the rendered scan before
  changing anything. Changes went through `pipeline/amend.py`, which keeps the extractor's value
  and logs each change, with its reason, to `extractions/integration_log.jsonl` (38 entries).
- **Decisions:** by cbordiu (see "Open questions").

## Corrections made

| Paper | Record | Change | Evidence on the scan |
|---|---|---|---|
| 1976ApJ...207L.195G | 2 (RW Cep, OH) | limit 0.12 → 0.13 K; velocity range −105 to 95 km/s | Table 1: the old values came from the W Cep row |
| 1977ApJ...218..687M | 0 (VY CMa, SiO) | fṀ 3.8e-9 → range 9.2e-10 to 3.8e-9 (D = 400 and 1500 pc) | Table 2, col. 6 |
| 1977ApJ...218..687M | 0 | added Ṁ_min 6.9e-7 to 2.9e-6 M☉/yr | Table 2, col. 7 |
| 1977ApJ...218..687M | 0 | dropped [SiO]/[H2] = 6e-5 | Sect. V: an assumption (all cosmic Si in SiO) used to derive Ṁ_min |
| 1977ApJ...211..170W | 0 (VY CMa, TiO) | added five γ′ lines: (1,1) R3, R2; (0,0) Q3, R3, R1 | Table 2; the OCR text garbled γ′ |
| 1977PASP...89..391W | 0 (VY CMa, H2O) | added the Δν = 4 band near λ8100 (not detected) | Sect. II |
| 1978ApJ...221..137F | 0 (VY CMa, H2O) | transition: none → 1.35 cm (22 GHz) | Sect. II |
| 1979ApJ...230L..47G | 0 (VY CMa, 28SiO) | column density value "(7 + 3) X10 17" → 7e17; quote page 1 → 2 | Table 1: (7±3)×10¹⁷ cm⁻² |
| 1980ApJ...242L..25K | 0 (Betelgeuse, CO) | added Ṁ 4e-7 to 2e-6 M☉/yr | Abstract |
| 1981ApJ...248..638L | 3 (HR 8752, 13C16O) | dropped T_ex 2200–2400 K | Table 3 gives the 12CO line temperatures (already in record 2); its minimum also contradicted its own epochs |
| 1982ApJ...252..616K | 0 (α Ori, CO) | added Ṁ 8.1e-7 M☉/yr | Table 5 |
| 1982ApJ...256L..55S | 0 (VY CMa, SiO) | J=3-2 v=2 removed (not observed); J=5-4 v=0, 1, 2 → not detected | Table 1 (landscape), footnote 4 |
| 1982ApJ...256L..55S | 1 (VX Sgr, SiO) | J=3-2 v=2 → not detected (< 20 Jy) | Table 1 |
| 1986AJ.....92..416S | 2 (NML Cyg, SiO) | added v=2 (detected); v=3 and v=4 → not detected | Table I; Sect. IV l, "the searches … v = 3 and v = 4 … were negative" |
| 1986AJ.....92..416S | 1 (VX Sgr, SiO) | v=4 → not detected | Sect. IV j |
| 1987ApJ...323..749J | 0 (VY CMa, SiO) | v=2 J=5-4 → tentative ("?"); v=1 J=6-5 → not detected (< 38.3 Jy) | Table 1 |
| 1987ApJ...323..749J | 1 (VX Sgr, SiO) | v=3 J=5-4 → tentative ("?"); v=1 J=6-5 → not detected (< 39.4 Jy) | Table 1 |
| 1987ApJ...323..749J | 2 (NML Cyg, SiO) | added limit S_ν < 31.1 Jy | Table 1 continued |
| 1988ApJ...330..374N | 0 (VY CMa, HCN) | added J=1-0 v=2 (not detected, < 0.20 K) | Table 2 (landscape) |
| 1989A&A...210..225N | 0 (IRC +10420, HCN) | abundance 4e-7 → 4.2e-7 | Table 2 |
| 1989A&A...210..225N | 5 (NML Cyg, HCN) | abundance 7.9e-7 → 7.9e-8 | Table 2 |
| 1989A&A...210..225N | 10 (VY CMa, HCN) | ratio 36 → 36 ± 9, quoted from Table 2 | Table 2 |
| 1989A&A...210..225N | 2, 7 (HNC) | abundance limits: unit added (relative to H nuclei) | Table 2 caption |
| 1989ChA&A..13...46Z | 3 (VY CMa, 28SiO) | transitions v=0, 2, 3 → v=0, 1, 2 | Table 1 has no v=3 column |
| 1989ChA&A..13...46Z | 3 | E_K unit "~11 K" → "11.1 K" | Sect. 2 |
| 1989ChA&A..13...46Z | 4 (VX Sgr, 28SiO) | added v=1; v=0 → not detected (< 0.1 K) | Table 1; Sect. 3 |
| 1991A&A...249..465L | 0 (S Per, H2O) | "6,,-5,," → 6(1,6)-5(2,3) | Sect. 2 |
| 1991JRASC..85..191F | 0 (VY CMa, H2O) | two garbled lines → one, 17(4,13)-16(7,10) | Abstract, Fig. 1 |
| 1991ApJ...377..647M | 1 (NML Cyg, H2O) | added limit S_peak < 15 Jy (3σ) | Table 3 |
| 1992ApJ...401L.109C | 0 (VY CMa, 29SiO) | v=2 J=3-2 removed (no data); v=1 J=2-1, J=5-4, v=2 J=4-3, J=5-4, v=3 J=4-3 → not detected | Fig. 1c; Sect. 2–3 |
| 1993ApJ...407L..33C | 0 (VY CMa, SiO) | added v=2 J=5-4; v=1 J=6-5, v=3 J=6-5, v=4 J=1-0, 2-1, 4-3, 6-5 → not detected | Fig. 1; gives the 14 lines of the abstract |
| 1997MNRAS.291L..42S | 0 (IRC +10420, OH) | 48.8 and 53.3 µm labels swapped back | Table 2 |

Upper limits on maser non-detections were added because the prompt keeps "the upper limit of a
maser search that detected nothing" (protocol v5). This settles the open question in the
2026-10-29 README.

After `make site`, every quote is still found in the text. One value is flagged as not in its
quote: the IRC +10420 HCN abundance (4.2e-7), where the OCR text reads "42107".

## Deferred

Two flagged papers are in the blind manual verification (`INSTRUCTIONS-VERIFICATION.md`):
1978ApJ...224..512S and 1986A&A...164..101W. They are left unchanged, and not described here,
until the manual check is scored. Otherwise the check would measure the integration, not
the extractor. Until then, do not read those papers' rows in `gemini-batch2.md` and
`gemini-batch4.md`.

## Not changed

- **Target names** (`p Cas`, `a Ori`, `a Her`, `uCep`, `u Cep`): targets are kept as the text
  writes them. The star overrides already resolve them to ρ Cas, α Ori, α Her and μ Cep.
- **SiO vs 28SiO** (1978ApJ...221..854L and others): the atlas uses SiO for the main
  isotopologue.
- **Flattened quantum numbers** that are still readable (`616-523`, `516-> 616`; the latter is the
  paper's own typo for 6₁₆–5₂₃).
- **Per-line lists:** the P/R lines of 1979ApJ...233L.135B (the band, v=1-0, is recorded), and
  the VO band system of 1977ApJ...211..170W.
- **Not headline results:** the 0.01 M☉ envelope mass of 1980ApJ...242L..25K (it combines the
  dust extent with the upper Ṁ); the E_K = 15 cm⁻¹ prediction of 1989ChA&A..13...46Z; the
  28SiO pointing line of 1992ApJ...401L.109C.
- **1981ChA&A...5..139Z:** the H2O and SiO "omissions" are published velocities that the model is
  compared with, not new observations.

## Errors in the reports (left as written)

- Gemini missed several transition statuses that were wrong in the same tables it read. They
  were found while checking its flags:
  - 1986AJ: NML Cyg v=3 and v=4, and VX Sgr v=4, are non-detections.
  - 1987ApJ: the VY CMa and VX Sgr "?" lines, and the J=6-5 limits.
  - 1992ApJ: four of the five non-detections.
- 1977ApJ...218..687M: Gemini suggests an abundance < 6e-6. The paper says only that SiO is < 10%
  of the available Si, and prints no such number.
- 1989A&A...210..225N record 4: Gemini says the IRC +10420 SiO maser is not detected. The panel
  shows no line, but the line would fall at about +410 km/s, the edge of the plotted range, and
  the paper states no search result (see Open questions).

## Decisions by cbordiu

1. **Records the extractor left out.** `amend.py` now adds records as well as quantities, with
   `--add-record`, and changes the eligibility decision with `--set-eligibility`; both are checked
   against the contract and keep what the extractor said. 1988ApJ...330..374N gets three
   non-detections toward VY CMa from Table 2: C2H 1-0 (< 0.20 K), HC5N 33-32 (< 0.22 K) and
   C3N 9-8 (< 0.23 K). The OCR text of that landscape table is unreadable, so each record quotes
   the abstract's list of searched lines, and its limit is given in the reason, not as a value.
2. **1989A&A...210..225N record 4** (IRC +10420, SiO maser): kept as detected.
3. **1989A&A...210..225N record 12** (VY CMa, 12CO): set to tentative ("Confusion with galactic
   emission is however possible").
4. **1988PAZh...14..240L:** excluded at full text as `EX-ISM`. Its CO "detections" are cavities in
   the ambient Cygnus OB1 cloud, and the paper says their link to WR 139 and WR 143 is
   unconfirmed. The extractor's decision is kept in `eligibility.amended`. `promote.py` and
   `year_summary.py` were re-run: 1988 now has 4 included papers and 1 excluded at full text.
5. **Not added:**
   - **1977ApJ...211..160M:** the paper is an OH VLBI study. Its H2O values (the VX Sgr
     sentence, the H2O velocity ranges in Table 3) give context for the OH maps; the paper
     presents no H2O observations of its own.
   - **1982ApJ...252..616K:** NML Cyg's Ṁ in Table 5 is derived from a published CO 1-0
     intensity (its ref. 11), and NML Cyg is not in Table 1 of the observations.

## Pattern

13 of the 21 papers changed had a wrong or garbled list of transitions, mostly from landscape or
garbled tables. In six of them (1982ApJ...256L, 1986AJ, 1987ApJ, 1989ChA&A, 1992ApJ, 1993ApJ),
lines that were not detected or not observed were listed as detected. All six are multi-line
SiO maser papers. The text-layer papers have not been checked for this.
