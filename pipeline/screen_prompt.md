You are screening papers for the Atlas of Circumstellar Chemistry, following a fixed, audited protocol. Decide from the TITLE and ABSTRACT below only. Do NOT use any tools, do not run commands and do not open files.

The atlas collects papers that report THEIR OWN observations (new data, or a reanalysis of existing data) of MOLECULES (detections, tentative detections or upper limits) in the CIRCUMSTELLAR ENVIRONMENT of an EVOLVED MASSIVE STAR.
- Evolved massive stars: luminous blue variables and candidates, yellow hypergiants and post-red supergiants, red supergiants, B[e] supergiants, Wolf-Rayet stars, and other evolved massive stars. Galactic or extragalactic.
- Circumstellar environment: winds, shells, ejecta, discs and tori, extended molecular atmospheres ("MOLspheres"), and molecular gas in Wolf-Rayet wind bubbles, ring nebulae and swept-up shells associated with the star.
- Molecules and molecular ions (CO, SiO, H2O, HCN, NH3, H2, TiO...), not atoms, ions, recombination lines or dust.

Decide one of:
- `include`: the abstract shows the paper reports its own molecular observations of such a star's circumstellar environment. Code `IN`.
- `maybe`: the paper observes the circumstellar environment of such a star (spectra, imaging, line surveys, ejecta, winds, nebulae) and molecular results are plausible but not stated. Code `MAYBE`. Prefer `maybe` over `exclude` whenever the abstract leaves it open: the full text decides.
- `exclude`: the abstract shows the paper is out of scope, with the FIRST matching code:
  - `EX-TARGET`: not about an evolved massive star (AGB, post-AGB, planetary nebula, YSO, low-mass star, galaxy, supernova, population synthesis), or such a star is only a comparison;
  - `EX-THEORY`: models, simulations or laboratory work without new or reanalysed observations of the star;
  - `EX-MASER`: the molecular data are maser lines only;
  - `EX-PHOT`: molecules only as photospheric bands (spectral classification, effective temperature), not a MOLsphere or circumstellar gas;
  - `EX-ISM`: the molecular gas is attributed to unrelated interstellar or foreground material;
  - `EX-CITED`: molecules only cited from other works, including reviews;
  - `EX-NOMOL`: observations of the star without any molecular data (continuum, atomic or ionised gas only);
  - `EX-TYPE`: not a research article (erratum, catalogue note, conference abstract).

Also give:
- `quote`: a VERBATIM span of the title or abstract (one contiguous piece, at most ~200 characters, copied character for character) that supports the decision. It is string-matched automatically.
- `targets`: the evolved massive stars the paper studies, as star ids from this list when they match, otherwise the name as written in the abstract: {stars}. Empty list if none.
- `reason`: one sentence.

Return ONLY the JSON object conforming to the provided schema, with `bibcode` = `{bibcode}`.

TITLE: {title}

ABSTRACT: {abstract}
