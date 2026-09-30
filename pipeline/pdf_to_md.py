"""Convert corpus PDFs to Markdown with page markers, using Docling.

Docling finds the page layout and table structure with small vision models and
copies the text layer of the PDF; it does not generate text. Output:
  corpus/text/<bibcode>.md   prose in reading order, tables as Markdown tables,
                             with the same `=== PAGE N ===` markers as the
                             plain-text renderings (PDF page indices, 1-based)

The plain-text renderings from pdf_to_text.py are kept: verify.py searches all
renderings, so a quote is found even where the converter dropped something.
Runs on CPU; expect a minute or more per paper. Existing files are kept.

Usage:
    python pipeline/pdf_to_md.py [BIBCODE ...]     # no bibcodes: every corpus paper with a PDF
"""

import html
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PDF_DIR = ROOT / "corpus" / "pdf"
TEXT_DIR = ROOT / "corpus" / "text"


def converter():
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import PdfPipelineOptions
    from docling.document_converter import DocumentConverter, PdfFormatOption

    opts = PdfPipelineOptions(do_ocr=False, do_table_structure=True)  # the text layer is used as is
    opts.table_structure_options.do_cell_matching = True  # cell text comes from the PDF, not the model
    return DocumentConverter(format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=opts)})


def to_markdown(conv, pdf: Path) -> str:
    doc = conv.convert(pdf).document
    pages = sorted(doc.pages)
    # Docling escapes <, > and & as HTML entities; the papers print the characters themselves
    return "".join(f"\n=== PAGE {p} ===\n{html.unescape(doc.export_to_markdown(page_no=p))}\n" for p in pages)


def main() -> None:
    conv = None
    bibs = sys.argv[1:] or [p.stem for p in sorted(PDF_DIR.glob("*.pdf"))]
    for bib in bibs:
        out = TEXT_DIR / f"{bib}.md"
        if out.exists():
            print(f"{bib}: exists")
            continue
        conv = conv or converter()
        t0 = time.time()
        out.write_text(to_markdown(conv, PDF_DIR / f"{bib}.pdf"))
        print(f"{bib}: {out.stat().st_size:,} bytes in {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
