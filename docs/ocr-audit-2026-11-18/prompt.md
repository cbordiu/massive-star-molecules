You are auditing records extracted by another model from scanned papers whose
text came from OCR. The extraction was checked only against that OCR text, so
nothing has compared it with the printed page. Read
`docs/ocr-audit-2026-11-18/records-batch<N>.md` and, for each paper, the scan
`corpus/pdf/<bibcode>.pdf`.

For every record, check on the scan: the target, the species (watch for lost
superscripts and subscripts: 13CO, 29SiO, H2O, TiO2), the status (detected /
tentative / not_detected; "possible", "marginal" or "probable" means
tentative), whether the line is a maser, the transitions, and every value
(number, exponent, minus sign, < or >, error, unit). Then list omissions: any
molecule the paper reports for a listed target that has no record, and any
headline value (summary value, range, or upper limit of a non-detection)
printed for a target that no record carries. Per-line intensities of detected
lines are not wanted.

Rules: transcribe what the scan prints (up to ~300 characters) instead of
paraphrasing; give the PDF page (1-based) and the location (table, row,
column, or section); write "illegible" rather than guess; add nothing from
memory (catalogue numbers, authors, frequencies) unless it is printed on the
page you cite; edit no file other than your report.

Write `docs/ocr-audit-2026-11-18/gemini-batch<N>.md` with:
1. one table row per record and per value:
   `bibcode | record # | field | extraction says | scan says | PDF p. | location | verdict`
   (verdict: match, mismatch, illegible, unsure); only mismatches, illegible
   and unsure need the transcription, matches can leave it empty;
2. a table of omissions: `bibcode | target | species | what the scan prints | PDF p. | location`;
3. a short list of the mismatches and omissions you are certain of, then the
   likely ones.
