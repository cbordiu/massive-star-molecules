"""Convert corpus PDFs to plain text with explicit page markers.

Two renderings are produced per paper, because neither is good at everything:
  corpus/text/<bibcode>.txt         reading order: prose flows correctly across columns
  corpus/text/<bibcode>.layout.txt  physical layout: tables keep their rows and columns

Page numbers are PDF page indices (1-based) of the downloaded file, which for
arXiv preprints differ from the journal pagination. The atlas links evidence to
`<pdf>#page=N`, so these are the numbers that matter for auditing.
Each paper's text source (typeset or scanned) is recorded by text_source.py.
"""

import json
import subprocess
from pathlib import Path

import fetch_corpus
import text_source
from progress import log

ROOT = Path(__file__).resolve().parent.parent
PDF_DIR = ROOT / "corpus" / "pdf"
TEXT_DIR = ROOT / "corpus" / "text"


def pdf_to_pages(pdf: Path, layout: bool) -> list[str]:
    out = subprocess.run(
        ["pdftotext", *(["-layout"] if layout else []), str(pdf), "-"],
        capture_output=True, text=True, check=True,
    ).stdout
    pages = out.split("\f")
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    return pages


def main() -> None:
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    papers = json.loads((ROOT / "corpus" / "papers.json").read_text())
    for p in papers:
        pdf = PDF_DIR / f"{p['bibcode']}.pdf"
        if not fetch_corpus.complete_pdf(pdf):
            log("pdf2txt", f"{p['bibcode']}: NO FULL TEXT (missing, not a PDF, or incomplete)")
            continue
        src = text_source.record(p["bibcode"], pdf)["source"]
        for suffix, layout in ((".txt", False), (".layout.txt", True)):
            pages = pdf_to_pages(text_source.text_pdf(p["bibcode"]), layout)  # the OCR copy for scan_ocr_local
            body = "".join(
                f"\n=== PAGE {i} ===\n{text}" for i, text in enumerate(pages, start=1)
            )
            (TEXT_DIR / f"{p['bibcode']}{suffix}").write_text(body)
        log("pdf2txt", f"{p['bibcode']}: {len(pages)} pages"
            + ("" if src == "text_layer" else f", {text_source.SOURCE_LABEL[src]}"))


if __name__ == "__main__":
    main()
