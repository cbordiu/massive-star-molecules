"""Full-text extraction, one call per paper (docs/protocol.md v3; contract in prompt.md + schema.json).

For every paper of a year that passed screening AND the user's human check
(pipeline/gate.py), fetch the PDF (arXiv, else the publisher; a PDF added by
hand to corpus/pdf/ is used as is), convert it to Markdown (pdf_to_md.py), and
send the complete Markdown in one call to the model (pipeline/llm.py: no tools,
empty workspace). The answer decides eligibility, names the targets, and holds
the molecular records, searches and stellar parameters. For an included paper a
second call (the completeness pass, completeness_prompt.md) gets the paper and
the first answer and returns only what was left out; merge_additions adds it,
never changing or dropping anything, and both answers are kept in provenance.

A call counts as successful only if the answer validates against the schema,
returns the bibcode we sent, used no tools, and names only its own targets in
records, searches and stellar parameters. Otherwise it is retried with back-off,
and every attempt is logged in the provenance. Results go to
extractions/<bibcode>.json; failures and papers without a full text to
extractions/failed/<bibcode>.json, never overwriting a good extraction.

A completeness pass that did not run (usage limit, or failed calls) leaves the first
answer in place, marked in provenance; `--complete` runs that pass alone on such
extractions later, without repeating the first call.

Usage:
    python pipeline/extract.py --year 2025 [--model claude-opus-5-5] [--workers 3] [--force]
    python pipeline/extract.py --year 2025 --complete   # completeness pass only, where it did not succeed
    python pipeline/extract.py --year 2025 --check      # report coverage only
"""

import argparse
import re
import threading
import datetime as dt
import hashlib
import json
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import jsonschema

import llm
import progress
import text_source

ROOT = Path(__file__).resolve().parent.parent
TEXT_DIR = ROOT / "corpus" / "text"
OUT_DIR = ROOT / "extractions"
FAILED_DIR = OUT_DIR / "failed"
PROMPT = ROOT / "pipeline" / "prompt.md"
SCHEMA = ROOT / "pipeline" / "schema.json"
COMPLETENESS_PROMPT = ROOT / "pipeline" / "completeness_prompt.md"
# Opus 5.5 for full-text extraction (recall pilot 2026-09-30: 28/28 key items vs Sonnet's 19/31);
# screening has its own two models (gate.SCREENERS)
EXTRACT_MODEL = "claude-opus-5-5"
COMPLETENESS_BACKOFF = [0, 20, 60]
STARS = ROOT / "pipeline" / "stars.json"
BACKOFF = [0, 20, 60, 120, 240]  # seconds to wait before each attempt
# llm.call runs without tools; any event it reports is an attempt to use one
# Set when the subscription quota is exhausted: retrying is pointless, so the
# current paper stops and papers not yet started are skipped.
QUOTA_HIT = threading.Event()
# How a usage limit reads: our own "quota" reasons, and Claude Code's "You've hit your
# 5-hour limit" / "session limit" / "weekly limit" (2026-10-14 to 2026-11-11, four
# completeness passes failed on these after three futile retries).
USAGE_LIMIT = re.compile(r"quota|hit your [\w -]*limit|usage limit", re.I)


def usage_limited(reason: str | None) -> bool:
    return bool(reason) and bool(USAGE_LIMIT.search(reason))


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def parse_json_response(text: str) -> dict:
    text = text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0]
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end < 0:
        raise ValueError("no JSON object in response")
    return json.loads(text[start : end + 1])


def build_prompt(bibcode: str) -> tuple[str, str, dict]:
    """The paper goes in as its Markdown rendering (pdf_to_md.py), made here if missing."""
    md_path = TEXT_DIR / f"{bibcode}.md"
    if not md_path.exists():
        import pdf_to_md
        progress.log("pdf2md", f"{bibcode}: converting PDF to Markdown (Docling)")
        t0 = time.time()
        md_path.write_text(pdf_to_md.to_markdown(pdf_to_md.converter(), text_source.text_pdf(bibcode)))
        progress.log("pdf2md", f"{bibcode}: {md_path.stat().st_size:,} bytes in {time.time() - t0:.0f} s")
    template, md = PROMPT.read_text(), md_path.read_text()
    prompt = template.replace("{bibcode}", bibcode).replace("{markdown}", md)
    return template, prompt, {"markdown": {"chars": len(md), "sha256": sha256(md.encode())}}


