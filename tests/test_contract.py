"""The extraction contract: schema, call checks, model-backend schema handling, prompt placeholders."""

import copy
import json
import unittest

import jsonschema

import fixtures as F

import extract
import llm
import screen

SCHEMA = json.loads(extract.SCHEMA.read_text())
VALIDATOR = jsonschema.Draft202012Validator(SCHEMA)


class Schema(unittest.TestCase):
    def test_fixture_validates(self):
        self.assertEqual([e.message for e in VALIDATOR.iter_errors(F.extraction())], [])

    def test_removed_kinds_rejected(self):
        ext = F.extraction()
        ext["records"][0]["quantities"][0]["kind"] = "line_width"
        self.assertTrue(list(VALIDATOR.iter_errors(ext)))

    def test_maser_records_and_emission_required(self):
        ext = F.extraction()
        ext["records"][2]["emission"] = "maser"
        self.assertEqual([e.message for e in VALIDATOR.iter_errors(ext)], [])
        del ext["records"][2]["emission"]
        self.assertTrue(list(VALIDATOR.iter_errors(ext)))

    def test_maser_is_no_longer_an_exclusion_code(self):
        ext = F.extraction()
        ext["eligibility"] |= {"decision": "exclude", "code": "EX-MASER"}
        self.assertTrue(list(VALIDATOR.iter_errors(ext)))

    def test_merge_combines_thermal_and_maser_lines(self):
        maser = {**F.extraction()["records"][1], "emission": "maser", "transitions": ["v=1 J=1-0"], "quantities": []}
        ext, log = extract.merge_additions(F.extraction(), {"records": [maser], "stellar_parameters": []})
        self.assertEqual(ext["records"][1]["emission"], "thermal_and_maser")
        self.assertIn("emission Star B CO -> thermal_and_maser", log)

    def test_stellar_parameters_need_no_quote(self):
        self.assertNotIn("evidence", SCHEMA["properties"]["stellar_parameters"]["items"]["properties"])

    def test_prompt_placeholders(self):
        prompt = extract.PROMPT.read_text()
        self.assertIn("{bibcode}", prompt)
        self.assertIn("{markdown}", prompt)
        self.assertNotIn("{star}", prompt)  # v3: the paper names its own targets


class CallChecks(unittest.TestCase):
    def check(self, ext, events=None):
        return extract.check_call(F.result_envelope(ext, events), F.BIB, VALIDATOR)

    def test_good_call_accepted(self):
        ext, reason = self.check(F.extraction())
        self.assertIsNone(reason)
        self.assertEqual(ext["bibcode"], F.BIB)

    def test_tool_use_rejected(self):
        self.assertIn("tools", self.check(F.extraction(), {"permission_denial": 1})[1])

    def test_bibcode_mismatch_rejected(self):
        ext = F.extraction()
        ext["bibcode"] = "2099OTHER...1....1A"
        self.assertIn("bibcode", self.check(ext)[1])

    def test_code_must_fit_decision(self):
        ext = F.extraction()
        ext["eligibility"]["code"] = "EX-NOMOL"
        self.assertIn("does not fit", self.check(ext)[1])

    def test_record_target_must_be_a_listed_target(self):
        ext = F.extraction()
        ext["records"][1]["target"] = "Star C"
        self.assertIn("Star C", self.check(ext)[1])

    def test_screening_code_must_fit_decision(self):
        v = jsonschema.Draft202012Validator(json.loads(screen.SCHEMA.read_text()))
        ans = {"bibcode": F.BIB, "decision": "exclude", "code": "IN", "quote": "q", "targets": [], "reason": "r"}
        self.assertIn("does not fit", screen.check(F.result_envelope(ans), F.BIB, v)[1])


class Completeness(unittest.TestCase):
    def additions(self, records=(), params=()):
        return {"bibcode": F.BIB, "records": list(records), "stellar_parameters": list(params), "notes": "n"}

    def test_merge_adds_quantities_records_and_parameters_without_changing_anything(self):
        ext = F.extraction()
        tex = {"kind": "excitation_temperature", "value": "150", "error": "", "limit": "none", "unit": "K",
               "method": "", "evidence": F.ev("| A1  | 2.1e17       | 150     |", 2)}
        old_13co = next(r for r in ext["records"] if r["species"] == "13CO")
        more = [{**old_13co, "quantities": [tex], "transitions": ["J=2-1", "J=3-2"]},
                {**old_13co, "target": "Star A", "species": "HCN", "status": "not_detected", "quantities": []}]
        param = {"target": "Star A", "param": "teff", "value": "3500", "unit": "K", "limit": "none",
                 "numeric": 3500, "origin": "this_paper", "cited": "", "note": ""}
        merged, log = extract.merge_additions(ext, self.additions(more, [param, ext["stellar_parameters"][0]]))
        self.assertEqual(len(merged["records"]), len(ext["records"]) + 1)
        self.assertEqual(next(r for r in merged["records"] if r["species"] == "13CO")["quantities"], [tex])
        self.assertEqual(len(merged["stellar_parameters"]), 3)  # the duplicate parameter is not added again
        self.assertEqual(len(log), 4)
        self.assertEqual(ext, F.extraction())  # the first answer itself is untouched
        self.assertEqual([e.message for e in VALIDATOR.iter_errors(merged)], [])

    def test_additions_must_name_known_targets_and_searches(self):
        v = jsonschema.Draft202012Validator(extract.additions_schema())
        ext = F.extraction()
        bad_target = {**ext["records"][0], "target": "Star C"}
        self.assertIn("Star C", extract.check_additions(F.result_envelope(self.additions([bad_target])),
                                                        F.BIB, v, ext)[1])
        bad_obs = {**ext["records"][0], "observations": [5]}
        self.assertIn("out of range", extract.check_additions(F.result_envelope(self.additions([bad_obs])),
                                                              F.BIB, v, ext)[1])
        self.assertIsNone(extract.check_additions(F.result_envelope(self.additions()), F.BIB, v, ext)[1])


