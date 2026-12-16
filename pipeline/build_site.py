"""Merge corpus metadata, audited extractions and star metadata into site/data/atlas.js.

The site is fully static: it loads `atlas.js` (which sets `window.ATLAS`) so it
also works when opened straight from disk.
"""

import datetime as dt
from collections import Counter
import json
import re
from pathlib import Path

import classify
import text_source
from progress import log

ROOT = Path(__file__).resolve().parent.parent
EXTRACTIONS = ROOT / "extractions"
OUT = ROOT / "site" / "data" / "atlas.js"

STARS = json.loads((ROOT / "pipeline" / "stars.json").read_text())
OVERRIDES = ROOT / "pipeline" / "star_overrides.json"

# SIMBAD writes Bayer letters as abbreviations ("* alf Ori", "* mu. Cep",
# "* zet01 Sco"); the site shows the Greek letter and searches both forms.
GREEK = dict(zip(
    "alf bet gam del eps zet eta tet iot kap lam mu nu ksi omi pi rho sig tau ups phi chi psi ome".split(),
    "αβγδεζηθικλμνξοπρστυφχψω"))
GREEK |= {"xi": "ξ"}
BAYER = re.compile(r"^(%s)\.?(\d{0,2})(?= [A-Z][A-Za-z]{2}$)" % "|".join(GREEK))


def display_name(name: str) -> str:
    """'alf Ori' -> 'α Ori', 'mu. Cep' -> 'μ Cep', 'zet01 Sco' -> 'ζ¹ Sco'; other names unchanged."""
    def sub(m):
        n = m.group(2).lstrip("0")
        return GREEK[m.group(1)] + n.translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))
    return BAYER.sub(sub, name)

# Common names for the species most likely to appear; anything else falls back
# to its formula.
NAMES = {
    "CO": "carbon monoxide", "CN": "cyano radical", "HCN": "hydrogen cyanide",
    "HNC": "hydrogen isocyanide", "HCO+": "formyl cation", "N2H+": "diazenylium",
    "NH3": "ammonia", "NH": "imidogen", "NH2": "amidogen", "H2": "molecular hydrogen", "OH": "hydroxyl",
    "CH": "methylidyne", "CH+": "methylidyne cation", "H2O": "water", "CH3OH": "methanol",
    "SiO": "silicon monoxide", "SiS": "silicon monosulfide", "SiN": "silicon nitride",
    "SO": "sulfur monoxide", "SO2": "sulfur dioxide", "CS": "carbon monosulfide",
    "H2S": "hydrogen sulfide", "OCS": "carbonyl sulfide", "NO": "nitric oxide",
    "N2O": "nitrous oxide", "HC3N": "cyanoacetylene", "H2CO": "formaldehyde",
    "C2H": "ethynyl", "NS": "nitrogen sulfide", "HCO": "formyl radical", "CO+": "carbon monoxide cation",
    "OH+": "hydroxyl cation", "H2O+": "oxidaniumyl", "H3O+": "hydronium", "NH+": "imidogen cation",
    "SH+": "sulfanylium", "HF": "hydrogen fluoride", "HCl": "hydrogen chloride",
    "PN": "phosphorus nitride", "PO": "phosphorus monoxide", "TiO": "titanium monoxide", "TiO2": "titanium dioxide",
    "AlO": "aluminium monoxide", "AlOH": "aluminium hydroxide", "AlCl": "aluminium monochloride", "AlF": "aluminium monofluoride",
    "NaCl": "sodium chloride", "KCl": "potassium chloride", "SH": "mercapto radical", "SiC2": "silicon dicarbide",
    "FeO": "iron monoxide", "MgO": "magnesium monoxide", "CaO": "calcium monoxide", "VO": "vanadium monoxide", "ScO": "scandium monoxide", "HNCO": "isocyanic acid", "c-C3H2": "cyclopropenylidene",
    "CH3CN": "methyl cyanide", "SiC2": "silicon dicarbide", "H2CS": "thioformaldehyde",
    "C60": "buckminsterfullerene", "C60+": "buckminsterfullerene cation", "C70": "fullerene C70",
}

# Names that are molecular classes, not formulas: no formula metadata is derived from them.
CLASSES = {
    "PAH": {"name": "polycyclic aromatic hydrocarbons", "elements": ["C", "H"]},
}
CLASS_ALIASES = {"PAHs": "PAH"}
# The same molecule written as another formula: one key each, so a search for one is not missed under the other.
FORMULA_SYNONYMS = {"NNH+": "N2H+"}
LARGE_C = "Large carbonaceous molecules"  # PAHs and fullerenes
FULLERENE = re.compile(r"C(\d{2,})[+-]?")  # pure-carbon clusters, e.g. C60, C70, C60+

_SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "01234567890123456789+-")


def canonical(raw: str) -> tuple[str, str, str]:
    """Return (key, parent, variant) for a species string as written in a paper.

    key     - isotopologue-level identifier, e.g. '13CO', 'C18O', 'H2O'
    parent  - main species, e.g. 'CO', 'H2O'
    variant - spin/vibrational qualifier kept for display, e.g. 'ortho', 'v=1'

    Raises ValueError for a name written in words ('TiO rare isotopologues'): it names a
    group, not one species, and read as a formula it would make one up ('TiOr').
    """
    s = raw.translate(_SUB).strip()
    variant = ""
    m = re.search(r"\((ortho|para|o|p)\)|\b(ortho|para)[- ]", s, re.I)
    if m:
        variant = {"o": "ortho", "p": "para"}.get((m.group(1) or m.group(2)).lower(), (m.group(1) or m.group(2)).lower())
        s = s.replace(m.group(0), "")
    if re.match(r"^[op]-", s):
        variant = "ortho" if s[0] == "o" else "para"
        s = s[2:]
    vm = re.search(r"\(?\s*v\s*=\s*\d+\s*\)?", s)
    if vm:
        variant = (variant + " " if variant else "") + vm.group(0).strip("() ").replace(" ", "")
        s = s.replace(vm.group(0), "")
    s = re.sub(r"[\^{}\s$_]", "", s)
    s = re.sub(r"\((\d{1,2})\)(?=[A-Z])", r"\1", s)  # a mass number in parentheses, 'H2(18)O', is an isotope
    s = re.sub(r"\(.*?\)", "", s)
    s = re.sub(r"[^A-Za-z0-9+\-]", "", s)  # keys are used in URLs and HTML
    if re.search(r"[a-z]{2}", re.sub(r"^[a-z]{1,2}-", "", s)):  # an element symbol has at most one lower-case letter
        raise ValueError(f"not a formula: {raw!r}")
    s = CLASS_ALIASES.get(s, s)
    s = FORMULA_SYNONYMS.get(s, s)
    if s in CLASSES:
        return s, s, variant
    toks = tokenize(s)
    main = [t for t in toks if not (t[0] == "iso" and MAIN_ISOTOPE.get(t[2]) == t[1])]
    key = "".join(t[1] for t in main)
    parent = parent_formula(main)
    if not any(t[0] == "iso" or t[1:] == ("D",) for t in main):
        key = parent  # 'NNO' and 'N2O' are one key; only an isotopologue keeps its spelling ('SO17O')
    return key, parent or key, variant


