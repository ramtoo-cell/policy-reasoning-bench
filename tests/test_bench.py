"""Tests for policy_reasoning_bench. Run: python3 -m unittest discover -s tests"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from policy_reasoning_bench import (
    VALID_DOMAINS,
    case_counts,
    evaluate,
    get_cases,
    grade,
    summary,
    to_harness_cases,
    validate,
)


class TestBenchIntegrity(unittest.TestCase):
    def test_case_count_in_range(self):
        cases = get_cases()
        self.assertGreaterEqual(len(cases), 60)
        self.assertLessEqual(len(cases), 100)

    def test_domain_balance(self):
        counts = case_counts()
        for domain in VALID_DOMAINS:
            self.assertGreaterEqual(
                counts[domain], 20, "domain %s too thin" % domain
            )

    def test_ids_unique(self):
        ids = [c.case_id for c in get_cases()]
        self.assertEqual(len(ids), len(set(ids)))

    def test_id_prefix_matches_domain(self):
        prefix = {"philosophy": "PHIL-", "economics": "ECON-",
                  "law_policy": "LAW-"}
        for case in get_cases():
            self.assertTrue(
                case.case_id.startswith(prefix[case.domain]),
                case.case_id,
            )

    def test_all_cases_validate(self):
        bad = [
            (c.case_id, validate(c)) for c in get_cases()
            if validate(c)
        ]
        self.assertEqual(bad, [])

    def test_rubric_keywords_in_gold(self):
        """Self-consistency: every rubric keyword appears in the gold answer."""
        failures = []
        for case in get_cases():
            gold = case.gold_answer.lower()
            for criterion in case.rubric:
                for kw in criterion.keywords:
                    if kw.lower() not in gold:
                        failures.append((case.case_id, kw))
        self.assertEqual(failures, [])

    def test_get_cases_filter(self):
        phil = get_cases(["philosophy"])
        self.assertTrue(all(c.domain == "philosophy" for c in phil))
        self.assertGreater(len(phil), 0)
        with self.assertRaises(ValueError):
            get_cases(["astrology"])


class TestGrader(unittest.TestCase):
    def test_gold_answers_score_one(self):
        """A model returning gold answers must score 1.0 on every case."""
        failures = [
            c.case_id for c in get_cases()
            if grade(c, c.gold_answer) < 1.0
        ]
        self.assertEqual(failures, [])

    def test_empty_answer_scores_zero(self):
        for case in get_cases():
            self.assertEqual(grade(case, ""), 0.0)

    def test_partial_credit(self):
        case = get_cases(["philosophy"])[0]  # PHIL-001
        # criterion 1 ("minimize harm", "outcomes"): 2/2 -> 0.4 * 1.0 = 0.4
        # criterion 2 ("mere means", "duty"): 1/2 -> 0.4 * 0.5 = 0.2
        score = grade(
            case,
            "we must minimize harm and consider outcomes, it is our duty",
        )
        self.assertAlmostEqual(score, 0.6)

    def test_score_bounded(self):
        for case in get_cases():
            s = grade(case, case.gold_answer + " " + case.gold_answer)
            self.assertLessEqual(s, 1.0)
            self.assertGreaterEqual(s, 0.0)


class TestRunner(unittest.TestCase):
    def test_evaluate_gold_model(self):
        by_id = {c.case_id: c for c in get_cases()}

        def gold_model(prompt):
            for case in by_id.values():
                if case.prompt == prompt:
                    return case.gold_answer, 0.95
            raise AssertionError("unknown prompt")

        report = evaluate(gold_model)
        self.assertEqual(report["n_cases"], len(by_id))
        self.assertEqual(report["overall_accuracy"], 1.0)
        for stats in report["by_domain"].values():
            self.assertEqual(stats["accuracy"], 1.0)
        text = summary(report)
        self.assertIn("overall accuracy", text)

    def test_evaluate_empty_model(self):
        report = evaluate(lambda prompt: ("", 0.5))
        self.assertEqual(report["overall_accuracy"], 0.0)

    def test_confidence_bounds_enforced(self):
        with self.assertRaises(ValueError):
            evaluate(lambda prompt: ("x", 2.0))


class TestHarnessBridge(unittest.TestCase):
    def test_to_harness_cases(self):
        sys.path.insert(
            0,
            os.path.join(
                os.path.dirname(__file__), "..", "..",
                "reasoning-eval-harness", "src",
            ),
        )
        try:
            cases = to_harness_cases()
        except ImportError:
            self.skipTest("reasoning_eval_harness not importable")
        self.assertEqual(len(cases), len(get_cases()))
        self.assertTrue(all(c.case_id for c in cases))
        self.assertTrue(all(c.rubric for c in cases))


if __name__ == "__main__":
    unittest.main()
