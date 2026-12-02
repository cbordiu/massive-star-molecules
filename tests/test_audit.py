"""verify.py and the screening quote check: the deterministic trust model."""

import json
import unittest
from unittest import mock

import fixtures as F

import screen
import verify


class QuoteAudit(unittest.TestCase):
    def setUp(self):
        self.text_dir = F.tempdir() / "text"
        F.write_texts(self.text_dir)
        patcher = mock.patch.object(verify, "TEXT_DIR", self.text_dir)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.pages = verify.load_pages(F.BIB)

    def test_exact_on_claimed_page(self):
        self.assertEqual(verify.check_quote("We detect CO and 13CO emission", 1, self.pages)["verdict"], "exact")

    def test_exact_on_other_page_is_moved(self):
        a = verify.check_quote("We searched for SiO without detecting it.", 1, self.pages)
        self.assertEqual((a["verdict"], a["page"], a["claimed_page"]), ("exact_moved", 2, 1))

    def test_near_verbatim_is_fuzzy(self):
        self.assertEqual(verify.check_quote("We detect CO and 13CO emision towards Star A and Star B", 1,
                                            self.pages)["verdict"], "fuzzy")

    def test_invented_quote_not_found(self):
        self.assertEqual(verify.check_quote("An entirely invented sentence about HCN in Star C.", 1,
                                            self.pages)["verdict"], "not_found")

    def test_too_short_quote_rejected(self):
        self.assertEqual(verify.check_quote("13 CO", 1, self.pages)["verdict"], "not_found")

    def test_normalization(self):
        self.assertEqual(verify.normalize("2.1 × 10−3  molec-\nular “CO”"), '2.1 x 10-3 molecular "co"')

    def test_value_tokens(self):
        self.assertEqual(verify.value_tokens("3.4e14"), ["3.4"])
        self.assertEqual(verify.value_tokens("1e18"), ["1018"])
        self.assertEqual(verify.value_tokens("0.74e14 - 2.75e14"), ["0.74", "2.75"])

    def test_power_of_ten_with_a_space(self):
        """Markdown prints the superscript of 10^13 after a space; '10 130' is not 10^13."""
        self.assertTrue(verify.in_text("1013", "a(tio) < 10 13 cm\" 2"))
        self.assertTrue(verify.in_text("10-6", "10 -6 , roughly 30 times lower"))
        self.assertFalse(verify.in_text("1013", "between 10 130 and 200"))
        self.assertFalse(verify.in_text("1013", "~10\" 4 mq yr"))

    def test_numbers_as_text_layers_print_them(self):
        """Decimal points and exponent signs that fonts extract as other characters; nothing that changes a digit."""
        n = lambda s: verify.normalize(s)
        self.assertTrue(verify.in_text("2.7", n("the estimated co-h2 abundance is 2:7 � 10 �4")))
        self.assertTrue(verify.in_text("10-4", n("the estimated co-h2 abundance is 2:7 � 10 �4")))
        self.assertTrue(verify.in_text("10-4", n('~10" 4 Mq yr -1')))
        self.assertTrue(verify.in_text("1014", n("| HCO+ | 1.0 (14) | Y |")))
        self.assertTrue(verify.in_text("1000", n("a total mass of ∼ 1, 000 M⊙")))
        self.assertTrue(verify.in_text("1017", n("density was found to be 1016−17 cm−2")))
        self.assertTrue(verify.in_text("1019.2", n("NCO = 1021.5 - 1019.2mol/cm-2")))
        self.assertEqual(verify.value_tokens("1e19.2 - 1e21.5"), ["1019.2", "1021.5"])
        self.assertFalse(verify.in_text("2.7", n("2:8 x 10-4")))  # another digit is another number
        self.assertFalse(verify.in_text("1014", n("1.0 (15)")))
        self.assertFalse(verify.in_text("10-4", n("10�5")))

    def test_a_table_cell_is_checked_by_its_row(self):
        lines = {12: [verify.normalize(l) for l in (
            "| Star | RA | Dec | I(SiO) |", "| FMR2006 12 | 18:38:03.30 | -06:52:45.1 | 0.497 |",
            "| FMR2006 18 | 18:38:05.1 | -06:52:40 | 0.499 |", "0.13", "the 0.13 K line of OH")]}
        cell = lambda q, names, page=12: verify.check_cell(q, page, lines, names)["verdict"]
        self.assertEqual(cell("0.497", ["FMR2006 12", "SiO"]), "cell")
        self.assertEqual(cell("0.499", ["FMR2006 12", "SiO"]), "cell_unattributed")  # the row of another star
        self.assertEqual(cell("0.13", ["RW Cep", "OH"]), "cell_unattributed")  # a cell alone on its line
        self.assertEqual(cell("0.497", ["FMR2006 12", "SiO"], page=13), "not_found")  # not on the claimed page
        self.assertEqual(cell("0.49", ["FMR2006 12", "SiO"]), "not_found")  # part of a cell is not a cell


