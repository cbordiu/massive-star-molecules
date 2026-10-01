"""Synthetic papers, extractions and years for the tests: no network, no model, no real data."""

import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))

BIB = "2099TEST....1....1A"
TARGETS = ["Star A", "Star B"]
PAGE1 = """Test paper. We detect CO and 13CO emission towards Star A and Star B with ALMA Band 6,
covering 211.4-215.2 and 226.8-230.6 GHz with an rms of 1.2 mJy/beam.
The adopted distance to Star A is 1.6 kpc (Zhang et al. 2012). Its outflow reaches 50,000 au at 6 400 K."""
PAGE2 = """| Pos | N(CO) (cm-2) | Tex (K) |
|-----|--------------|---------|
| A1  | 2.1e17       | 150     |
| A2  | 3.4e17       | 200     |
The [CO/13CO] ratio has an average value of 5.2 in Star A. We searched for SiO without detecting it."""


def paper_text() -> str:
    return f"\n=== PAGE 1 ===\n{PAGE1}\n=== PAGE 2 ===\n{PAGE2}\n"


def write_texts(text_dir: Path, bib: str = BIB) -> None:
    text_dir.mkdir(parents=True, exist_ok=True)
    for suffix in (".txt", ".layout.txt", ".md"):
        (text_dir / f"{bib}{suffix}").write_text(paper_text())


def ev(quote: str, page: int = 1, location: str = "Sect. 1") -> dict:
    return {"page": page, "location": location, "quote": quote}


def extraction() -> dict:
    """A valid per-paper extraction (contract of protocol v5) of the synthetic paper."""
    q_det = "We detect CO and 13CO emission towards Star A and Star B with ALMA Band 6"
    q_obs = "covering 211.4-215.2 and 226.8-230.6 GHz with an rms of 1.2 mJy/beam."
    rec = lambda target, species, status="detected", quantities=(): {
        "target": target, "species": species, "status": status, "emission": "thermal", "transitions": ["J=2-1"], "region": "",
        "facility": "ALMA Band 6", "observations": [0], "quantities": list(quantities),
        "first_detection_claim": False, "evidence": ev(q_det)}
    n_range = {"kind": "column_density", "value": "2.1e17 - 3.4e17", "error": "", "limit": "range", "unit": "cm-2",
               "method": "LTE", "evidence": ev("| A1  | 2.1e17       | 150     |", 2, "Table 1"),
               "evidence_max": ev("| A2  | 3.4e17       | 200     |", 2, "Table 1"), "components": "2 positions, Table 1"}
    ratio = {"kind": "isotopic_ratio", "value": "5.2", "error": "", "limit": "none", "unit": "relative to 13CO",
             "method": "", "evidence": ev("The [CO/13CO] ratio has an average value of 5.2 in Star A.", 2)}
    return {
        "bibcode": BIB,
        "eligibility": {"decision": "include", "code": "IN", "reason": "Own ALMA detections.", "evidence": ev(q_det)},
        "targets": list(TARGETS),
        "paper_notes": "Synthetic test paper.",
        "observations": [{"targets": list(TARGETS), "facility": "ALMA Band 6",
                          "spectral_coverage": "211.4-215.2 and 226.8-230.6 GHz", "sensitivity": "1.2 mJy/beam",
                          "beam": "", "evidence": ev(q_obs)}],
        "records": [rec("Star A", "CO", quantities=[n_range, ratio]), rec("Star B", "CO"), rec("Star B", "13CO"),
                    {**rec("Star A", "SiO", "not_detected"),
                     "evidence": ev("We searched for SiO without detecting it.", 2)}],
        "stellar_parameters": [
            {"target": "Star A", "param": "distance", "value": "1.6", "unit": "kpc", "limit": "none", "numeric": 1.6,
             "origin": "adopted", "cited": "Zhang et al. 2012", "note": ""},
            {"target": "Star B", "param": "teff", "value": "98765", "unit": "K", "limit": "none", "numeric": 98765,
             "origin": "this_paper", "cited": "", "note": "not in the paper: must be flagged"}],
    }


def result_envelope(structured, events=None) -> dict:
    """What llm.call returns for a good call."""
    return {"status": "SUCCESS", "structured_output": structured, "response": json.dumps(structured),
            "events": events or {}, "usage": {"total_tokens": 1}, "conversation_id": "t"}


def tempdir() -> Path:
    return Path(tempfile.mkdtemp(prefix="cse-atlas-test-"))


def screening_line(bib: str, decision: str, screener: str | None = "A") -> dict:
    code = {"include": "IN", "maybe": "MAYBE", "exclude": "EX-TARGET"}
    who = {"model": f"test-{screener or 'v3'}"} | ({"id": screener} if screener else {})
    return {"bibcode": bib, "decision": decision, "code": code[decision], "quote": f"q {screener}", "targets": [],
            "reason": "r", "quote_check": "exact", "screener": who, "attempts": []}


def write_year(years: Path, year: int, decisions: dict[str, str], b: dict[str, str] | None = None) -> Path:
    """A searched year screened by A (`decisions` {bibcode: include|maybe|exclude}) and by B (`b`,
    default the same decisions; pass {} to leave B unscreened)."""
    ydir = years / str(year)
    ydir.mkdir(parents=True)
    hits = [{"bibcode": b, "title": f"Title of {b}", "arxiv": None} for b in decisions]
    (ydir / "ads_results.json").write_text(json.dumps(
        {"year": year, "query_version": 3, "protocol": "test", "run": "now", "counts": {}, "hits": hits}))
    b = decisions if b is None else b
    lines = [screening_line(x, d, "A") for x, d in decisions.items()] + [screening_line(x, d, "B") for x, d in b.items()]
    (ydir / "screening.jsonl").write_text("".join(json.dumps(l) + "\n" for l in lines))
    return ydir


def add_screening(ydir: Path, decisions: dict[str, str], screener: str | None) -> None:
    with (ydir / "screening.jsonl").open("a") as f:
        f.writelines(json.dumps(screening_line(x, d, screener)) + "\n" for x, d in decisions.items())


def fill_check(ydir: Path, verdicts: dict[str, str], default: str = "agree", note: str = "test note") -> None:
    """Fill human_check.md: verdicts {bibcode: agree|overturn}, the rest `default` ('' leaves it empty).
    Overturns get `note`."""
    path = ydir / "human_check.md"
    out = []
    for line in path.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 7 and cells[0].isdigit():
            cells[5] = verdicts.get(cells[1], default)
            cells[6] = note if cells[5] == "overturn" else ""
            line = "| " + " | ".join(cells) + " |"
        out.append(line)
    path.write_text("\n".join(out) + "\n")
