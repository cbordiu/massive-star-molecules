"""Screening: title-and-abstract decisions for one year's hits (docs/protocol.md, v4).

Each hit of corpus/years/<Y>/ads_results.json gets one decision from each of two
independent screeners (gate.SCREENERS: A Claude Sonnet 5.5, B gpt-6.1-sol via
the Codex CLI), run one screener at a time. Each sees only the prompt, the title
and the abstract, never the other's decision. A decision is
(include / maybe / exclude, with a reason code, a verbatim quote and the target
stars), appended to corpus/years/<Y>/screening.jsonl as soon as it is made and
tagged with its screener (`screener.id`), so an interrupted run resumes where
that screener stopped. The quote is string-matched
against the title and abstract (verify.normalize); the verdict is stored with
the decision, never used to hide it. Every attempt's token usage is kept.

Usage:
    python pipeline/screen.py --year 2025 --screener A [--workers 4]
    python pipeline/screen.py --year 2025 --screener B
"""

import argparse
import difflib
import datetime as dt
import hashlib
import json
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import jsonschema

import extract
import gate
import llm
import verify
from progress import log

ROOT = Path(__file__).resolve().parent.parent
YEARS = ROOT / "corpus" / "years"
PROMPT = ROOT / "pipeline" / "screen_prompt.md"
SCHEMA = ROOT / "pipeline" / "screen_schema.json"
BACKOFF = [0, 20, 60]
CODE_OF = {"include": {"IN"}, "maybe": {"MAYBE"}}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def quote_check(quote: str, hit: dict) -> str:
    # ADS titles and abstracts carry HTML markup (<SUP>12</SUP>CO); quotes usually drop it
    strip = lambda t: re.sub(r"</?(?:SUP|SUB|I|B|EM|STRONG|BR|P)\s*/?>", "", t, flags=re.I)
    q, text = verify.normalize(strip(quote)), verify.normalize(strip(f"{hit['title']}\n{hit['abstract']}"))
    if len(q) < 8:
        return "not_found"
    if q in text:
        return "exact"
    # near-verbatim: one contiguous match covering >= 90% of the quote (scattered
    # character matches across a whole abstract would pass a plain ratio)
    m = difflib.SequenceMatcher(None, q, text, autojunk=False).find_longest_match(0, len(q), 0, len(text))
    return "fuzzy" if m.size >= 0.9 * len(q) else "not_found"


def check(result: dict, bibcode: str, validator, schema: Path = SCHEMA) -> tuple[dict | None, str | None]:
    """Shared by screening and eligibility: a valid, tool-free answer whose code fits its decision."""
    if result.get("status") != "SUCCESS":
        return None, f"status {result.get('status')}: {(result.get('error') or result.get('stderr', ''))[-200:]}"
    if result["events"]:
        return None, f"model tried to use tools: {result['events']}"
    out = result.get("structured_output")
    if out is None:
        try:
            out = extract.parse_json_response(result.get("response") or "")
        except (ValueError, json.JSONDecodeError) as err:
            return None, f"unparseable JSON: {err}"
    out = {k: v for k, v in out.items() if k not in ("toolAction", "toolSummary")}
    errors = list(validator.iter_errors(out))
    if errors:
        return None, f"schema: {errors[0].message[:200]}"
    if out["bibcode"] != bibcode:
        return None, f"bibcode mismatch: {out['bibcode']}"
    ok_codes = CODE_OF.get(out["decision"], {c for c in json.loads(schema.read_text())["properties"]["code"]["enum"] if c.startswith("EX-")})
    if out["code"] not in ok_codes:
        return None, f"code {out['code']} does not fit decision {out['decision']}"
    return out, None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--screener", default="A", choices=sorted(gate.SCREENERS))
    ap.add_argument("--model", help="override the screener's model (gate.SCREENERS)")
    ap.add_argument("--effort", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    args.model = args.model or gate.SCREENERS[args.screener]["model"]
    args.effort = args.effort or gate.SCREENERS[args.screener]["effort"]

    ydir = YEARS / str(args.year)
    hits = json.loads((ydir / "ads_results.json").read_text())["hits"]
    abstracts = json.loads((ydir / "abstracts.json").read_text())
    for h in hits:
        h["abstract"] = abstracts.get(h["bibcode"], "")
    out = ydir / "screening.jsonl"
    # a failed decision is retried on the next run; its line stays, and the new one supersedes it
    done = {b for b, r in gate.screening(ydir, args.screener).items() if r["decision"] != "failed"}
    todo = [h for h in hits if h["bibcode"] not in done]
    log("screen", f"{args.year}: {len(hits)} hits, {len(done)} already screened by {args.screener}, {len(todo)} to do "
                  f"with {args.model}, {args.workers} worker(s)")

    template = PROMPT.read_text()
    validator = jsonschema.Draft202012Validator(json.loads(SCHEMA.read_text()))
    backend = (f"Codex CLI exec, read-only sandbox, tools disabled ({llm.codex_version()})" if args.model.startswith("gpt-")
               else f"Claude Code print mode, no tools ({llm.cli_version()})")
    screener = {"id": args.screener, "model": args.model, "effort": args.effort, "backend": backend,
                "prompt_template_sha256": sha256(PROMPT), "schema_sha256": sha256(SCHEMA)}
    lock = threading.Lock()

    def run(hit: dict) -> None:
        prompt = (template.replace("{bibcode}", hit["bibcode"])
                  .replace("{title}", hit["title"]).replace("{abstract}", hit["abstract"]))
        attempts, decision = [], None
        for wait in BACKOFF:
            time.sleep(wait)
            t0 = time.time()
            result = llm.call(prompt, SCHEMA.read_text(), args.model, args.effort)
            decision, reason = check(result, hit["bibcode"], validator)
            attempts.append({"seconds": round(time.time() - t0, 1), "ok": decision is not None,
                             "reason": reason, "usage": result.get("usage"), "session": result.get("conversation_id")})
            if decision is not None or (reason and "quota" in reason.lower()):
                break
        line = {"bibcode": hit["bibcode"], "screened": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                "screener": screener, "attempts": attempts}
        if decision is None:
            line["decision"] = "failed"
        else:
            line |= {k: decision[k] for k in ("decision", "code", "quote", "targets", "reason")}
            line["quote_check"] = quote_check(decision["quote"], hit)
        with lock:
            with out.open("a") as f:
                f.write(json.dumps(line, ensure_ascii=False) + "\n")
        log("screen", f"{args.screener} {line['decision']:8} {line.get('code', ''):10} {line.get('quote_check', ''):9} {hit['bibcode']}  {hit['title'][:60]}")

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(run, todo))


if __name__ == "__main__":
    main()