def check_call(result: dict, bibcode: str, validator) -> tuple[dict | None, str | None]:
    """Return (extraction, None) if the call is good, else (None, reason)."""
    if result.get("status") != "SUCCESS":
        return None, f"status {result.get('status')}: {result.get('error') or result.get('stderr', '')[-300:]}"
    if result["events"]:
        return None, f"model tried to use tools: {result['events']}"
    extraction = result.get("structured_output")
    if extraction is None:
        if not (result.get("response") or "").strip():
            return None, "empty response"
        try:
            extraction = parse_json_response(result["response"])
        except (ValueError, json.JSONDecodeError) as err:
            return None, f"unparseable JSON: {err}"
    # structured output sometimes carries bookkeeping keys of the CLI
    extraction = {k: v for k, v in extraction.items() if k not in ("toolAction", "toolSummary")}
    errors = sorted(validator.iter_errors(extraction), key=lambda e: list(e.path))
    if errors:
        e = errors[0]
        return None, f"schema: {len(errors)} error(s), first at /{'/'.join(map(str, e.path))}: {e.message[:200]}"
    if extraction["bibcode"] != bibcode:
        return None, f"bibcode mismatch: got {extraction['bibcode']}"
    el = extraction["eligibility"]
    if (el["decision"] == "include") != (el["code"] == "IN"):
        return None, f"eligibility code {el['code']} does not fit decision {el['decision']}"
    targets = set(extraction["targets"])
    named = ({r["target"] for r in extraction["records"]} | {p["target"] for p in extraction["stellar_parameters"]}
             | {t for o in extraction["observations"] for t in o["targets"]})
    if named - targets:
        return None, f"names not in targets: {sorted(named - targets)}"
    return extraction, None


def additions_schema() -> dict:
    """The completeness pass returns records and stellar parameters to add, in the contract's own shapes."""
    s = json.loads(SCHEMA.read_text())
    p = s["properties"]
    return {"type": "object", "additionalProperties": False,
            "required": ["bibcode", "records", "stellar_parameters", "notes"],
            "properties": {"bibcode": p["bibcode"], "records": p["records"],
                           "stellar_parameters": p["stellar_parameters"], "notes": {"type": "string"}}}


def check_additions(result: dict, bibcode: str, validator, extraction: dict) -> tuple[dict | None, str | None]:
    if result.get("status") != "SUCCESS":
        return None, f"status {result.get('status')}: {result.get('error') or result.get('stderr', '')[-300:]}"
    if result["events"]:
        return None, f"model tried to use tools: {result['events']}"
    add = result.get("structured_output")
    if add is None:
        return None, "no structured answer"
    add = {k: v for k, v in add.items() if k not in ("toolAction", "toolSummary")}
    errors = list(validator.iter_errors(add))
    if errors:
        return None, f"schema: {len(errors)} error(s), first: {errors[0].message[:200]}"
    if add["bibcode"] != bibcode:
        return None, f"bibcode mismatch: got {add['bibcode']}"
    targets, n_obs = set(extraction["targets"]), len(extraction["observations"])
    named = {r["target"] for r in add["records"]} | {p["target"] for p in add["stellar_parameters"]}
    if named - targets:
        return None, f"names not in targets: {sorted(named - targets)}"
    if any(not 0 <= j < n_obs for r in add["records"] for j in r["observations"]):
        return None, "observation index out of range"
    return add, None


def emission(rec: dict) -> str:
    """A record's line type; records made before protocol v5 have none and hold thermal lines only."""
    return rec.get("emission", "thermal")


