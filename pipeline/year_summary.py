"""Year summary: flow counts, screener agreement, gate status, recall check and cost (docs/protocol.md v4).

Reads corpus/years/<Y>/ (ads_results.json, screening.jsonl, human_check.md) and
the year's full-text outcomes in extractions/<bibcode>.json and
extractions/failed/<bibcode>.json, and writes corpus/years/<Y>/summary.md.
Once screening is complete it also writes human_check.md (pipeline/gate.py).

A year is DONE when its human check has passed and every paper sent to full
text has an outcome (included, excluded, or no full text).

Usage:
    python pipeline/year_summary.py --year 2025
"""

import argparse
import json
from collections import Counter
from pathlib import Path

import bench_report
import gate
from progress import log

ROOT = Path(__file__).resolve().parent.parent
EXTRACTIONS = ROOT / "extractions"
KNOWN = ROOT / "archive" / "prototype-2026-09-30" / "corpus" / "bibcodes.txt"
CORPUS = ROOT / "corpus" / "bibcodes.txt"
# Causes of recall-check misses, recorded by hand (docs/protocol.md, "Recall check"); a miss fixed by a later
# query version stays listed, since a query changed to catch a paper no longer tests it.
RECALL_CAUSES = ROOT / "corpus" / "recall_causes.json"
SITE_DATA = ROOT / "site" / "data" / "atlas.js"


def after_done(included: list[str]) -> str:
    """The next step of a DONE year, from what the repo already holds."""
    listed = {l.split()[0] for l in CORPUS.read_text().splitlines() if l and not l.startswith("#")} if CORPUS.exists() else set()
    if not set(included) <= listed:
        return "run pipeline/promote.py, then make site"
    site = SITE_DATA.read_text() if SITE_DATA.exists() else ""
    if any(f'"{b}"' not in site for b in included):
        return "make site"
    return "none (promoted, and in the site data)"


def usage_of(attempts: list[dict], model: str) -> tuple[int, float | None]:
    """Tokens and list-price equivalent; the price is None when the model has none (Codex reports no cost)."""
    tokens, usd, priced = 0, 0.0, False
    for a in attempts:
        u = a.get("usage") or {}
        tokens += u.get("total_tokens", 0)
        try:
            usd += bench_report.price(model, u)
            priced = True
        except StopIteration:  # no list price for this model
            pass
    return tokens, (usd if priced or not tokens else None)


def money(usd: float | None) -> str:
    return "no list price" if usd is None else f"${usd:.2f}"


