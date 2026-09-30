"""Year summary: flow counts, recall check, human check and cost (docs/protocol.md).

Reads corpus/years/<Y>/{ads_results.json, screening.jsonl, fulltext.jsonl} and
writes corpus/years/<Y>/summary.md. On first run it also draws the human-check
sample of model exclusions (seeded with the year, so the draw is reproducible)
into corpus/years/<Y>/human_check.md, where the user fills the Verdict column
with `agree` or `overturn`. That file is never overwritten; its verdicts are
read back into the summary.

A year is DONE when every hit has a screening decision, every paper that passed
screening has a full-text outcome, and the human check is complete and passed.

Usage:
    python pipeline/year_summary.py --year 2025
"""

import argparse
import json
import math
import random
from collections import Counter
from pathlib import Path

import bench_report

ROOT = Path(__file__).resolve().parent.parent
YEARS = ROOT / "corpus" / "years"


def jsonl(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.read_text().splitlines()] if path.exists() else []


def latest(rows: list[dict]) -> dict[str, dict]:
    """The last line per bibcode wins (re-runs append)."""
    return {r["bibcode"]: r for r in rows}


def cost(rows: list[dict], key: str) -> tuple[int, float]:
    tokens, usd = 0, 0.0
    for r in rows:
        model = (r.get(key) or {}).get("model", "")
        for a in r.get("attempts", []):
            u = a.get("usage") or {}
            tokens += u.get("total_tokens", 0)
            try:
                usd += bench_report.price(model, u)
            except StopIteration:  # no list price for this model
                pass
    return tokens, usd


def sample_size(n_hits: int, n_excluded: int) -> int:
    return n_excluded if n_hits <= 30 else min(n_excluded, max(10, math.ceil(0.1 * n_excluded)))