def merge_additions(extraction: dict, add: dict) -> tuple[dict, list[str]]:
    """Merge the completeness pass into the first answer: add only, never change or drop."""
    ext = json.loads(json.dumps(extraction))
    log = []
    by_key = {(r["target"], r["species"]): r for r in ext["records"]}
    for r in add["records"]:
        old = by_key.get((r["target"], r["species"]))
        if old is None:
            ext["records"].append(r)
            by_key[(r["target"], r["species"])] = r
            log.append(f"record {r['target']} {r['species']} ({r['status']}, {len(r['quantities'])} quantities)")
            continue
        have = {(q["kind"], q["value"]) for q in old["quantities"]}
        for q in r["quantities"]:
            if (q["kind"], q["value"]) not in have:
                old["quantities"].append(q)
                log.append(f"quantity {r['target']} {r['species']} {q['kind']}={q['value']}")
        for t in r["transitions"]:
            if t not in old["transitions"]:
                old["transitions"].append(t)
                log.append(f"transition {r['target']} {r['species']} {t}")
        old["observations"] = sorted(set(old["observations"]) | set(r["observations"]))
        if emission(r) != emission(old):
            old["emission"] = "thermal_and_maser"
            log.append(f"emission {r['target']} {r['species']} -> thermal_and_maser")
    have_p = {(p["target"], p["param"], p["value"]) for p in ext["stellar_parameters"]}
    for p in add["stellar_parameters"]:
        if (p["target"], p["param"], p["value"]) not in have_p:
            ext["stellar_parameters"].append(p)
            log.append(f"parameter {p['target']} {p['param']}={p['value']}")
    return ext, log


def completeness_pass(bibcode: str, extraction: dict, model: str, effort: str | None) -> dict:
    """Second call: paper + instructions + first answer -> what was left out (docs/status-review, fifth decision)."""
    template = COMPLETENESS_PROMPT.read_text()
    md = (TEXT_DIR / f"{bibcode}.md").read_text()
    prompt = (template.replace("{bibcode}", bibcode).replace("{instructions}", PROMPT.read_text())
              .replace("{extraction}", json.dumps(extraction, ensure_ascii=False, indent=1)).replace("{markdown}", md))
    schema = additions_schema()
    validator = jsonschema.Draft202012Validator(schema)
    attempts, add, result = [], None, {}
    for n, wait in enumerate(COMPLETENESS_BACKOFF, 1):
        time.sleep(wait)
        progress.log("complete", f"{bibcode}: call {n}/{len(COMPLETENESS_BACKOFF)} to {model} (what the first answer left out)")
        t0 = time.time()
        result = llm.call(prompt, json.dumps(schema), model, effort)
        add, reason = check_additions(result, bibcode, validator, extraction)
        if add is None:
            progress.log("complete", f"{bibcode}: call {n} rejected after {time.time() - t0:.0f} s: {reason}")
        attempts.append({"at": now(), "seconds": round(time.time() - t0, 1), "ok": add is not None, "reason": reason,
                         "conversation_id": result.get("conversation_id"), "usage": result.get("usage"),
                         "events": result.get("events"), "models": result.get("models")})
        if add is not None:
            break
        if usage_limited(reason):
            QUOTA_HIT.set()
            break
    merged, log = merge_additions(extraction, add) if add else (extraction, [])
    status = ("SUCCESS" if add else "NOT RUN (usage limit; first answer kept, run --complete)"
              if usage_limited(attempts[-1]["reason"]) else "FAILED (first answer kept as is)")
    return {"merged": merged, "provenance": {
        "status": status,
        "prompt_template_sha256": sha256(template.encode()), "prompt_sha256": sha256(prompt.encode()),
        "notes": (add or {}).get("notes", ""), "added": log, "attempts": attempts}}


def extract(bibcode: str, model: str, validator, effort: str | None = None, completeness: bool = True) -> dict:
    template, prompt, sources = build_prompt(bibcode)
    started = now()
    attempts = []
    extraction, result = None, {}
    for n, wait in enumerate(BACKOFF, 1):
        if wait:
            progress.log("extract", f"{bibcode}: waiting {wait} s before call {n}")
        time.sleep(wait)
        progress.log("extract", f"{bibcode}: call {n}/{len(BACKOFF)} to {model}, {sources['markdown']['chars']:,} chars of Markdown")
        t0 = time.time()
        result = llm.call(prompt, SCHEMA.read_text(), model, effort)
        extraction, reason = check_call(result, bibcode, validator)
        if extraction is None:
            progress.log("extract", f"{bibcode}: call {n} rejected after {time.time() - t0:.0f} s: {reason}")
        attempts.append({
            "at": now(), "seconds": round(time.time() - t0, 1), "ok": extraction is not None,
            "reason": reason, "conversation_id": result.get("conversation_id"),
            "usage": result.get("usage"), "events": result.get("events"), "models": result.get("models"),
        })
        if extraction is not None:
            break
        if usage_limited(reason):
            QUOTA_HIT.set()
            break
    first, comp = extraction, None
    if extraction is not None and completeness and extraction["eligibility"]["decision"] == "include":
        comp = completeness_pass(bibcode, extraction, model, effort)
        extraction = comp["merged"]
    return {
        "bibcode": bibcode,
        "ok": extraction is not None,
        "provenance": {
            "extractor": f"{result.get('cli', '')} print mode, no tools, effort {effort or 'default'}",
            "model": model,
            "input_mode": "full text inline (Markdown, pdf_to_md.py), no files, tool use rejected",
            "prompt_template_sha256": sha256(template.encode()),
            "prompt_sha256": sha256(prompt.encode()),
            "schema_sha256": sha256(SCHEMA.read_bytes()),
            "sources": sources,
            "source_sha256": next(iter(sources.values()))["sha256"],
            "started": started,
            "finished": now(),
            "conversation_id": result.get("conversation_id"),
            "usage": result.get("usage"),
            "status": "SUCCESS" if extraction is not None else "FAILED",
            "attempts": attempts,
            "completeness": comp["provenance"] if comp else None,
        },
        "first_answer": first if comp and comp["provenance"]["added"] else None,
        "raw_response": result.get("response", ""),
        "structured_output_used": result.get("structured_output") is not None,
        "extraction": extraction,
    }


