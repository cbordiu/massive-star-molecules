"""From a per-paper extraction to the site data: splitting by star, searches, parameters, coverage."""

import contextlib
import io
import json
import shutil
import unittest
from unittest import mock

import fixtures as F

import build_site
import promote
import text_source
import verify


class Families(unittest.TestCase):
    """Molecular classes are not formulas: PAHs and fullerenes are large carbonaceous molecules (issue #1)."""

    def test_pah_and_fullerenes_are_large_carbonaceous(self):
        for raw in ("PAH", "PAHs", "C60", "C70", "C60+"):
            key, parent, _ = build_site.canonical(raw)
            self.assertEqual(build_site.family(parent), "Large carbonaceous molecules", raw)
        self.assertEqual(build_site.canonical("PAHs")[0], "PAH")

    def test_pah_gets_no_formula_metadata(self):
        m = build_site.metadata("PAH")
        self.assertEqual((m["mass"], m["n_atoms"], m["elements"]), (None, None, ["C", "H"]))
        self.assertTrue(m["molecular_class"])

    def test_formulas_keep_their_families(self):
        self.assertEqual(build_site.family("PN"), "P-bearing")
        self.assertEqual(build_site.family("C2H"), "C-bearing")
        self.assertEqual(build_site.metadata("C60")["n_atoms"], 60)


class StarNames(unittest.TestCase):
    """SIMBAD's Bayer abbreviations are shown as Greek letters; other names are left alone."""

    def test_bayer_letters_become_greek(self):
        for ascii_, shown in (("alf Ori", "α Ori"), ("mu. Cep", "μ Cep"), ("rho Cas", "ρ Cas"),
                              ("eta Car", "η Car"), ("zet01 Sco", "ζ¹ Sco"), ("ksi Cyg", "ξ Cyg")):
            self.assertEqual(build_site.display_name(ascii_), shown)

    def test_other_names_unchanged(self):
        for name in ("l Pup", "VY CMa", "eta", "HD 179821", "[FMR2006] 15", "alfa Ori", "pi1 Gru x"):
            self.assertEqual(build_site.display_name(name), name)


class MethodBlock(unittest.TestCase):
    """The Method page's data comes from the pipeline's own sources (protocol, queries, gate, year facts)."""

    def test_real_repository(self):
        m = build_site.method_block()
        self.assertRegex(m["protocol"]["version"], r"^\d+$")
        self.assertIn("EX-TARGET", [c["code"] for c in m["exclusion_codes"]])
        self.assertEqual(set(m["screeners"]), {"A", "B"})
        self.assertTrue(m["years"])  # method_block itself asserts that every passed paper lands in one box


