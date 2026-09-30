"""Compare benchmark extractions (extractions/bench/<model>/) with the reference.

The reference is the production extraction in extractions/<bibcode>.json. Any
quote the integrator amended is put back to the model's original before the
reference is audited, so every model is scored on its own raw output.

Matching is deterministic:
  species    a record matches on (species, status)
  quantity   same species, same kind and the same leading number (1% tolerance)
  audit      verify.py verdicts on the benchmark files as written

Cost uses the Gemini API paid-tier list prices below (USD per 1M tokens, prompts
<= 200k). agy reports `output_tokens` including thinking, and `cache_read_tokens`
as part of `input_tokens`. All attempts are counted, including failed ones.

Both sides must follow the same extraction contract: a reference made under the
per-row contract (before 2026-09-30) cannot score a headline-value extraction.
Re-run the reference first.

Usage:
    python pipeline/bench_report.py [--json]
"""

import argparse
import copy
import json
import re
from collections import Counter

import extract
import verify

BENCH_DIR = extract.OUT_DIR / "bench"
# the pilot references are the prototype extractions, archived 2026-09-30
REF_DIR = extract.ROOT / "archive" / "prototype-2026-09-30" / "extractions"
PRICES = {  # input, cached input, output (incl. thinking)
    "gemini-3.1-pro": (2.00, 0.20, 12.00),
    "gemini-3.8-flash": (0.75, 0.075, 3.75),  # introductory, through 2026-12-31
    "claude-sonnet-5-5": (2.00, 0.20, 10.00),
    "claude-opus-5-5": (4.00, 0.20, 20.00),
}


def price(model: str, usage: dict) -> float:
    if usage.get("cost_usd") is not None:  # Claude Code reports its own list-price figure
        return usage["cost_usd"]
    base = next(k for k in PRICES if model.startswith(k))
    p_in, p_cache, p_out = PRICES[base]
    cached = usage.get("cache_read_tokens", 0)
    fresh = usage.get("input_tokens", 0) - cached
    return (fresh * p_in + cached * p_cache + usage.get("output_tokens", 0) * p_out) / 1e6


def lead_number(value: str) -> float | None:
    m = re.search(r"[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?", value or "")
    return float(m.group()) if m else None


def same(a: float | None, b: float | None) -> bool:
    return a is not None and b is not None and abs(a - b) <= 0.01 * max(abs(a), abs(b), 1e-300)


def unamend(data: dict) -> dict:
    data = copy.deepcopy(data)
    for rec in data["extraction"]["records"]:
        for ev in [rec["evidence"]] + [q[k] for q in rec["quantities"] for k in ("evidence", "evidence_max") if q.get(k)]:
            if "original_quote" in ev:
                ev["quote"] = ev.pop("original_quote")
                ev.pop("amended", None)
    return data


def audit(data: dict) -> dict:
    """Quote and value checks for every record and quantity, from verify.py."""
    pages = verify.load_pages(data["bibcode"])
    rec_q, val_q, in_quote, n_val = Counter(), Counter(), 0, 0
    for rec in data["extraction"]["records"]:
        rec_q[verify.check_quote(rec["evidence"]["quote"], rec["evidence"]["page"], pages)["verdict"]] += 1
        for v in verify.check_values(rec, pages):
            worst = min([v["quote"]] + ([v["quote_max"]] if "quote_max" in v else []),
                        key=lambda q: q["verdict"] in ("exact", "exact_moved"))
            val_q[worst["verdict"]] += 1
            in_quote += v["in_quote"]
            n_val += 1
    ok = lambda c: c["exact"] + c["exact_moved"]
    return {"records_verbatim": ok(rec_q), "records": sum(rec_q.values()), "record_verdicts": dict(rec_q),
            "values_verbatim": ok(val_q), "values_in_quote": in_quote, "values": n_val, "value_verdicts": dict(val_q)}


def scaled(q: dict) -> float | None:
    """Leading number with a unit prefix such as '10^14 cm-2' folded in."""
    v = lead_number(q["value"])
    m = re.match(r"\s*10\s*\^\s*([-+]?\d+)", q.get("unit") or "")
    return v * 10 ** int(m.group(1)) if v is not None and m else v


