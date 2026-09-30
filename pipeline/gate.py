"""The human check after screening (docs/protocol.md, v3): write it, read it, gate on it.

corpus/years/<Y>/human_check.md lists every paper screened `include` or `maybe`
and a random sample of the model's exclusions (seeded with the year, so the
draw is reproducible). The user fills the Verdict column with `agree` or
`overturn` (synonyms such as `accept` / `reject` are read the same way), with a
note for every overturn. The file is written once and never overwritten; only the user edits it.

The gate passes when every row has a verdict and at most one sampled exclusion
is overturned. The papers that go to full text are then the screened
inclusions the user agreed with, plus any exclusion the user overturned.
"""

import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEARS = ROOT / "corpus" / "years"
HEADER = "| # | Bibcode | Title | Screening | Quote | Verdict | Note |"
AGREE = {"agree", "accept", "accepted", "yes", "ok"}  # read as agreement with the model
OVERTURN = {"overturn", "overturned", "reject", "rejected", "no"}


def screening(ydir: Path) -> dict[str, dict]:
    """Latest screening line per bibcode (re-runs append)."""
    path = ydir / "screening.jsonl"
    rows = [json.loads(l) for l in path.read_text().splitlines()] if path.exists() else []
    return {r["bibcode"]: r for r in rows}


def sample_size(n_hits: int, n_excluded: int) -> int:
    return n_excluded if n_hits <= 30 else min(n_excluded, max(10, math.ceil(0.1 * n_excluded)))


def write_check(ydir: Path) -> bool:
    """Draw and write human_check.md once screening is complete. Returns True if written now."""
    path = ydir / "human_check.md"
    scr = screening(ydir)
    hits = {h["bibcode"]: h for h in json.loads((ydir / "ads_results.json").read_text())["hits"]}
    if path.exists() or not scr or len(scr) < len(hits) or any(s["decision"] == "failed" for s in scr.values()):
        return False
    year = int(ydir.name)
    passed = sorted(b for b, s in scr.items() if s["decision"] in ("include", "maybe"))
    excluded = sorted(b for b, s in scr.items() if s["decision"] == "exclude")
    n = sample_size(len(hits), len(excluded))
    sample = sorted(random.Random(year).sample(excluded, n))
    cell = lambda t, k: t[:k].replace("|", "/").replace("\n", " ")

    def rows(bibs, start):
        return [f"| {i} | {b} | {cell(hits[b]['title'], 80)} | {scr[b]['decision']} {scr[b]['code']} | "
                f"{cell(scr[b]['quote'], 160)} |  |  |" for i, b in enumerate(bibs, start)]

    path.write_text("\n".join([
        f"# Human check of screening, {year}", "",
        "Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.",
        "Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).", "",
        f"## Passed screening ({len(passed)}): confirm each", "",
        "An overturned inclusion is dropped.", "", HEADER, "|---|---|---|---|---|---|---|", *rows(passed, 1), "",
        f"## Excluded at screening: random sample of {n} of {len(excluded)} (seed {year})", "",
        "An overturned exclusion goes to full text. More than one overturn here means the prompt or criteria "
        "are fixed and the year is re-screened.", "",
        HEADER, "|---|---|---|---|---|---|---|", *rows(sample, len(passed) + 1), ""]))
    return True


def read_check(ydir: Path) -> dict[str, tuple[str, str]]:
    """{bibcode: (verdict, note)} for every row of human_check.md."""
    path = ydir / "human_check.md"
    out = {}
    if path.exists():
        for line in path.read_text().splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 7 and cells[0].isdigit():
                v = cells[5].lower()
                out[cells[1]] = ("agree" if v in AGREE else "overturn" if v in OVERTURN else v, cells[6])
    return out


def status(ydir: Path) -> dict:
    """Gate status and, when it passes, the papers that go to full text."""
    scr, verdicts = screening(ydir), read_check(ydir)
    if not verdicts:
        return {"passed": False, "state": "not drawn yet (screening incomplete)" if not (ydir / "human_check.md").exists()
                else "empty", "to_fulltext": []}
    filled = {b: v for b, (v, _) in verdicts.items() if v in ("agree", "overturn")}
    sampled_excl = [b for b in verdicts if scr[b]["decision"] == "exclude"]
    overturned_excl = [b for b in sampled_excl if filled.get(b) == "overturn"]
    info = {"rows": len(verdicts), "reviewed": len(filled), "overturned_inclusions":
            [b for b in verdicts if scr[b]["decision"] != "exclude" and filled.get(b) == "overturn"],
            "overturned_exclusions": overturned_excl}
    if len(filled) < len(verdicts):
        odd = sorted({v for v, _ in verdicts.values() if v and v not in ("agree", "overturn")})
        return {**info, "passed": False, "to_fulltext": [], "state": f"pending: {len(filled)}/{len(verdicts)} rows reviewed"
                + (f" (unrecognised verdicts {odd}: use agree or overturn)" if odd else "")}
    unnoted = [b for b, (v, note) in verdicts.items() if v == "overturn" and not note]
    if unnoted:
        return {**info, "passed": False, "to_fulltext": [],
                "state": f"pending: every overturn needs a note ({', '.join(unnoted)})"}
    if len(overturned_excl) > 1:
        return {**info, "passed": False, "state": "failed: more than one exclusion overturned; fix the prompt and re-screen",
                "to_fulltext": []}
    to_ft = sorted([b for b, s in scr.items() if s["decision"] in ("include", "maybe") and filled.get(b) != "overturn"]
                   + overturned_excl)
    return {**info, "passed": True, "state": "passed", "to_fulltext": to_ft}