class UsageLimit(unittest.TestCase):
    """A usage limit stops the pass at once and leaves it to `--complete`, which runs it alone later."""
    LIMIT = {"status": "ERROR (success, api_error)",
             "error": "You've hit your 5-hour limit · resets 1am (Europe/Madrid)", "events": {}}

    def setUp(self):
        self.tmp = F.tempdir()
        F.write_texts(self.tmp)
        self.saved = (extract.TEXT_DIR, extract.OUT_DIR, extract.COMPLETENESS_BACKOFF, extract.llm.call)
        extract.TEXT_DIR, extract.OUT_DIR, extract.COMPLETENESS_BACKOFF = self.tmp, self.tmp, [0, 0, 0]
        extract.QUOTA_HIT.clear()
        self.calls = 0

    def tearDown(self):
        extract.TEXT_DIR, extract.OUT_DIR, extract.COMPLETENESS_BACKOFF, extract.llm.call = self.saved
        extract.QUOTA_HIT.clear()

    def fake(self, answer):
        def call(*_a, **_k):
            self.calls += 1
            return answer
        extract.llm.call = call

    def saved_extraction(self, status):
        d = {"bibcode": F.BIB, "ok": True, "extraction": F.extraction(), "first_answer": None,
             "provenance": {"prompt_template_sha256": extract.sha256(extract.PROMPT.read_text().encode()),
                            "completeness": {"status": status, "added": [], "attempts": []}}}
        (self.tmp / f"{F.BIB}.json").write_text(json.dumps(d))
        return d

    def test_reasons_that_are_usage_limits(self):
        for r in ["status ERROR: You've hit your 5-hour limit · resets 1am", "You've hit your session limit",
                  "You've hit your weekly limit", "quota exhausted"]:
            self.assertTrue(extract.usage_limited(r), r)
        for r in [None, "", "schema: 1 error(s)", "empty response", "rate limited, retry"]:
            self.assertFalse(extract.usage_limited(r), r)

    def test_completeness_stops_at_a_usage_limit(self):
        self.fake(self.LIMIT)
        comp = extract.completeness_pass(F.BIB, F.extraction(), "m", None)
        self.assertEqual(self.calls, 1)
        self.assertTrue(extract.QUOTA_HIT.is_set())
        self.assertTrue(comp["provenance"]["status"].startswith("NOT RUN"))
        self.assertEqual(comp["merged"], F.extraction())

    def test_which_extractions_need_the_pass(self):
        d = self.saved_extraction("FAILED (first answer kept as is)")
        self.assertTrue(extract.needs_completeness(d))
        self.assertIsNone(extract.needs_completeness({**d, "provenance": {
            **d["provenance"], "completeness": {"status": "SUCCESS"}}}))
        self.assertIsNone(extract.needs_completeness({**d, "provenance": {
            **d["provenance"], "prompt_template_sha256": "older contract"}}))
        excluded = json.loads(json.dumps(d))
        excluded["extraction"]["eligibility"] |= {"decision": "exclude", "code": "EX-TARGET"}
        self.assertIsNone(extract.needs_completeness(excluded))

    def test_complete_only_merges_and_keeps_the_earlier_pass(self):
        self.saved_extraction("FAILED (first answer kept as is)")
        hcn = {**F.extraction()["records"][0], "target": "Star A", "species": "HCN", "status": "not_detected",
               "quantities": []}
        self.fake(F.result_envelope({"bibcode": F.BIB, "records": [hcn], "stellar_parameters": [], "notes": "n"}))
        self.assertTrue(extract.complete_only(F.BIB, "m", None).startswith("SUCCESS, 1 addition"))
        d = json.loads((self.tmp / f"{F.BIB}.json").read_text())
        self.assertEqual(d["first_answer"], F.extraction())
        self.assertIn("HCN", {r["species"] for r in d["extraction"]["records"]})
        self.assertEqual(d["provenance"]["completeness"]["earlier"][0]["status"], "FAILED (first answer kept as is)")
        self.assertEqual(extract.complete_only(F.BIB, "m", None), "not needed")


class CodexSchema(unittest.TestCase):
    def test_strict_schema_requires_every_key_and_answers_round_trip(self):
        strict = llm.strict_schema(copy.deepcopy(SCHEMA))
        q = strict["properties"]["records"]["items"]["properties"]["quantities"]["items"]
        self.assertEqual(set(q["required"]), set(q["properties"]))
        ext = F.extraction()
        for r in ext["records"]:
            for qq in r["quantities"]:
                qq.setdefault("evidence_max", None)
                qq.setdefault("components", None)
        back = llm.drop_nulls(ext, SCHEMA)
        self.assertEqual([e.message for e in VALIDATOR.iter_errors(back)], [])
        self.assertNotIn("evidence_max", back["records"][0]["quantities"][1])


if __name__ == "__main__":
    unittest.main()
