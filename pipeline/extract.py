"""Run Gemini (via the Antigravity CLI, `agy`) on each corpus paper.

The COMPLETE text of the paper (both renderings) is sent inside the prompt over
stdin (`--input-format stream-json`), so the model cannot skip parts of it and
needs no file or shell tools. It runs in an empty scratch directory, so there is
nothing else it could read.

A call only counts as successful if ALL of these hold:
  * agy reports status SUCCESS and a non-empty response;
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
import subprocess
import sys
import tempfile
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parent.parent
TEXT_DIR = ROOT / "corpus" / "text"
OUT_DIR = ROOT / "extractions"
FAILED_DIR = OUT_DIR / "failed"
PROMPT = ROOT / "pipeline" / "prompt.md"
SCHEMA = ROOT / "pipeline" / "schema.json"
STAR = "eta Car (η Carinae)"
BACKOFF = [0, 20, 60, 120, 240]  # seconds to wait before each attempt
# step types agy emits when the model just reads the prompt and answers
ALLOWED_STEPS = {"user_input", "agent_response", "finish"}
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


def build_prompt(bibcode: str) -> tuple[str, str, dict]:
    template = PROMPT.read_text()
    text = (TEXT_DIR / f"{bibcode}.txt").read_text()
    layout = (TEXT_DIR / f"{bibcode}.layout.txt").read_text()
    prompt = (template.replace("{bibcode}", bibcode).replace("{star}", STAR)
              .replace("{text}", text).replace("{layout}", layout))
    sources = {
        "reading_order": {"chars": len(text), "sha256": sha256(text.encode())},
        "layout": {"chars": len(layout), "sha256": sha256(layout.encode())},
    }
    return template, prompt, sources


def call_agy(prompt: str, model: str, schema: Path = SCHEMA) -> dict:
    """One agy call. Returns the result envelope plus the event types seen."""
    message = json.dumps({"event": "user", "message": {"content": prompt}}, ensure_ascii=False)
    with tempfile.TemporaryDirectory(prefix="cse-atlas-") as work:
        try:
            proc = subprocess.run(
                ["agy", "--print=", "--input-format", "stream-json", "--output-format", "stream-json",
                 "--model", model, "--json-schema", str(schema), "--print-timeout", "20m",
                 "--sandbox", "--new-project"],
                cwd=work, input=message + "\n", capture_output=True, text=True, timeout=25 * 60,
            )
        except subprocess.TimeoutExpired:
            return {"status": "TIMEOUT", "response": "", "events": {}, "stderr": ""}
    result, events = {}, Counter()
    for line in proc.stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        name = ev.get("event", "?")
        if name == "step_update":
            events[ev["step_update"].get("step_type", "?")] += 1
        elif name == "result":
            result = ev.get("result", {})
    result.setdefault("status", f"NO_RESULT (exit {proc.returncode})")
    result["events"] = dict(events)
    result["stderr"] = proc.stderr[-1500:]
    return result


def check_call(result: dict, bibcode: str, validator) -> tuple[dict | None, str | None]:
    """Return (extraction, None) if the call is good, else (None, reason)."""
    if result.get("status") != "SUCCESS":
        return None, f"status {result.get('status')}: {result.get('error') or result.get('stderr', '')[-300:]}"
    tool_steps = {k: v for k, v in result["events"].items() if k not in ALLOWED_STEPS}
    if tool_steps:
        return None, f"model took tool steps: {tool_steps}"
    extraction = result.get("structured_output")
    if extraction is None:
        if not (result.get("response") or "").strip():
            return None, "empty response"
        try:
            extraction = parse_json_response(result["response"])
        except (ValueError, json.JSONDecodeError) as err:
            return None, f"unparseable JSON: {err}"
    # agy decorates the finish call with its own bookkeeping keys
    extraction = {k: v for k, v in extraction.items() if k not in ("toolAction", "toolSummary")}
    errors = sorted(validator.iter_errors(extraction), key=lambda e: list(e.path))
    if errors:
        e = errors[0]
        return None, f"schema: {len(errors)} error(s), first at /{'/'.join(map(str, e.path))}: {e.message[:200]}"
    if extraction["bibcode"] != bibcode:
        return None, f"bibcode mismatch: got {extraction['bibcode']}"
    return extraction, None


def extract(bibcode: str, model: str, validator) -> dict:
    template, prompt, sources = build_prompt(bibcode)
    started = now()
    attempts = []
    extraction, result = None, {}
    for wait in BACKOFF:
        time.sleep(wait)
        t0 = time.time()
        result = call_agy(prompt, model)
        extraction, reason = check_call(result, bibcode, validator)
        attempts.append({
            "at": now(), "seconds": round(time.time() - t0, 1), "ok": extraction is not None,
            "reason": reason, "conversation_id": result.get("conversation_id"),
            "usage": result.get("usage"), "events": result.get("events"),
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
            "extractor": "agy (Antigravity CLI) print mode, stream-json stdin",
            "model": model,
            "input_mode": "full text inline, no files, tool use rejected",
            "prompt_template_sha256": sha256(template.encode()),
            "prompt_sha256": sha256(prompt.encode()),
            "schema_sha256": sha256(SCHEMA.read_bytes()),
            "sources": sources,
            "source_sha256": sources["reading_order"]["sha256"],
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


def has_valid(bibcode: str) -> bool:
    path = OUT_DIR / f"{bibcode}.json"
    return path.exists() and json.loads(path.read_text()).get("ok", False)


def coverage(papers: list[dict]) -> list[str]:
    """Print coverage and return the bibcodes without a valid extraction."""
    missing = []
    for p in papers:
        b = p["bibcode"]
        if has_valid(b):
            n = len(json.loads((OUT_DIR / f"{b}.json").read_text())["extraction"]["records"])
            print(f"  OK   {b}  {n} records")
        else:
            print(f"  MISS {b}")
            missing.append(b)
    return missing


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="gemini-3.1-pro-high")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--force", action="store_true", help="re-extract papers that already have a valid extraction")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--check", action="store_true", help="only report coverage")
    args = ap.parse_args()

    papers = json.loads((ROOT / "corpus" / "papers.json").read_text())
    if not args.check:
        OUT_DIR.mkdir(exist_ok=True)
        FAILED_DIR.mkdir(exist_ok=True)
        validator = jsonschema.Draft202012Validator(json.loads(SCHEMA.read_text()))
        todo = [p["bibcode"] for p in papers
                if (not args.only or p["bibcode"] in args.only) and (args.force or not has_valid(p["bibcode"]))]
        print(f"extracting {len(todo)} paper(s) with {args.model}", flush=True)

        def run(bibcode: str) -> None:
            if QUOTA_HIT.is_set():
                print(f"SKIP   {bibcode}: quota exhausted", flush=True)
                return
            res = extract(bibcode, args.model, validator)
            n_att = len(res["provenance"]["attempts"])
            if res["ok"]:
                (OUT_DIR / f"{bibcode}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
                (FAILED_DIR / f"{bibcode}.json").unlink(missing_ok=True)
                print(f"OK     {bibcode}: {len(res['extraction']['records'])} records, attempt {n_att}", flush=True)
            else:
                (FAILED_DIR / f"{bibcode}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
                last = res["provenance"]["attempts"][-1]["reason"]
                print(f"FAILED {bibcode} after {n_att} attempts: {last}", flush=True)

        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            list(pool.map(run, todo))

    if QUOTA_HIT.is_set():
        print("QUOTA EXHAUSTED: batch stopped early; re-run the same command after the reset.")
    print("coverage:")
    missing = coverage(papers)
    if missing:
        print(f"{len(missing)} paper(s) without a valid extraction: {' '.join(missing)}")
        sys.exit(1)
    print("all papers have a valid extraction")


if __name__ == "__main__":
    main()
