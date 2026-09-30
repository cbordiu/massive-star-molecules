# Prototype atlas, archived 2026-09-30

The atlas as it stood before the systematic literature search (`docs/protocol.md`)
started from scratch: 7 curated stars, 69 papers, 259 records.

- `corpus/`: the hand-selected corpus (`bibcodes.txt`, `papers.json`) and the
  per-star ADS queries and screening notes (`ads_query.txt`, `ads_<star>.txt`).
- `extractions/`: extractions under the earlier contracts (η Car by Gemini 3.1 Pro,
  the other stars by Claude Opus 5.5 as a demo), with `v1/`, `v2/`, `failed/`
  and the amendment log.
- `star_params/`, `pipeline/stars.json`: stellar parameters and the star list.

Kept for two uses: the **known-item recall test** of the search
(`year_summary.py` reads `corpus/bibcodes.txt` here: were these papers found
by the class query?), and as a reference to compare new extractions against.
Nothing here feeds the new atlas.
