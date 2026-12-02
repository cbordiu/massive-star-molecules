"""The human check after screening (docs/protocol.md, v5): write it, read it, gate on it.

Two independent screeners (SCREENERS) decide every hit; their lines share
corpus/years/<Y>/screening.jsonl, told apart by `screener.id` (lines without an
id are screener A, written under v3). A paper *passes* if either screener
passes it (include or maybe, or `EX-MASER`: maser-only papers are in scope
from v5, and the screening prompt keeps the code so every year is screened
the same way); a *joint exclusion* is excluded by both.

corpus/years/<Y>/human_check.md lists every paper that passed, with both
decisions and the disagreements marked `split`, and a random sample of the
joint exclusions (seeded with the year, so the draw is reproducible). The user
fills the Verdict column with `agree` or `overturn` (synonyms such as `accept`
/ `reject` are read the same way), with a note for every overturn. Verdicts are
on the paper, read by the section the row was listed in: `agree` sends a
paper listed as passed to full text and keeps a paper listed as excluded out;
`overturn` does the opposite. A row keeps its meaning if a later screener
changes how the paper is routed.

The file is drawn once both screeners are complete. A check with no verdict
and no note yet is redrawn; one with verdicts is never rewritten, only
appended to: papers that pass and are not listed yet, and a top-up of the
joint-exclusion sample. A maser-coded paper listed as an exclusion before v5
and not overturned is asked again, as a passed paper. Only the user
fills verdicts.

The gate passes when both screeners are complete, the check lists every
passed paper and a full sample of joint exclusions, every row has a verdict,
every overturn has a note, and at most one sampled joint exclusion is
overturned. The papers that go to full text are then the passed papers the user
agreed with, plus any joint exclusion the user overturned.
"""

import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEARS = ROOT / "corpus" / "years"
SCREENERS = {"A": {"model": "claude-sonnet-5-5", "effort": "low"},
             "B": {"model": "gpt-6.1-sol", "effort": "medium"}}
V4_MARK = "Screeners:"  # header line of a check drawn under v4
HEADER = "| # | Bibcode | Title | Screening | Quote | Verdict | Note |"
RULE = "|---|---|---|---|---|---|---|"
AGREE = {"agree", "accept", "accepted", "yes", "ok"}
OVERTURN = {"overturn", "overturned", "reject", "rejected", "no"}


def screener_id(line: dict) -> str:
    return (line.get("screener") or {}).get("id", "A")


def screenings(ydir: Path) -> dict[str, dict[str, dict]]:
    """{screener id: {bibcode: latest line}} (re-runs append; the latest line wins)."""
    path = ydir / "screening.jsonl"
    out = {s: {} for s in SCREENERS}
    for line in (path.read_text().splitlines() if path.exists() else []):
        r = json.loads(line)
        out.setdefault(screener_id(r), {})[r["bibcode"]] = r
    return out


def screening(ydir: Path, screener: str = "A") -> dict[str, dict]:
    """One screener's latest line per bibcode."""
    return screenings(ydir)[screener]


MASER = "EX-MASER"  # a screening code, routed to full text from v5


def passes(line: dict) -> bool:
    return line["decision"] in ("include", "maybe") or line.get("code") == MASER


def maser_coded(scr: dict[str, dict], bibcode: str) -> bool:
    return any(scr[s][bibcode].get("code") == MASER for s in SCREENERS if bibcode in scr.get(s, {}))


def hit_list(ydir: Path) -> dict[str, dict]:
    return {h["bibcode"]: h for h in json.loads((ydir / "ads_results.json").read_text())["hits"]}


def incomplete(scr: dict[str, dict], hits: dict) -> list[str]:
    """'screener B: 12/61 hits' for every screener that has not decided every hit."""
    out = []
    for s in SCREENERS:
        done = {b for b, r in scr.get(s, {}).items() if r["decision"] != "failed"} & set(hits)
        if len(done) < len(hits):
            out.append(f"screener {s}: {len(done)}/{len(hits)} hits")
    return out


def split(scr: dict[str, dict], hits: dict) -> tuple[list[str], list[str]]:
    """(passed by either screener, excluded by both), both sorted."""
    passed = sorted(b for b in hits if any(passes(scr[s][b]) for s in SCREENERS))
    return passed, sorted(b for b in hits if b not in passed)


def sample_size(n_hits: int, n_excluded: int) -> int:
    return n_excluded if n_hits <= 30 else min(n_excluded, max(10, math.ceil(0.1 * n_excluded)))


