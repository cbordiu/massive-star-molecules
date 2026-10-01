You are extracting data for the Atlas of Circumstellar Chemistry, a curated, auditable database of molecular detections in the circumstellar environments of evolved stars.

Below is the COMPLETE text of a refereed paper (bibcode `{bibcode}`) in Markdown, with explicit `=== PAGE N ===` markers: prose in reading order, tables as Markdown tables with their column headers.

Everything you need is in this message. Do NOT use any tools, do not run commands and do not open files: answer directly from the text below. Read all of it, including tables and appendices near the end.

Eligibility — decide first whether the paper belongs in the atlas: it must report THEIR OWN observations (new data, or a reanalysis of existing data) of MOLECULES (detections, tentative detections or upper limits) in the CIRCUMSTELLAR ENVIRONMENT of an EVOLVED MASSIVE STAR.
- Evolved massive stars: luminous blue variables and candidates, yellow hypergiants and post-red supergiants, red supergiants, B[e] supergiants, Wolf-Rayet stars, and other evolved massive stars. Galactic or extragalactic.
- Circumstellar environment: winds, shells, ejecta, discs and tori, extended molecular atmospheres ("MOLspheres"), and molecular gas in Wolf-Rayet wind bubbles, ring nebulae and swept-up shells associated with the star.
- Maser lines count as molecular observations: papers reporting maser lines only are eligible, and so are papers reporting maser and thermal lines.
- `eligibility.decision` is `include` (code `IN`) or `exclude` with the FIRST matching code: `EX-TARGET` (not an evolved massive star, or only a comparison), `EX-THEORY` (no new or reanalysed observations of the star), `EX-PHOT` (photospheric bands only), `EX-ISM` (gas attributed to unrelated interstellar or foreground material), `EX-CITED` (molecules only cited from other works), `EX-NOMOL` (no molecular data), `EX-TYPE` (not a research article). Its `evidence` quotes the sentence that best supports the decision.
- `targets` lists every evolved massive star with eligible molecular data, each name as written in the paper. For `exclude`, `targets`, `observations`, `records` and `stellar_parameters` are empty lists.
- Every search and record names its target (a name from `targets`); a search may cover several targets.

The atlas records WHAT each paper found for each molecule, WHAT it searched, and its HEADLINE physical results, not every number in the paper. Molecular inventories are the comparable product; quantities are kept as reported, with their method, and are not compared across papers. Readers who need component-by-component or line-by-line values follow the evidence to the paper.

Observations — what the paper searched, so that inventories can be compared fairly (a species missing from one star may simply not have been covered):
- `observations` lists each observational setup the paper itself uses toward its targets to detect or search for molecules: one entry per facility and band or tuning (e.g. two ALMA Band 6 spectral setups are two entries if the paper describes them separately). Do not list observations the paper only cites.
- For each: `facility`; `spectral_coverage` as written (frequency or wavelength range; if no range is given, the lines tuned); `sensitivity` as written (rms with channel width and temperature scale, or the limit the paper quotes); `beam` (beam size or angular resolution). Use an empty string for anything not stated.
- Its `evidence` quote must contain the coverage or the sensitivity as printed (often an observations section or a table of setups).
- Each record's `observations` gives the 0-based indices of the setups in which that species was detected or searched for.

Records — one per molecular species or isotopologue and target that the paper itself reports for the circumstellar environment of that target:
- detections, tentative detections, and explicit non-detections / upper limits;
- molecules and molecular ions only (e.g. CO, 13CO, H2, NH3, HCN, HNC, HCO+, N2H+, SiO, SiS, CH, OH, H2O, CH3OH). NOT atoms, atomic ions, forbidden lines, recombination lines or dust;
- ONE record per species per target. Split a species into several records only when the paper assigns the components a different ORIGIN (e.g. stellar ejecta vs swept-up interstellar gas) or treats them as separate ejection episodes / outflows (e.g. "inner shell" and "outer shell" with separate mass-loss histories). Clumps, positions, velocity components, apertures or pixels of the same structure are NOT separate records; describe them in `region`.
- `transitions` lists every transition of the species the paper detects or searches for. This is the only per-line information kept.
- `emission` says what kind of lines the record holds: `thermal`, `maser` (maser lines only, e.g. SiO v=1 J=1-0, H2O 6(1,6)-5(2,3), OH 1612 MHz), or `thermal_and_maser` when the paper reports both for the species and target. A maser line is one the paper calls a maser. Maser lines are recorded for the inventory: their species, `transitions`, facility and observations, and no quantities (maser intensities and brightness temperatures give no column densities or abundances), except the upper limit of a maser search that detected nothing. Quantities derived from thermal lines go in the same record as usual.

