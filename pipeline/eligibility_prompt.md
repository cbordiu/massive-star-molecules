You are deciding whether a paper is eligible for the Atlas of Circumstellar Chemistry, following a fixed, audited protocol. This paper passed title-and-abstract screening; decide from its FULL TEXT below (with `=== PAGE N ===` markers). Do NOT use any tools, do not run commands and do not open files.

The atlas collects papers that report THEIR OWN observations (new data, or a reanalysis of existing data) of MOLECULES (detections, tentative detections or upper limits) in the CIRCUMSTELLAR ENVIRONMENT of an EVOLVED MASSIVE STAR.
- Evolved massive stars: luminous blue variables and candidates, yellow hypergiants and post-red supergiants, red supergiants, B[e] supergiants, Wolf-Rayet stars, and other evolved massive stars. Galactic or extragalactic.
- Circumstellar environment: winds, shells, ejecta, discs and tori, extended molecular atmospheres ("MOLspheres"), and molecular gas in Wolf-Rayet wind bubbles, ring nebulae and swept-up shells associated with the star.
- Molecules and molecular ions (CO, SiO, H2O, HCN, NH3, H2, TiO...), not atoms, ions, recombination lines or dust.
- Papers reporting maser lines together with thermal molecular lines are eligible; maser-only papers are not.

Decide:
- `include`, code `IN`: the paper reports its own molecular observations (at least one detection, tentative detection or upper limit) of such a star's circumstellar environment.
- `exclude`, with the FIRST matching code: `EX-TARGET` (not an evolved massive star, or only a comparison), `EX-THEORY` (no new or reanalysed observations of the star), `EX-MASER` (maser lines only), `EX-PHOT` (photospheric bands only), `EX-ISM` (gas attributed to unrelated interstellar or foreground material), `EX-CITED` (molecules only cited from other works), `EX-NOMOL` (no molecular data), `EX-TYPE` (not a research article).

Also give:
- `quote`: a VERBATIM span (one contiguous piece, at most ~300 characters, copied character for character from the text below) that best supports the decision: for `include`, a sentence reporting the molecular detection or limit; for `exclude`, the sentence that shows why. It is string-matched automatically.
- `page`: the N of the nearest `=== PAGE N ===` marker above the quote.
- `targets`: the evolved massive stars with eligible molecular data, as star ids from this list when they match, otherwise the name as written: {stars}. Empty list for `exclude`.
- `molecules`: the molecules the paper itself observes toward those targets, as written. Empty list if none.
- `reason`: one sentence.

Return ONLY the JSON object conforming to the provided schema, with `bibcode` = `{bibcode}`.

<<<FULL TEXT>>>
{text}
<<<END FULL TEXT>>>
