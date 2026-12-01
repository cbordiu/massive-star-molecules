"""amend.py: integration changes keep what the extractor said and are logged (offline)."""
import json
import sys
import unittest
from unittest import mock

import jsonschema

import fixtures as F

import amend

QTY = {"kind": "abundance", "value": "5.1e-7", "error": "", "limit": "upper", "unit": "relative to H2",
       "method": "assumed Tex 20 K", "evidence": {"page": 2, "location": "Table 1", "quote": "<5.1 10-7"}}


def record() -> dict:
    return {"target": "Star A", "species": "CO", "status": "detected", "quantities": [],
            "evidence": {"page": 1, "location": "Sect. 2", "quote": "We detect CO"}}


class Amend(unittest.TestCase):
    def test_field_keeps_the_extractors_value_through_two_amendments(self):
        rec = record()
        amend.amend_field(rec, "species", "13CO", "me", "scan shows 13CO")
        amend.amend_field(rec, "species", "C18O", "me", "second look")
        self.assertEqual(rec["species"], "C18O")
        self.assertEqual(rec["amended_fields"]["species"], {"original": "CO", "by": "me", "reason": "second look"})

    def test_only_species_and_status_and_only_values_the_contract_allows(self):
        for field, value in (("target", "Star B"), ("status", "seen"), ("species", "CO")):
            with self.assertRaises((ValueError, jsonschema.ValidationError)):
                amend.amend_field(record(), field, value, "me", "r")

    def test_added_quantity_is_checked_against_the_contract_and_marked(self):
        rec = record()
        entry = amend.add_quantity(rec, QTY, "me", "garbled in the OCR text")
        self.assertEqual(rec["quantities"], [{**QTY, "added": {"by": "me", "reason": "garbled in the OCR text"}}])
        self.assertEqual(entry["quantity"], 0)
        with self.assertRaises(jsonschema.ValidationError):
            amend.add_quantity(record(), {k: v for k, v in QTY.items() if k != "unit"}, "me", "r")

    def test_transitions_take_a_list(self):
        rec = {**record(), "transitions": ["6i6-523"]}
        amend.amend_field(rec, "transitions", ["616-523"], "me", "OCR read the subscript 1 as i")
        self.assertEqual((rec["transitions"], rec["amended_fields"]["transitions"]["original"]), (["616-523"], ["6i6-523"]))
        with self.assertRaises(jsonschema.ValidationError):
            amend.amend_field(rec, "transitions", "616-523", "me", "r")

    def test_replaced_quantity_keeps_the_extractors_through_two_replacements(self):
        rec = {**record(), "quantities": [QTY]}
        wider = {**QTY, "value": "1.2e-9 - 2.9e-9", "limit": "range"}
        amend.replace_quantity(rec, 0, wider, "me", "both epochs")
        amend.replace_quantity(rec, 0, {**wider, "method": "LTE"}, "me", "method")
        self.assertEqual((rec["quantities"][0]["method"], rec["quantities"][0]["replaced"]["original"]), ("LTE", QTY))

    def test_dropped_quantity_moves_to_the_record_with_its_reason(self):
        rec = {**record(), "quantities": [QTY, {**QTY, "kind": "mass"}]}
        entry = amend.drop_quantity(rec, 0, "me", "a model assumption")
        self.assertEqual([q["kind"] for q in rec["quantities"]], ["mass"])
        self.assertEqual(rec["dropped_quantities"], [{**QTY, "dropped": {"by": "me", "reason": "a model assumption"}}])
        self.assertEqual((entry["old"], entry["new"]), (QTY, None))

    def test_main_writes_the_file_and_logs_the_species_before_the_change(self):
        root = F.tempdir()
        path = root / f"{F.BIB}.json"
        path.write_text(json.dumps({"extraction": {"records": [record()]}}))
        argv = ["amend.py", str(path), "0", "--set", "species=13CO", "--reason", "image sideband", "--by", "me"]
        with mock.patch.object(amend, "LOG", root / "log.jsonl"), mock.patch.object(sys, "argv", argv):
            amend.main()
        self.assertEqual(json.loads(path.read_text())["extraction"]["records"][0]["species"], "13CO")
        log = json.loads((root / "log.jsonl").read_text())
        self.assertEqual((log["species"], log["field"], log["old"], log["new"]), ("CO", "species", "CO", "13CO"))

    def test_added_record_is_checked_against_the_contract_and_its_targets(self):
        new = {"target": "Star A", "species": "C2H", "status": "not_detected", "emission": "thermal",
               "transitions": ["1-0"], "region": "", "facility": "NRAO 12 m", "observations": [], "quantities": [],
               "first_detection_claim": False, "evidence": {"page": 3, "location": "Table 2", "quote": "<0.20"}}
        ext = {"targets": ["Star A"], "records": [record()]}
        entry = amend.add_record(ext, new, "me", "landscape table garbled")
        self.assertEqual((entry["record"], ext["records"][1]), (1, {**new, "added": {"by": "me", "reason": "landscape table garbled"}}))
        with self.assertRaises(ValueError):
            amend.add_record(ext, {**new, "target": "Star B"}, "me", "r")
        with self.assertRaises(jsonschema.ValidationError):
            amend.add_record(ext, {k: v for k, v in new.items() if k != "emission"}, "me", "r")

    def test_added_search_is_checked_against_the_contract_and_its_targets(self):
        obs = {"targets": ["Star A"], "facility": "APEX SHeFI APEX-1", "spectral_coverage": "217.104980 and 244.935644 GHz",
               "sensitivity": "", "beam": "30\"", "evidence": {"page": 3, "location": "Sect. 2.3", "quote": "at 217.104980"}}
        ext = {"targets": ["Star A"], "records": [record()], "observations": [{"targets": ["Star A"]}]}
        entry = amend.add_observation(ext, obs, "me", "left out with the interstellar CO")
        self.assertEqual((entry["observation"], ext["observations"][1]),
                         (1, {**obs, "added": {"by": "me", "reason": "left out with the interstellar CO"}}))
        with self.assertRaises(ValueError):
            amend.add_observation(ext, {**obs, "targets": ["Star B"]}, "me", "r")
        with self.assertRaises(jsonschema.ValidationError):
            amend.add_observation(ext, {k: v for k, v in obs.items() if k != "beam"}, "me", "r")

    def test_a_record_points_only_to_searches_the_paper_has(self):
        rec = {**record(), "facility": "GNIRS", "observations": [1]}
        amend.amend_field(rec, "observations", [1, 2], "me", "APEX search added", n_searches=3)
        self.assertEqual((rec["observations"], rec["amended_fields"]["observations"]["original"]), ([1, 2], [1]))
        with self.assertRaises(ValueError):
            amend.amend_field(rec, "observations", [3], "me", "r", n_searches=3)
        amend.amend_field(rec, "facility", "GNIRS; APEX", "me", "APEX search added")
        self.assertEqual(rec["amended_fields"]["facility"]["original"], "GNIRS")

    def test_search_field_keeps_the_extractors_value(self):
        ext = {"observations": [{"targets": ["Star A"], "facility": "UVES", "spectral_coverage": "47706825 Å",
                                 "sensitivity": "", "beam": ""}]}
        entry = amend.amend_search(ext, 0, "spectral_coverage", "4770-6825 Å", "me", "OCR merged the range")
        amend.amend_search(ext, 0, "spectral_coverage", "4770–6825 Å", "me", "en dash as printed")
        obs = ext["observations"][0]
        self.assertEqual((obs["spectral_coverage"], obs["amended_fields"]["spectral_coverage"]["original"]),
                         ("4770–6825 Å", "47706825 Å"))
        self.assertEqual((entry["observation"], entry["old"]), (0, "47706825 Å"))
        with self.assertRaises(ValueError):
            amend.amend_search(ext, 0, "targets", '["Star B"]', "me", "r")  # not a target of the paper
        ext["targets"] = ["Star A", "Star B"]
        ext["observations"][0]["targets"] = ["Star A", "Star B"]
        amend.amend_search(ext, 0, "targets", '["Star B"]', "me", "Table 1: only Star B was observed with it")
        self.assertEqual((obs["targets"], obs["amended_fields"]["targets"]["original"]), (["Star B"], ["Star A", "Star B"]))
        with self.assertRaises(ValueError):
            amend.amend_search(ext, 0, "rms", "1 mK", "me", "r")

    def test_emission_on_a_record_made_before_v5(self):
        rec = record()  # no `emission`: read as thermal
        amend.amend_field(rec, "emission", "maser", "me", "the paper calls the v=1 lines masers")
        self.assertEqual((rec["emission"], rec["amended_fields"]["emission"]["original"]), ("maser", ""))
        with self.assertRaises(jsonschema.ValidationError):
            amend.amend_field(rec, "emission", "both", "me", "r")

    def test_dropped_record_keeps_the_extractors_record_and_reason(self):
        ext = {"records": [record(), {**record(), "species": "SiS"}, {**record(), "species": "NaCl"}]}
        entry = amend.drop_record(ext, 1, "me", "only a blend on a NaCl line")
        self.assertEqual([r["species"] for r in ext["records"]], ["CO", "NaCl"])
        self.assertEqual(ext["dropped_records"], [{**record(), "species": "SiS",
                                                  "dropped": {"by": "me", "reason": "only a blend on a NaCl line"}}])
        self.assertEqual((entry["record"], entry["species"], entry["new"]), (1, "SiS", None))

    def test_parameter_field_keeps_the_extractors_value(self):
        sp = {"target": "Star A", "param": "expansion_velocity", "value": "-14.1", "unit": "km s-1", "limit": "none",
              "numeric": -14.1, "origin": "this_paper", "cited": "", "note": ""}
        ext = {"stellar_parameters": [sp]}
        amend.amend_parameter(ext, 0, "note", "infall (contraction) velocity of the SiO maser zone", "me", "r")
        amend.amend_parameter(ext, 0, "numeric", "null", "me", "not an expansion")
        self.assertEqual((sp["numeric"], sp["amended_fields"]["numeric"]["original"]), (None, -14.1))
        with self.assertRaises(jsonschema.ValidationError):
            amend.amend_parameter(ext, 0, "param", "infall_velocity", "me", "r")  # not a kind of the contract
        with self.assertRaises(ValueError):
            amend.amend_parameter(ext, 0, "origin", "adopted", "me", "r")

    def test_first_detection_flag(self):
        rec = {**record(), "first_detection_claim": True}
        amend.amend_field(rec, "first_detection_claim", False, "me", "a first for one band, not the species")
        self.assertEqual((rec["first_detection_claim"], rec["amended_fields"]["first_detection_claim"]["original"]), (False, True))

    def test_dropped_parameter_keeps_the_extractors_value_and_reason(self):
        sp = {"target": "Star A", "param": "current_mass", "value": "0.008-0.03", "unit": "M_sun", "limit": "range",
              "numeric": 0.019, "origin": "this_paper", "cited": "", "note": "mass of outer photosphere"}
        ext = {"stellar_parameters": [{**sp, "param": "teff"}, sp]}
        entry = amend.drop_parameter(ext, 1, "me", "a gas layer, not the star")
        self.assertEqual([x["param"] for x in ext["stellar_parameters"]], ["teff"])
        self.assertEqual(ext["dropped_parameters"], [{**sp, "dropped": {"by": "me", "reason": "a gas layer, not the star"}}])
        self.assertEqual((entry["parameter"], entry["old"], entry["new"]), (1, sp, None))

    def test_eligibility_keeps_the_extractors_decision_and_codes_match_decisions(self):
        ev = {"page": 2, "location": "Sect. 4", "quote": "voids in the CO distribution"}
        ext = {"eligibility": {"decision": "include", "code": "IN", "reason": "CO", "evidence": ev, "audit": {}}}
        amend.set_eligibility(ext, {"decision": "exclude", "code": "EX-ISM", "reason": "ambient CO", "evidence": ev}, "me", "ISM")
        self.assertEqual((ext["eligibility"]["code"], ext["eligibility"]["amended"]["original"]["code"]), ("EX-ISM", "IN"))
        self.assertNotIn("audit", ext["eligibility"]["amended"]["original"])
        with self.assertRaises(ValueError):
            amend.set_eligibility(ext, {"decision": "exclude", "code": "IN", "reason": "r", "evidence": ev}, "me", "r")

    def test_main_adds_a_record_without_a_record_index_and_logs_it(self):
        root = F.tempdir()
        path = root / f"{F.BIB}.json"
        path.write_text(json.dumps({"extraction": {"targets": ["Star A"], "records": [record()]}}))
        new = {"target": "Star A", "species": "C3N", "status": "not_detected", "emission": "thermal", "transitions": [],
               "region": "", "facility": "", "observations": [], "quantities": [], "first_detection_claim": False,
               "evidence": {"page": 3, "location": "Table 2", "quote": "<0.23"}}
        argv = ["amend.py", str(path), "--add-record", json.dumps(new), "--reason", "garbled", "--by", "me"]
        with mock.patch.object(amend, "LOG", root / "log.jsonl"), mock.patch.object(sys, "argv", argv):
            amend.main()
        self.assertEqual(json.loads(path.read_text())["extraction"]["records"][1]["species"], "C3N")
        log = json.loads((root / "log.jsonl").read_text())
        self.assertEqual((log["record"], log["species"], log["field"]), (1, "C3N", "record"))


if __name__ == "__main__":
    unittest.main()