class Build(unittest.TestCase):
    def setUp(self):
        root = F.tempdir()
        (root / "pipeline").mkdir()
        shutil.copy(F.ROOT / "pipeline" / "queries.json", root / "pipeline" / "queries.json")
        F.write_texts(root / "corpus" / "text")
        (root / "extractions").mkdir()
        path = root / "extractions" / f"{F.BIB}.json"
        ext = F.extraction()
        del ext["records"][1]["emission"]  # Star B CO: a record made before protocol v5
        ext["records"][2]["emission"] = "maser"  # Star B 13CO
        # a group written as words, as in 2013A&A...551A.113K: not a species, so not on the site
        ext["records"].append({**ext["records"][3], "species": "TiO rare isotopologues"})
        path.write_text(json.dumps({"bibcode": F.BIB, "year": 2099, "ok": True, "extraction": ext,
                                    "provenance": {"model": "test", "attempts": []}}))
        with mock.patch.object(verify, "TEXT_DIR", root / "corpus" / "text"):
            verify.audit_file(path)
        paper = {"bibcode": F.BIB, "title": "Test", "year": 2099, "first_author": "Doe, J.", "second_author": None,
                 "n_authors": 1, "journal": "Test", "volume": "1", "page": "1", "doi": None, "arxiv": None,
                 "stars": ["star-a", "star-b"], "target_ids": {"Star A": "star-a", "Star B": "star-b"}}
        (root / "corpus" / "papers.json").write_text(json.dumps([paper]))
        stars = [{"id": s, "name": s, "type": "Red supergiant", "status": "queued"} for s in ("star-a", "star-b")]
        sources = root / "corpus" / "text_sources.json"
        sources.write_text(json.dumps({F.BIB: {"source": "scan_ocr", "pages": 2, "scanned_pages": 2, "scanned_without_text": 0}}))
        out = root / "site" / "data" / "atlas.js"
        for name, value in (("ROOT", root), ("EXTRACTIONS", root / "extractions"), ("OUT", out), ("STARS", stars)):
            patcher = mock.patch.object(build_site, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        patcher = mock.patch.object(text_source, "SOURCES", sources)
        patcher.start()
        self.addCleanup(patcher.stop)
        with contextlib.redirect_stdout(io.StringIO()):
            build_site.main()
        s = out.read_text()
        self.atlas = json.loads(s[s.index("{"): s.rindex("}") + 1])

    def test_records_split_by_star(self):
        by = {}
        for r in self.atlas["records"]:
            by.setdefault(r["star"], []).append(r["species"])
        self.assertEqual({k: sorted(v) for k, v in by.items()}, {"star-a": ["CO", "SiO"], "star-b": ["13CO", "CO"]})

    def test_species_written_as_words_left_out_and_reported(self):
        self.assertNotIn("TiOr", self.atlas["species"])
        self.assertNotIn("TiO", self.atlas["species"])
        a = self.atlas["papers"][0]["by_star"]["star-a"]
        self.assertEqual(a["n_records"], 2)
        self.assertEqual(a["skipped_species"], ["TiO rare isotopologues"])
        self.assertEqual(sum(a["audit_summary"].values()), 2)

    def test_emission_kept_and_pre_v5_records_read_as_thermal(self):
        em = {(r["star"], r["species"]): r["emission"] for r in self.atlas["records"]}
        self.assertEqual(em[("star-b", "CO")], "thermal")
        self.assertEqual(em[("star-b", "13CO")], "maser")
        self.assertEqual(em[("star-a", "CO")], "thermal")

    def test_search_shared_by_both_stars_and_pointers_renumbered(self):
        p = self.atlas["papers"][0]
        for star in ("star-a", "star-b"):
            obs = p["by_star"][star]["observations"]
            self.assertEqual(len(obs), 1)
            self.assertEqual(obs[0]["ghz"], [[211.4, 215.2], [226.8, 230.6]])
        self.assertTrue(all(r["observations"] == [0] for r in self.atlas["records"]))

    def test_stellar_parameters_go_to_their_star_with_citation(self):
        params = {s["id"]: s["params"] for s in self.atlas["stars"]}
        self.assertEqual([(p["param"], p["cited"], p["audit"]["in_paper"]) for p in params["star-a"]],
                         [("distance", "Zhang et al. 2012", True)])
        self.assertFalse(params["star-b"][0]["audit"]["in_paper"])

    def test_scanned_paper_flagged(self):
        self.assertEqual(self.atlas["papers"][0]["text_source"], "scan_ocr")

    def test_star_with_records_is_curated(self):
        self.assertEqual({s["id"]: s["status"] for s in self.atlas["stars"]}, {"star-a": "curated", "star-b": "curated"})


class Parsing(unittest.TestCase):
    def test_coverage_ghz(self):
        c = build_site.coverage_ghz
        self.assertEqual(c("217.00..218.87 and 219.08..220.95 GHz"), [[217.0, 218.87], [219.08, 220.95]])
        self.assertEqual(c("345.8 GHz"), [[345.8, 345.8]])
        self.assertEqual(c("J=3-2 and 6-5 lines"), [])
        self.assertAlmostEqual(c("2.29–2.45 µm")[0][0], 122364.269, places=2)
        self.assertAlmostEqual(c("2.2 \U0001D707m - 2.4 \U0001D707m")[0][0], 124913.524, places=2)
        self.assertAlmostEqual(c("3.98-4.15 \U0001D707m")[0][1], 75324.738, places=2)
        self.assertAlmostEqual(c("4500 - 9000 Å")[0][0], 333102.731, places=2)
        self.assertEqual(c("G750M tilt 7795 Å"), [[384595.841, 384595.841]])  # 'G750M' is a name, not a number
        self.assertEqual(c("CO J=2-1"), [])
        self.assertEqual(c("12CO J=2-1, center 230.513 GHz, VLSR -58.74 to +140.63 km s-1"), [[230.513, 230.513]])
        self.assertEqual(c("216.20 - 235.45 GHz (four 1.875 GHz spw centred at 217.090, 219.974 GHz)"),
                         [[216.2, 235.45], [217.09, 217.09], [219.974, 219.974]])
        self.assertEqual(c("343.6-345.4, 355.5-357.3GHz"), [[343.6, 345.4], [355.5, 357.3]])
        self.assertEqual(c("1.875 GHz line spw covering CO(2-1) at 230.538 GHz"), [[230.538, 230.538]])
        self.assertAlmostEqual(c("1.8 < λ < 2.4µm")[0][1], 166551.366, places=2)
        self.assertEqual(c("CO 4-3 461.0407 GHz"), [[461.041, 461.041]])
        self.assertAlmostEqual(c("between 12 500 and 23 000 Å")[0][0], 130344.547, places=2)  # thousands with a space
        self.assertEqual(c("230 345 GHz"), [[345.0, 345.0]])  # not merged into 230345 (space-separated numbers are unrelated)
        self.assertEqual(c("0-5 GHz"), [])  # a zero end is dropped, not divided by
        self.assertEqual(c("±90 kms-1 centred on the CO J = 2 - 1 line at 230.538 GHz"), [[230.538, 230.538]])
        self.assertEqual(c("22.243 GHz to 22.227 GHz"), [[22.227, 22.243]])  # unit on both ends, joined by 'to'
        self.assertEqual(c("556.55-560.69 (LSB) and 568.54-572.68 (USB) GHz"), [[556.55, 560.69], [568.54, 572.68]])
        self.assertEqual(c("22-GHz H2O maser line"), [[22.0, 22.0]])
        self.assertEqual(c("22.2 GHz H2O maser; 16-MHz IF band"), [[22.2, 22.2]])  # a hyphenated MHz is a width
        self.assertAlmostEqual(c("H2O line at λ = 1.35 cm")[0][0], 22.207, places=2)
        self.assertEqual(c("2000-2200 cm-1"), [])  # a wavenumber, not a wavelength
        self.assertEqual(len(c("[194-313] [303-671] µm")), 2)
        self.assertEqual(c("SiO v=1, J=2-1 at 86.24335 GHz (240 MHz VESPA band)"), [[86.243, 86.243]])  # a width, not a line
        self.assertEqual(c("AlOH J = 9→8 (283,253.9 MHz)"), [[283.254, 283.254]])  # thousands written with a comma
        self.assertEqual(c("spw centres 330.65, 345.80 GHz (widths 0.94, 1.88 GHz)"), [[330.65, 330.65], [345.8, 345.8]])

    def test_lines_ghz(self):
        f = lambda t: [a for a, _ in build_site.lines_ghz(t)]
        self.assertEqual(f("CO J=2-1"), [230.544])
        self.assertEqual(f("12CO J=2-1, 3-2, 4-3"), [230.544, 345.816, 461.088])
        self.assertEqual(f("CO and 13CO J=1-0"), [110.202, 115.272])  # a transition belongs to every species before it
        self.assertEqual(f("J = (1→0) 12CO"), [115.272])  # ... or to the next one, when it comes first
        self.assertEqual(f("SiO v=1, J=2-1"), [86.848])  # 'v=1' is not a transition
        self.assertEqual(f("SO JK=22-11"), [])  # not a ΔJ = 1 line of a listed molecule
        self.assertEqual(f("velocity coverage -5 to 135 km s-1"), [])
        self.assertEqual(f("NH3 (3,3)"), [23.87])

    def test_search_coverage_says_how_it_was_read(self):
        s = build_site.search_coverage
        self.assertEqual(s("230.538 GHz", "SMA")[1], "text")
        self.assertEqual(s("CO J=2-1", "APEX")[1], "lines")
        self.assertEqual(s("", "SEST 15 m, 115 GHz")[1], "facility")
        self.assertEqual(s("K-band", "SOFI")[1], "band")
        self.assertEqual(s("tunings e, f", "ALMA Band 6")[0], [[211.0, 275.0]])
        self.assertEqual(s("Band 6", "SMA"), ([], ""))  # a band number means an ALMA band only with ALMA named

    def test_telescopes(self):
        t = build_site.telescopes
        self.assertEqual(t("IRAM 30m (A100/B100, filterbank + VESPA)"), ["IRAM 30 m"])
        self.assertEqual(t("SMA, IRAM PdBI"), ["NOEMA / PdBI", "SMA"])
        self.assertEqual(t("IRAM PdBI (+ 30m zero-spacing)"), ["IRAM 30 m", "NOEMA / PdBI"])
        self.assertEqual(t("VLT UT4 SINFONI K-band (R=4500)"), ["VLT"])
        self.assertEqual(t("VLTI/AMBER MR-K 2.3 µm"), ["VLTI"])  # VLTI is not the VLT
        self.assertEqual(t("VLBA; VLA"), ["VLBA", "VLA"])
        self.assertEqual(t("ARO SMT 1 mm (ALMA Band 6 receiver)"), ["ARO SMT / 12 m"])  # a receiver, not ALMA
        self.assertEqual(t("ALMA Band 6 (combined with ARO SMT via feathering)"), ["ALMA", "ARO SMT / 12 m"])
        self.assertEqual(t("Single-dish line profiles from QL07 (reanalysed)"), [])  # no telescope named
        self.assertEqual({n for n, _ in build_site._TELESCOPES} - set(build_site.TELESCOPE_DOMAIN), set())  # each has a domain

    def test_species_canonical(self):
        self.assertEqual(build_site.canonical("12CO")[0], "CO")
        self.assertEqual(build_site.canonical("13CO")[0], "13CO")
        self.assertEqual(build_site.canonical("c-C3H2")[0], "c-C3H2")
        self.assertEqual(build_site.canonical("o-H2O")[:3:2], ("H2O", "ortho"))
        for raw in ("TiO rare isotopologues", "TiO2 rare isotopologues", "SiO isotopologues"):
            with self.assertRaises(ValueError, msg=raw):
                build_site.canonical(raw)

    def test_star_slug(self):
        self.assertEqual(promote.slug("Cl* Stephenson    2    DFK      52"), "stephenson-2-dfk-52")
        self.assertEqual(promote.slug("V* NML Cyg"), "nml-cyg")


if __name__ == "__main__":
    unittest.main()
