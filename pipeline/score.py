"""Score extractions against the known-answer set (extractions/bench/known_answers.json).

Recall is what the quote audit cannot measure: which species, and which key
quantities, an extraction left out. Species names are compared loosely (12CO =
CO, spaces, parentheses and vibrational states ignored); temperatures match any
temperature kind; numbers match within 2% (a range matches if either end does).
Species an extraction has but the key lacks are listed as `extra`: either an
error or a gap in the key.

Usage:
    python pipeline/score.py extractions extractions/bench/claude-opus-5-5-labels ...
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = ROOT / "extractions" / "bench" / "known_answers.json"
TEMPS = {"excitation_temperature", "rotational_temperature", "kinetic_temperature"}


def norm_species(s: str) -> str:
    s = re.sub(r",?\s*v\s*=\s*\d.*$", "", s)  # vibrational state
    s = re.sub(r"[\s()\[\]]", "", s).lower()
    return "co" if s == "12co" else s


def norm_name(s: str) -> str:
    return re.sub(r"[\s_]", "", s).lower()


def numbers(value: str) -> list[float]:
    out = []
    for mant, exp in re.findall(r"(\d+(?:\.\d+)?)(?:\s*[eE]\s*([+-]?\d+))?", (value or "").replace(",", "")):
        out.append(float(mant) * 10 ** int(exp or 0))
    return out


def kind_of(k: str) -> str:
    return "temperature" if k in TEMPS else k


def score(ext: dict, key: dict) -> dict:
    res = {}
    for tname, want in key["targets"].items():
        recs = [r for r in ext["records"] if norm_name(r["target"]) == norm_name(tname)]
        have = {norm_species(r["species"]) for r in recs}
        exp = {norm_species(s) for s in want["species"]}
        found_q, missed_q = [], []
        for q in want["quantities"]:
            ok = any((q["species"] == "any" or norm_species(r["species"]) == norm_species(q["species"]))
                     and kind_of(x["kind"]) == q["kind"]
                     and any(abs(n - q["value"]) <= 0.02 * abs(q["value"]) for n in numbers(x["value"]))
                     for r in recs for x in r["quantities"])
            (found_q if ok else missed_q).append(f"{q['species']} {q['kind']}={q['value']:g}")
        res[tname] = {"species_found": sorted(exp & have), "species_missed": sorted(exp - have),
                      "extra": sorted(have - exp), "q_found": found_q, "q_missed": missed_q}
    return res


def main() -> None:
    key = {k: v for k, v in json.loads(KEY.read_text()).items() if not k.startswith("_")}
    for d in sys.argv[1:]:
        tot = [0, 0, 0, 0]
        print(f"\n### {d}")
        for bib, k in key.items():
            f = Path(d) / f"{bib}.json"
            if not f.exists():
                f = next(Path(d).glob(f"{bib}*.json"), None)
            if not f:
                print(f"  {bib}: no extraction")
                continue
            for t, r in score(json.loads(f.read_text())["extraction"], k).items():
                ns, nq = len(r["species_found"]) + len(r["species_missed"]), len(r["q_found"]) + len(r["q_missed"])
                tot = [tot[0] + len(r["species_found"]), tot[1] + ns, tot[2] + len(r["q_found"]), tot[3] + nq]
                print(f"  {bib} {t}: species {len(r['species_found'])}/{ns}, quantities {len(r['q_found'])}/{nq}")
                if r["species_missed"]:
                    print(f"      missed species: {', '.join(r['species_missed'])}")
                if r["q_missed"]:
                    print(f"      missed values:  {', '.join(r['q_missed'])}")
                if r["extra"]:
                    print(f"      extra (error or key gap): {', '.join(r['extra'])}")
        print(f"  TOTAL: species {tot[0]}/{tot[1]}, quantities {tot[2]}/{tot[3]}")


if __name__ == "__main__":
    main()
