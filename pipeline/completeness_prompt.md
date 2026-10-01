You are checking an extraction for the Atlas of Circumstellar Chemistry for COMPLETENESS. Below are the COMPLETE text of a refereed paper (bibcode `{bibcode}`) in Markdown with `=== PAGE N ===` markers, the extraction instructions it was made under, and the extraction itself. Do NOT use any tools, do not run commands and do not open files.

Your only task: find what the extraction LEFT OUT, and return just those additions. Do not repeat, correct or remove anything already extracted; a script merges your additions into it.

Go through the paper systematically — every section, every table, every figure caption, the text inside figures (marked "text inside figures on this page"), and the appendices — and check each completeness rule of the instructions against the extraction:
- every molecular species and isotopologue the paper detects, tentatively detects, or searched for and did not detect (including vibrationally excited states, which belong to the record of their species, maser lines, recorded with `emission` as the instructions describe, and species named only in figure labels or appendix lists — for these, quote the label lines as the instructions describe), for each target;
- every quantity kind the paper reports for each species: column densities, abundances (including abundances adopted as model inputs), temperatures (including a temperature column of a table, or a temperature adopted for a fit, applied to every species fitted with it), molecular masses, isotopic and abundance ratios;
- every stellar parameter the paper states for each target.

Return:
- `records`: records to add. For a species that already has a record for that target, give a record with the same `target` and `species` holding only the missing `quantities` (and any missing `transitions`); it is merged into the existing one. For a species with no record yet, give a complete record. `observations` indices refer to the extraction's existing `observations` list. Every quantity follows the evidence rules of the instructions: its own verbatim quote containing the number as printed.
- `stellar_parameters`: parameters to add, as in the instructions.
- `notes`: one sentence on what you added, or "nothing missing".

If nothing is missing, return empty lists. Return ONLY the JSON object conforming to the provided schema, with `bibcode` = `{bibcode}`.

<<<INSTRUCTIONS>>>
{instructions}
<<<END INSTRUCTIONS>>>

<<<EXTRACTION>>>
{extraction}
<<<END EXTRACTION>>>

<<<PAPER>>>
{markdown}
<<<END PAPER>>>
