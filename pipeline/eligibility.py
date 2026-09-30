"""Eligibility: full-text decisions for the papers that passed screening.

For every hit screened `include` or `maybe` in corpus/years/<Y>/screening.jsonl:
fetch the PDF (arXiv, else the publisher through ADS; a PDF added by hand to
corpus/pdf/ is used as is), convert it to text with page markers, and ask the
model for an include / exclude decision with a code, a verbatim quote and its
page. The quote is checked with verify.check_quote. Outcomes are appended to
corpus/years/<Y>/fulltext.jsonl, so an interrupted run resumes; a paper without
a full text is recorded as `no_fulltext` (an outcome, not an exclusion) and is
retried on the next run.

Usage:
    python pipeline/eligibility.py --year 2025 [--model claude-sonnet-5-5] [--effort medium] [--workers 3]
"""

import argparse
import datetime as dt
import hashlib
import json
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import jsonschema

import extract
import llm
import fetch_corpus
import pdf_to_text
import screen
import verify

ROOT = Path(__file__).resolve().parent.parent
YEARS = ROOT / "corpus" / "years"
PROMPT = ROOT / "pipeline" / "eligibility_prompt.md"
SCHEMA = ROOT / "pipeline" / "eligibility_schema.json"
BACKOFF = [0, 20, 60]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ensure_text(hit: dict) -> bool:
    """PDF and both text renderings for this paper; False when no PDF can be had."""
    bib = hit["bibcode"]
    pdf = pdf_to_text.PDF_DIR / f"{bib}.pdf"
    pdf.parent.mkdir(parents=True, exist_ok=True)
    if not pdf.exists():
        fetch_corpus.download({"bibcode": bib, "arxiv": hit["arxiv"]})
    if not pdf.exists() or not pdf.read_bytes().startswith(b"%PDF"):
        return False
    pdf_to_text.TEXT_DIR.mkdir(parents=True, exist_ok=True)
    for suffix, layout in ((".txt", False), (".layout.txt", True)):
        dest = pdf_to_text.TEXT_DIR / f"{bib}{suffix}"
        if not dest.exists():
            pages = pdf_to_text.pdf_to_pages(pdf, layout)
            dest.write_text("".join(f"\n=== PAGE {i} ===\n{t}" for i, t in enumerate(pages, start=1)))
    return True


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--model", default=llm.DEFAULT_MODEL)
    ap.add_argument("--effort", default="medium", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--workers", type=int, default=3)
    args = ap.parse_args()

    ydir = YEARS / str(args.year)
    hits = {h["bibcode"]: h for h in json.loads((ydir / "ads_results.json").read_text())["hits"]}
    screened = [json.loads(l) for l in (ydir / "screening.jsonl").read_text().splitlines()]
    passed = [s["bibcode"] for s in screened if s["decision"] in ("include", "maybe")]
    out = ydir / "fulltext.jsonl"
    prior = [json.loads(l) for l in out.read_text().splitlines()] if out.exists() else []
    # failed decisions and missing full texts are retried; the newest line per paper supersedes older ones
    decided = {p["bibcode"] for p in prior if p["outcome"] not in ("no_fulltext", "failed")}
    todo = [b for b in passed if b not in decided]
    print(f"{len(passed)} passed screening, {len(decided)} decided, {len(todo)} to do with {args.model}", flush=True)

    template = PROMPT.read_text()
    validator = jsonschema.Draft202012Validator(json.loads(SCHEMA.read_text()))
    reviewer = {"model": args.model, "effort": args.effort, "backend": f"Claude Code print mode, no tools ({llm.cli_version()})",
                "prompt_template_sha256": sha256(PROMPT), "schema_sha256": sha256(SCHEMA)}
    lock = threading.Lock()

    def record(line: dict) -> None:
        with lock:
            with out.open("a") as f:
                f.write(json.dumps(line, ensure_ascii=False) + "\n")
        print(f"{line['outcome']:12} {line.get('code', ''):10} {line.get('quote_check', ''):12} {line['bibcode']}", flush=True)

    def run(bib: str) -> None:
        now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        if not ensure_text(hits[bib]):
            record({"bibcode": bib, "outcome": "no_fulltext", "decided": now,
                    "note": "no PDF from arXiv or the publisher; add it to corpus/pdf/ by hand"})
            return
        text = (pdf_to_text.TEXT_DIR / f"{bib}.txt").read_text()
        prompt = template.replace("{bibcode}", bib).replace("{text}", text)
        attempts, decision = [], None
        for wait in BACKOFF:
            time.sleep(wait)
            t0 = time.time()
            result = llm.call(prompt, SCHEMA.read_text(), args.model, args.effort)
            decision, reason = screen.check(result, bib, validator, SCHEMA)
            attempts.append({"seconds": round(time.time() - t0, 1), "ok": decision is not None,
                             "reason": reason, "usage": result.get("usage"), "session": result.get("conversation_id")})
            if decision is not None or (reason and "quota" in reason.lower()):
                break
        line = {"bibcode": bib, "decided": now, "reviewer": reviewer, "attempts": attempts,
                "source_sha256": hashlib.sha256(text.encode()).hexdigest()}
        if decision is None:
            line["outcome"] = "failed"
        else:
            line |= {"outcome": "included" if decision["decision"] == "include" else "excluded",
                     **{k: decision[k] for k in ("code", "quote", "page", "targets", "molecules", "reason")}}
            qa = verify.check_quote(decision["quote"], decision["page"], verify.load_pages(bib))
            line["quote_check"] = qa["verdict"]
            line["quote_audit"] = qa
        record(line)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(run, todo))


if __name__ == "__main__":
    main()