class ExtractionAudit(unittest.TestCase):
    def setUp(self):
        tmp = F.tempdir()
        F.write_texts(tmp / "text")
        for target, value in ((verify, tmp / "text"),):
            patcher = mock.patch.object(target, "TEXT_DIR", value)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.path = tmp / f"{F.BIB}.json"
        self.path.write_text(json.dumps({"bibcode": F.BIB, "ok": True, "extraction": F.extraction()}))

    def audited(self, ext=None):
        if ext is not None:
            self.path.write_text(json.dumps({"bibcode": F.BIB, "ok": True, "extraction": ext}))
        verify.audit_file(self.path)
        return json.loads(self.path.read_text())["extraction"]

    def test_every_quote_of_the_fixture_verifies(self):
        e = self.audited()
        self.assertEqual(e["eligibility"]["audit"]["verdict"], "exact")
        self.assertTrue(all(o["audit"]["verdict"] == "exact" for o in e["observations"]))
        for r in e["records"]:
            self.assertIn(r["audit"]["quote"]["verdict"], ("exact", "exact_moved"))
            for v in r["audit"]["values"]:
                self.assertTrue(v["in_quote"], v)

    def test_range_needs_min_in_evidence_and_max_in_evidence_max(self):
        ext = F.extraction()
        ext["records"][0]["quantities"][0]["value"] = "2.1e17 - 9.9e17"  # wrong maximum
        v = self.audited(ext)["records"][0]["audit"]["values"][0]
        self.assertFalse(v["in_quote"])
        self.assertEqual(v["quote_max"]["verdict"], "exact")

    def test_stellar_parameter_number_check(self):
        params = {p["value"]: p["audit"]["in_paper"] for p in self.audited()["stellar_parameters"]}
        self.assertEqual(params, {"1.6": True, "98765": False})

    def test_thousands_separators_in_the_paper(self):
        ext = F.extraction()
        ext["stellar_parameters"] += [{**ext["stellar_parameters"][0], "param": "shell_size", "value": "50000"},
                                      {**ext["stellar_parameters"][0], "param": "teff", "value": "6,400"}]
        self.assertTrue(all(p["audit"]["in_paper"] for p in self.audited(ext)["stellar_parameters"][2:]))

    def test_wrong_number_in_a_good_quote_is_flagged(self):
        ext = F.extraction()
        ext["records"][0]["quantities"][1]["value"] = "5.7"
        self.assertFalse(self.audited(ext)["records"][0]["audit"]["values"][1]["in_quote"])


class FigureText(unittest.TestCase):
    def test_labels_inside_figures_are_appended_once_and_axis_ticks_dropped(self):
        import pdf_to_md
        md = "\n=== PAGE 1 ===\nSome prose about CO.\n<!-- image -->\n"
        page = "Some prose about CO.\nNaCl,v = 1\nAlOH\n-5\n0.25\nJy/beam\nRA (arcsec)\n"
        with mock.patch("pdf_to_text.pdf_to_pages", return_value=[page]):
            out = pdf_to_md.add_figure_text(md, None)
            self.assertEqual(pdf_to_md.add_figure_text(out, None), out)
        extra = out.split(pdf_to_md.FIGURE_MARK)[1].split()
        self.assertIn("NaCl,v", extra)
        self.assertIn("AlOH", extra)
        self.assertNotIn("-5", extra)
        self.assertNotIn("Jy/beam", extra)
        self.assertEqual(out.count("Some prose about CO."), 1)


class Glyphs(unittest.TestCase):
    def test_docling_code_points_decoded(self):
        import pdf_to_md
        self.assertEqual(pdf_to_md.fix_glyphs("| u1D447CO u1D441CO | 𝐾u1D460 | menu1D4"), "| 𝑇CO 𝑁CO | 𝐾𝑠 | menu1D4")


class ScreeningQuote(unittest.TestCase):
    hit = {"title": "CO in <SUP>12</SUP>CO-rich shells",
           "abstract": "We report <SUP>12</SUP>CO and <SUP>13</SUP>CO emission from the shell of a red supergiant."}

    def test_ads_markup_ignored(self):
        self.assertEqual(screen.quote_check("We report 12CO and 13CO emission from the shell", self.hit), "exact")

    def test_scattered_letters_are_not_a_match(self):
        self.assertEqual(screen.quote_check("an invented sentence not in the abstract", self.hit), "not_found")


if __name__ == "__main__":
    unittest.main()