def human_check(ydir: Path, year: int, hits: dict, screening: dict) -> dict:
    path = ydir / "human_check.md"
    excluded = sorted(b for b, s in screening.items() if s["decision"] == "exclude")
    if not path.exists() and excluded and all(s["decision"] != "failed" for s in screening.values()):
        n = sample_size(len(hits), len(excluded))
        picked = sorted(random.Random(year).sample(excluded, n))
        rows = [f"| {i} | {b} | {hits[b]['title'][:80].replace('|', '/')} | {screening[b]['code']} | "
                f"{screening[b]['quote'][:160].replace('|', '/')} |  |  |" for i, b in enumerate(picked, 1)]
        path.write_text("\n".join([
            f"# Human check of screening exclusions, {year}", "",
            f"Random sample of {n} of the {len(excluded)} model exclusions (seed {year}); protocol: all when "
            "the year has 30 hits or fewer, otherwise 10% with a minimum of 10.",
            "Fill **Verdict** with `agree` or `overturn`, and add a note for every overturn.", "",
            "| # | Bibcode | Title | Code | Quote | Verdict | Note |", "|---|---|---|---|---|---|---|", *rows, ""]))
    if not path.exists():
        return {"status": "not drawn yet"}
    verdicts = []
    for line in path.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 7 and cells[0].isdigit():
            verdicts.append(cells[5].lower())
    over = sum(v == "overturn" for v in verdicts)
    filled = sum(v in ("agree", "overturn") for v in verdicts)
    status = ("pending" if filled < len(verdicts) else "passed" if over <= 1 else "failed: re-screen the year")
    return {"status": status, "sampled": len(verdicts), "reviewed": filled, "overturned": over}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, required=True)
    args = ap.parse_args()
    ydir = YEARS / str(args.year)
    res = json.loads((ydir / "ads_results.json").read_text())
    hits = {h["bibcode"]: h for h in res["hits"]}
    s_rows, f_rows = jsonl(ydir / "screening.jsonl"), jsonl(ydir / "fulltext.jsonl")
    screening, fulltext = latest(s_rows), latest(f_rows)
    passed = [b for b, s in screening.items() if s["decision"] in ("include", "maybe")]
    unscreened = [b for b in hits if b not in screening or screening[b]["decision"] == "failed"]
    pending_ft = [b for b in passed if b not in fulltext or fulltext[b]["outcome"] == "failed"]
    included = {b: f for b, f in fulltext.items() if f["outcome"] == "included"}
    hc = human_check(ydir, args.year, hits, screening)

    # known items: the hand-selected prototype corpus, found by name searches (archive/)
    known = [l.split()[0] for l in (ROOT / "archive" / "prototype-2026-09-30" / "corpus" / "bibcodes.txt")
             .read_text().splitlines() if l[:4] == str(args.year)]
    missed = [b for b in known if b not in hits]
    studied = Counter(t for f in included.values() for t in f["targets"])
    s_tok, s_usd = cost(s_rows, "screener")
    f_tok, f_usd = cost(f_rows, "reviewer")
    done = not unscreened and not pending_ft and hc["status"] == "passed"

    dec = Counter(s["decision"] for s in screening.values())
    codes = Counter(s["code"] for s in screening.values() if s["decision"] == "exclude")
    qc = Counter(s.get("quote_check") for s in screening.values() if s["decision"] != "failed")
    out = Counter(f["outcome"] for f in fulltext.values())
    ft_codes = Counter(f["code"] for f in fulltext.values() if f["outcome"] == "excluded")
    L = [f"# {args.year}: search and screening summary", "",
         f"Status: **{'DONE' if done else 'IN PROGRESS'}**. Generated by `pipeline/year_summary.py`; "
         f"query version {res['query_version']}, identification run {res['run']}.", "",
         "## Flow", "",
         "| Stage | Papers |", "|---|---:|",
         f"| Identified (unique hits) | {len(hits)} |",
         f"| Screened | {len(hits) - len(unscreened)} |",
         f"| Excluded at screening | {dec['exclude']} |",
         f"| Passed to full text (include {dec['include']}, maybe {dec['maybe']}) | {len(passed)} |",
         f"| No full text | {out['no_fulltext']} |",
         f"| Excluded at full text | {out['excluded']} |",
         f"| **Included** | **{len(included)}** |", ""]
    if unscreened or pending_ft:
        L += [f"Still to do: {len(unscreened)} to screen, {len(pending_ft)} awaiting a full-text decision.", ""]
    L += ["## Exclusions by code", "", "| Code | Screening | Full text |", "|---|---:|---:|",
          *[f"| `{c}` | {codes[c]} | {ft_codes[c]} |" for c in sorted(set(codes) | set(ft_codes))], "",
          f"Screening quotes: {dict(qc)}. Full-text quotes: "
          f"{dict(Counter(f.get('quote_check') for f in fulltext.values() if f.get('quote_check')))}.", "",
          "## Included papers", "", "| Bibcode | Title | Targets | Molecules |", "|---|---|---|---|",
          *[f"| {b} | {hits[b]['title'][:70]} | {', '.join(f['targets'])} | {', '.join(f['molecules'][:8])} |"
            for b, f in sorted(included.items())], ""]
    if out["no_fulltext"]:
        L += ["## No full text", "", *[f"- {b}: {hits[b]['title'][:80]}" for b, f in fulltext.items()
                                       if f["outcome"] == "no_fulltext"], ""]
    L += ["## Stars discovered", "",
          "Names as written in the included papers; they are resolved to objects, and searched by name, in phase 2.", "",
          (", ".join(f"{t} ({n})" for t, n in studied.most_common()) or "None."), "",
          "## Recall check (Q1 alone)", "",
          (f"{len(known) - len(missed)} of the {len(known)} corpus papers from {args.year} are among the Q1 hits"
           + (f"; missed: {', '.join(missed)} (cause to record: query gap, or left to phase 2)." if missed else ".")
           if known else f"No corpus papers from {args.year} to test against."), "",
          "## Human check", "",
          f"{hc['status']}" + (f": {hc['reviewed']}/{hc['sampled']} reviewed, {hc['overturned']} overturned "
                               "(see `human_check.md`)." if "sampled" in hc else "."), "",
          "## Cost", "",
          f"Screening: {s_tok:,} tokens, ${s_usd:.2f}. Full text: {f_tok:,} tokens, ${f_usd:.2f}. "
          f"Per paper screened: ${s_usd / max(1, len(screening)):.4f}; per full-text decision: "
          f"${f_usd / max(1, len(fulltext)):.4f}. List-price equivalent (Claude Code reports it; on a subscription it is plan usage, not billed), failed attempts included.", ""]
    (ydir / "summary.md").write_text("\n".join(L))
    print("\n".join(L[:14]))


if __name__ == "__main__":
    main()