def facts(ydir: Path) -> dict:
    """Counts of one year's flow, read-only: the numbers of summary.md, also used by build_site.py (Method page)."""
    res = json.loads((ydir / "ads_results.json").read_text())
    hits = {h["bibcode"]: h for h in res["hits"]}
    scr = gate.screenings(ydir)
    ids = list(gate.SCREENERS)
    st = gate.status(ydir)

    # full-text outcomes: a good extraction, else a failure or missing PDF
    outcomes = {}
    for b in st["to_fulltext"]:
        good, bad = EXTRACTIONS / f"{b}.json", EXTRACTIONS / "failed" / f"{b}.json"
        if good.exists() and json.loads(good.read_text()).get("ok"):
            outcomes[b] = json.loads(good.read_text())
        elif bad.exists():
            outcomes[b] = json.loads(bad.read_text())
    included = {b: d for b, d in outcomes.items() if d.get("ok") and d["extraction"]["eligibility"]["decision"] == "include"}
    excluded = {b: d for b, d in outcomes.items() if d.get("ok") and b not in included}
    no_ft = [b for b, d in outcomes.items() if d.get("outcome") == "no_fulltext"]
    pending = [b for b in st["to_fulltext"] if b not in outcomes or (not outcomes[b].get("ok") and b not in no_ft)]
    inc = gate.incomplete(scr, hits)
    passed, joint = gate.split(scr, hits) if not inc else (None, None)
    done = st["passed"] and not pending and not inc

    mine = {s: {b: r for b, r in scr[s].items() if b in hits and r["decision"] != "failed"} for s in ids}
    dec = {s: Counter(r["decision"] for r in mine[s].values()) for s in ids}
    codes = {s: Counter(r["code"] for r in mine[s].values() if r["decision"] == "exclude") for s in ids}
    ft_codes = Counter(d["extraction"]["eligibility"]["code"] for d in excluded.values())
    model_of = {s: next(iter(scr[s].values()))["screener"]["model"] if scr[s] else gate.SCREENERS[s]["model"]
                for s in ids}
    s_use = {s: usage_of([a for r in scr[s].values() for a in r.get("attempts", [])], model_of[s]) for s in ids}
    x_tok, x_usd = 0, 0.0
    for d in outcomes.values():
        if "provenance" in d:
            atts = d["provenance"]["attempts"] + ((d["provenance"].get("completeness") or {}).get("attempts") or [])
            t, u = usage_of(atts, d["provenance"]["model"])
            x_tok, x_usd = x_tok + t, x_usd + u
    return {"res": res, "hits": hits, "scr": scr, "ids": ids, "st": st, "outcomes": outcomes, "included": included, "excluded": excluded, "no_ft": no_ft, "pending": pending, "inc": inc, "passed": passed, "joint": joint, "done": done, "mine": mine, "dec": dec, "codes": codes, "ft_codes": ft_codes, "model_of": model_of, "s_use": s_use, "x_tok": x_tok, "x_usd": x_usd}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, required=True)
    args = ap.parse_args()
    ydir = gate.YEARS / str(args.year)
    drawn = gate.write_check(ydir)
    F = facts(ydir)
    (res, hits, scr, ids, st, outcomes, included, excluded, no_ft, pending, inc, passed, joint, done, mine, dec, codes, ft_codes, model_of, s_use, x_tok, x_usd) = (F[k] for k in ("res", "hits", "scr", "ids", "st", "outcomes", "included", "excluded", "no_ft", "pending", "inc", "passed", "joint", "done", "mine", "dec", "codes", "ft_codes", "model_of", "s_use", "x_tok", "x_usd"))
    known = [l.split()[0] for l in KNOWN.read_text().splitlines() if l[:4] == str(args.year)] if KNOWN.exists() else []
    # the recall check tests Q1 alone: a paper only Q2 returned (phase 2) is still a Q1 miss
    missed = [b for b in known if b not in hits or "Q1" not in hits[b].get("queries", ["Q1"])]
    step = (f"screen the remaining hits ({'; '.join(inc)}): python pipeline/screen.py --year {args.year} "
            "--screener <A|B>" if inc else
            "fill the Verdict column of human_check.md" if not st["passed"] else
            f"run pipeline/extract.py --year {args.year}" if pending else after_done(sorted(included)))

    L = [f"# {args.year}: search, screening and extraction summary", "",
         f"Status: **{'DONE' if done else 'IN PROGRESS'}**. Next step: {step}.", "",
         f"Generated by `pipeline/year_summary.py`; query version {res['query_version']}, "
         f"identification run {res['run']}.", "",
         "## Flow", "", "| Stage | Papers |", "|---|---:|",
         f"| Identified (unique hits) | {len(hits)} |",
         f"| Screened by {' / by '.join(ids)} | {' / '.join(str(len(mine[s])) for s in ids)} |",
         *[f"| Passed by {s} (include {dec[s]['include']}, maybe {dec[s]['maybe']}) | "
           f"{dec[s]['include'] + dec[s]['maybe']} |" for s in ids],
         f"| Passed by either screener | {len(passed) if passed is not None else '–'} |",
         f"| Excluded by both screeners | {len(joint) if joint is not None else '–'} |",
         f"| Human check | {st['state']} |",
         f"| Sent to full text | {len(st['to_fulltext'])} |",
         f"| No full text | {len(no_ft)} |",
         f"| Excluded at full text | {len(excluded)} |",
         f"| **Included** | **{len(included)}** |", ""]
    if st.get("overturned_inclusions") or st.get("overturned_exclusions"):
        L += [f"Overturned by the human check: inclusions {st['overturned_inclusions']}, "
              f"exclusions {st['overturned_exclusions']}.", ""]
    if passed is not None:
        a = [gate.passes(scr["A"][b]) for b in sorted(hits)]
        bb = [gate.passes(scr["B"][b]) for b in sorted(hits)]
        k = gate.kappa(a, bb)
        po = sum(x == y for x, y in zip(a, bb)) / len(a) if a else 0
        L += ["## Screener agreement", "", "| | B passes | B excludes |", "|---|---:|---:|",
              f"| **A passes** | {sum(x and y for x, y in zip(a, bb))} | {sum(x and not y for x, y in zip(a, bb))} |",
              f"| **A excludes** | {sum(y and not x for x, y in zip(a, bb))} | {sum(not (x or y) for x, y in zip(a, bb))} |", "",
              f"Raw agreement {po:.0%}; Cohen's κ = " + (f"{k:.2f}" if k is not None else "undefined (no variation)")
              + f". Excluded by both with different codes: {sum(scr['A'][b]['code'] != scr['B'][b]['code'] for b in joint)}.", ""]
    err = gate.screener_errors(ydir)
    if any(e["checked"] for e in err.values()):
        L += ["## Screener errors against the human check", "",
              "| Screener | Rows checked | Passed, dropped by the check | Excluded, kept by the check |", "|---|---:|---:|---:|",
              *[f"| {s} ({model_of[s]}) | {e['checked']} | {len(e['false_pass'])} | {len(e['false_exclusion'])} |"
                for s, e in err.items()], "",
              *[f"- {s}: " + "; ".join(f"{label} {', '.join(e[key])}" for key, label in
                                        (("false_pass", "passed, dropped:"), ("false_exclusion", "excluded, kept:")) if e[key])
                for s, e in err.items() if e["false_pass"] or e["false_exclusion"]]]
        reviewed = {b: v for b, (v, _, sec) in gate.check_rows(ydir).items()
                    if sec == "exclusion" and v in ("agree", "overturn") and joint is not None and b in joint}
        n_s = len(reviewed)
        if n_s:
            k_s = sum(v == "overturn" for v in reviewed.values())
            rest = len(joint) - n_s
            L += [f"Excluded by both: {k_s} of {n_s} sampled overturned; at that rate about {k_s / n_s * rest:.1f} "
                  f"of the {rest} unsampled would be papers both screeners missed."]
        L += [""]
    L += ["## Exclusions by code", "", f"| Code | {' | '.join(f'Screener {s}' for s in ids)} | Full text |",
          "|---|" + "---:|" * (len(ids) + 1),
          *[f"| `{c}` | {' | '.join(str(codes[s][c]) for s in ids)} | {ft_codes[c]} |"
            for c in sorted(set().union(*codes.values()) | set(ft_codes))], "",
          "Screening quotes: " + "; ".join(f"{s} {dict(Counter(r.get('quote_check') for r in mine[s].values()))}"
                                           for s in ids) + ". "
          f"Eligibility quotes: {dict(Counter(d['extraction']['eligibility'].get('audit', {}).get('verdict') for d in outcomes.values() if d.get('ok')))}.", "",
          "## Included papers", "", "| Bibcode | Title | Targets | Records | Stellar parameters |", "|---|---|---|---:|---:|",
          *[f"| {b} | {hits[b]['title'][:70]} | {', '.join(d['extraction']['targets'])} | "
            f"{len(d['extraction']['records'])} | {len(d['extraction']['stellar_parameters'])} |"
            for b, d in sorted(included.items())], ""]
    if excluded:
        L += ["## Excluded at full text", "", *[f"- {b} `{d['extraction']['eligibility']['code']}`: "
                                                  f"{d['extraction']['eligibility']['reason']}" for b, d in sorted(excluded.items())], ""]
    if no_ft:
        L += ["## No full text", "", *[f"- {b}: {hits[b]['title'][:80]}" for b in no_ft], ""]
    L += ["## Recall check (Q1 alone)", "",
          recall_line(args.year, known, missed, res["query_version"], {b for b, h in hits.items() if "Q2" in h.get("queries", [])}), "",
          "## Cost", "",
          "Screening: " + "; ".join(f"{s} ({model_of[s]}) {s_use[s][0]:,} tokens, {money(s_use[s][1])}" for s in ids)
          + f". Extraction: {x_tok:,} tokens, ${x_usd:.2f}. "
          "List-price equivalent (Claude Code reports it; on a subscription it is plan usage, not billed; "
          "the Codex CLI reports tokens only), failed attempts included.", ""]
    (ydir / "summary.md").write_text("\n".join(L))
    for line in L[:4]:
        if line:
            log("summary", line)
    if drawn:
        log("summary", f"wrote corpus/years/{args.year}/human_check.md: fill its Verdict column")


def recall_line(year: int, known: list[str], missed: list[str], version, q2: set[str] = frozenset()) -> str:
    if not known:
        return f"No prototype-corpus papers from {year} to test against."
    causes = json.loads(RECALL_CAUSES.read_text()) if RECALL_CAUSES.exists() else {}
    line = f"{len(known) - len(missed)} of the {len(known)} prototype-corpus papers from {year} are among the Q1 hits"
    line += "; missed: " + "; ".join(f"{b} ({causes[b]['cause'] if b in causes else 'cause to record: query gap, or left to phase 2'}"
                                     f"{'; found by Q2 in phase 2' if b in q2 else ''})" for b in missed) + "." if missed else "."
    fixed = [b for b in known if b not in missed and b in causes]
    for b in fixed:
        c = causes[b]
        line += (f" {b} is found since query version {c['fixed_in']}, made to catch it, so it no longer tests Q1;"
                 f" missed under version {c['missed_in']}: {c['cause']}.")
    return line


if __name__ == "__main__":
    main()
