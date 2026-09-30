# Markdown input vs. two text renderings (2026-09-30)

Same contract prompt (the Markdown variant swaps only the input instructions, `extract.MD_SWAPS`),
one run each. Markdown by `pipeline/pdf_to_md.py` (Docling 2.131, CPU, no OCR; 83–220 s per paper
once, cached). Usage in list-price equivalent from Claude Code; Codex reports none.

| Paper | Run | Time | Tokens | Records | Values (all verified) | Ranges | Ratios |
|---|---|---:|---:|---:|---:|---:|---:|
| 2022ApJ...939L..30B | Sonnet 5.5, text | 12 s | 64,828 ($0.27) | 6 | 4 | 0 | 0 |
| | Sonnet 5.5, **Markdown** | 18 s | 38,165 ($0.16) | 7 (+SiC₂ limit) | 9 | 5 | 0 |
| | gpt-6.1-sol, text | 189 s | 57,915 | 7 | 10 | 5 | 1 |
| 2012ApJ...749L...4L | Sonnet 5.5, text | 28 s | 31,992 ($0.16) | 8 (1 quote too short) | 19 | 0 | 2 |
| | Sonnet 5.5, **Markdown** | 16 s | 19,204 ($0.08) | 8 | 8 | 0 | 0 |
| | gpt-6.1-sol, text | 347 s | 34,570 | 8 | 33 | 2 | 9 |

- Markdown halves the input and fixed the table problem on the 2022 paper: all five per-clump
  ranges, each end quoted from its own Table 2 row, and the SiC₂ non-detection as a record.
- On the 2012 paper Sonnet returned only column densities, although Table 2 of the Markdown holds
  N, N/N(H₂) and N/N(CO) for every species: an omission by the model, not by the converter.
- gpt-6.1-sol was the most complete on both papers (text input), 10–20× slower.
- Still missing everywhere except gpt-6.1-sol: the [SiO/SiS] = 0.6 ratio stated in the 2022 text.
- Not yet run: gpt-6.1-sol on Markdown; any run with the planned completeness rules in the prompt.

## Contract revision 3 (Markdown input + completeness rules), 2026-09-30

| Paper | Run | Time | Tokens | Records | Values (all verified) | Ratios |
|---|---|---:|---:|---:|---:|---:|
| 2022ApJ...939L..30B | Sonnet 5.5 | 19 s | 38,682 ($0.16) | 7 (SO₂, SiC₂ limits) | 10 | 1 ([SiO/SiS] = 0.6) |
| | gpt-6.1-sol | 284 s | 40,173 | 7 (SO₂, SiC₂ limits) | 19 | 1 |
| 2012ApJ...749L...4L | Sonnet 5.5 | 28 s | 22,009 ($0.11) | 8 | 26 | 9 |
| | gpt-6.1-sol | 407 s | 28,601 | 8 | 42 | 10 |

- Both models now return every column density, abundance, range, ratio and non-detection;
  every record and value quote verifies.
- Sonnet leaves out shared temperatures: none on the 2022 paper (Table 2 has a Tex column;
  Sect. 3 gives 150–200 K), and T_ex = 70 K only on CO in the 2012 paper.
- gpt-6.1-sol adds them but with errors: the 2022 Table 2 T_ex column filed as
  `kinetic_temperature` next to an `excitation_temperature` from the text (the same quantity
  twice), a `kinetic_temperature` for CN from a sentence that names no temperature type, and a
  source size as `other`.
