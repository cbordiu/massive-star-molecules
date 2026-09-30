"""Benchmark a cheaper model against the reference (production) extractions.

Runs the production extraction path (same prompt, schema, checks and retries as
extract.py) with another model, writes the results to extractions/bench/<model>/
so they never touch the atlas, and audits them with verify.py. Token usage
(including failed attempts) is kept in each file's provenance.

Usage:
    python pipeline/benchmark.py --model claude-sonnet-5-5 [--effort medium] [--input md] --only BIB [BIB ...] [--runs 2]
"""

import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import jsonschema

import extract
import verify

BENCH_DIR = extract.OUT_DIR / "bench"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--only", nargs="+", required=True)
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--effort", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--input", choices=["text", "md"], default="text", help="md: one Markdown rendering (pdf_to_md.py)")
    args = ap.parse_args()

    out = BENCH_DIR / (args.model + ("-md" if args.input == "md" else ""))
    out.mkdir(parents=True, exist_ok=True)
    validator = jsonschema.Draft202012Validator(json.loads(extract.SCHEMA.read_text()))
    jobs = [(b, r) for b in args.only for r in range(1, args.runs + 1)]

    def run(job: tuple[str, int]) -> None:
        bibcode, n = job
        res = extract.extract(bibcode, args.model, validator, args.effort, args.input)
        path = out / f"{bibcode}.run{n}.json"
        path.write_text(json.dumps(res, indent=1, ensure_ascii=False))
        audit = verify.audit_file(path) if res["ok"] else None
        tokens = [a.get("usage") or {} for a in res["provenance"]["attempts"]]
        print(f"{'OK' if res['ok'] else 'FAILED'} {bibcode} run{n}: "
              f"{len(res['provenance']['attempts'])} attempt(s), audit {audit}, "
              f"tokens {sum(t.get('total_tokens', 0) for t in tokens)}", flush=True)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(run, jobs))


if __name__ == "__main__":
    main()