def parent_formula(tokens: list[tuple]) -> str:
    """The main isotopic species of a tokenised formula: isotope labels dropped, deuterium counted as hydrogen,
    and the same element written twice in a row merged, so SO17O -> SO2 (not 'SOO') and HDO -> H2O."""
    out: list[list] = []  # [text, count] per element, or [text, None] for a prefix or charge
    for t in tokens:
        if t[0] == "el":
            el = "H" if t[1] == "D" else t[1]
            if out and out[-1][0] == el and out[-1][1] is not None:
                out[-1][1] += 1
            else:
                out.append([el, 1])
        elif t[0] == "count" and out and out[-1][1] is not None:
            out[-1][1] += int(t[1]) - 1
        elif t[0] in ("prefix", "charge"):
            out.append([t[1], None])
    return "".join(text if n is None else text + (str(n) if n > 1 else "") for text, n in out)


# Mass numbers per element, used to tell isotope labels from atom counts:
# in 'HN13C' 13 precedes C and is a carbon mass number, so it is an isotope;
# in 'HC3N' 3 is not a nitrogen mass number, so it is a count; in 'H218O' the
# run '218' splits into a count (2) and an isotope (18O).
MASSES = {"H": set(), "D": set(), "C": {"12", "13", "14"}, "N": {"14", "15"}, "O": {"16", "17", "18"},
          "Si": {"28", "29", "30"}, "S": {"32", "33", "34", "36"}, "P": {"31"}, "Cl": {"35", "37"},
          "Fe": {"54", "56"}, "Ti": {"46", "47", "48", "49", "50"}, "Al": {"26", "27"}, "Mg": {"24", "25", "26"},
          "Na": {"23"}, "K": {"39", "40", "41"}}
MAIN_ISOTOPE = {"C": "12", "N": "14", "O": "16", "Si": "28", "S": "32", "Ti": "48", "Cl": "35", "K": "39", "Na": "23", "Al": "27"}


def tokenize(s: str) -> list[tuple]:
    """Split a formula into ('prefix'|'el'|'count'|'charge', text) and ('iso', mass, element)."""
    out: list[tuple] = []
    m = re.match(r"^([a-z]{1,2}-)", s)  # structural prefix such as c- or l-
    if m:
        out.append(("prefix", m.group(1)))
        s = s[m.end():]
    parts = re.findall(r"\d+|[A-Z][a-z]?|[+-]", s)
    for n, part in enumerate(parts):
        nxt = parts[n + 1] if n + 1 < len(parts) else ""
        if part.isdigit():
            masses = MASSES.get(nxt, set())
            if part in masses:
                out.append(("iso", part, nxt))
            elif len(part) > 2 and part[-2:] in masses:
                out.append(("count", part[:-2]))
                out.append(("iso", part[-2:], nxt))
            else:
                out.append(("count", part))
        elif part in "+-":
            out.append(("charge", part))
        else:
            out.append(("el", part))
    return out


# Monoisotopic masses (u), NIST/AME. Main isotope used when none is labelled.
ISOTOPE_MASS = {
    ("H", None): 1.007825, ("D", None): 2.014102,
    ("C", None): 12.0, ("C", "13"): 13.003355, ("C", "14"): 14.003242,
    ("N", None): 14.003074, ("N", "15"): 15.000109,
    ("O", None): 15.994915, ("O", "17"): 16.999132, ("O", "18"): 17.999160,
    ("Si", None): 27.976927, ("Si", "29"): 28.976495, ("Si", "30"): 29.973770,
    ("S", None): 31.972071, ("S", "33"): 32.971459, ("S", "34"): 33.967867, ("S", "36"): 35.967081,
    ("P", None): 30.973762, ("Cl", None): 34.968853, ("Cl", "37"): 36.965903,
    ("Fe", None): 55.934936, ("Ti", None): 47.947941, ("Al", None): 26.981538, ("Mg", None): 23.985042,
    ("Ti", "46"): 45.952628, ("Ti", "47"): 46.951759, ("Ti", "49"): 48.947866, ("Ti", "50"): 49.944787,
    ("Na", None): 22.989769, ("K", None): 38.963706, ("K", "41"): 40.961825,
    ("Ca", None): 39.962591, ("V", None): 50.943957, ("Sc", None): 44.955908, ("F", None): 18.998403,
}
ELECTRON_MASS = 0.000549


def metadata(key: str) -> dict:
    """Exact, formula-derived properties of a species (no external data); none for a molecular class."""
    if key in CLASSES:
        return {"mass": None, "n_atoms": None, "shape": "molecular class", "elements": CLASSES[key]["elements"],
                "isotopes": [], "charge": 0, "cyclic": False, "molecular_class": True}
    toks = tokenize(key)
    atoms: list[tuple[str, str | None]] = []
    pending_iso = None
    charge = 0
    for n, t in enumerate(toks):
        if t[0] == "iso":
            pending_iso = t[1]
        elif t[0] == "el":
            atoms.append((t[1], pending_iso))
            pending_iso = None
        elif t[0] == "count":
            atoms.extend([atoms[-1]] * (int(t[1]) - 1))
        elif t[0] == "charge":
            charge += 1 if t[1] == "+" else -1
    try:
        mass = sum(ISOTOPE_MASS[(el, iso if iso != MAIN_ISOTOPE.get(el) else None)] for el, iso in atoms) - charge * ELECTRON_MASS
    except KeyError:
        mass = None
    n = len(atoms)
    shape = {1: "atom", 2: "diatomic", 3: "triatomic", 4: "tetratomic", 5: "pentatomic"}.get(n, f"{n}-atomic")
    elements = []
    for el, _ in atoms:
        if el not in elements:
            elements.append(el)
    return {
        "mass": round(mass, 4) if mass else None,
        "n_atoms": n,
        "shape": shape,
        "elements": elements,
        "isotopes": [f"{iso}{el}" for el, iso in atoms if iso],
        "charge": charge,
        "cyclic": key.startswith("c-"),
    }


def family(parent: str) -> str:
    m = FULLERENE.fullmatch(parent)
    if parent in CLASSES or (m and int(m.group(1)) >= 20):
        return LARGE_C
    elements = set(re.findall(r"[A-Z][a-z]?", parent))
    if elements & {"Li", "Na", "K", "Rb", "Mg", "Ca", "Sr", "Ba", "Al", "Sc", "Ti", "V", "Cr", "Fe", "Ni", "Y", "Zr", "La"}:
        return "Metal-bearing"
    if "P" in elements:
        return "P-bearing"
    if "Si" in elements:
        return "Si-bearing"
    if "S" in elements:
        return "S-bearing"
    if "N" in elements:
        return "N-bearing"
    if "C" in elements:
        return "C-bearing"
    return "O/H-bearing"


def formula_html(key: str) -> str:
    html = []
    for t in tokenize(key):
        if t[0] == "iso":
            html.append(f"<sup>{t[1]}</sup>")
        elif t[0] == "count":
            html.append(f"<sub>{t[1]}</sub>")
        elif t[0] == "charge":
            html.append(f"<sup>{t[1]}</sup>")
        elif t[0] == "prefix":
            html.append(f"<i>{t[1]}</i>")
        else:
            html.append(t[1])
    return "".join(html)


