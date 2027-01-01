"""Regression checks for the fixed judgments in library_evaluation.py."""

import unittest

from library_evaluation import GAPS, PARAPHRASES, QUESTIONS, ROOT, evaluate, metrics


class LibraryEvaluationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = evaluate(ROOT / "library")
        cls.scores = metrics(cls.report)

    def test_primary_and_reworded_queries(self):
        self.assertEqual(len({key for key, _, _ in QUESTIONS}), len(QUESTIONS))
        self.assertEqual(self.scores["queries"], len(QUESTIONS) + len(PARAPHRASES))
        for case in self.report["queries"]:
            with self.subTest(query=case["query"]):
                self.assertIn(case["target"], case["results"])
        self.assertEqual(self.scores["both_wordings"], len(PARAPHRASES))

    def test_relevance_across_the_result_list(self):
        # Reference levels for the original corpus. Inspect changed rankings before revising.
        self.assertGreaterEqual(self.scores["first"], 65)
        self.assertGreaterEqual(self.scores["matched_slots"], 94)

    def test_complementary_perspectives(self):
        for pair in self.report["pairs"]:
            with self.subTest(decision=pair["decision"]):
                self.assertEqual(len(set(pair["targets"])), 2)
                self.assertTrue(pair["combined"], pair)

    def test_unrepresented_topics(self):
        for query in GAPS:
            with self.subTest(query=query):
                self.assertEqual(self.report["gaps"][query], [])
