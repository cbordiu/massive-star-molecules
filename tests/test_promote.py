"""CDS lookups in promote.py: retried on network errors, and a stop rather than a wrong id (offline)."""
import unittest
from unittest import mock

import promote


class Fetch(unittest.TestCase):
    def setUp(self):
        for p in (mock.patch.object(promote, "RETRY_WAITS", (0, 0, 0)), mock.patch.object(promote.time, "sleep")):
            p.start()
            self.addCleanup(p.stop)

    def test_retried_after_a_timeout_and_a_dns_failure(self):
        ok = mock.Mock(read=mock.Mock(return_value=b"<x/>"))
        with mock.patch.object(promote.urllib.request, "urlopen",
                               side_effect=[TimeoutError("read timed out"), OSError("name resolution"), ok]) as u:
            self.assertEqual(promote.fetch("https://cds.example/", 30), b"<x/>")
        self.assertEqual(u.call_count, 3)

    def test_stops_when_cds_stays_unreachable(self):
        with mock.patch.object(promote.urllib.request, "urlopen", side_effect=OSError("name resolution")) as u:
            with self.assertRaises(SystemExit):
                promote.fetch("https://cds.example/", 30)
        self.assertEqual(u.call_count, len(promote.RETRY_WAITS) + 1)


if __name__ == "__main__":
    unittest.main()