C_UM_GHZ = 299792.458  # c in µm·GHz: nu[GHz] = C_UM_GHZ / lambda[µm]
_TO_GHZ = {"thz": lambda v: v * 1e3, "ghz": lambda v: v, "mhz": lambda v: v / 1e3,
           "µm": lambda v: C_UM_GHZ / v, "um": lambda v: C_UM_GHZ / v, "μm": lambda v: C_UM_GHZ / v,
           "micron": lambda v: C_UM_GHZ / v, "mm": lambda v: C_UM_GHZ / (v * 1e3),
           "nm": lambda v: C_UM_GHZ / (v / 1e3), "å": lambda v: C_UM_GHZ / (v / 1e4),
           "cm": lambda v: C_UM_GHZ / (v * 1e4), "kayser": lambda v: v * C_UM_GHZ / 1e4}
_NUM = r"\d+(?:\.\d+)?"
_UNIT = r"thz|ghz|mhz|µm|μm|um|microns?|mm|cm|nm|å|kayser"
# radio windows named by their wavelength ('3 mm atmospheric window', 'ARO 12 m, 1 mm'), as frequency ranges in GHz
_MM_WINDOWS = {"1": "200-300", "2": "125-180", "3": "72-116"}


def _mm_windows(m: re.Match) -> str:
    return ", ".join(_MM_WINDOWS[w] for w in re.findall(r"[123]", m.group(1))) + " GHz;"


# Two wavelengths joined by 'and' bound a range ('7.5 and 13.5 µm', '1250 and 3160Å'), but two frequencies are two
# lines tuned ('1665 and 1667 MHz'), and so are wavelengths named as bands, features or lines ('H2O 1.4 and 1.9 µm
# bands'), centres ('centred on 2.312 µm and 2.36µm') or the last two of a list ('0.9, 1.1, 1.4 and 1.9 µm').
_WAVE = r"µm|μm|um|microns?|nm|å|kayser"
_WAVE_PAIR = re.compile(rf"(?<![\d.])({_NUM})\s*({_WAVE})?\s+and\s+({_NUM})\s*({_WAVE})(?![a-z])"
                        rf"(?!\s*(?:bands?|features?|lines?)\b)", re.I)


def _wave_pair(m: re.Match) -> str:
    before = m.string[max(0, m.start() - 16):m.start()]
    if (m.group(2) and m.group(2).lower() != m.group(4).lower()) or re.search(r"cent(?:e?re)d\s+(?:on|at)\s*$|,\s*$", before, re.I):
        return m.group(0)
    return f"{m.group(1)}-{m.group(3)} {m.group(4)}"


def coverage_ghz(text: str) -> list[list[float]]:
    """Frequency ranges in GHz from a coverage string as written, e.g.
    '211.4–215.2 and 226.8–230.6 GHz', '217.00..218.87 GHz', '2.29–2.45 µm',
    '345.8 GHz', '4500 - 9000 Å', '2.2 𝜇m - 2.4 𝜇m', 'between 12 500 and 23 000 Å'. Numbers without their own
    unit take the next unit only when nothing but list separators comes between
    ('211–215 and 227–231 GHz'), so the 12 of '12CO' and the 2-1 of 'J=2-1' are
    not frequencies; a width ('1.875 GHz spw', '2 GHz wide') is not a range
    either. Unparsable text gives [] and the search is left out of the band
    comparison."""
    text = (text or "").replace("\U0001D707", "µ").replace("Å", "å")  # mathematical italic mu (𝜇), ångström sign
    text = re.sub(r"[˚°]\s?A\b|Â", "å", text)  # ångström as scans and old typesetting give it: '1150 to 2350˚A', '8700 Â'
    # a bare capital A after a wavelength-sized number is an ångström: '1350-1450 A', '9200 to 24,500 A'
    text = re.sub(r"(\d[\d,]*(?:\.\d+)?)\s?A(?![A-Za-z])",
                  lambda m: m.group(1) + " å" if float(m.group(1).replace(",", "")) >= 900 else m.group(0), text)
    # λ notation, in ångström: 'λλ4270-6700', 'λ9200 to λ9460', 'λ21218'
    text = re.sub(r"λλ?\s?(\d{3,5}(?:\.\d+)?)(?:\s*([-–]|to)\s*λ?\s?(\d{3,5}(?:\.\d+)?))?(?!\s*(?:å|nm|µm|μm))",
                  lambda m: f"{m.group(1)} - {m.group(3)} å" if m.group(3) else f"{m.group(1)} å", text)
    text = re.sub(r"cm\s*(?:\^\s*)?(?:-|−|⁻)\s*1\b(?!\d)", "kayser", text)  # wavenumbers, '1970-2200 cm-1'
    text = re.sub(r"\s*\([LUD]SB\)", "", text)  # '556.55-560.69 (LSB) and 568.54-572.68 (USB) GHz'
    text = re.sub(r"\(\s*widths?\b[^)]*\)", "", text, flags=re.I)  # '(widths 0.94, 1.88 GHz)' are spw widths
    text = re.sub(r"(?<![\d.,])(\d{1,3}),(\d{3})(?![\d.])(?=\s*ghz)", r"\1.\2", text, flags=re.I)  # '22,235 GHz': a decimal comma
    text = re.sub(r"(?<![\d.,])(\d{1,3}),(\d{3}(?:\.\d+)?)(?=\s*(?:mhz|å))", r"\1\2", text, flags=re.I)  # '283,253.9 MHz'
    text = re.sub(r"(\d)-(?=[mg]hz\b)", r"\1 ", text, flags=re.I)  # '22-GHz H2O maser', '1612-MHz OH'
    text = re.sub(r"(\d+\.\d{3})\s(\d{1,3})(?=\s*[mg]hz\b)", r"\1\2", text, flags=re.I)  # '22.235 079 GHz'
    text = re.sub(r"(\d+\.\d*?)(\d)/(\d)(?=\s*[mg]hz\b)", r"\1\2, \1\3", text, flags=re.I)  # '1.665/7 GHz'
    text = re.sub(r"(H2O\s*)\(?\d{3}\)?\s*(?:→|->|[-–])\s*\(?\d{3}\)?", r"\1", text)  # 'H2O 616 → 523' is a transition
    text = re.sub(r"(?<![\d.])((?:[123]\s*(?:,|and|&)\s*)*[123])\s*mm\b", _mm_windows, text)  # '3 mm', '1, 2 and 3mm'
    # '2.2 µm - 2.4 µm', '22.243 GHz to 22.227 GHz': the unit written on both ends of a range
    text = re.sub(rf"({_NUM})\s*({_UNIT})\s*([-–—−]|to)\s*({_NUM})\s*\2", r"\1 \3 \4 \2", text, flags=re.I)
    text = re.sub(rf"({_NUM})\s*<\s*[λν]\s*<\s*({_NUM})", r"\1-\2", text)  # '1.8 < λ < 2.4µm'
    text = re.sub(r"(?<![\d.])(\d{1,2}) (\d{3})(?![\d.])", r"\1\2", text)  # thousands written with a space: '12 500 Å'
    text = re.sub(r"\b(?:inter-?chip\s+)?gaps?\s+between\b[^;)]*", " ", text, flags=re.I)  # a gap is not coverage
    text = re.sub(rf"\bbetween\s+({_NUM})\s+and\s+({_NUM})", r"\1-\2", text, flags=re.I)  # 'between 12500 and 23000 Å'
    text = re.sub(rf"\bbetween\s+({_NUM})\s*({_UNIT})\s+and\s+({_NUM})\s*\2", r"\1-\3 \2", text, flags=re.I)  # '... cm-1 and ... cm-1'
    text = _WAVE_PAIR.sub(_wave_pair, text)  # '7.5 and 13.5 µm', '2.28µm and 2.31µm': a range
    # quantum numbers are not frequencies: the 1 of 'J=2-1, 86.24 GHz' would otherwise join the list before 'GHz'
    text = re.sub(r"(?<![A-Za-z])v\s*=\s*\d+(?![\d.])(?:\s*(?:,|and|&)\s*\d+(?![\d.]))*", " ", text)  # 'v=1, 2'
    text = re.sub(r"(?<![A-Za-z])[JNFK]\s*=\s*\d+(?![\d.])(?:/\d+)?(?:\s*(?:[-–—−→]|->)\s*\d+(?![\d.])(?:/\d+)?)?", " ", text)
    end = rf"(?!\d)(?!(?!(?:{_UNIT})(?![a-z]))[A-Za-z])"  # a number may touch its unit ('240.0GHz'), no other letter
    num = rf"(?<![A-Za-z\d.=])({_NUM}){end}"  # not part of a name ('G750M', '12CO') or a quantum number ('J=2-1')
    unit = rf"(?<![A-Za-z])({_UNIT})(?![a-z])(?!\s*(?:\^|⁻|[-−]\s*\d))"  # not 'cm-1' (a wavenumber) or 'cm-2'
    token = re.compile(rf"{num}\s*(?:\.\.|[-–—−\ufffd]|to)\s*({_NUM}){end}|{num}|{unit}", re.I)
    separator = re.compile(r"[\s,;/&\[\]]*(?:(?:and|or)[\s,;/&\[\]]*)?", re.I)  # '[54-73] [102-220] µm'
    width = re.compile(r"\s*(?:(?:line\s+)?spws?|(?:spectral\s+)?windows?|wide|(?:total\s+)?band\s*width|width|resolution"
                       r"|channels?|higher|lower|apart|each|per\s+sideband|band\s+cent(?:e?re)d)\b", re.I)
    # '(DSB, WBS 2.4-4 GHz)' is an IF range of the backend, not the sky
    width_before = re.compile(r"(?:band\s*width|width|resolution|spacing|separation)\s*(?:of|=|:|is)?\s*[~∼≈]?\s*$"
                              r"|\b(?:WBS|IF)\s*$", re.I)
    out, pending, pos, start = [], [], 0, 0
    for m in token.finditer(text):
        gap = text[pos:m.start()]
        # numbers apart by more than a list separator, or by bare space ('CO 4-3 461.04 GHz'), are unrelated
        if not separator.fullmatch(gap) or (pending and not m.group(4) and not gap.strip()):
            pending = []
        if not pending:
            start = m.start()
        pos = m.end()
        if m.group(4):
            unit_name = m.group(4).lower().rstrip("s")
            conv = _TO_GHZ[unit_name]
            # '2 GHz total bandwidth', 'with a bandwidth of 1.875 GHz': widths, not frequencies
            if not width.match(text, pos) and not width_before.search(text, 0, start):
                for lo, hi in (p for p in pending if p[0] > 0 and p[1] > 0):  # a zero is never a frequency or wavelength
                    if not _plausible(lo, unit_name) or not _plausible(hi, unit_name):
                        continue
                    a, b = sorted((conv(lo), conv(hi)))
                    # no line in the atlas lies below OH at 1.6 GHz: a smaller number is a bandwidth, channel or window
                    if a >= 1:
                        out.append([round(a, 3), round(b, 3)])
            pending = []
        elif m.group(1):
            pending.append((float(m.group(1)), float(m.group(2))))
        else:
            pending.append((float(m.group(3)), float(m.group(3))))
    return out


