import unittest
from evaluate_panel import evaluate


def review(name, a, b):
    return {"reviewer": name, "grades": {"accuracy": a, "clarity": b},
            "evidence": {"accuracy": "Compared with source.", "clarity": "Read the draft."}}


class PanelTests(unittest.TestCase):
    def test_median_per_criterion_and_best_version(self):
        record = {"criteria": {"accuracy": 3, "clarity": 1}, "required_gates": ["check"],
                  "versions": [
                      {"id": "first", "gates": {"check": "pass"},
                       "gate_evidence": {"check": "Check output recorded."},
                       "reviews": [review("a", 2, 2), review("b", 2, 1), review("c", 1, 2)]},
                      {"id": "later", "gates": {"check": "fail"},
                       "gate_evidence": {"check": "Check failed."}, "reviews": []}]}
        result = evaluate(record)
        self.assertEqual(result["best_passing_version"], "first")
        self.assertEqual(result["versions"][0]["score"], 10)
        self.assertEqual(result["versions"][1]["status"], "blocked")

    def test_missing_reviews_pending(self):
        result = evaluate({"criteria": {"accuracy": 1}, "required_gates": [],
                           "versions": [{"id": "v1", "reviews": []}]})
        self.assertEqual(result["versions"][0]["status"], "pending")
        self.assertIsNone(result["best_passing_version"])

    def test_duplicate_reviewers_rejected(self):
        with self.assertRaises(ValueError):
            evaluate({"criteria": {"accuracy": 1, "clarity": 1}, "required_gates": [],
                      "versions": [{"id": "v1", "reviews": [review("a", 2, 2), review("a", 2, 2)]}]})

    def test_gate_evidence_required(self):
        with self.assertRaises(ValueError):
            evaluate({"criteria": {"accuracy": 1}, "required_gates": ["check"],
                      "versions": [{"id": "v1", "gates": {"check": "pass"}}]})