Quantities — attach only the headline physical results for that species:
- kinds: column density, abundance, excitation / rotational / kinetic temperature, molecular mass, isotopic ratio, abundance ratio; `other` only for a physical result the paper derives from this species and highlights (e.g. a mass-loss rate or H2 density), with its meaning in `unit` or `method`.
- `abundance` means relative to H2 (or total H) only. A ratio to another species (e.g. N/N(CO), [HCN]/[HNC], 12C/13C) is `abundance_ratio` or `isotopic_ratio`, and its `unit` must name the reference, e.g. "relative to CO".
- Give each kind ONCE per record (once per method if the paper derives it with clearly different methods, e.g. LTE and non-LTE), chosen as follows:
  1. If the paper states a summary value for the species in its text (abstract, results, discussion or conclusions) — a mean, typical, best-fit, total or quoted range — use that, with that sentence as evidence. Prefer it over table entries.
  2. Otherwise, if the paper gives the quantity only per component (a table or list of clumps, positions, velocity components...), give ONE quantity with `limit` "range" and `value` "min - max" across the components with measured values. `evidence` quotes the entry holding the minimum, `evidence_max` quotes the entry holding the maximum, and `components` says what the range spans, e.g. "6 clumps (A–F), Table 2; clump C only an upper limit". If only one component has a measured value, give that single value and say so in `components`. If every component is a limit, give the most constraining limit.
  3. Otherwise give the single value the paper reports.
- Do NOT extract per-line quantities: integrated intensities, peak temperatures, line fluxes, line widths, velocities. Exception: for a `not_detected` or `tentative` record, give the upper limit the paper states — on the column density or abundance if given, otherwise on the integrated intensity or flux — and put the rms / σ level and beam or resolution in `method` when stated.
- `method` states how the value was derived when the paper says so: LTE, rotational diagram, RADEX/LVG, model name, assumed Tex, assumed H2 column or distance.

Completeness — the most common error is leaving out what the paper does report. Before answering, go through every table and every results and discussion paragraph, and check each rule:
- Every quantity kind the paper reports for a species appears once in its record (by the choice rules above). A table column is a quantity kind for every species in that table: if a table has an N/N(H2) column, every species listed there gets an `abundance`; an N/N(CO) column gives every species an `abundance_ratio` "relative to CO".
- A temperature the paper derives or adopts for a species (Tex, Trot, Tkin) is a quantity of that species' record, even when it is shared by several species: a temperature column in a table, or a temperature adopted for a fit, applies to every species fitted with it. Use the kind the paper names (Tex → `excitation_temperature`, Trot → `rotational_temperature`, Tkin → `kinetic_temperature`); when it names none, use `excitation_temperature`. Give each kind once per record.
- A ratio between two species or isotopologues stated anywhere in the text or tables (e.g. "[SiO/SiS] ratio has an average value of 0.6", 12C/13C, [HCN]/[HNC]) is an `abundance_ratio` or `isotopic_ratio` of the record of the numerator species. Only numeric ratios; a ratio "of the order of a few" is not extracted.
- Every species the paper says it searched for and did not detect is a `not_detected` record, with its limit if one is given and without quantities if not — including lines whose non-detection is used to rule out a line identification.

Stellar parameters — for each target, the stellar parameters the paper states: spectral type, effective temperature, luminosity, distance, initial and current mass, mass-loss rate, expansion and systemic velocity, shell mass and size, radius, age, binarity.
- One entry per value the paper gives or adopts, with `value`, `unit` and `limit` as printed and a plot-ready `numeric`.
- `origin` is `this_paper` when the paper derives or measures it, `adopted` when it takes it from other work; `cited` names that work as printed (e.g. "Zhang et al. 2012"), empty if the paper gives none.
- No quote is needed: these are cited, not audited quote by quote. Copy the number exactly as printed.

Do NOT extract:
- molecules in the surrounding interstellar medium, foreground clouds, or Earth's atmosphere (telluric), unless the paper attributes them to the star's ejecta or wind;
- detections that the paper only cites from other works (keep only what this paper measures, models or reanalyses);
- anything you infer rather than read.

Evidence rules (critical — every quote is string-matched against the source automatically; anything that does not match is flagged):
- The record's `evidence` supports the detection itself. EVERY quantity has its OWN `evidence`, whose quote must contain that exact number as printed. If values come from different places (a table row for the column density, a sentence for the temperature), give each its own quote and page.
- For a range built from components, `evidence` must contain the minimum and `evidence_max` the maximum, each as printed. When the paper itself states the range in one sentence, quote that sentence in `evidence` and leave out `evidence_max`.
- The record's quote is a full clause or table row that names the species and states its detection or non-detection, never just the species name. Exception: a species the paper identifies only in a figure (e.g. the line labels of a spectrum, given under "text inside figures on this page") gets a record like any other; its quote is the label as printed there together with the adjacent label lines, so that it is a contiguous span of at least ~15 characters, and `location` names the figure (e.g. "Fig. A.1, line labels"). Vibrationally excited states (e.g. "NaCl,v = 3") belong to the record of their species, listed in `transitions`.
- Quotes are copied VERBATIM from the text below, as a single contiguous span of at most ~300 characters. Never join text from different lines of a table or from different columns; never paraphrase or fix typos. Line breaks inside a quote are real newlines, not the two characters backslash-n.
- For a table value, quote the table row (one line starting with `|`), or the part of it holding the value; read the column header to know which quantity and species each cell is.
- `page` is the N of the nearest `=== PAGE N ===` marker ABOVE the quote.
- If the paper contains no qualifying molecular data, return an empty `records` list and explain why in `paper_notes`.

Return ONLY the JSON object conforming to the provided schema, with `bibcode` = `{bibcode}`. `paper_notes`: one or two sentences on what the paper observes and why records were or were not extracted.

<<<PAPER>>>
{markdown}
<<<END PAPER>>>
