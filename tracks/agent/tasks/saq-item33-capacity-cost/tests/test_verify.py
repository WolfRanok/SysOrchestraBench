"""Exercise the same verifier locally with positive and negative audit artifacts."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from verify import verify


TESTS = Path(__file__).resolve().parent
TASK = TESTS.parent
SCENARIO = TESTS / "scenario.json"
ORACLE = TASK / "solution" / "audit.json"


class AuditAcceptance(unittest.TestCase):
    """Check the reference artifact, calculation boundaries, and report format."""

    def setUp(self):
        # Keep work files under the isolated worktree during offline runs.
        scratch = self.enterContext(TemporaryDirectory(dir=TASK))
        self.report = Path(scratch) / "audit.json"
        self.audit = json.loads(ORACLE.read_text(encoding="utf-8"))

    def assert_rejected(self, message):
        self.report.write_text(json.dumps(self.audit), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, message):
            verify(SCENARIO, self.report)

    def test_same_frozen_input(self):
        self.assertEqual(SCENARIO.read_bytes(), (TASK / "environment" / "scenario.json").read_bytes())

    def test_oracle_passes(self):
        verify(SCENARIO, ORACLE)

    def test_missing_report_fails(self):
        with self.assertRaises(FileNotFoundError):
            verify(SCENARIO, self.report)

    def test_forecast_used_for_shortfall_fails(self):
        self.audit["plans"]["conservative"]["unserved_requests"] = 0
        self.assert_rejected(r"conservative\.unserved_requests")

    def test_omitted_penalty_fails(self):
        for plan in self.audit["plans"].values():
            plan["penalty_cost"] = 0
            plan["total_cost"] = plan["deployment_cost"] + plan["maintenance_cost"]
        self.audit["selected_plan"] = "conservative"
        self.assert_rejected(r"conservative\.penalty_cost")

    def test_rounding_down_fails(self):
        self.audit["plans"]["conservative"]["instances"] = 11
        self.assert_rejected(r"conservative\.instances")

    def test_charging_all_instances_for_deployment_fails(self):
        self.audit["plans"]["robust"]["deployment_cost"] = 1400
        self.assert_rejected(r"robust\.deployment_cost")

    def test_wrong_selection_fails_even_with_correct_costs(self):
        self.audit["selected_plan"] = "conservative"
        self.assert_rejected("selected_plan")

    def test_missing_field_fails(self):
        del self.audit["plans"]["robust"]["total_cost"]
        self.assert_rejected("robust has incorrect fields")

    def test_boolean_as_integer_fails(self):
        self.audit["plans"]["conservative"]["deployment_cost"] = False
        self.assert_rejected(r"conservative\.deployment_cost")

    def test_duplicate_key_fails(self):
        self.report.write_text('{"selected_plan":"conservative", "selected_plan":"robust"}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            verify(SCENARIO, self.report)


if __name__ == "__main__":
    unittest.main()
