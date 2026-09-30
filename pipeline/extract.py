"""Full-text extraction, one call per paper (docs/protocol.md v3; contract in prompt.md + schema.json).

For every paper of a year that passed screening AND the user's human check
(pipeline/gate.py), fetch the PDF (arXiv, else the publisher; a PDF added by
hand to corpus/pdf/ is used as is), convert it to Markdown (pdf_to_md.py), and
send the complete Markdown in one call to the model (pipeline/llm.py: no tools,
empty workspace). The answer decides eligibility, names the targets, and holds
the molecular records, searches and stellar parameters.

A call counts as successful only if the answer validates against the schema,
returns the bibcode we sent, used no tools, and names only its own targets in
records, searches and stellar parameters. Otherwise it is retried with back-off,
and every attempt is logged in the provenance. Results go to
extractions/<bibcode>.json; failures and papers without a full text to
extractions/failed/<bibcode>.json, never overwriting a good extraction.

Usage:
    python pipeline/extract.py --year 2025 [--model claude-sonnet-5-5] [--workers 3] [--force]
    python pipeline/extract.py --year 2025 --check      # report coverage only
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
STARS = ROOT / "pipeline" / "stars.json"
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


def build_prompt(bibcode: str) -> tuple[str, str, dict]:
    """The paper goes in as its Markdown rendering (pdf_to_md.py), made here if missing."""
    md_path = TEXT_DIR / f"{bibcode}.md"
    if not md_path.exists():
        import pdf_to_md
        md_path.write_text(pdf_to_md.to_markdown(pdf_to_md.converter(), pdf_to_md.PDF_DIR / f"{bibcode}.pdf"))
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


def extract(bibcode: str, model: str, validator, effort: str | None = None) -> dict:
    template, prompt, sources = build_prompt(bibcode)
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


def ensure_pdf(bibcode: str, arxiv: str | None) -> bool:
    """The paper's PDF in corpus/pdf/, downloaded if missing; False when none can be had."""
    import fetch_corpus
    pdf = ROOT / "corpus" / "pdf" / f"{bibcode}.pdf"
    pdf.parent.mkdir(parents=True, exist_ok=True)
    if not pdf.exists():
        fetch_corpus.download({"bibcode": bibcode, "arxiv": arxiv})
    return pdf.exists() and pdf.read_bytes().startswith(b"%PDF")


def has_valid(bibcode: str) -> bool:
    path = OUT_DIR / f"{bibcode}.json"
    return path.exists() and json.loads(path.read_text()).get("ok", False)


def main() -> None:
    import gate
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--model", default=llm.DEFAULT_MODEL)
    ap.add_argument("--effort", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--only", nargs="*", help="bibcodes")
    ap.add_argument("--force", action="store_true", help="re-extract papers that already have a valid extraction")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--check", action="store_true", help="only report coverage")
    args = ap.parse_args()

    ydir = gate.YEARS / str(args.year)
    st = gate.status(ydir)
    if not st["passed"]:
        sys.exit(f"{args.year}: human check {st['state']} (corpus/years/{args.year}/human_check.md). "
                 "Nothing is read in full text before it passes.")
    hits = {h["bibcode"]: h for h in json.loads((ydir / "ads_results.json").read_text())["hits"]}
    jobs = [b for b in st["to_fulltext"] if not args.only or b in args.only]
    if not args.check:
        OUT_DIR.mkdir(exist_ok=True)
        FAILED_DIR.mkdir(exist_ok=True)
        validator = jsonschema.Draft202012Validator(json.loads(SCHEMA.read_text()))
        todo = [b for b in jobs if args.force or not has_valid(b)]
        print(f"{args.year}: extracting {len(todo)} of {len(jobs)} paper(s) with {args.model}", flush=True)

        def run(bibcode: str) -> None:
            if QUOTA_HIT.is_set():
                print(f"SKIP   {bibcode}: quota exhausted", flush=True)
                return
            if not ensure_pdf(bibcode, hits[bibcode].get("arxiv")):
                (FAILED_DIR / f"{bibcode}.json").write_text(json.dumps(
                    {"bibcode": bibcode, "year": args.year, "ok": False, "outcome": "no_fulltext", "checked": now(),
                     "note": "no PDF from arXiv or the publisher; add it to corpus/pdf/ by hand and re-run"}, indent=1))
                print(f"NO PDF {bibcode}", flush=True)
                return
            res = extract(bibcode, args.model, validator, args.effort)
            res["year"] = args.year
            n_att = len(res["provenance"]["attempts"])
            if res["ok"]:
                (OUT_DIR / f"{bibcode}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
                (FAILED_DIR / f"{bibcode}.json").unlink(missing_ok=True)
                e, u = res["extraction"], res["provenance"]["usage"] or {}
                print(f"OK     {bibcode}: {e['eligibility']['code']}, {len(e['targets'])} target(s), "
                      f"{len(e['records'])} records, {len(e['stellar_parameters'])} parameters, attempt {n_att}, "
                      f"{u.get('total_tokens', 0):,} tokens, ${u.get('cost_usd') or 0:.2f}", flush=True)
            else:
                (FAILED_DIR / f"{bibcode}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
                print(f"FAILED {bibcode} after {n_att} attempts: {res['provenance']['attempts'][-1]['reason']}", flush=True)

        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            list(pool.map(run, todo))

    if QUOTA_HIT.is_set():
        print("QUOTA EXHAUSTED: batch stopped early; re-run the same command after the reset.")
    missing = [b for b in jobs if not has_valid(b)]
    print(f"coverage: {len(jobs) - len(missing)}/{len(jobs)} papers extracted")
    if missing:
        print("missing: " + " ".join(missing))
        sys.exit(1)


if __name__ == "__main__":
    main()