def ensure_pdf(bibcode: str, arxiv: str | None) -> bool:
    """The paper's PDF in corpus/pdf/, downloaded if missing; False when none can be had."""
    import fetch_corpus
    pdf = ROOT / "corpus" / "pdf" / f"{bibcode}.pdf"
    pdf.parent.mkdir(parents=True, exist_ok=True)
    if not fetch_corpus.complete_pdf(pdf):
        progress.log("fetch", f"{bibcode}: downloading PDF")
        fetch_corpus.download({"bibcode": bibcode, "arxiv": arxiv})
    return fetch_corpus.complete_pdf(pdf)


def has_valid(bibcode: str) -> bool:
    path = OUT_DIR / f"{bibcode}.json"
    return path.exists() and json.loads(path.read_text()).get("ok", False)


def needs_completeness(d: dict) -> str | None:
    """Why an extraction should get the completeness pass now (None: it should not).

    Only included papers under the current contract: a pass under the current
    instructions on a first answer made under older ones would mix contracts
    (re-extract those with --force)."""
    if not d.get("ok") or d["extraction"]["eligibility"]["decision"] != "include":
        return None
    if d["provenance"]["prompt_template_sha256"] != sha256(PROMPT.read_text().encode()):
        return None
    c = d["provenance"].get("completeness")
    if c and c.get("status") == "SUCCESS":
        return None
    return c["status"] if c else "never run"


def complete_only(bibcode: str, model: str, effort: str | None) -> str:
    """Run the completeness pass alone on a saved extraction; keep the earlier pass's provenance."""
    path = OUT_DIR / f"{bibcode}.json"
    d = json.loads(path.read_text())
    why = needs_completeness(d)
    if why is None:
        return "not needed"
    comp = completeness_pass(bibcode, d["extraction"], model, effort)
    prov = comp["provenance"]
    prov["earlier"] = [c for c in [d["provenance"].get("completeness")] if c] + \
        (d["provenance"].get("completeness") or {}).get("earlier", [])
    for c in prov["earlier"]:
        c.pop("earlier", None)
    if prov["added"]:
        d["first_answer"] = d.get("first_answer") or d["extraction"]
        d["extraction"] = comp["merged"]
    d["provenance"]["completeness"] = prov
    path.write_text(json.dumps(d, indent=1, ensure_ascii=False))
    return f"{prov['status']}, {len(prov['added'])} addition(s) (was: {why})"


