"""Typeset or scanned: the text source of a paper, detected from the PDF (offline, poppler)."""
import tempfile
import unittest
import zlib
from pathlib import Path

import fixtures  # noqa: F401 (puts pipeline/ on the path)
import text_source

LINE = "SiO v=1 J=2-1 emission detected towards the red supergiant"


def make_pdf(pages: list[tuple[bool, bool]]) -> bytes:
    """A letter-size PDF; each page (image covering the page?, text?)."""
    objs = {1: b"<< /Type /Catalog /Pages 2 0 R >>",
            3: b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"}
    gray = zlib.compress(b"\xff" * 64)
    objs[4] = (b"<< /Type /XObject /Subtype /Image /Width 8 /Height 8 /ColorSpace /DeviceGray "
               b"/BitsPerComponent 8 /Filter /FlateDecode /Length %d >>\nstream\n" % len(gray) + gray + b"\nendstream")
    kids = []
    for n, (image, text) in enumerate(pages):
        page, content = 5 + 2 * n, 6 + 2 * n
        ops = b"q 612 0 0 792 0 0 cm /Im0 Do Q\n" if image else b""
        if text:
            # invisible text (render mode 3), as an OCR layer is written over a scan
            ops += b"BT /F1 10 Tf 3 Tr " + b"".join(b"72 %d Td (%s) Tj " % (-14 if i else 720, LINE.encode())
                                               for i in range(5)) + b"ET\n"
        objs[content] = b"<< /Length %d >>\nstream\n" % len(ops) + ops + b"endstream"
        objs[page] = (b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents %d 0 R "
                      b"/Resources << /Font << /F1 3 0 R >> /XObject << /Im0 4 0 R >> >> >>" % content)
        kids.append(b"%d 0 R" % page)
    objs[2] = b"<< /Type /Pages /Kids [%s] /Count %d >>" % (b" ".join(kids), len(pages))
    out, offsets = bytearray(b"%PDF-1.4\n"), {}
    for k in sorted(objs):
        offsets[k] = len(out)
        out += b"%d 0 obj\n" % k + objs[k] + b"\nendobj\n"
    xref = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)
    out += b"".join(b"%010d 00000 n \n" % offsets[k] for k in sorted(objs))
    out += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objs) + 1, xref)
    return bytes(out)


class Classify(unittest.TestCase):
    def test_typeset(self):
        self.assertEqual(text_source.classify([0.0, 0.2, 0.1], [3000, 2800, 2500])["source"], "text_layer")

    def test_full_page_figures_do_not_make_a_scan(self):
        # a typeset paper with a few full-page figures (2022MNRAS.510..383A: 17 of 47 pages)
        r = text_source.classify([1.0] * 3 + [0.1] * 5, [100] * 3 + [3000] * 5)
        self.assertEqual((r["source"], r["scanned_pages"]), ("text_layer", 3))

    def test_scan_with_ocr_layer(self):
        self.assertEqual(text_source.classify([1.0] * 4, [3000, 2900, 20, 3100])["source"], "scan_ocr")

    def test_scan_without_text(self):
        r = text_source.classify([1.0] * 4, [0, 0, 0, 120])
        self.assertEqual((r["source"], r["scanned_without_text"]), ("scan_no_text", 3))

    def test_scan_in_strips_without_text(self):
        # images in line strips cover under half of each page, and no page has text (1998Ap&SS.255..293T)
        r = text_source.classify([0.45] * 6, [0] * 6)
        self.assertEqual((r["source"], r["scanned_without_text"]), ("scan_no_text", 6))

    def test_empty(self):
        self.assertEqual(text_source.classify([], [])["source"], "text_layer")


class LocalOcr(unittest.TestCase):
    """A scan without a text layer that has an OCR copy in corpus/pdf_ocr/ is read from that copy."""

    def setUp(self):
        from unittest import mock
        self.tmp = Path(tempfile.mkdtemp())
        for d in ("pdf", "pdf_ocr"):
            (self.tmp / d).mkdir()
        self.patches = [mock.patch.object(text_source, "SOURCES", self.tmp / "text_sources.json"),
                        mock.patch.object(text_source, "PDF_DIR", self.tmp / "pdf"),
                        mock.patch.object(text_source, "OCR_DIR", self.tmp / "pdf_ocr"),
                        mock.patch.object(text_source, "ocr_tools", lambda: "test"),
                        mock.patch.object(text_source, "detect", lambda pdf: text_source.classify([1.0] * 2, [0, 0]))]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()

    def test_without_copy(self):
        self.assertEqual(text_source.record("B", self.tmp / "pdf" / "B.pdf")["source"], "scan_no_text")
        self.assertEqual(text_source.text_pdf("B"), self.tmp / "pdf" / "B.pdf")

    def test_with_copy(self):
        (self.tmp / "pdf_ocr" / "B.pdf").write_bytes(b"%PDF-1.4 ocr")
        r = text_source.record("B", self.tmp / "pdf" / "B.pdf")
        self.assertEqual((r["source"], r["ocr"]["tools"], len(r["ocr"]["sha256"])), ("scan_ocr_local", "test", 64))
        self.assertEqual(text_source.text_pdf("B"), self.tmp / "pdf_ocr" / "B.pdf")


class Detect(unittest.TestCase):
    def detect(self, pages):
        with tempfile.TemporaryDirectory() as d:
            pdf = Path(d) / "x.pdf"
            pdf.write_bytes(make_pdf(pages))
            return text_source.detect(pdf)

    def test_typeset_pdf(self):
        self.assertEqual(self.detect([(False, True)] * 2)["source"], "text_layer")

    def test_scan_with_hidden_ocr_text(self):
        self.assertEqual(self.detect([(True, True)] * 3)["source"], "scan_ocr")

    def test_scan_without_text(self):
        self.assertEqual(self.detect([(True, False)] * 3),
                         {"source": "scan_no_text", "pages": 3, "scanned_pages": 3, "scanned_without_text": 3})


if __name__ == "__main__":
    unittest.main()
