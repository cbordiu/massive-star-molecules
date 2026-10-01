"""Stellar class of each star, from what the papers state (issue #4). Deterministic, offline.

Precedence, first that applies:
  1. the paper's own class for the target: a `type` in pipeline/star_overrides.json, with its reason;
  2. the class implied by a spectral type the papers cite (`stellar_parameters`, `spectral_type`):
     a class word ("YHG", "luminous blue variable") or an MK type with a luminosity class;
  3. SIMBAD's object type, as mapped by promote.py (stars.json `type`);
  4. the generic "Evolved massive star".

An MK type without a luminosity class ("M5", "F3-5") implies no class.
"""

import re

GENERIC = "Evolved massive star"
WORDS = [  # class words written in a spectral-type field
    (re.compile(r"post[- ]?(?:RSG|red supergiant)", re.I), "Post-red supergiant"),
    (re.compile(r"\bLBV\b|luminous blue variable", re.I), "LBV"),
    (re.compile(r"\bYHG\b|yellow hypergiant", re.I), "Yellow hypergiant"),
    (re.compile(r"\bRSG\b|red supergiant", re.I), "Red supergiant"),
    (re.compile(r"B\[e\]", re.I), "B[e] supergiant"),
    (re.compile(r"\bWR\b|Wolf[- ]Rayet|^\s*W[NCO]\d", re.I), "Wolf-Rayet star"),
]
# temperature class (first letter of a range such as "F8-G2"), then a luminosity class
TEMP = re.compile(r"^\s*([OBAFGKM])(?=\s*\d|\s|-|$)")
# the luminosity class follows a space, so the 0 of "G0" is a subtype, not class 0
MK = re.compile(r"^\s*([OBAFGKM])\s*\d*(?:\.\d+)?(?:\s*[-–/]\s*[OBAFGKM]?\s*\d*(?:\.\d+)?)?\s+(Ia\+|Ia0|Iab|Ia|Ib|0|I)(?![a-zV])")
HYPER = {"Ia+", "Ia0", "0"}


def parse_sptype(value: str) -> dict:
    """{'temp': 'M' | None, 'lum': 'Ia' | None, 'word': class | None} for a cited spectral type."""
    word = next((cls for pat, cls in WORDS if pat.search(value or "")), None)
    m, t = MK.match(value or ""), TEMP.match(value or "")
    return {"temp": t.group(1) if t else None, "lum": m.group(2) if m else None, "word": word}


def class_from_sptype(value: str) -> str | None:
    p = parse_sptype(value)
    if p["word"] == "LBV" and re.search(r"\?|candidate", value, re.I):
        return "LBV candidate"  # "LBV in S Dor cycle?", "LBV candidate"
    if p["word"]:
        return p["word"]
    t, lum = p["temp"], p["lum"]
    if not (t and lum):
        return None
    if t in "KM":
        return "Red supergiant"
    if t in "FG":
        return "Yellow hypergiant" if lum in HYPER else "Yellow supergiant"
    return "Blue supergiant"  # O, B, A


def star_class(star: dict, overrides: dict, sptypes: list[dict]) -> tuple[str, dict]:
    """(class, provenance) for a star. `sptypes`: the star's cited spectral_type parameters, in order."""
    for name in star.get("names_seen", []):
        ov = overrides.get(name, {})
        if ov.get("type"):
            return ov["type"], {"from": "paper", "name": name, "reason": ov.get("reason", "")}
    for p in sptypes:
        cls = class_from_sptype(p.get("value", ""))
        if cls:
            return cls, {"from": "spectral_type", "value": p["value"], "bibcode": p.get("bibcode")}
    if star.get("type") and star["type"] != GENERIC:
        return star["type"], {"from": "simbad", "otype": star.get("otype")}
    return GENERIC, {"from": "none"}