def main() -> None:
    import gate
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--model", default=EXTRACT_MODEL)
    ap.add_argument("--effort", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--only", nargs="*", help="bibcodes")
    ap.add_argument("--force", action="store_true", help="re-extract papers that already have a valid extraction")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--check", action="store_true", help="only report coverage")
    ap.add_argument("--complete", action="store_true",
                    help="run only the completeness pass, on included papers where it did not succeed")
    args = ap.parse_args()

    ydir = gate.YEARS / str(args.year)
    st = gate.status(ydir)
    if not st["passed"]:
        sys.exit(f"{args.year}: human check {st['state']} (corpus/years/{args.year}/human_check.md). "
                 "Nothing is read in full text before it passes.")
    hits = {h["bibcode"]: h for h in json.loads((ydir / "ads_results.json").read_text())["hits"]}
    jobs = [b for b in st["to_fulltext"] if not args.only or b in args.only]
    if args.complete:
        todo = [b for b in jobs if has_valid(b) and needs_completeness(json.loads((OUT_DIR / f"{b}.json").read_text()))]
        progress.log("complete", f"{args.year}: completeness pass for {len(todo)} paper(s) with {args.model}")
        for b in todo:
            if QUOTA_HIT.is_set():
                progress.log("complete", f"{b}: SKIPPED, usage limit")
                continue
            progress.log("complete", f"{b}: {complete_only(b, args.model, args.effort)}")
        if QUOTA_HIT.is_set():
            progress.log("complete", "USAGE LIMIT: stopped early; re-run the same command after the reset.")
        return
    if not args.check:
        OUT_DIR.mkdir(exist_ok=True)
        FAILED_DIR.mkdir(exist_ok=True)
        validator = jsonschema.Draft202012Validator(json.loads(SCHEMA.read_text()))
        todo = [b for b in jobs if args.force or not has_valid(b)]
        progress.log("extract", f"{args.year}: extracting {len(todo)} of {len(jobs)} paper(s) with {args.model}, "
                     f"{args.workers} worker(s)")

        def run(bibcode: str) -> None:
            if QUOTA_HIT.is_set():
                progress.log("extract", f"{bibcode}: SKIPPED, quota exhausted")
                return
            if not ensure_pdf(bibcode, hits[bibcode].get("arxiv")):
                (FAILED_DIR / f"{bibcode}.json").write_text(json.dumps(
                    {"bibcode": bibcode, "year": args.year, "ok": False, "outcome": "no_fulltext", "checked": now(),
                     "note": "no PDF from arXiv or the publisher; add it to corpus/pdf/ by hand and re-run"}, indent=1))
                progress.log("fetch", f"{bibcode}: NO PDF (add it to corpus/pdf/ by hand)")
                return
            if text_source.record(bibcode, ROOT / "corpus" / "pdf" / f"{bibcode}.pdf")["source"] == "scan_no_text":
                (FAILED_DIR / f"{bibcode}.json").write_text(json.dumps(
                    {"bibcode": bibcode, "year": args.year, "ok": False, "outcome": "no_text_layer", "checked": now(),
                     "note": "scanned PDF without a text layer and no OCR copy in corpus/pdf_ocr/ (text_source.py)"}, indent=1))
                progress.log("extract", f"{bibcode}: SKIPPED, scan without a text layer")
                return
            res = extract(bibcode, args.model, validator, args.effort)
            res["year"] = args.year
            n_att = len(res["provenance"]["attempts"])
            if res["ok"]:
                (OUT_DIR / f"{bibcode}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
                (FAILED_DIR / f"{bibcode}.json").unlink(missing_ok=True)
                e, u = res["extraction"], res["provenance"]["usage"] or {}
                progress.log("extract", f"{bibcode}: OK, {e['eligibility']['code']}, {len(e['targets'])} target(s), "
                      f"{len(e['records'])} records, {len(e['stellar_parameters'])} parameters, attempt {n_att}, "
                      f"{u.get('total_tokens', 0):,} tokens, ${u.get('cost_usd') or 0:.2f}")
                c = res["provenance"].get("completeness")
                if c:
                    cu = [a.get("usage") or {} for a in c["attempts"]]
                    progress.log("complete", f"{bibcode}: {c['status']}, {len(c['added'])} addition(s), "
                          f"{sum(x.get('total_tokens', 0) for x in cu):,} tokens, "
                          f"${sum(x.get('cost_usd') or 0 for x in cu):.2f}")
            else:
                (FAILED_DIR / f"{bibcode}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
                progress.log("extract", f"{bibcode}: FAILED after {n_att} attempts: {res['provenance']['attempts'][-1]['reason']}")

        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            list(pool.map(run, todo))

    if QUOTA_HIT.is_set():
        progress.log("extract", "QUOTA EXHAUSTED: batch stopped early; re-run the same command after the reset.")
    missing = [b for b in jobs if not has_valid(b)]
    progress.log("extract", f"coverage: {len(jobs) - len(missing)}/{len(jobs)} papers extracted")
    if missing:
        progress.log("extract", "missing: " + " ".join(missing))
        sys.exit(1)


if __name__ == "__main__":
    main()
