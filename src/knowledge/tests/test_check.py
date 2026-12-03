"""Interface tests use synthetic fixtures only; no medical evidence is implied."""

import json
import unittest
from pathlib import Path

from check import check


FIXTURE = Path(__file__).parents[1] / "rules" / "fixture_rule.json"


def case(flag="unknown"):
    context = {} if flag == "unknown" else {"fixture_flag": flag}
    return {
        "contract_version": "0.1-draft",
        "data_kind": "synthetic",
        "case_id": "SYNTH-C-001",
        "diagnoses": [{"system": "fixture-dx", "code": "D1"}],
        "procedures": [],
        "history": [],
        "context": context,
    }


def recommendation(code="DEMO-1"):
    return {
        "contract_version": "0.1-draft",
        "data_kind": "synthetic",
        "case_id": "SYNTH-C-001",
        "status": "ok",
        "input_issues": [],
        "model_version": "synthetic_fixture",
        "execution": "synthetic_fixture",
        "candidates": [{"drug": {"system": "fixture-drug", "code": code}, "score": 0.5}],
    }


class CheckInterfaceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rule = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_matching_condition_flags_issue(self):
        result = check(case(True), recommendation(), [self.rule])
        self.assertEqual(result["status"], "issues_found")
        self.assertEqual(result["findings"][0]["matched_facts"], [{"field": "fixture_flag", "value": True}])
        self.assertEqual(result["case_id"], "SYNTH-C-001")

    def test_complete_nonmatching_rule_is_checked(self):
        result = check(case(False), recommendation(), [self.rule])
        self.assertEqual(result["status"], "checked")
        self.assertEqual(result["coverage"]["checked"], 1)
        self.assertEqual(result["findings"], [])

    def test_unknown_required_fact_is_insufficient(self):
        result = check(case(), recommendation(), [self.rule])
        self.assertEqual(result["status"], "insufficient_information")
        self.assertEqual(result["missing_fields"][0]["field"], "fixture_flag")

    def test_no_loaded_rule_is_not_checked(self):
        result = check(case(True), recommendation(), [])
        self.assertEqual(result["status"], "not_checked")
        self.assertIn("no_applicable_loaded_rules", result["unchecked_reasons"])

    def test_unmapped_candidate_is_not_checked(self):
        result = check(case(True), recommendation("UNKNOWN"), [self.rule])
        self.assertEqual(result["status"], "not_checked")
        self.assertEqual(result["findings"], [])
        self.assertIn("no_applicable_loaded_rules", result["unchecked_reasons"])

    def test_draft_real_rule_is_never_activated(self):
        real_draft = {**self.rule, "data_kind": "real_source", "review_status": "draft"}
        result = check(case(True), recommendation(), [real_draft])
        self.assertEqual(result["status"], "not_checked")
        self.assertTrue(any("not_reviewed" in reason for reason in result["unchecked_reasons"]))


if __name__ == "__main__":
    unittest.main()
