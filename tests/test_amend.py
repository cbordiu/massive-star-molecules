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


if __name__ == "__main__":
    unittest.main()
