import unittest
from demo import analyze


class AnalyzeTest(unittest.TestCase):
    def test_inclusive_and_zero_coverage(self):
        rows = analyze({"samples": [[0.8, True], [0.3, False]], "thresholds": [0.9, 0.8, 0.0]})
        self.assertEqual([r["coverage"] for r in rows], [1.0, 0.5, 0.0])
        self.assertEqual([r["answered_error_rate"] for r in rows], [0.5, 0.0, None])

    def test_reject_nan(self):
        with self.assertRaises(ValueError):
            analyze({"samples": [[float("nan"), True]], "thresholds": [0]})

    def test_no_samples(self):
        with self.assertRaises(ValueError):
            analyze({"samples": [], "thresholds": [0]})
