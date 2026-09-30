"""Run the extraction model on each corpus paper (pipeline/llm.py: Claude Code on the subscription).

The COMPLETE text of the paper (both renderings) is sent inside the prompt over
stdin (`--input-format stream-json`), so the model cannot skip parts of it and
needs no file or shell tools. It runs in an empty scratch directory, so there is
nothing else it could read.

A call only counts as successful if ALL of these hold:
  * the call reports success and returns an answer;
  * the response parses as JSON and validates against pipeline/schema.json;
  * the returned bibcode is the one we sent;
  * the model took no steps other than answering (no file reads, no commands).
Otherwise the call is retried with back-off. Every attempt is logged in the
provenance. A failed paper is written to extractions/failed/ and never
overwrites a good extraction, and the run exits non-zero listing every paper
that still lacks a valid extraction.

Usage:
    python pipeline/extract.py [--only BIBCODE ...] [--force] [--workers 3]
    python pipeline/extract.py --check        # report corpus coverage only
"""

import argparse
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

ROOT = Path(__file__).resolve().parent.parent
TEXT_DIR = ROOT / "corpus" / "text"
OUT_DIR = ROOT / "extractions"
FAILED_DIR = OUT_DIR / "failed"
PROMPT = ROOT / "pipeline" / "prompt.md"
SCHEMA = ROOT / "pipeline" / "schema.json"
STAR = "eta Car (η Carinae)"  # target of the legacy pilot papers (benchmark.py)
STARS = ROOT / "pipeline" / "stars.json"


def star_label(star: dict) -> str:
    """How the target is named in the prompt: name, a few other names, class."""
    survey = ("Gaia ", "TIC ", "GEN#", "GSC ", "CPC ", "AAVSO ", "2MASS ", "DENIS ", "WISE", "UCAC", "TYC ")
    names = [*star.get("names_seen", []), *[a for a in star.get("aliases", []) if not a.startswith(survey)]]
    others = [n for n in dict.fromkeys(names) if n != star["name"]][:6]
    return f"{star['name']} ({'; '.join(others + [star.get('type', '')])})" if others else star["name"]
BACKOFF = [0, 20, 60, 120, 240]  # seconds to wait before each attempt
# llm.call runs without tools; any event it reports is an attempt to use one
# Set when the subscription quota is exhausted: retrying is pointless, so the
# current paper stops and papers not yet started are skipped.
QUOTA_HIT = threading.Event()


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


def build_prompt(bibcode: str, star: str = STAR) -> tuple[str, str, dict]:
    """The paper goes in as its Markdown rendering (pdf_to_md.py), made here if missing."""
    md_path = TEXT_DIR / f"{bibcode}.md"
    if not md_path.exists():
        import pdf_to_md
        md_path.write_text(pdf_to_md.to_markdown(pdf_to_md.converter(), pdf_to_md.PDF_DIR / f"{bibcode}.pdf"))
    template, md = PROMPT.read_text(), md_path.read_text()
    prompt = template.replace("{bibcode}", bibcode).replace("{star}", star).replace("{markdown}", md)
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
    return extraction, None


def extract(bibcode: str, model: str, validator, effort: str | None = None, star: str = STAR) -> dict:
    template, prompt, sources = build_prompt(bibcode, star)
    started = now()
    attempts = []
    extraction, result = None, {}
    for wait in BACKOFF:
        time.sleep(wait)
        t0 = time.time()
        result = llm.call(prompt, SCHEMA.read_text(), model, effort)
        extraction, reason = check_call(result, bibcode, validator)
        attempts.append({
            "at": now(), "seconds": round(time.time() - t0, 1), "ok": extraction is not None,
            "reason": reason, "conversation_id": result.get("conversation_id"),
            "usage": result.get("usage"), "events": result.get("events"), "models": result.get("models"),
        })
        if extraction is not None:
            break
        if reason and "quota" in reason.lower():
            QUOTA_HIT.set()
            break
    return {
        "bibcode": bibcode,
        "ok": extraction is not None,
        "provenance": {
            "extractor": f"{result.get('cli', '')} print mode, no tools, effort {effort or 'default'}",
            "target": star,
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
        },
        "raw_response": result.get("response", ""),
        "structured_output_used": result.get("structured_output") is not None,
        "extraction": extraction,
    }


def out_path(bibcode: str, star_id: str, failed: bool = False) -> Path:
    return (FAILED_DIR if failed else OUT_DIR) / f"{bibcode}__{star_id}.json"


def has_valid(bibcode: str, star_id: str) -> bool:
    path = out_path(bibcode, star_id)
    return path.exists() and json.loads(path.read_text()).get("ok", False)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default=llm.DEFAULT_MODEL)
    ap.add_argument("--effort", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--only", nargs="*", help="bibcodes")
    ap.add_argument("--force", action="store_true", help="re-extract pairs that already have a valid extraction")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--check", action="store_true", help="only report coverage")
    args = ap.parse_args()

    # one job per (included paper, resolved target): corpus/papers.json and pipeline/stars.json (promote.py)
    papers = json.loads((ROOT / "corpus" / "papers.json").read_text())
    stars = {s["id"]: s for s in json.loads(STARS.read_text())}
    jobs = [(p["bibcode"], sid) for p in papers for sid in p["stars"] if not args.only or p["bibcode"] in args.only]
    if not args.check:
        OUT_DIR.mkdir(exist_ok=True)
        FAILED_DIR.mkdir(exist_ok=True)
        validator = jsonschema.Draft202012Validator(json.loads(SCHEMA.read_text()))
        todo = [j for j in jobs if args.force or not has_valid(*j)]
        print(f"extracting {len(todo)} paper-star pair(s) with {args.model}", flush=True)

        def run(job: tuple[str, str]) -> None:
            bibcode, sid = job
            if QUOTA_HIT.is_set():
                print(f"SKIP   {bibcode} {sid}: quota exhausted", flush=True)
                return
            res = extract(bibcode, args.model, validator, args.effort, star_label(stars[sid]))
            res["star"] = sid
            n_att = len(res["provenance"]["attempts"])
            if res["ok"]:
                out_path(bibcode, sid).write_text(json.dumps(res, indent=1, ensure_ascii=False))
                out_path(bibcode, sid, failed=True).unlink(missing_ok=True)
                u = res["provenance"]["usage"] or {}
                print(f"OK     {bibcode} {sid}: {len(res['extraction']['records'])} records, attempt {n_att}, "
                      f"{u.get('total_tokens', 0):,} tokens, ${u.get('cost_usd') or 0:.2f}", flush=True)
            else:
                out_path(bibcode, sid, failed=True).write_text(json.dumps(res, indent=1, ensure_ascii=False))
                print(f"FAILED {bibcode} {sid} after {n_att} attempts: {res['provenance']['attempts'][-1]['reason']}", flush=True)

        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            list(pool.map(run, todo))

    if QUOTA_HIT.is_set():
        print("QUOTA EXHAUSTED: batch stopped early; re-run the same command after the reset.")
    missing = [j for j in jobs if not has_valid(*j)]
    print(f"coverage: {len(jobs) - len(missing)}/{len(jobs)} paper-star pairs extracted")
    if missing:
        print("missing: " + " ".join(f"{b}__{s}" for b, s in missing))
        sys.exit(1)


if __name__ == "__main__":
    main()
