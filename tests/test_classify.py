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
        for value in ("M5", "F3-5", "G0 (±2 subtypes)", "L-type supergiant", ""):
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
