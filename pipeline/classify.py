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
MK = re.compile(r"^\s*([OBAFGKM])\s*\d*(?:\.\d+)?(?:\s*[-–/]\s*[OBAFGKM]?\s*\d*(?:\.\d+)?)?\s+(Ia\+|Ia0|Iab|Ia|Ib|0|I)(?![a-zIV])")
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


def caveat(star: dict, overrides: dict) -> dict:
    """A warning on the star's nature, from a `caveat` override: {'text', 'name'}, and whether the star counts in class
    statistics (`class_statistics`, default true), e.g. a merger remnant shown beside the classes but in none of their
    totals. {} when no override gives one."""
    for name in star.get("names_seen", []):
        ov = overrides.get(name, {})
        if "caveat" in ov or "class_statistics" in ov:
            return {"text": ov.get("caveat", ""), "name": name, "class_statistics": ov.get("class_statistics", True)}
    return {}


# ---------- multiplicity ----------
# The papers write multiplicity as free text (`binarity`). Each entry gets the state the paper claims,
# by keyword, first that applies; the site draws a glyph for it and keeps the paper's text beside it.
# A `multiplicity` entry in pipeline/star_overrides.json ({bibcode: state}, with a reason) wins.
MULTIPLICITY = [
    ("none_found", re.compile(r"\bno (?:confirmed |binary |known |embedded |visible )*(?:companion|evidence)|never confirmed|inconclusive"
                              r"|\bno indications? (?:for|of) (?:a )?(?:companion|binar)|not known to be (?:a )?binary"
                              r"|shows no \w* ?companion|\bsingle\b(?![- ]lined)", re.I)),
    ("suspected", re.compile(r"suspect|suggest|propos|possible\b|postulat|hypothe|tentative|candidate|not known whether|argue against"
                             r"|marginal|\?", re.I)),
    ("multiple", re.compile(r"triple system|quadruple|multiple system|hierarchical", re.I)),
    ("binary", re.compile(r"binary|companion|components?\b|secondary|\b(?:W[NCO]|[OBAFGKM])\d[\w.]*\s?\+\s?[OBAFGKM]\d", re.I)),
]
MULTIPLICITY_RANK = ["multiple", "binary", "suspected", "none_found"]  # strongest claim first
PERIOD = re.compile(r"period\s*(?:of\s*)?[~≈]?\s*(\d[\d.]*)\s*(d|days?|yr|years?)\b|(\d[\d.]*)[- ](day|year|yr|d)\s+period", re.I)
SEPARATION = re.compile(r"(?:separation|separated by about|separated by|at)\s*(?:of\s*)?[~≈]?\s*(\d[\d.]*(?:\s*[-–]\s*\d[\d.]*)?)\s*(AU|au|arcsec|mas|\")", re.I)


def multiplicity_status(entry: dict, star: dict, overrides: dict) -> str | None:
    """'multiple' | 'binary' | 'suspected' | 'none_found' | None for one cited `binarity` entry."""
    for name in star.get("names_seen", []):
        status = overrides.get(name, {}).get("multiplicity", {}).get(entry.get("bibcode"))
        if status:
            return status
    text = f"{entry.get('value', '')} ; {entry.get('note', '')}"
    return next((state for state, pat in MULTIPLICITY if pat.search(text)), None)


def multiplicity_key_number(value: str) -> str | None:
    """The orbital period, else the separation, as the paper writes it: 'P ≈ 5.54 yr', 'a ≈ 51 AU'."""
    m = PERIOD.search(value or "")
    if m:
        n, u = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
        return f"P ≈ {n} {'d' if u.lower().startswith('d') else 'yr'}"
    m = SEPARATION.search(value or "")
    if m:
        unit = {"au": "AU", '"': "arcsec"}.get(m.group(2).lower(), m.group(2))
        return f"sep. ≈ {m.group(1).replace('-', '–')} {unit}"
    return None
