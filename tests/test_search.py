"""Phase 2 of the search (pipeline/search.py, docs/protocol.md v9): the name rule, Q2, and merging into a year."""

import json
import unittest

import fixtures as F

import gate
import search

RULES = json.loads(search.NAME_RULES.read_text())
Q = json.loads(search.QUERIES.read_text())


def star(**kw):
    return {"id": "x", "names_seen": [], "name": "", "simbad_id": "", "aliases": []} | kw


class NameRule(unittest.TestCase):
    def test_sources_prefixes_and_spaces(self):
        n = search.q2_names(star(names_seen=["VY CMa"], simbad_id="V* VY CMa",
                                 aliases=["HD  58061", "Gaia DR3 123", "2MASS J07225830-2546030", "NAME Foo"]), RULES)
        self.assertEqual(n["names"], ["Foo", "HD 58061", "VY CMa"])  # Gaia and 2MASS left out, prefixes dropped

    def test_context_names(self):
        n = search.q2_names(star(names_seen=["S18", "W 20", "S Per", "MY Cep", "Antares", "α Ori", "η Car", "6 Cas"]), RULES)
        self.assertEqual(n["context"], ["Antares", "MY Cep", "S Per", "S18", "W 20"])
        self.assertEqual(n["names"], ["6 Cas", "α Ori", "η Car"])  # Greek letters search well

    def test_garbled_names_are_left_out_with_a_reason(self):
        n = search.q2_names(star(names_seen=["<rCMa", "sig CMa"]), RULES)
        self.assertEqual(n["names"], ["sig CMa"])
        self.assertIn("<rCMa", n["left_out"])

    def test_stopword_names_are_matched_exactly(self):
        self.assertEqual(search.name_clause(["MY Cep", "IRC +60375"], RULES),
                         'title:("IRC +60375") OR abs:("IRC +60375") OR =title:"MY Cep" OR =abs:"MY Cep"')


class Query(unittest.TestCase):
    def test_both_parts(self):
        q = search.q2_query(Q, ["VY CMa"], ["S Per"], RULES)
        self.assertIn(f"year:{Q['Q2_years']}", q)
        self.assertIn('(title:("VY CMa") OR abs:("VY CMa") OR ((title:("S Per") OR abs:("S Per")) ' + Q["Q2_class"] + "))", q)
        self.assertTrue(q.endswith(Q["Q2_topic"]))
        self.assertIn("-collection:earthscience", q)

    def test_an_empty_part_is_left_out(self):
        self.assertNotIn(Q["Q2_class"], search.q2_query(Q, ["VY CMa"], [], RULES))
        self.assertTrue(search.q2_query(Q, [], ["S Per"], RULES).count("title:(") == 1)
        self.assertIsNone(search.q2_query(Q, [], [], RULES))

    def test_template_matches_its_parts(self):
        self.assertEqual(Q["Q2"], f"{Q['Q2_filter']} (title:({{names}}) OR abs:({{names}}) OR ((title:({{context_names}}) "
                                  f"OR abs:({{context_names}})) {Q['Q2_class']})) {Q['Q2_topic']}")


class Merge(unittest.TestCase):
    def test_new_hits_are_added_and_decisions_kept(self):
        ydir = F.write_year(F.tempdir(), 2099, {"2099OLD.......A": "include"})
        before = (ydir / "screening.jsonl").read_text()
        results = json.loads((ydir / "ads_results.json").read_text())
        abstracts = {}
        docs = [{"bibcode": "2099OLD.......A", "year": "2099"},
                {"bibcode": "2099NEW.......A", "year": "2099", "title": ["New"], "abstract": "An abstract."}]
        new = search.merge_phase2(results, abstracts, docs, {"2099OLD.......A": ["s1"], "2099NEW.......A": ["s1", "s2"]})
        self.assertEqual(new, 1)
        hits = {h["bibcode"]: h for h in results["hits"]}
        self.assertEqual(hits["2099OLD.......A"]["queries"], ["Q2"])  # the fixture's hit has no queries
        self.assertNotIn("phase", hits["2099OLD.......A"])  # a phase-1 hit keeps its phase
        self.assertEqual((hits["2099NEW.......A"]["phase"], hits["2099NEW.......A"]["q2_stars"]), (2, ["s1", "s2"]))
        self.assertEqual(abstracts, {"2099NEW.......A": "An abstract."})
        self.assertNotIn("abstract", hits["2099NEW.......A"])
        self.assertEqual(results["counts"]["Q2"], 2)
        # merging twice changes nothing
        self.assertEqual(search.merge_phase2(results, abstracts, docs, {"2099OLD.......A": ["s1"], "2099NEW.......A": ["s1"]}), 0)
        self.assertEqual(len(results["hits"]), 2)
        (ydir / "ads_results.json").write_text(json.dumps(results))
        self.assertEqual((ydir / "screening.jsonl").read_text(), before)
        self.assertIn("2099NEW.......A", gate.hit_list(ydir))