def _plausible(value: float, unit: str) -> bool:
    """Whether a number can be a wavelength in this unit: nobody writes a UV wavelength as '0.1 µm' (it is a
    width, '∼ 0.1µm centered on Brα'), and a wavelength past 10 µm is not written in ångström (an OCR-merged range,
    '47706825 Å' for 4770–6825 Å)."""
    if unit in ("µm", "μm", "um", "micron"):
        return value >= 0.3
    if unit == "å":  # below the Lyman limit nothing in the atlas was observed: '6460-83 15Å' is an OCR split
        return 500 <= value <= 1e5
    if unit == "ghz":  # past Herschel/PACS (5.5 THz) a frequency is written in THz or µm: '75270GHz' is '75–270 GHz'
        return value <= 6000
    return True


# Rotational constants B (GHz) of linear molecules: a J -> J-1 line sits near 2 B J, close enough to place it in a
# band (CO J=16-15: 1844 vs 1841 GHz). Rest frequencies of the few non-linear lines that are named without one.
_ROTOR_B = {"CO": 57.636, "12CO": 57.636, "13CO": 55.101, "C18O": 54.891, "C17O": 56.180,
            "SiO": 21.712, "28SiO": 21.712, "29SiO": 21.449, "30SiO": 21.213, "HCN": 44.316, "H13CN": 43.170,
            "HNC": 45.332, "HCO+": 44.594, "CS": 24.496, "SiS": 9.077, "HC3N": 4.549, "N2H+": 46.587,
            "CN": 56.694, "PN": 23.495}
_FIXED_LINES = [(r"H2O\s*(?:6\s*\(?\s*1\s*,?\s*6\s*\)?\s*[-–→]\s*5\s*\(?\s*2\s*,?\s*3\s*\)?|616\s*[-–→]\s*523)", 22.235),
                (r"\b(?:H2O|water)\s+masers?\b", 22.235)]  # 'H2O maser line' with no other line named: the 22 GHz line
# NH3 metastable inversion lines (J,K) = (n,n), named anywhere after 'NH3': 'NH3 (J,K)=(1,1) and (2,2)'
_NH3_INVERSION = {1: 23.694, 2: 23.723, 3: 23.870, 4: 24.139, 5: 24.533, 6: 25.056}
# photometric bands (µm), and ALMA receiver bands (GHz)
_LETTER_UM = {"I": (0.7, 0.9), "J": (1.1, 1.4), "H": (1.5, 1.8), "K": (1.95, 2.45), "L": (3.4, 4.1), "M": (4.5, 5.0),
              "N": (8.0, 13.0), "Q": (17.0, 25.0)}
_ALMA_GHZ = {3: (84, 116), 4: (125, 163), 5: (163, 211), 6: (211, 275), 7: (275, 373), 8: (385, 500),
             9: (602, 720), 10: (787, 950)}


