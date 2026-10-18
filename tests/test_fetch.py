"""PDF completeness check and download fallbacks, used before conversion and extraction (offline)."""
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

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


PDF = b"%PDF-1.5\n" + b"x" * 5000 + b"\n%%EOF\n"
HTML = b"<!DOCTYPE html><html>...</html>"


class Download(unittest.TestCase):
    """download() with a fake curl: each URL either fails (an int exit code) or writes the given bytes."""

    def run_download(self, paper: dict, responses: dict) -> tuple[list[str], Path]:
        tried = []

        def fake_curl(cmd, **kwargs):
            url, dest = cmd[-1], Path(cmd[cmd.index("-o") + 1])
            tried.append(url)
            response = responses[url]
            if isinstance(response, int):
                dest.write_bytes(b"<html>redirect</html>")  # curl can leave a partial file behind
                return subprocess.CompletedProcess(cmd, response)
            dest.write_bytes(response)
            return subprocess.CompletedProcess(cmd, 0)

        d = Path(tempfile.mkdtemp())
        (d / "pdf").mkdir()
        with mock.patch.object(fetch_corpus, "CORPUS", d), \
                mock.patch.object(fetch_corpus.subprocess, "run", side_effect=fake_curl), \
                mock.patch.object(fetch_corpus.time, "sleep"), \
                mock.patch.object(fetch_corpus, "log"):
            fetch_corpus.download(paper)
        return tried, d / "pdf" / f"{paper['bibcode']}.pdf"

    GATEWAY = "https://ui.adsabs.harvard.edu/link_gateway/1995ApJ...448..416M"
    OLD = {"bibcode": "1995ApJ...448..416M", "arxiv": None}

    def test_redirect_loop_falls_back_to_scan(self):
        # 1995ApJ...448..416M: PUB_PDF loops (curl exit 47); the ADS scan works
        tried, dest = self.run_download(self.OLD, {f"{self.GATEWAY}/PUB_PDF": 47, f"{self.GATEWAY}/ADS_PDF": PDF})
        self.assertEqual(tried, [f"{self.GATEWAY}/PUB_PDF", f"{self.GATEWAY}/ADS_PDF"])
        self.assertTrue(fetch_corpus.complete_pdf(dest))

    def test_html_page_falls_back_to_scan(self):
        tried, dest = self.run_download(self.OLD, {f"{self.GATEWAY}/PUB_PDF": HTML, f"{self.GATEWAY}/ADS_PDF": PDF})
        self.assertEqual(len(tried), 2)
        self.assertTrue(fetch_corpus.complete_pdf(dest))

    def test_publisher_pdf_first(self):
        tried, dest = self.run_download(self.OLD, {f"{self.GATEWAY}/PUB_PDF": PDF})
        self.assertEqual(tried, [f"{self.GATEWAY}/PUB_PDF"])
        self.assertTrue(fetch_corpus.complete_pdf(dest))

    def test_all_sources_fail_without_raising(self):
        tried, dest = self.run_download(self.OLD, {f"{self.GATEWAY}/PUB_PDF": 47, f"{self.GATEWAY}/ADS_PDF": 22})
        self.assertEqual(len(tried), 2)
        self.assertFalse(dest.exists())  # no partial file left for a later run to trust

    def test_arxiv_only_when_there_is_one(self):
        paper = {"bibcode": "2021ApJ...914..117T", "arxiv": "2104.00001"}
        tried, dest = self.run_download(paper, {"https://arxiv.org/pdf/2104.00001": PDF})
        self.assertEqual(tried, ["https://arxiv.org/pdf/2104.00001"])
        self.assertTrue(dest.exists())


if __name__ == "__main__":
    unittest.main()