class RecallLine(unittest.TestCase):
    def test_a_paper_only_q2_found_is_still_a_q1_miss(self):
        import year_summary
        line = year_summary.recall_line(2099, ["2099A", "2099B"], ["2099B"], 5, {"2099B"})
        self.assertTrue(line.startswith("1 of the 2"))
        self.assertIn("found by Q2 in phase 2", line)


if __name__ == "__main__":
    unittest.main()


class UpdatePhase1(unittest.TestCase):
    """Protocol v11: Q1 run again under a new query version merges into the year instead of overwriting it."""

    def setUp(self):
        self.root = F.tempdir()
        self.ydir = F.write_year(self.root, 2099, {"2099OLD.......A": "include"})
        r = json.loads((self.ydir / "ads_results.json").read_text())
        r["hits"].append({"bibcode": "2099QTWO......A", "title": "Q2 only", "queries": ["Q2"], "phase": 2})
        r.setdefault("counts", {})
        (self.ydir / "ads_results.json").write_text(json.dumps(r))
        (self.ydir / "query.md").write_text("# Identification, 2099\n")
        self.saved = search.YEARS, search.ads
        search.YEARS = self.root

    def tearDown(self):
        search.YEARS, search.ads = self.saved

    def test_new_hits_merge_and_old_ones_stay(self):
        before = (self.ydir / "screening.jsonl").read_text()
        search.ads = lambda q: [{"bibcode": "2099OLD.......A", "year": "2099"},
                                {"bibcode": "2099NEWQ1.....A", "year": "2099", "title": ["New"], "abstract": "OH masers."}]
        search.update_phase1(2099)
        r = json.loads((self.ydir / "ads_results.json").read_text())
        hits = {h["bibcode"]: h for h in r["hits"]}
        self.assertEqual(set(hits), {"2099OLD.......A", "2099QTWO......A", "2099NEWQ1.....A"})  # the Q2 hit stays
        self.assertEqual(hits["2099QTWO......A"]["queries"], ["Q2"])
        new = hits["2099NEWQ1.....A"]
        self.assertEqual((new["phase"], new["queries"], new["query_version"]), (1, ["Q1"], Q["version"]))
        self.assertEqual(r["updates"][-1]["new"], {"Q1": 1})
        self.assertEqual(json.loads((self.ydir / "abstracts.json").read_text())["2099NEWQ1.....A"], "OH masers.")
        self.assertIn("Phase 1 again", (self.ydir / "query.md").read_text())
        self.assertEqual((self.ydir / "screening.jsonl").read_text(), before)
        self.assertIn("2099NEWQ1.....A", gate.hit_list(self.ydir))

    def test_known_papers_are_added_with_their_source(self):
        search.ads = lambda q: [{"bibcode": "2099KNOWN.....A", "year": "2099", "title": ["Known"], "abstract": "x"}]
        search.add_known(["2099KNOWN.....A"], "prototype corpus")
        hits = {h["bibcode"]: h for h in json.loads((self.ydir / "ads_results.json").read_text())["hits"]}
        k = hits["2099KNOWN.....A"]
        self.assertEqual((k["queries"], k["phase"], k["source"]), (["known"], "known", "prototype corpus"))
        self.assertNotIn("Q1", k["queries"])  # so the recall check still counts it as a Q1 miss