def lines_ghz(text: str) -> list[list[float]]:
    """Frequencies of rotational lines named without a frequency: 'CO J=2-1', '12CO and 13CO J = 1-0',
    'CO (2-1), (3-2)', 'SiO 2 → 1 (v = 1)', 'J = (1→0) 12CO', 'NH3 (3,3)'. A transition belongs to the species
    named since the previous transition (or the next one, when it comes first); only ΔJ = 1 counts, so 'JK=22-11'
    and velocity ranges are not lines."""
    text = text or ""
    out = {f for pat, f in _FIXED_LINES if re.search(pat, text)}
    nh3 = re.search(r"\bNH3\b|ammonia", text, re.I)
    if nh3:
        out |= {_NH3_INVERSION[int(n)] for n in re.findall(r"(?<![A-Za-z])\(\s*([1-6])\s*,\s*\1\s*\)", text[nh3.start():])}  # not 'aQ(2,2)', an infrared line
    names = "|".join(re.escape(k) for k in sorted(_ROTOR_B, key=len, reverse=True))
    token = re.compile(rf"(?<![A-Za-z0-9+])({names})(?![A-Za-z0-9+])|(?<![\d.(,])(?<!v\s=\s)(?<!v=)(\d{{1,2}})\s*(?:-|–|→|->)\s*(\d{{1,2}})(?![\d.])"
                       rf"|\(\s*(\d{{1,2}})\s*(?:-|–|→|->)\s*(\d{{1,2}})\s*\)")
    group, pending, waiting = [], [], []
    for m in token.finditer(text):
        if m.group(1):
            pending.append(m.group(1))
            for u in waiting:  # 'J = (1→0) 12CO'
                out.add(round(2 * _ROTOR_B[m.group(1)] * u, 3))
            waiting = []
            continue
        u, l = (int(m.group(2)), int(m.group(3))) if m.group(2) else (int(m.group(4)), int(m.group(5)))
        if u != l + 1:
            continue
        if pending:
            group, pending = pending, []
        if group:
            out.update(round(2 * _ROTOR_B[s] * u, 3) for s in group)
        else:
            waiting.append(u)
    return [[f, f] for f in sorted(out)]


def letter_bands_ghz(text: str) -> list[list[float]]:
    """'K band', 'K-band', 'N-band', 'band K', and 'ALMA Band 6' (only with ALMA named)."""
    text = text or ""
    out = []
    letters = [m.group(1) or m.group(2) for m in re.finditer(r"(?<![A-Za-z])([JHKLMNQ])[-\s]?band\b|\bband\s+([JHKLMNQ])\b", text)]
    # lists: 'H and K windows', 'I, J, H, and K infrared bands', 'J, H and K band'
    for m in re.finditer(r"(?<![A-Za-z])((?:[IJHKLMNQ]\s*(?:,\s*(?:and\s+)?|\s+and\s+|\s*&\s*))+[IJHKLMNQ])"
                         r"[-\s]+(?:infrared\s+)?(?:bands?|windows?)\b", text):
        letters += re.findall(r"[IJHKLMNQ]", m.group(1))
    for letter in dict.fromkeys(letters):
        lo, hi = _LETTER_UM[letter]
        out.append([round(C_UM_GHZ / hi, 3), round(C_UM_GHZ / lo, 3)])
    if "ALMA" in text:
        for m in re.finditer(r"\bband\s*(\d{1,2})\b", text, re.I):
            if int(m.group(1)) in _ALMA_GHZ:
                out.append(list(map(float, _ALMA_GHZ[int(m.group(1))])))
    return out


# Telescopes named in a facility string as written ('IRAM 30m (A100/B100, filterbank + VESPA)', 'SMA, IRAM PdBI'),
# in order; an instrument name stands for its telescope (SINFONI: VLT, HIFI: Herschel).
R_SUN_CM, AU_R_SUN = 6.957e10, 215.032


def plot_numeric(param: dict) -> float | None:
    """A parameter's plot-ready number in one unit per kind. The contract fixes it for teff, luminosity, distance,
    masses, mass-loss and velocities; radius and age it leaves open, and the extractor wrote them in the printed unit
    or converted. Radius goes to R_sun (cm, m and au converted when the number is the printed one; an angular radius,
    in mas, has none without a distance), age to years (Myr, log yr). Anything else is returned as given."""
    n, unit, kind = param.get("numeric"), (param.get("unit") or "").strip().lower(), param.get("param")
    if not isinstance(n, (int, float)) or kind not in ("radius", "age"):
        return n
    if kind == "radius":
        if unit.startswith("mas"):
            return None
        if unit in ("cm", "m"):  # a number in R_sun already (1.21e14 cm written as 1738) is far below a stellar radius in cm
            return round(n / (R_SUN_CM if unit == "cm" else R_SUN_CM / 100), 1) if n > 1e7 else n
        if unit == "au":
            return round(n * AU_R_SUN, 1) if n < 100 else n
        return n if "r_sun" in unit or "r⊙" in unit else None
    if unit in ("yr", "years", "a"):
        return n
    if unit == "myr":  # no star here is 1000 Myr old: a larger number is in years already (0.2 Myr written as 200000)
        return n * 1e6 if n < 1e3 else n
    if unit == "log yr":
        return round(10 ** n) if n < 20 else n
    return None


_TELESCOPES = [
    ("ALMA", r"\bALMA\b"), ("IRAM 30 m", r"IRAM[- ]?30|\bEMIR\b|\bHERA\b|\+\s*30[- ]?m\b"), ("NOEMA / PdBI", r"\bNOEMA\b|\bPdBI\b|Plateau de Bure"),
    ("SMA", r"\bSMA\b"), ("Herschel", r"Herschel|\bHIFI\b|\bPACS\b|\bSPIRE\b"), ("JCMT", r"\bJCMT\b"),
    ("APEX", r"\bAPEX\b|\bSEPIA|\bFLASH"), ("ARO SMT", r"\bSMT\b|Sub-?Millimeter Telescope"),
    ("Kitt Peak 12 m", r"(?:\bARO\b|\bNRAO\b|Kitt Peak)[^,;()]*?\b12\s*-?\s*m\b"),
    ("ARO (SMT or 12 m)", r"^(?!.*(?:\bSMT\b|\b12\s*-?\s*m\b)).*\bARO\b"), ("Nobeyama 45 m", r"Nobeyama|\bNRO 45"),
    ("OSO 20 m", r"\bOSO\b"), ("SEST", r"\bSEST\b"), ("Yebes 40 m", r"\bYebes\b"), ("NANTEN", r"\bNANTEN\b"),
    ("FCRAO 14 m", r"\bFCRAO\b"), ("CfA 1.2 m", r"\bCfA\b|Dame et al"), ("PMO 13.7 m", r"\bPMO\b"), ("Mopra", r"\bMopra\b"),
    ("ASTE", r"\bASTE\b"), ("OVRO", r"\bOVRO\b"), ("Parkes", r"\bParkes\b"), ("Effelsberg", r"\bEffelsberg\b"),
    ("Pushchino RT-22", r"\bPushchino\b"), ("KVN / KaVA", r"\bKVN\b|\bKaVA\b"), ("VERA", r"\bVERA\b"),
    ("JVN", r"\bJVN\b|Japanese VLBI"), ("VLBA", r"\bVLBA\b"), ("VLA", r"\bJ?VLA\b"), ("MERLIN", r"\bMERLIN\b"), ("ATCA", r"\bATCA\b"),
    ("SOFIA", r"\bSOFIA\b"), ("ISO", r"\bISO\b"), ("Spitzer", r"\bSpitzer\b"), ("HST", r"\bHST\b"),
    ("VLTI", r"\bVLTI\b|\bAMBER\b|\bMATISSE\b|\bGRAVITY\b|\bMIDI\b"),
    ("VLT", r"\bVLT\b|\bSINFONI\b|\bCRIRES\b|\bISAAC\b|\bUVES\b|\bVISIR\b|\bNACO\b"),
    ("Gemini", r"\bGemini\b|\bGEMINI\b|\bGNIRS\b|^(?!.*\bKPNO\b).*\bPhoenix\b|\bIGRINS\b|\bT-ReCS\b|\bFLAMINGOS"), ("Keck", r"\bKeck\b"),
    ("LBT", r"\bLBT\b"), ("IRTF", r"\bIRTF\b"), ("UKIRT", r"\bUKIRT\b"), ("CFHT", r"\bCFHT\b"), ("NOT", r"\bNOT\b"),
    ("WHT", r"\bWHT\b"), ("SOAR", r"\bSOAR\b"), ("NTT", r"\bNTT\b"), ("VATT", r"\bVATT\b"), ("ESO 2.2 m (FEROS)", r"\bFEROS\b"),
    ("du Pont 2.5 m", r"du Pont"), ("NAOJ 1.5 m", r"\bNAOJ 1\.5"), ("Ritter 1 m", r"\bRitter\b"), ("CASLEO", r"\bCASLEO\b"), ("CHARA", r"\bCHARA\b"), ("ISI", r"\bISI\b"), ("Stratoscope II", r"Stratoscope"),
]
# The domain a telescope mostly works in, for a use whose band could not be read from its search (the site places
# a use by its search band when it has one: Herschel's PACS is far-IR, SPIRE and HIFI sub-mm).
TELESCOPE_DOMAIN = {
    **dict.fromkeys(["HST", "CFHT", "NOT", "WHT", "ESO 2.2 m (FEROS)", "du Pont 2.5 m", "Ritter 1 m", "CASLEO"], "optical"),
    **dict.fromkeys(["VLT", "VLTI", "Gemini", "Keck", "LBT", "IRTF", "UKIRT", "SOAR", "NTT", "VATT", "NAOJ 1.5 m", "CHARA",
                     "Stratoscope II"], "nir"),
    **dict.fromkeys(["ISO", "Spitzer", "ISI"], "mir"),
    **dict.fromkeys(["Herschel", "SOFIA"], "fir"),
    **dict.fromkeys(["JCMT", "APEX", "ASTE"], "submm"),
    **dict.fromkeys(["ALMA", "IRAM 30 m", "NOEMA / PdBI", "SMA", "ARO SMT", "Kitt Peak 12 m", "ARO (SMT or 12 m)", "Nobeyama 45 m", "OSO 20 m", "SEST", "NANTEN",
                     "FCRAO 14 m", "CfA 1.2 m", "PMO 13.7 m", "Mopra", "OVRO"], "mm"),
    **dict.fromkeys(["Yebes 40 m", "Parkes", "Effelsberg", "Pushchino RT-22", "KVN / KaVA", "VERA", "JVN", "VLBA", "VLA", "MERLIN",
                     "ATCA"], "radio"),
}
# a receiver built for ALMA bands is not ALMA ('ARO SMT 1 mm (ALMA Band 6 receiver)', 'ALMA Band 9 mixers')
_ALMA_RECEIVER = re.compile(r"ALMA(?:-type)? Band \d+[^,;()]*?(?:receiver|mixers?|\bSBS\b)", re.I)