def kappa(a: list[bool], b: list[bool]) -> float | None:
    """Cohen's kappa of two binary raters; None when chance agreement is 1 (both constant and equal)."""
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return None if pe == 1 else (po - pe) / (1 - pe)


def write_check(ydir: Path) -> bool:
    """Draw human_check.md once both screeners are complete, or append the rows it lacks.
    Returns True if the file was written or extended now."""
    path = ydir / "human_check.md"
    scr, hits = screenings(ydir), hit_list(ydir)
    if not hits or incomplete(scr, hits):
        return False
    year = int(ydir.name)
    passed, joint = split(scr, hits)
    existing = read_check(ydir)
    fresh = not path.exists() or not any(v or n for v, n in existing.values())
    if fresh:
        existing = {}
    else:  # a maser paper kept excluded under the rule of v1-v4 is asked again, as a passed paper
        existing = {b: r for b, r in existing.items() if not (b in passed and maser_coded(scr, b) and r[0] != "overturn"
                                                              and check_rows(ydir)[b][2] == "exclusion")}
    n = sample_size(len(hits), len(joint))
    pool = [b for b in joint if b not in existing]
    have = sum(b in existing for b in joint)
    sample = sorted(random.Random(year).sample(pool, min(len(pool), max(0, n - have))))
    new_passed = [b for b in passed if b not in existing]
    if not fresh and not new_passed and not sample:
        return False
    cell = lambda t, k: t[:k].replace("|", "/").replace("\n", " ")

    def screening_cell(b):
        d = {s: scr[s][b] for s in SCREENERS}
        disagree = len({passes(r) for r in d.values()}) > 1
        maser = any(r["code"] == MASER for r in d.values())
        return (("**split** " if disagree else "") + ("**maser** " if maser else "")
                + "; ".join(f"{s} {r['decision']} {r['code']}" for s, r in d.items()))

    def rows(bibs, start):
        quote = lambda b: next((scr[s][b]["quote"] for s in SCREENERS if passes(scr[s][b])), scr["A"][b]["quote"])
        return [f"| {i} | {b} | {cell(hits[b]['title'], 80)} | {screening_cell(b)} | {cell(quote(b), 160)} |  |  |"
                for i, b in enumerate(bibs, start)]

    pass_note = ("`agree` sends the paper to full text; `overturn` drops it. **split** marks a paper one screener "
                 "passed and the other excluded; **maser** one coded `EX-MASER`, in scope from v5.")
    excl_note = ("`agree` keeps the paper excluded; `overturn` sends it to full text. More than one overturn here "
                 "means the prompt or criteria are fixed and the year is re-screened.")
    if fresh:
        models = ", ".join(f"{s} = {next(iter(scr[s].values()))['screener'].get('model', '?')}" for s in SCREENERS)
        text = "\n".join([
            f"# Human check of screening, {year}", "",
            f"{V4_MARK} {models}, deciding independently (docs/protocol.md, v5).", "",
            "Fill **Verdict** with `agree` or `overturn` in every row, and add a note for every overturn.",
            "Nothing of this year is read in full text until every row has a verdict (docs/protocol.md).", "",
            f"## Passed by either screener ({len(passed)}): confirm each", "",
            pass_note, "", HEADER, RULE, *rows(passed, 1), "",
            f"## Excluded by both screeners: random sample of {n} of {len(joint)} (seed {year})", "",
            excl_note, "", HEADER, RULE, *rows(sample, len(passed) + 1), ""])
        if path.exists() and path.read_text() == text:
            return False
        path.write_text(text)
        return True
    start = 1 + sum(1 for l in path.read_text().splitlines()
                    if len(c := [x.strip() for x in l.strip().strip("|").split("|")]) == 7 and c[0].isdigit())
    add = ["", "## Added after the check was filled (docs/protocol.md)", "",
           "Rows this check did not list before: papers a later screener passed, maser papers (in scope from v5), "
           "or a top-up of the exclusion sample. The verdicts above are kept.", ""]
    if new_passed:
        add += [f"### Passed by either screener, not listed above ({len(new_passed)})", "",
                pass_note, "", HEADER, RULE, *rows(new_passed, start), ""]
    if sample:
        add += [f"### Excluded by both screeners: sample top-up, {len(sample)} more for {n} of {len(joint)} "
                f"(seed {year})", "", excl_note, "", HEADER, RULE, *rows(sample, start + len(new_passed)), ""]
    path.write_text(path.read_text().rstrip("\n") + "\n" + "\n".join(add))
    return True


