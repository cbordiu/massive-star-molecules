"""Stellar class from the papers (pipeline/classify.py, issue #4): spectral-type parser and precedence."""

import unittest

import fixtures  # noqa: F401  (puts pipeline/ on the path)

import classify


class SpectralType(unittest.TestCase):
    def test_spellings_in_the_extractions(self):
        cases = {
            "F8-G2 Ia0": "Yellow hypergiant", "YHG": "Yellow hypergiant", "G6 I": "Yellow supergiant",
            "A3 Ia": "Blue supergiant", "M3-4.5 I": "Red supergiant", "K2 Ia": "Red supergiant",
            "M2 Iab": "Red supergiant", "B1.5 Ia+": "Blue supergiant", "luminous blue variable (LBV)": "LBV",
            "post-RSG": "Post-red supergiant", "WN8h": "Wolf-Rayet star", "B[e]SG": "B[e] supergiant",
            "LBV (blue supergiant)": "LBV", "LBV in S Dor cycle?": "LBV candidate",
        }
        for value, cls in cases.items():
            self.assertEqual(classify.class_from_sptype(value), cls, value)

    def test_no_luminosity_class_implies_no_class(self):
        for value in ("M5", "F3-5", "G0 (±2 subtypes)", "L-type supergiant", "", "B5 II"):  # B5 II: a bright giant
            self.assertIsNone(classify.class_from_sptype(value), value)

    def test_subtype_zero_is_not_luminosity_class_zero(self):
        self.assertEqual(classify.parse_sptype("G0 (±2 subtypes)"), {"temp": "G", "lum": None, "word": None})

    def test_temperature_class_without_luminosity_class(self):
        self.assertEqual(classify.parse_sptype("M5")["temp"], "M")
        self.assertEqual(classify.parse_sptype("F3-5")["temp"], "F")


class Precedence(unittest.TestCase):
    star = {"names_seen": ["Star X"], "type": "Blue supergiant", "otype": "s*b"}

    def test_paper_override_first(self):
        cls, src = classify.star_class(self.star, {"Star X": {"type": "LBV", "reason": "the paper says so"}},
                                       [{"value": "M2 Ia", "bibcode": "B"}])
        self.assertEqual((cls, src["from"]), ("LBV", "paper"))

    def test_spectral_type_before_simbad(self):
        cls, src = classify.star_class(self.star, {}, [{"value": "M5", "bibcode": "A"}, {"value": "M2 Ia", "bibcode": "B"}])
        self.assertEqual((cls, src["from"], src["bibcode"]), ("Red supergiant", "spectral_type", "B"))

    def test_simbad_then_generic(self):
        self.assertEqual(classify.star_class(self.star, {}, [])[0], "Blue supergiant")
        self.assertEqual(classify.star_class({"names_seen": [], "type": classify.GENERIC}, {}, [{"value": "M5"}]),
                         (classify.GENERIC, {"from": "none"}))


if __name__ == "__main__":
    unittest.main()


class Caveat(unittest.TestCase):
    def test_a_caveat_override_takes_the_star_out_of_class_statistics(self):
        ov = {"V838 Mon": {"type": "Luminous red nova remnant", "caveat": "Probably a merger remnant.",
                           "class_statistics": False, "reason": "r"}}
        self.assertEqual(classify.caveat({"names_seen": ["V838 Mon"]}, ov),
                         {"text": "Probably a merger remnant.", "name": "V838 Mon", "class_statistics": False})

    def test_no_caveat_without_the_override(self):
        self.assertEqual(classify.caveat({"names_seen": ["VY CMa"]}, {"VY CMa": {"type": "Red supergiant"}}), {})


class Multiplicity(unittest.TestCase):
    """The state each paper claims for a star's multiplicity (site glyphs), from the cited free text."""

    def test_entries_in_the_extractions(self):
        cases = {
            "no companion detected within 50 mas": "none_found",
            "no confirmed binary companion": "none_found",
            "earlier binarity claims never confirmed; no evidence of embedded companion": "none_found",
            "binary nature inconclusive; no evidence of binarity found": "none_found",
            "suggested binary (not confirmed)": "suspected",
            "possible Wolf-Rayet companion postulated": "suspected",
            "multiple-star interaction hypothesised": "suspected",
            "proposed companion MWC349B (B0 III) 2.4\" west; radial velocities argue against a bound system": "suspected",
            "B3V companion at projected separation ~225-250 au; triple system with a merged inner binary": "multiple",
            "binary with a hot B3V companion (possibly a triple progenitor)": "binary",
            "binary, e = 0.9, 5.54-year period, 1.54 AU at periastron": "binary",
            "companion at 0.3 mas (~0.63 au), 3.7 mag fainter": "binary",
            "binary": "binary",
            "": None,
            # phrases from the consistency audit of 2026-11-30
            "single (free of the effects of binarity)": "none_found",
            "no visible companion": "none_found",
            "no indications for a companion": "none_found",
            "not known to be a binary": "none_found",
            "probably single star (IUE shows no B companion; white dwarf not excluded)": "none_found",
            "only marginal evidence of a binary system": "suspected",
            "WN5+B1II": "binary",
            "single-lined spectroscopic binary": "binary",
        }
        for value, state in cases.items():
            self.assertEqual(classify.multiplicity_status({"value": value}, {}, {}), state, value)

    def test_note_counts(self):
        e = {"value": "A3 Ia + O9.5 II components, separated by about 1.5\"", "note": "not known whether the pair is bound"}
        self.assertEqual(classify.multiplicity_status(e, {}, {}), "suspected")

    def test_override_wins(self):
        e = {"value": "binary", "bibcode": "2099Test....1....1D"}
        ov = {"Star A": {"multiplicity": {"2099Test....1....1D": "suspected"}, "reason": "test"}}
        self.assertEqual(classify.multiplicity_status(e, {"names_seen": ["Star A"]}, ov), "suspected")

    def test_key_number(self):
        k = classify.multiplicity_key_number
        self.assertEqual(k("binary, e = 0.9, 5.54-year period, 1.54 AU at periastron"), "P ≈ 5.54 yr")
        self.assertEqual(k("confirmed binary, separation ~1.7 AU, period ~107 d"), "P ≈ 107 d")
        self.assertEqual(k("binary, separation 51 AU"), "sep. ≈ 51 AU")
        self.assertEqual(k("A3 Ia + O9.5 II components, separated by about 1.5\""), "sep. ≈ 1.5 arcsec")
        self.assertIsNone(k("binary"))