def telescopes(facility: str) -> list[str]:
    """Telescopes named in a facility string, in the order of _TELESCOPES; [] when none is recognised."""
    text = _ALMA_RECEIVER.sub("", facility or "")
    return [name for name, pat in _TELESCOPES if re.search(pat, text)]


def search_coverage(coverage: str, facility: str) -> tuple[list[list[float]], str]:
    """Where a search was made, in GHz, and how that was read: 'text' (frequencies or wavelengths written in the
    coverage), 'lines' (named lines), 'facility' (a frequency, wavelength or line in the facility name, e.g.
    'IRAM 30m SIS 3 mm'), 'band' (a band letter or ALMA band), or '' when nothing could be read."""
    for source, fn, text in (("text", coverage_ghz, coverage), ("lines", lines_ghz, coverage),
                             ("facility", coverage_ghz, facility), ("facility", lines_ghz, facility),
                             ("band", letter_bands_ghz, coverage), ("band", letter_bands_ghz, facility)):
        ghz = fn(text)
        if ghz:
            return ghz, source
    return [], ""


def species_entry(key: str, parent: str) -> dict:
    return {"key": key, "parent": parent, "html": formula_html(key),
            "name": NAMES.get(parent) or CLASSES.get(parent, {}).get("name", ""), "family": family(parent),
            "isotopologue": key != parent, **metadata(key)}


def presets_block() -> dict:
    """Molecule presets of the Compare page: Splatalogue's Top 20 list (pipeline/presets/), with atlas keys."""
    f = ROOT / "pipeline" / "presets" / "splatalogue_top20.json"
    if not f.exists():
        return {}
    d = json.loads(f.read_text())
    rows = []
    for sp_ in d["species"]:
        key, parent, _ = canonical(sp_["name"])
        rows.append({**species_entry(key, parent), "as_listed": sp_["name"], "splatalogue_id": sp_.get("splatalogue_id")})
    return {"top20": {"source": d["source"], "filter": d["filter"], "retrieved": d["retrieved"], "species": rows}}


