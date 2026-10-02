"""PDF completeness check used before conversion and extraction (offline)."""
import tempfile
import unittest
from pathlib import Path

import fetch_corpus


class CompletePdf(unittest.TestCase):
    def check(self, data: bytes) -> bool:
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.pdf"
            p.write_bytes(data)
            return fetch_corpus.complete_pdf(p)

    def test_whole_pdf(self):
        self.assertTrue(self.check(b"%PDF-1.5\n" + b"x" * 5000 + b"\nstartxref\n123\n%%EOF\n"))

    def test_truncated_download_rejected(self):
        # 2021ApJ...914..117T: header present, cut off before the trailer
        self.assertFalse(self.check(b"%PDF-1.5\n" + b"x" * 5000))

    def test_html_page_rejected(self):
        self.assertFalse(self.check(b"<!DOCTYPE html><html>...</html>\n%%EOF"))

    def test_missing_file(self):
        self.assertFalse(fetch_corpus.complete_pdf(Path("/nonexistent/x.pdf")))


if __name__ == "__main__":
    unittest.main()