def check_rows(ydir: Path) -> dict[str, tuple[str, str, str]]:
    """{bibcode: (verdict, note, section)} for every row of human_check.md; section is
    'pass' or 'exclusion', from the heading the row is listed under (v3 to v5 headings).
    A paper listed twice (a maser exclusion asked again) reads its later row."""
    path = ydir / "human_check.md"
    out, section = {}, None
    if path.exists():
        for line in path.read_text().splitlines():
            if line.startswith("#"):
                section = "pass" if "Passed" in line else "exclusion" if "Excluded" in line else section
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 7 and cells[0].isdigit():
                v = cells[5].lower()
                out[cells[1]] = ("agree" if v in AGREE else "overturn" if v in OVERTURN else v, cells[6], section)
    return out


def read_check(ydir: Path) -> dict[str, tuple[str, str]]:
    """{bibcode: (verdict, note)} for every row of human_check.md."""
    return {b: (v, n) for b, (v, n, _) in check_rows(ydir).items()}


def kept(verdict: str, section: str) -> bool:
    """Whether a filled row sends its paper to full text."""
    return (verdict == "agree") == (section == "pass")


def status(ydir: Path) -> dict:
    """Gate status and, when it passes, the papers that go to full text."""
    scr, hits = screenings(ydir), hit_list(ydir)
    inc = incomplete(scr, hits)
    if inc:
        return {"passed": False, "state": "screening incomplete (" + "; ".join(inc) + ")", "to_fulltext": []}
    if not hits:  # nothing found, so nothing to check or read
        return {"passed": True, "state": "no hits", "to_fulltext": []}
    rows = check_rows(ydir)
    verdicts = {b: (v, n) for b, (v, n, _) in rows.items()}
    if not verdicts:
        return {"passed": False, "state": "not drawn yet" if not (ydir / "human_check.md").exists() else "empty",
                "to_fulltext": []}
    passed, joint = split(scr, hits)
    filled = {b: v for b, (v, _) in verdicts.items() if v in ("agree", "overturn")}
    sampled = [b for b in verdicts if b in joint]
    overturned = [b for b in filled if filled[b] == "overturn"]
    overturned_excl = [b for b in overturned if rows[b][2] == "exclusion"]
    info = {"rows": len(verdicts), "reviewed": len(filled), "sampled_exclusions": len(sampled),
            "joint_exclusions": len(joint),
            "overturned_inclusions": [b for b in overturned if rows[b][2] == "pass"],
            "overturned_exclusions": overturned_excl}
    missing = [b for b in passed if b not in verdicts]
    if missing or len(sampled) < sample_size(len(hits), len(joint)):
        return {**info, "passed": False, "to_fulltext": [],
                "state": "pending: the check lacks rows (run pipeline/year_summary.py to add them)"}
    if len(filled) < len(verdicts):
        odd = sorted({v for v, _ in verdicts.values() if v and v not in ("agree", "overturn")})
        return {**info, "passed": False, "to_fulltext": [], "state": f"pending: {len(filled)}/{len(verdicts)} rows reviewed"
                + (f" (unrecognised verdicts {odd}: use agree or overturn)" if odd else "")}
    unnoted = [b for b, (v, note) in verdicts.items() if v == "overturn" and not note]
    if unnoted:
        return {**info, "passed": False, "to_fulltext": [],
                "state": f"pending: every overturn needs a note ({', '.join(unnoted)})"}
    if sum(b in joint for b in overturned_excl) > 1:
        return {**info, "passed": False, "to_fulltext": [],
                "state": "failed: more than one joint exclusion overturned; fix the prompt and re-screen"}
    to_ft = sorted(b for b, v in filled.items() if kept(v, rows[b][2]))
    return {**info, "passed": True, "state": "passed", "to_fulltext": to_ft}


def screener_errors(ydir: Path) -> dict[str, dict]:
    """Each screener scored against the verdicts filled so far:
    {id: {"checked": n, "false_pass": [...], "false_exclusion": [...]}}."""
    scr, hits = screenings(ydir), hit_list(ydir)
    truth = {b: kept(v, sec) for b, (v, _, sec) in check_rows(ydir).items() if v in ("agree", "overturn") and b in hits}
    out = {}
    for s in SCREENERS:
        rows = {b: k for b, k in truth.items() if b in scr.get(s, {}) and scr[s][b]["decision"] != "failed"}
        out[s] = {"checked": len(rows),
                  "false_pass": sorted(b for b, k in rows.items() if passes(scr[s][b]) and not k),
                  "false_exclusion": sorted(b for b, k in rows.items() if not passes(scr[s][b]) and k)}
    return out