def method_block() -> dict:
    """What the Method page states, read from the pipeline's own sources so the page cannot drift from them:
    protocol version and changes and the exclusion codes (docs/protocol.md), the queries (queries.json),
    the screeners (gate.py), the extraction contract hashes, and each year's flow (year_summary.facts)."""
    import hashlib
    import extract
    import gate
    import screen
    import year_summary
    sha = lambda f: hashlib.sha256(f.read_bytes()).hexdigest()
    if not (ROOT / "docs" / "protocol.md").exists():  # a partial tree (the offline build tests)
        return {}
    proto = (ROOT / "docs" / "protocol.md").read_text()
    version = re.search(r"^Version (\d+), (\d{4}-\d{2}-\d{2})", proto, re.M)
    changes = [{"version": m.group(1), "date": m.group(2), "text": " ".join(m.group(3).split())}
               for m in re.finditer(r"^- \*\*(v\d+(?: amendment)?) \((\d{4}-\d{2}-\d{2})\):\*\* (.+?\.)(?=\s)", proto, re.M | re.S)]
    codes = [{"code": c, "meaning": m.strip()} for c, m in re.findall(r"^\| `(EX-[A-Z]+)` \| (.+?) \|$", proto, re.M)]
    # full-text outcomes from the extraction files, whatever the state of the year's check (a check reopened
    # for rows added later, e.g. the maser papers of v5, does not hide papers already in the atlas)
    outcome = {}
    for f in list(EXTRACTIONS.glob("*.json")) + list((EXTRACTIONS / "failed").glob("*.json")):
        d = json.loads(f.read_text())
        if "__" in f.name or "bibcode" not in d:
            continue
        kind = ("included" if d.get("ok") and d["extraction"]["eligibility"]["decision"] == "include" else
                "excluded" if d.get("ok") else "no_fulltext" if d.get("outcome") == "no_fulltext" else None)
        if kind and not (kind == "no_fulltext" and d["bibcode"] in outcome):
            code = d["extraction"]["eligibility"]["code"] if kind == "excluded" else None
            outcome[d["bibcode"]] = (int(d.get("year") or d["bibcode"][:4]), kind, code)
    years = []
    for ydir in sorted((ROOT / "corpus" / "years").iterdir(), reverse=True):
        if not (ydir / "ads_results.json").exists():
            continue
        F = year_summary.facts(ydir)
        st, scr, hits, ids = F["st"], F["scr"], F["hits"], F["ids"]
        y = {"year": int(ydir.name), "query_version": F["res"].get("query_version"), "run": F["res"].get("run"),
             "hits": len(hits), "known": sum(1 for h in hits.values() if h.get("queries") == ["known"]), "screened": {s: len(F["mine"][s]) for s in ids},
             "passed": {s: F["dec"][s]["include"] + F["dec"][s]["maybe"] for s in ids},
             "codes": {s: dict(F["codes"][s]) for s in ids}, "check": st["state"], "check_passed": st["passed"],
             "overturned_inclusions": len(st.get("overturned_inclusions", [])),
             "overturned_exclusions": len(st.get("overturned_exclusions", [])), "sampled": st.get("sampled_exclusions"),
             "to_fulltext": len(st["to_fulltext"]), "no_fulltext": len(F["no_ft"]), "excluded_fulltext": len(F["excluded"]),
             "fulltext_codes": dict(F["ft_codes"]), "included": len(F["included"]), "pending": len(F["pending"]),
             "done": F["done"], "either": len(F["passed"]) if F["passed"] is not None else None,
             "joint": len(F["joint"]) if F["joint"] is not None else None,
             "outcomes": {k: sum(1 for yy, kk, _ in outcome.values() if yy == int(ydir.name) and kk == k)
                          for k in ("included", "excluded", "no_fulltext")}}
        y["fulltext_codes"] = dict(Counter(c for yy, kk, c in outcome.values() if yy == int(ydir.name) and kk == "excluded"))
        if F["passed"] is not None:
            # every passed paper lands in one box: awaiting a verdict, dropped, or confirmed (plus overturned exclusions)
            rows = gate.check_rows(ydir)
            verdict = {bb: (v if v in ("agree", "overturn") else None, sec) for bb, (v, _, sec) in rows.items()}
            confirmed = [bb for bb, (v, sec) in verdict.items() if v and gate.kept(v, sec)]
            passed = set(F["passed"])
            # a paper the check dropped is not a full-text outcome, even if a file was made for it before the verdict
            for bb, (v, sec) in verdict.items():
                if v and not gate.kept(v, sec) and bb in outcome and outcome[bb][0] == y["year"] and outcome[bb][1] != "included":
                    y["outcomes"][outcome[bb][1]] -= 1
                    if outcome[bb][2]:
                        y["fulltext_codes"][outcome[bb][2]] -= 1
            y |= {"awaiting_verdict": sum(1 for bb in passed if verdict.get(bb, (None,))[0] is None),
                  "dropped": sum(1 for bb in passed if verdict.get(bb, (None, None)) == ("overturn", "pass")),
                  "kept_out": sum(1 for bb in passed if verdict.get(bb, (None, None)) == ("agree", "exclusion")),
                  "confirmed": len(confirmed), "confirmed_joint": sum(1 for bb in confirmed if bb not in passed),
                  "awaiting_extraction": sum(1 for bb in confirmed if bb not in outcome)}
            # either = awaiting + dropped + kept_out + confirmed passed papers
            assert y["either"] == y["awaiting_verdict"] + y["dropped"] + y["kept_out"] + y["confirmed"] - y["confirmed_joint"], ydir.name
            a = [gate.passes(scr["A"][b]) for b in sorted(hits)]
            b_ = [gate.passes(scr["B"][b]) for b in sorted(hits)]
            k = gate.kappa(a, b_)
            y |= {"kappa": round(k, 2) if k is not None else None,
                  "agree": {"both": sum(x and z for x, z in zip(a, b_)), "a_only": sum(x and not z for x, z in zip(a, b_)),
                            "b_only": sum(z and not x for x, z in zip(a, b_)), "neither": sum(not (x or z) for x, z in zip(a, b_))}}
        years.append(y)
    queries = json.loads((ROOT / "pipeline" / "queries.json").read_text())
    return {
        "protocol": {"version": version.group(1) if version else None, "date": version.group(2) if version else None,
                     "changes": changes},
        "exclusion_codes": codes,
        "queries": {"version": queries["version"], "filter": queries["filter"], "Q1": queries["Q1"], "Q2": queries["Q2"]},
        "screeners": {k: {**v, "prompt_sha256": sha(screen.PROMPT), "schema_sha256": sha(screen.SCHEMA)} for k, v in gate.SCREENERS.items()},
        "sample": {"all_up_to_hits": 30, "fraction": 0.1, "minimum": 10},
        "extraction": {"model": extract.EXTRACT_MODEL, "prompt_sha256": sha(extract.PROMPT), "schema_sha256": sha(extract.SCHEMA),
                       "completeness_prompt_sha256": sha(extract.COMPLETENESS_PROMPT)},
        "years": years,
    }


def outside_search() -> dict[str, dict]:
    """Papers neither query returned (`queries: ["known"]`, docs/protocol.md, Other sources): bibcode -> where each
    came from. The atlas holds them, flagged; a count of what the search found leaves them out."""
    out = {}
    for f in sorted((ROOT / "corpus" / "years").glob("*/ads_results.json")):
        for h in json.loads(f.read_text())["hits"]:
            if h.get("queries") == ["known"]:
                out[h["bibcode"]] = {"source": h.get("source", ""), "added": h.get("added", "")[:10]}
    return out


def author_label(p: dict) -> str:
    last = p["first_author"].split(",")[0]
    if p["n_authors"] == 1:
        return f"{last} {p['year']}"
    if p["n_authors"] == 2:
        return f"{last} & {(p.get('second_author') or 'co.').split(',')[0]} {p['year']}"
    return f"{last} et al. {p['year']}"


def disambiguate_labels(papers: list[dict]) -> None:
    """Papers sharing a label get a letter after the year, in bibcode order ('Kamiński et al. 2013a', '… 2013b')."""
    groups: dict[str, list[dict]] = {}
    for p in papers:
        groups.setdefault(p["label"], []).append(p)
    for same in groups.values():
        if len(same) > 1:
            for i, p in enumerate(sorted(same, key=lambda q: q["bibcode"])):
                p["label"] += "abcdefghijklmnopqrstuvwxyz"[i] if i < 26 else f"-{i + 1}"


