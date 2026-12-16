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
        self.assertEqual(build_site.family("YO"), "Metal-bearing")  # yttrium monoxide (V838 Mon)
        self.assertEqual(build_site.metadata("C60")["n_atoms"], 60)


class StarNames(unittest.TestCase):
    """SIMBAD's Bayer abbreviations are shown as Greek letters; other names are left alone."""

    def test_bayer_letters_become_greek(self):
        for ascii_, shown in (("alf Ori", "α Ori"), ("mu. Cep", "μ Cep"), ("rho Cas", "ρ Cas"),
                              ("eta Car", "η Car"), ("zet01 Sco", "ζ¹ Sco"), ("ksi Cyg", "ξ Cyg"),
                              ("omi01 CMa", "ο¹ CMa"), ("sig CMa", "σ CMa")):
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
        root = self.root = F.tempdir()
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
        year = root / "corpus" / "years" / "2099"
        year.mkdir(parents=True)
        (year / "ads_results.json").write_text(json.dumps({"hits": [
            {"bibcode": F.BIB, "queries": ["known"], "source": "a hand-made list", "added": "2099-01-02T00:00:00+00:00"},
            {"bibcode": "2099Other", "queries": ["Q1", "known"]}, {"bibcode": "2099Old"}]}))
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

    def test_paper_neither_query_returned_is_flagged(self):
        self.assertEqual(self.atlas["papers"][0]["outside_search"], {"source": "a hand-made list", "added": "2099-01-02"})
        with mock.patch.object(build_site, "ROOT", self.root):
            self.assertEqual(list(build_site.outside_search()), [F.BIB])  # a paper a query also returned is not flagged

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
        self.assertAlmostEqual(c("2000-2200 cm-1")[0][0], 59958.492, places=2)  # a wavenumber, not a wavelength
        self.assertEqual(len(c("[194-313] [303-671] µm")), 2)
        self.assertEqual(c("SiO v=1, J=2-1 at 86.24335 GHz (240 MHz VESPA band)"), [[86.243, 86.243]])  # a width, not a line
        self.assertEqual(c("AlOH J = 9→8 (283,253.9 MHz)"), [[283.254, 283.254]])  # thousands written with a comma
        self.assertEqual(c("spw centres 330.65, 345.80 GHz (widths 0.94, 1.88 GHz)"), [[330.65, 330.65], [345.8, 345.8]])
        # widths and quantum numbers read as frequencies (consistency check of 2026-11-30)
        self.assertEqual(c("HCN(1-0) at 88.6316 GHz (2 GHz total bandwidth)"), [[88.632, 88.632]])
        self.assertEqual(c("two 1.875 GHz windows centered at 230.481 GHz (CO 2-1) and 220.4 GHz"),
                         [[230.481, 230.481], [220.4, 220.4]])
        self.assertEqual(c("centered at 231.9 GHz with a bandwidth of 1.875 GHz"), [[231.9, 231.9]])
        self.assertEqual(c("85-95 GHz (SiO v=1 J=2-1, 86.243442 GHz)"), [[85.0, 95.0], [86.243, 86.243]])
        self.assertEqual(c("42.1-44.1 GHz (SiO v=1, 2 J=1-0, 43.122080 and 42.820587 GHz)"),
                         [[42.1, 44.1], [43.122, 43.122], [42.821, 42.821]])
        self.assertEqual(c("12C16O(J = 12-11, 1.38 THz, 216.9µm)"), [[1380.0, 1380.0], [1382.169, 1382.169]])
        # patterns from the Gemini consistency audit of 2026-11-30 (docs/consistency-audit-2026-11-30)
        self.assertEqual(c("1612-MHz OH"), [[1.612, 1.612]])
        self.assertAlmostEqual(c("7600 to 8700 Â")[0][0], 344589.032, places=2)  # ångström written Â, ˚A or A
        self.assertAlmostEqual(c("1150 to 2350˚A")[0][1], 2606890.939, places=2)
        self.assertAlmostEqual(c("1350-1450 A")[0][0], 2067534.193, places=2)
        self.assertAlmostEqual(c("9200 to 24,500 A")[0][0], 122364.269, places=2)  # thousands with a comma
        self.assertAlmostEqual(c("3060-10,430 Å")[0][0], 287432.846, places=2)
        self.assertEqual(len(c("6180 A to 6250 A")), 1)
        self.assertEqual(c("Structure A at 4 K"), [])  # a capital A after a small number is not a unit
        self.assertAlmostEqual(c("λλ4270-6700")[0][1], 702090.065, places=2)  # λ notation, in ångström
        self.assertEqual(len(c("λ9200 to λ9460")), 1)
        self.assertEqual(len(c("H2 v=1-0 S(1) λ21218 (and [Fe ii] λ16435)")), 2)
        self.assertAlmostEqual(c("1970-2200 cm-1")[0][0], 59059.114, places=2)  # a wavenumber, in cm-1
        self.assertEqual(c("4010-5220Å (blue), 6460-83 15Å (red)")[1:], [])  # 15 Å is an OCR split, not X-rays
        self.assertEqual(c("4 MHz centred on 22.235 079 GHz"), [[22.235, 22.235]])  # digits grouped by a thin space
        self.assertEqual(c("1.665/7 GHz"), [[1.665, 1.665], [1.667, 1.667]])  # '1.665/7' is 1.665 and 1.667
        self.assertEqual(c("22,235 GHz"), [[22.235, 22.235]])  # a decimal comma before GHz
        self.assertEqual(c("H2O 616 → 523, 22.23507985 GHz"), [[22.235, 22.235]])  # H2O quantum numbers
        self.assertEqual(c("21.3-23.3 GHz (H2O 616-523, 22.235080 GHz)"), [[21.3, 23.3], [22.235, 22.235]])
        self.assertEqual(c("2 GHz band centered at 214.8 GHz (28SiO v=1 215.5959 GHz)"), [[214.8, 214.8], [215.596, 215.596]])
        self.assertEqual(c("12CO(2-1) in USB (2 GHz per sideband)"), [])
        self.assertEqual(c("SPW centres 214.800, 217.105 GHz (1.875 GHz each)"), [[214.8, 214.8], [217.105, 217.105]])
        self.assertEqual(c("LO 564.56 GHz (DSB, WBS 2.4-4 GHz)"), [[564.56, 564.56]])  # an IF range, not the sky
        self.assertEqual(c("3 mm atmospheric window"), [[72.0, 116.0]])  # a window name, not one frequency
        self.assertEqual(c("1.3 mm"), [[230.61, 230.61]])
        self.assertEqual(c("1, 2 and 3mm (75270GHz)"), [[200.0, 300.0], [125.0, 180.0], [72.0, 116.0]])  # OCR-merged 75–270
        self.assertEqual(c("∼ 0.1µm centered on Brα"), [])  # a width in µm, not a UV wavelength
        self.assertEqual(c("47706825 Å with an inter-chip gap"), [])  # an OCR-merged range, not 4.8 mm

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
        self.assertEqual(f("NH3 (J,K)=(1,1) and (2,2) inversion lines"), [23.694, 23.723])
        self.assertEqual(f("H2O maser line"), [22.235])  # the 22 GHz line, when no other is named
        self.assertEqual(f("NH3 aR(0,0) and aQ(2,2) (VY CMa)"), [])  # infrared rovibrational lines, not inversion lines

    def test_radius_in_r_sun_and_age_in_years(self):
        f = lambda param, unit, n: build_site.plot_numeric({"param": param, "unit": unit, "numeric": n})
        self.assertEqual(f("radius", "cm", 9.8e13), 1408.7)
        self.assertEqual(f("radius", "cm", 1738), 1738)  # converted by the extractor already
        self.assertEqual(f("radius", "AU", 8), 1720.3)
        self.assertIsNone(f("radius", "mas (stellar diameter)", 18.7))  # angular: no radius without a distance
        self.assertEqual(f("radius", "10^3 R_sun", 2260), 2260)
        self.assertEqual(f("age", "Myr", 5), 5e6)
        self.assertEqual(f("age", "Myr", 200000), 200000)  # 0.2 Myr written in years
        self.assertEqual(f("age", "log yr", 7.0), 10_000_000)
        self.assertEqual(f("age", "yr", 570), 570)
        self.assertEqual(f("teff", "K", 3500), 3500)  # kinds with a unit in the contract are left alone

    def test_two_wavelengths_joined_by_and_bound_a_range(self):
        f = build_site.coverage_ghz
        self.assertEqual(f("7.5 and 13.5 µm"), [[22206.849, 39972.328]])
        self.assertEqual(f("2.28µm and 2.31µm"), [[129780.285, 131487.92]])
        self.assertEqual(f("12 500 and 23 000 Å"), [[130344.547, 239833.966]])
        self.assertEqual(f("between 1167 cm-1 and 1235 cm-1 (8.1 µm and 8.6 µm), five intervals"),
                         [[34985.78, 37024.369], [34859.588, 37011.415]])
        self.assertEqual(f("4770-6825 Å with an inter-chip gap between 5785 Å and 5820 Å"), [[439256.349, 628495.719]])
        # but two lines, bands or centres stay two points
        self.assertEqual(len(f("1665 and 1667 MHz")), 2)
        self.assertEqual(len(f("SiO(5-4) and CS(5-4) at 217.104980 and 244.935644 GHz")), 2)
        self.assertEqual(len(f("H2O 1.4 and 1.9 µm bands")), 2)
        self.assertEqual(len(f("centred on 2.312 µm and 2.36µm")), 2)
        self.assertEqual(len(f("0.9, 1.1, 1.4 and 1.9 µm features")), 4)

    def test_letter_band_lists(self):
        b = build_site.letter_bands_ghz
        self.assertEqual(len(b("H and K windows")), 2)
        self.assertEqual(len(b("I, J, H, and K infrared bands")), 4)
        self.assertEqual(len(b("J, H and K band")), 3)
        self.assertEqual(len(b("K-band")), 1)

    def test_search_coverage_says_how_it_was_read(self):
        s = build_site.search_coverage
        self.assertEqual(s("230.538 GHz", "SMA")[1], "text")
        self.assertEqual(s("CO J=2-1", "APEX")[1], "lines")
        self.assertEqual(s("", "SEST 15 m, 115 GHz")[1], "facility")
        self.assertEqual(s("K-band", "SOFI")[1], "band")
        self.assertEqual(s("tunings e, f", "ALMA Band 6")[0], [[211.0, 275.0]])
        self.assertEqual(s("Band 6", "SMA"), ([], ""))  # a band number means an ALMA band only with ALMA named

    def test_same_label_gets_a_letter(self):
        ps = [{"bibcode": b, "label": l} for b, l in (("2013A&A...2", "K et al. 2013"), ("2013A&A...1", "K et al. 2013"), ("2014X", "K 2014"))]
        build_site.disambiguate_labels(ps)
        self.assertEqual([p["label"] for p in ps], ["K et al. 2013b", "K et al. 2013a", "K 2014"])

    def test_telescopes(self):
        t = build_site.telescopes
        self.assertEqual(t("IRAM 30m (A100/B100, filterbank + VESPA)"), ["IRAM 30 m"])
        self.assertEqual(t("SMA, IRAM PdBI"), ["NOEMA / PdBI", "SMA"])
        self.assertEqual(t("IRAM PdBI (+ 30m zero-spacing)"), ["IRAM 30 m", "NOEMA / PdBI"])
        self.assertEqual(t("VLT UT4 SINFONI K-band (R=4500)"), ["VLT"])
        self.assertEqual(t("VLTI/AMBER MR-K 2.3 µm"), ["VLTI"])  # VLTI is not the VLT
        self.assertEqual(t("VLBA; VLA"), ["VLBA", "VLA"])
        self.assertEqual(t("KPNO 2.1m Phoenix echelle spectrograph"), [])  # Phoenix at Kitt Peak, before Gemini
        self.assertEqual(t("Gemini South Phoenix (K band)"), ["Gemini"])
        self.assertEqual(t("ARO SMT 1 mm (ALMA Band 6 receiver)"), ["ARO SMT"])  # a receiver, not ALMA
        self.assertEqual(t("ALMA Band 6 (combined with ARO SMT via feathering)"), ["ALMA", "ARO SMT"])
        # the 10 m SMT on Mt Graham and the 12 m on Kitt Peak are two telescopes
        self.assertEqual(t("ARO 12 m, ARO SMT"), ["ARO SMT", "Kitt Peak 12 m"])
        self.assertEqual(t("NRAO 12m Kitt Peak, CO J=1-0 OTF map"), ["Kitt Peak 12 m"])
        self.assertEqual(t("ARO 10 m SMT, 1 mm ALMA Band 6 sideband-separating receiver"), ["ARO SMT"])
        self.assertEqual(t("ARO"), ["ARO (SMT or 12 m)"])
        for f in ("ARO SMT (1 mm, ALMA Band 6 mixer)", "ARO SMT 1 mm (ALMA Band 6 SBS)", "ARO SMT 1 mm (ALMA-type Band 6 receiver)",
                  "ARO SMT 10 m, 1 mm (ALMA Band 6 sideband-separating receiver)"):
            self.assertEqual(t(f), ["ARO SMT"], f)  # an ALMA receiver on the SMT
        self.assertEqual(t("Single-dish line profiles from QL07 (reanalysed)"), [])  # no telescope named
        self.assertEqual({n for n, _ in build_site._TELESCOPES} - set(build_site.TELESCOPE_DOMAIN), set())  # each has a domain

    def test_species_canonical(self):
        self.assertEqual(build_site.canonical("12CO")[0], "CO")
        self.assertEqual(build_site.canonical("13CO")[0], "13CO")
        self.assertEqual(build_site.canonical("c-C3H2")[0], "c-C3H2")
        self.assertEqual(build_site.canonical("o-H2O")[:3:2], ("H2O", "ortho"))
        self.assertEqual(build_site.canonical("NNH+")[:2], ("N2H+", "N2H+"))  # diazenylium written as NNH+
        self.assertEqual(build_site.canonical("H2(18)O")[:2], ("H218O", "H2O"))  # a mass number in parentheses
        self.assertEqual(build_site.canonical("SO17O")[:2], ("SO17O", "SO2"))  # parent SO2, not 'SOO'
        self.assertEqual(build_site.canonical("HDO")[:2], ("HDO", "H2O"))  # deuterated water is an isotopologue
        self.assertEqual(build_site.canonical("NNO")[:2], ("N2O", "N2O"))  # one key per molecule
        for raw in ("TiO rare isotopologues", "TiO2 rare isotopologues", "SiO isotopologues"):
            with self.assertRaises(ValueError, msg=raw):
                build_site.canonical(raw)

    def test_star_slug(self):
        self.assertEqual(promote.slug("Cl* Stephenson    2    DFK      52"), "stephenson-2-dfk-52")
        self.assertEqual(promote.slug("V* NML Cyg"), "nml-cyg")


if __name__ == "__main__":
    unittest.main()