def quantities(data: dict) -> list[tuple]:
    return [(r["species"], q["kind"], scaled(q), q.get("limit"), q.get("unit"))
            for r in data["extraction"]["records"] for q in r["quantities"]]


def compare(ref: dict, run: dict) -> dict:
    rs = {(r["species"], r["status"]) for r in ref["extraction"]["records"]}
    bs = {(r["species"], r["status"]) for r in run["extraction"]["records"]}
    rq, bq = quantities(ref), quantities(run)
    pool, matched = list(rq), 0
    for s, k, v, *_ in bq:
        hit = next((i for i, (s2, k2, v2, *_) in enumerate(pool) if s == s2 and k == k2 and same(v, v2)), None)
        if hit is not None:
            pool.pop(hit)
            matched += 1
    return {
        "species_ref": sorted(f"{s} ({st})" for s, st in rs), "species_run": sorted(f"{s} ({st})" for s, st in bs),
        "species_common": len(rs & bs), "species_missed": sorted(f"{s} ({st})" for s, st in rs - bs),
        "species_extra": sorted(f"{s} ({st})" for s, st in bs - rs),
        "q_ref": len(rq), "q_run": len(bq), "q_matched": matched,
        "q_kinds_ref": dict(Counter(k for _, k, *_ in rq)), "q_kinds_run": dict(Counter(k for _, k, *_ in bq)),
        "q_missed": [f"{s} {k} {v:g}" if v is not None else f"{s} {k}" for s, k, v, *_ in pool],
    }


def usage_of(data: dict, model: str) -> dict:
    atts = data["provenance"]["attempts"]
    tot = Counter()
    for a in atts:
        tot.update({k: v for k, v in (a.get("usage") or {}).items() if isinstance(v, int)})
    return {"attempts": len(atts), "ok": data["ok"], "seconds": round(sum(a["seconds"] for a in atts)),
            "reasons": [a["reason"] for a in atts if a["reason"]], "usage": dict(tot),
            "usd": round(sum(price(model, a.get("usage") or {}) for a in atts), 4),
            "usd_success_only": round(price(model, data["provenance"].get("usage") or {}), 4) if data["ok"] else None}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    rows = []
    for path in sorted(BENCH_DIR.glob("*/*.run*.json")):
        run = json.loads(path.read_text())
        ref = unamend(json.loads((REF_DIR / f"{run['bibcode']}.json").read_text()))
        model = path.parent.name
        row = {"model": model, "bibcode": run["bibcode"], "run": path.stem.rsplit(".run", 1)[1],
               "cost": usage_of(run, model)}
        if run["ok"]:
            row |= {"audit": audit(run), "vs_ref": compare(ref, run), "n_records": len(run["extraction"]["records"])}
        rows.append(row)
    refs = []
    for b in sorted({r["bibcode"] for r in rows}):
        ref = json.loads((REF_DIR / f"{b}.json").read_text())
        model = ref["provenance"]["model"]
        refs.append({"model": model, "bibcode": b, "cost": usage_of(ref, model),
                     "audit": audit(unamend(ref)), "n_records": len(ref["extraction"]["records"])})
    if args.json:
        print(json.dumps({"reference": refs, "runs": rows}, indent=1, ensure_ascii=False))
        return
    for r in refs + rows:
        a, c = r.get("audit", {}), r["cost"]
        v = r.get("vs_ref", {})
        print(f"{r['model']:24} {r['bibcode']} run{r.get('run', 'ref'):3} ok={c['ok']} att={c['attempts']} "
              f"{c['seconds']:5}s ${c['usd']:.4f}  recs={r.get('n_records')} "
              f"verb={a.get('records_verbatim')}/{a.get('records')} vals={a.get('values_verbatim')}/{a.get('values')} "
              f"inq={a.get('values_in_quote')}  q={v.get('q_matched')}/{v.get('q_ref')} (run {v.get('q_run')}) "
              f"sp={v.get('species_common')} miss={v.get('species_missed')} extra={v.get('species_extra')}")


if __name__ == "__main__":
    main()