def main() -> None:
    papers = json.loads((ROOT / "corpus" / "papers.json").read_text())
    Q = json.loads((ROOT / "pipeline" / "queries.json").read_text())
    query = (f"Query version {Q['version']} ({Q['protocol']}), run once per publication year.\n"
             f"Q1: {Q['filter'].replace('{year}', 'Y')} {Q['Q1']}")
    species: dict[str, dict] = {}
    records = []
    stellar_params: dict[str, list] = {}  # star id -> cited parameters from the per-paper extractions
    dropped_params: dict[str, list] = {}  # star id -> parameters dropped during integration (amend.py), shown with the reason
    sources = text_source.load()
    outside = outside_search()
    for p in papers:
        if p["bibcode"] in outside:
            p["outside_search"] = outside[p["bibcode"]]
        p["label"] = author_label(p)
    disambiguate_labels(papers)
    for p in papers:
        p["pdf_url"] = f"https://arxiv.org/pdf/{p['arxiv']}" if p["arxiv"] else None
        p["fulltext"] = (ROOT / "corpus" / "text" / f"{p['bibcode']}.txt").exists()
        # a scan's text layer is OCR: its quotes are checked against that, not against the print
        p["text_source"] = (sources.get(p["bibcode"]) or {}).get("source")
        p.setdefault("stars", [])
        p["by_star"] = {}
        # protocol v3: one extraction per paper, records tagged with their target name
        # (resolved to a star id by promote.py); older contracts: one file per paper and star
        paper_file = EXTRACTIONS / f"{p['bibcode']}.json"
        paper_data = json.loads(paper_file.read_text()) if paper_file.exists() else None
        for star in p["stars"]:
            data, split = paper_data, bool(paper_data and "eligibility" in (paper_data.get("extraction") or {}))
            if not split:
                path = EXTRACTIONS / f"{p['bibcode']}__{star}.json"
                data = json.loads(path.read_text()) if path.exists() else (paper_data if star == "eta-car" else None)
            if not p["fulltext"] and not data:
                p["by_star"][star] = {"status": "no_fulltext"}
                continue
            if not data or not data.get("ok", True) or not data.get("extraction"):
                p["by_star"][star] = {"status": "pending"}
                continue
            ext, prov = data["extraction"], data["provenance"]
            obs_all, recs, params = ext.get("observations", []), ext.get("records", []), []
            if split:
                mine = {n for n, sid in p.get("target_ids", {}).items() if sid == star}
                # keep only this star's searches, and renumber the records' pointers to them
                keep = [k for k, o in enumerate(obs_all) if mine & set(o.get("targets", []))]
                renum = {k: n for n, k in enumerate(keep)}
                obs_all = [obs_all[k] for k in keep]
                recs = [{**r, "observations": [renum[k] for k in r.get("observations", []) if k in renum]}
                        for r in recs if r.get("target") in mine]
                params = [{**sp, "bibcode": p["bibcode"]} for sp in ext.get("stellar_parameters", []) if sp["target"] in mine]
                stellar_params.setdefault(star, []).extend(params)
                dropped_params.setdefault(star, []).extend(
                    {**sp, "bibcode": p["bibcode"]} for sp in ext.get("dropped_parameters", []) if sp["target"] in mine)
            # a record whose species is written in words is left out of the site and reported (it stays in the extraction)
            skipped = []
            for r in recs:
                try:
                    canonical(r["species"])
                except ValueError:
                    skipped.append(r["species"])
            recs = [r for r in recs if r["species"] not in skipped]
            if skipped:
                print(f"  {p['bibcode']} ({star}): not a species, left out: {', '.join(skipped)}")
            # the searches behind the records; absent from extractions made before 2026-09-30
            observations = [{**o, **dict(zip(("ghz", "ghz_from"), search_coverage(o.get("spectral_coverage", ""), o.get("facility", "")))),
                             "telescopes": telescopes(o.get("facility", ""))} for o in obs_all]
            summary = {}
            for r in recs:
                v = (r.get("audit") or {}).get("quote", {}).get("verdict")
                summary[v] = summary.get(v, 0) + 1
            p["by_star"][star] = {
                "status": "done",
                "observations": observations,
                "has_coverage": "observations" in ext,
                "n_records": len(recs),
                "notes": ext.get("paper_notes", ""),
                "audit_summary": summary if split or skipped else data.get("audit_summary", {}),
                "skipped_species": skipped,
                # records dropped during integration (amend.py --drop-record), shown with the reason
                "dropped_records": [{"species": r["species"], "status": r["status"], **r["dropped"]}
                                    for r in ext.get("dropped_records", []) if not split or r.get("target") in mine],
                "provenance": {k: prov.get(k) for k in ("extractor", "model", "prompt_sha256", "prompt_template_sha256", "schema_sha256", "source_sha256", "finished", "conversation_id")},
            }
            for i, rec in enumerate(recs):
                key, parent, variant = canonical(rec["species"])
                species.setdefault(key, species_entry(key, parent))
                records.append({
                    "id": f"{p['bibcode']}#{star}#{i + 1}",
                    "star": star, "bibcode": p["bibcode"], "year": p["year"],
                    "species": key, "species_raw": rec["species"], "variant": variant,
                    **{k: rec[k] for k in ("status", "transitions", "region", "facility", "quantities", "first_detection_claim", "evidence")},
                    "emission": rec.get("emission", "thermal"),  # pre-v5 records: thermal lines only
                    "telescopes": telescopes(rec.get("facility", "")),
                    "observations": [j for j in rec.get("observations", []) if 0 <= j < len(observations)],
                    "audit": rec.get("audit"), "model": prov["model"], "extractor": prov.get("extractor", ""),
                    **{k: rec[k] for k in ("amended_fields", "dropped_quantities") if rec.get(k)},
                })
        # paper-level roll-up used by the Papers view
        states = [v["status"] for v in p["by_star"].values()]
        p["extraction_status"] = ("no_fulltext" if "no_fulltext" in states else
                                  "done" if all(s == "done" for s in states) else
                                  "pending" if all(s == "pending" for s in states) else "partial")
        p["n_records"] = sum(v.get("n_records", 0) for v in p["by_star"].values())
    with_records = {r["star"] for r in records}
    for s in STARS:
        s["ascii"] = s.get("ascii") or s["name"]
        s["name"] = display_name(s["name"])
        # a discovered star is shown as curated once any of its papers has records
        s["status"] = "curated" if s["id"] in with_records else "queued"
        f = ROOT / "star_params" / f"{s['id']}.json"
        s["params"] = (json.loads(f.read_text())["parameters"] if f.exists() else []) + stellar_params.get(s["id"], [])
        for x in s["params"]:
            if x.get("param") in ("radius", "age"):
                x["numeric"] = plot_numeric(x)  # R_sun, yr (the contract leaves these units open)
        if dropped_params.get(s["id"]):
            s["dropped_params"] = dropped_params[s["id"]]
        # class from the papers first (issue #4); SIMBAD's type is kept for the star page when it differs
        overrides = json.loads(OVERRIDES.read_text()) if OVERRIDES.exists() else {}
        sptypes = [x for x in s["params"] if x.get("param") == "spectral_type"]
        simbad_type = s.get("simbad_type", s.get("type"))
        s["type"], s["type_source"] = classify.star_class({**s, "type": simbad_type}, overrides, sptypes)
        s["simbad_type"] = simbad_type
        note = classify.caveat(s, overrides)  # e.g. V838 Mon: shown with a warning, in no class total
        if note.get("text"):
            s["caveat"] = note["text"]
        if note and not note["class_statistics"]:
            s["class_statistics"] = False
        for x in s["params"]:
            if x.get("param") == "binarity":  # the state each paper claims, drawn as a glyph by the site
                x["multiplicity"] = classify.multiplicity_status(x, s, overrides)
                x["key_number"] = classify.multiplicity_key_number(x.get("value", ""))
        parsed = [classify.parse_sptype(x.get("value", "")) for x in sptypes]
        s["sp_class"] = next((x["temp"] for x in parsed if x["temp"]), None)  # temperature class, for the filter
    atlas = {
        "generated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "corpus_query": query,
        "stars": STARS,
        "species": dict(sorted(species.items())),
        "papers": papers,
        "records": records,
        "method": method_block(),
        "presets": presets_block(),
        "telescope_domains": TELESCOPE_DOMAIN,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("window.ATLAS = " + json.dumps(atlas, ensure_ascii=False, indent=1) + ";\n")
    log("site", f"{len(records)} records, {len(species)} species, {len(papers)} papers -> {OUT.relative_to(ROOT)}")
    for k, v in sorted(species.items()):
        log("site", f"  {k:10s} parent={v['parent']:8s} {v['family']:12s} {v['html']}")


if __name__ == "__main__":
    main()
