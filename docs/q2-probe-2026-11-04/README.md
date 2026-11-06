# Q2 probe, 2026-11-04

An ADS probe of the phase-2 name query Q2, run before any phase-2 screening, to see how many new papers it
returns and where its off-topic hits come from. Counts only: nothing was screened, and no model was called. It
led to query version 5 (protocol v9, `docs/protocol.md`), which records the results and the decision.

## What ran

For each of the 241 stars in `pipeline/stars.json`, with no year limit, five variants of Q2:

| Variant | Topic terms | Filter | Names |
|---|---|---|---|
| V0 | query version 4 (molecules, bands, facilities) | astronomy | all |
| V1 | V0 without bands and facilities | astronomy | all |
| V2 | Q1's molecule terms + `maser`, `masers` | astronomy | all |
| V3a | as V2 | astronomy, not earth science | all |
| V3b | as V2 | astronomy, not earth science | context names only with a class term |

A hit is *new* if no phase-1 year returned it (`corpus/years/*/ads_results.json`, 1,467 hits, 1966–2026).
*Recall* counts the (star, included paper) pairs of phase 1 (`found_in` in `stars.json`, 528 pairs) whose paper
the star's query returns.

Results (the table in protocol v9): V0 889 new hits, recall 239; V1 727, 236; V2 946, 245; V3a 903, 245;
V3b 533, 245. V3b loses no included paper that any other variant finds.

## How the probe differs from the name rule of v9

- The probe left out `AS nnn` and `Fnn` names, and `W 75`, after a first pass in which each matched hundreds
  of papers. The name rule makes them context names instead, so the version-5 query returns somewhat more
  than V3b did.
- Exact matching was applied to `MY Cep` only; the rule applies it to every name led by a stopword.
- Per-name hit counts were taken for the 23 stars with five or more new V2 hits, and their titles sampled by
  hand; they are what the rule's examples come from.

## Files

`probe.py` runs the variants and prints the comparison table. It was rebuilt from the session's scratch scripts
after the run, which were not kept, and neither were the hit lists. Re-running it queries ADS's current
index, so its counts can differ from those above.
