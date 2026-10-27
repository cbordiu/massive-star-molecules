"""Where a paper's text comes from: typeset text, or a scan (docs/status-review, tenth decision).

A scanned page is a picture of print, so its text layer (if any) was made by OCR,
not printed. The audit matches quotes against the text layer, so for a scan it
checks the OCR text rather than what the paper printed. Deterministic, offline,
from poppler (`pdfimages`, `pdfinfo`, `pdftotext`):
  a page is scanned when its images cover most of it, or when it has no text at
  all (a scan cut into strips, 1998Ap&SS.255..293T, covers under half the page);
  a paper is a scan when most of its pages are scanned.
Sources:
  text_layer     typeset PDF: the text is what the paper printed
  scan_ocr       scanned, with a text layer from OCR (often added by the publisher)
  scan_no_text   scanned, no text layer: nothing to extract until it is OCR'd
  scan_ocr_local scanned without a text layer, OCR'd by the atlas (OCRmyPDF + Tesseract) into
                 corpus/pdf_ocr/; the text is read from that copy (status review, eleventh decision)
Recorded in corpus/text_sources.json by pdf_to_text.py and extract.py; read by
pdf_to_md.py, extract.py and build_site.py.

Usage:
    python pipeline/text_source.py [BIBCODE ...]   # no bibcodes: every corpus PDF
"""

import json
import re
import subprocess
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "corpus" / "text_sources.json"
PDF_DIR = ROOT / "corpus" / "pdf"
OCR_DIR = ROOT / "corpus" / "pdf_ocr"  # OCR copies of scans without a text layer, made by the atlas
_LOCK = threading.Lock()  # extract.py records from several worker threads

SCAN_COVER = 0.6   # fraction of a page covered by images for it to count as scanned
MIN_CHARS = 50     # letters and digits on a page for it to count as having text
SOURCE_LABEL = {
    "text_layer": "typeset text",
    "scan_ocr": "scan, OCR text layer",
    "scan_no_text": "scan, no text layer",
    "scan_ocr_local": "scan, OCR by the atlas",
}


def _run(*cmd: str) -> str:
    # poppler reports damaged objects on stderr and still lists what it can read
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def page_sizes(pdf: Path) -> list[tuple[float, float]]:
    """Page width and height in points, in page order."""
    n = int(re.search(r"^Pages:\s+(\d+)", _run("pdfinfo", str(pdf)), re.M).group(1))
    out = _run("pdfinfo", "-f", "1", "-l", str(n), str(pdf))
    return [(float(w), float(h)) for w, h in re.findall(r"^Page\s+\d+ size:\s+([\d.]+) x ([\d.]+)", out, re.M)]


def image_cover(pdf: Path, sizes: list[tuple[float, float]]) -> list[float]:
    """Fraction of each page covered by its images (summed, capped at 1), from `pdfimages -list`."""
    area = [0.0] * len(sizes)
    for line in _run("pdfimages", "-list", str(pdf)).splitlines()[2:]:
        f = line.split()
        # columns counted from the end: an inline image has "[inline]" for its two object-ID columns
        if len(f) < 15 or f[2] == "smask":  # a soft mask repeats the image it belongs to
            continue
        page, w, h, xppi, yppi = int(f[0]), int(f[3]), int(f[4]), float(f[-4]), float(f[-3])
        if 1 <= page <= len(sizes) and xppi > 0 and yppi > 0:
            area[page - 1] += (w / xppi * 72) * (h / yppi * 72)
    return [min(1.0, a / (pw * ph)) for a, (pw, ph) in zip(area, sizes)]


def classify(cover: list[float], chars: list[int]) -> dict:
    """The paper's source from per-page image cover and text characters."""
    n = len(cover)
    scanned = [i for i in range(n) if cover[i] >= SCAN_COVER or chars[i] < MIN_CHARS]
    textless = [i for i in scanned if chars[i] < MIN_CHARS]
    if n == 0 or len(scanned) * 2 <= n:
        source = "text_layer"
    else:
        source = "scan_no_text" if len(textless) * 2 > len(scanned) else "scan_ocr"
    return {"source": source, "pages": n, "scanned_pages": len(scanned), "scanned_without_text": len(textless)}


def detect(pdf: Path) -> dict:
    import pdf_to_text
    sizes = page_sizes(pdf)
    text = pdf_to_text.pdf_to_pages(pdf, layout=False)
    chars = [len(re.findall(r"[A-Za-z0-9]", text[i])) if i < len(text) else 0 for i in range(len(sizes))]
    return classify(image_cover(pdf, sizes), chars)


def load() -> dict:
    return json.loads(SOURCES.read_text()) if SOURCES.exists() else {}


def save(sources: dict) -> None:
    SOURCES.write_text(json.dumps(dict(sorted(sources.items())), indent=1) + "\n")


def source_of(bibcode: str) -> str | None:
    """The recorded source, or None for a paper not yet checked."""
    return (load().get(bibcode) or {}).get("source")


def ocr_tools() -> str:
    """The OCR tools on this machine, recorded with each copy they made."""
    try:
        return f"ocrmypdf {_run('ocrmypdf', '--version').strip()}, {_run('tesseract', '--version').splitlines()[0]}"
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def text_pdf(bibcode: str) -> Path:
    """The PDF whose text layer is read: the atlas's OCR copy for a scan_ocr_local paper, else the paper's PDF."""
    return (OCR_DIR if source_of(bibcode) == "scan_ocr_local" else PDF_DIR) / f"{bibcode}.pdf"


def record(bibcode: str, pdf: Path) -> dict:
    """Detect the paper's source and add it to corpus/text_sources.json. A scan without a text layer that has an
    OCR copy in corpus/pdf_ocr/ is recorded as scan_ocr_local, with the copy's hash and the OCR tools."""
    found = detect(pdf)
    ocr = OCR_DIR / f"{bibcode}.pdf"
    if found["source"] == "scan_no_text" and ocr.exists():
        import hashlib
        found = {**found, "source": "scan_ocr_local",
                 "ocr": {"sha256": hashlib.sha256(ocr.read_bytes()).hexdigest(), "tools": ocr_tools()}}
    with _LOCK:
        sources = load()
        sources[bibcode] = found
        save(sources)
    return found


def main() -> None:
    from progress import log
    bibs = sys.argv[1:] or [p.stem for p in sorted(PDF_DIR.glob("*.pdf"))]
    for bib in bibs:
        r = record(bib, PDF_DIR / f"{bib}.pdf")
        if r["source"] != "text_layer":
            log("source", f"{bib}: {SOURCE_LABEL[r['source']]} ({r['scanned_pages']} of {r['pages']} pages scanned)")
    log("source", f"{len(bibs)} paper(s) -> {SOURCES.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
