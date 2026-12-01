"""CDS lookups in promote.py: retried on network errors, a mirror when CDS is down, and a stop rather than a
wrong id (offline)."""
import json
import unittest
from unittest import mock

import fixtures as F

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
            self.assertEqual(promote.fetch(["https://cds.example/"], "q", 30), (b"<x/>", "https://cds.example/"))
        self.assertEqual(u.call_count, 3)

    def test_mirror_answers_when_cds_is_down_and_is_tried_first_afterwards(self):
        mirrors = ["https://cds.example/", "https://mirror.example/"]
        ok = mock.Mock(read=mock.Mock(return_value=b"<x/>"))
        with mock.patch.object(promote.urllib.request, "urlopen",
                               side_effect=[TimeoutError("connect timed out"), ok, ok]) as u:
            self.assertEqual(promote.fetch(mirrors, "q", 30), (b"<x/>", "https://mirror.example/"))
            self.assertEqual(promote.fetch(mirrors, "q", 30), (b"<x/>", "https://mirror.example/"))
        self.assertEqual([c.args[0] for c in u.call_args_list],
                         ["https://cds.example/q", "https://mirror.example/q", "https://mirror.example/q"])
        promote.time.sleep.assert_not_called()

    def test_stops_when_cds_and_mirrors_stay_unreachable(self):
        mirrors = ["https://cds.example/", "https://mirror.example/"]
        with mock.patch.object(promote.urllib.request, "urlopen", side_effect=OSError("name resolution")) as u:
            with self.assertRaises(SystemExit):
                promote.fetch(mirrors, "q", 30)
        self.assertEqual(u.call_count, (len(promote.RETRY_WAITS) + 1) * len(mirrors))


class Main(unittest.TestCase):
    """A run of main() with CDS down: stars looked up on the mirror are marked for a re-check against CDS."""

    def setUp(self):
        self.root = F.tempdir()
        (self.root / "extractions").mkdir()
        (self.root / "corpus").mkdir()
        (self.root / "pipeline").mkdir()
        ext = {"bibcode": F.BIB, "year": 2099, "ok": True,
               "extraction": {"eligibility": {"decision": "include"}, "targets": ["Star A", "Star B"]}}
        (self.root / "extractions" / f"{F.BIB}.json").write_text(json.dumps(ext))
        (self.root / "pipeline" / "stars.json").write_text("[]")
        hit = {"main_id": "V* A Sta", "otype": "s*r", "jpos": "05:55:10.30 +07:24:25.4", "ra_deg": 1.0, "dec_deg": 2.0}
        cfa = "https://mirror.example/?"

        def sesame(name):
            promote.SESAME[:] = [cfa, "https://cds.unistra.fr/?"]  # CDS timed out; the mirror answered and moved first
            return {**hit, "sesame": "mirror.example"} if name == "Star A" else None

        meta = [{"bibcode": F.BIB, "title": "Test paper"}]
        for p in (mock.patch.object(promote, "ROOT", self.root),
                  mock.patch.object(promote, "STARS", self.root / "pipeline" / "stars.json"),
                  mock.patch.object(promote, "OVERRIDES", self.root / "pipeline" / "star_overrides.json"),
                  mock.patch.object(promote, "SESAME", list(promote.SESAME)),
                  mock.patch.object(promote, "sesame", side_effect=sesame),
                  mock.patch.object(promote, "aliases", return_value=["V* A Sta", "HD 1"]),
                  mock.patch.object(promote.time, "sleep"),
                  mock.patch.object(promote.fetch_corpus, "fetch_metadata", return_value=meta)):
            p.start()
            self.addCleanup(p.stop)

    def test_mirror_lookups_are_marked(self):
        promote.main()
        stars = {s["id"]: s for s in json.loads((self.root / "pipeline" / "stars.json").read_text())}
        self.assertEqual((stars["a-sta"]["resolved"], stars["a-sta"]["sesame"]), (True, "mirror.example"))
        self.assertEqual((stars["star-b"]["resolved"], stars["star-b"]["sesame"]), (False, "mirror.example"))
        papers = json.loads((self.root / "corpus" / "papers.json").read_text())
        self.assertEqual(papers[0]["target_ids"], {"Star A": "a-sta", "Star B": "star-b"})

    def test_type_override_applies_to_a_star_already_known_under_another_name(self):
        known = {"id": "a-sta", "status": "queued", "names_seen": ["Star A", "HD 1"], "found_in": [], "summary": "",
                 "distance_kpc": None, "resolved": True, "simbad_id": "V* A Sta", "name": "A Sta", "otype": "LP*",
                 "type": "Evolved massive star", "aliases": []}
        (self.root / "pipeline" / "stars.json").write_text(json.dumps([known]))
        ov = {"type": "Red supergiant", "reason": "test"}
        (self.root / "pipeline" / "star_overrides.json").write_text(json.dumps({"HD 1": ov}))
        promote.main()
        star = {s["id"]: s for s in json.loads((self.root / "pipeline" / "stars.json").read_text())}["a-sta"]
        self.assertEqual((star["type"], star["overrides"]), ("Red supergiant", {"HD 1": ov}))

    def test_drop_override_removes_the_star_and_keeps_the_paper_for_its_other_targets(self):
        known = {"id": "star-b", "status": "queued", "names_seen": ["Star B"], "found_in": [F.BIB], "summary": "",
                 "distance_kpc": None, "resolved": False, "name": "Star B", "type": "Evolved massive star", "aliases": []}
        (self.root / "pipeline" / "stars.json").write_text(json.dumps([known]))
        (self.root / "pipeline" / "star_overrides.json").write_text(json.dumps({"Star B": {"drop": True, "reason": "AGB"}}))
        promote.main()
        stars = {s["id"] for s in json.loads((self.root / "pipeline" / "stars.json").read_text())}
        self.assertEqual(stars, {"a-sta"})
        papers = json.loads((self.root / "corpus" / "papers.json").read_text())
        self.assertEqual((papers[0]["stars"], papers[0]["target_ids"]), (["a-sta"], {"Star A": "a-sta"}))

    def test_a_star_whose_papers_were_all_excluded_since_leaves_the_atlas(self):
        ghost = {"id": "hd-193576", "status": "queued", "names_seen": ["WR 139"], "found_in": ["1988PAZh...14..240L"],
                 "summary": "", "distance_kpc": None, "resolved": True, "name": "HD 193576", "type": "Wolf-Rayet star",
                 "aliases": []}
        (self.root / "pipeline" / "stars.json").write_text(json.dumps([ghost]))
        promote.main()
        stars = {s["id"]: s for s in json.loads((self.root / "pipeline" / "stars.json").read_text())}
        self.assertEqual(set(stars), {"a-sta", "star-b"})
        self.assertEqual(stars["a-sta"]["found_in"], [F.BIB])

    def test_name_override_replaces_the_simbad_main_identifier(self):
        ov = {"name": "Nebula A", "reason": "test"}
        (self.root / "pipeline" / "star_overrides.json").write_text(json.dumps({"Star A": ov}))
        promote.main()
        star = {s["id"]: s for s in json.loads((self.root / "pipeline" / "stars.json").read_text())}["a-sta"]
        self.assertEqual((star["simbad_id"], star["name"], star["ascii"]), ("V* A Sta", "Nebula A", "Nebula A"))


if __name__ == "__main__":
    unittest.main()
