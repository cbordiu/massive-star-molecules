"""Convert corpus PDFs to Markdown with page markers, using Docling.

Docling finds the page layout and table structure with small vision models and
copies the text layer of the PDF; it does not generate text. Output:
  corpus/text/<bibcode>.md   prose in reading order, tables as Markdown tables,
                             with the same `=== PAGE N ===` markers as the
                             plain-text renderings (PDF page indices, 1-based)

Docling replaces figures with `<!-- image -->`, which drops text drawn inside
them (e.g. the species labels of a spectrum). On every page with a figure, the
lines of the PDF text layer that the Markdown lacks are appended under a
"text inside figures" marker (add_figure_text), minus bare axis ticks and units.
The plain-text renderings from pdf_to_text.py are kept: verify.py searches all
renderings, so a quote is found even where the converter dropped something.
Runs on CPU; expect a minute or more per paper. Existing files are kept.
Docling's OCR is off: a scan with an OCR text layer is converted from that layer
(and flagged by text_source.py); a scan without one is converted from the atlas's
OCR copy in corpus/pdf_ocr/ when there is one (scan_ocr_local), else skipped.

Usage:
    python pipeline/pdf_to_md.py [BIBCODE ...]     # no bibcodes: every corpus paper with a PDF
    python pipeline/pdf_to_md.py --figures [BIBCODE ...]   # update existing files: glyph fix, figure text
"""

import html
import re
import sys
import time
from pathlib import Path

import text_source
from progress import log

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


FIGURE_MARK = "<!-- text inside figures on this page (PDF text layer; position not preserved) -->"
# axis ticks, coordinates, units and panel letters: no information for extraction
AXIS_WORD = re.compile(r"^(jy|mjy|beam|dec|ra|j2000|arcsec|offset|velocity|km|s|ms|kms|flux|density|intensity|"
                       r"frequency|ghz|mhz|au|pc|kpc|deg|mag|wavelength|um|nm|a|b|c|d|e|f|log|and|of|the|in)$", re.I)


def _worth_keeping(line: str) -> bool:
    words = re.findall(r"[A-Za-z][A-Za-z0-9+]*", line)
    return any(len(w) >= 2 and not AXIS_WORD.match(w) for w in words)


def add_figure_text(md: str, pdf: Path) -> str:
    """Append, to every page with a figure, the text-layer lines the Markdown lacks (idempotent)."""
    import pdf_to_text
    if FIGURE_MARK in md:
        return md
    squash = lambda t: re.sub(r"\s+", "", t).lower()
    txt = pdf_to_text.pdf_to_pages(pdf, layout=False)
    parts = re.split(r"(\n=== PAGE (\d+) ===\n)", md)
    out = [parts[0]]
    for i in range(1, len(parts) - 2, 3):
        marker, page, body = parts[i], int(parts[i + 1]), parts[i + 2]
        out += [marker, body]
        if "<!-- image -->" in body and page <= len(txt):
            have = squash(body)
            extra = [l.strip() for l in txt[page - 1].splitlines()
                     if _worth_keeping(l) and squash(l) not in have]
            if extra:
                out.append(f"\n{FIGURE_MARK}\n" + "\n".join(extra) + "\n")
    return "".join(out)


def fix_glyphs(text: str) -> str:
    """Docling writes math-alphanumeric glyphs it cannot map as their code point ('u1D447' for 𝑇)."""
    # at a word start, or right after another math glyph (𝐾u1D460), never inside a word ('menu1D4...')
    return re.sub(r"(?:(?<![0-9A-Za-z])|(?<=[\U0001D400-\U0001D7FF]))u(1D[4-7][0-9A-F]{2})",
                  lambda m: chr(int(m.group(1), 16)), text)


def to_markdown(conv, pdf: Path) -> str:
    doc = conv.convert(pdf).document
    pages = sorted(doc.pages)
    # Docling escapes <, > and & as HTML entities; the papers print the characters themselves
    md = "".join(f"\n=== PAGE {p} ===\n{fix_glyphs(html.unescape(doc.export_to_markdown(page_no=p)))}\n"
                 for p in pages)
    return add_figure_text(md, pdf)


def main() -> None:
    args = sys.argv[1:]
    figures_only = "--figures" in args
    args = [a for a in args if a != "--figures"]
    conv = None
    bibs = args or [p.stem for p in sorted(PDF_DIR.glob("*.pdf"))]
    if figures_only:
        for bib in bibs:
            out = TEXT_DIR / f"{bib}.md"
            if out.exists():
                new = add_figure_text(fix_glyphs(out.read_text()), text_source.text_pdf(bib))
                log("pdf2md", f"{bib}: +{len(new) - len(out.read_text()):,} chars of figure text")
                out.write_text(new)
        return
    for bib in bibs:
        out = TEXT_DIR / f"{bib}.md"
        if out.exists():
            log("pdf2md", f"{bib}: exists, skipped")
            continue
        if text_source.source_of(bib) == "scan_no_text":  # no text layer and no OCR copy: the Markdown would be empty
            log("pdf2md", f"{bib}: scan without a text layer, skipped")
            continue
        conv = conv or converter()
        log("pdf2md", f"{bib}: converting (Docling)")
        t0 = time.time()
        out.write_text(to_markdown(conv, text_source.text_pdf(bib)))
        log("pdf2md", f"{bib}: {out.stat().st_size:,} bytes in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
