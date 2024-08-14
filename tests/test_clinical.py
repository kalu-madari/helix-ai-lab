import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from helix_lab.clinical.calibration import brier_score
from helix_lab.clinical.cohort import assign_risk_tertiles
from helix_lab.clinical.survival import concordance_index, kaplan_meier


class TestClinical(unittest.TestCase):
    def test_survival(self):
        c = concordance_index([5, 10, 20], [1, 1, 0], [0.9, 0.6, 0.1])
        self.assertAlmostEqual(c, 1.0)
        km = kaplan_meier([5, 10, 20], [1, 0, 1])
        self.assertEqual(len(km), 2)

    def test_calibration_and_cohort(self):
        self.assertAlmostEqual(brier_score([1, 0], [1.0, 0.0]), 0.0)
        strata = assign_risk_tertiles([0.1, 0.5, 0.9])
        self.assertEqual(set(strata), {"low", "medium", "high"})


if __name__ == "__main__":
    unittest.main()
