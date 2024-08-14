import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from helix_lab.protein.contact_map import ca_distance_matrix, precision_at_l, symmetrize_prob_map
from helix_lab.protein.features import gravy_score
from helix_lab.protein.scoring import plddt_confidence_bins, rmsd, tm_score


class TestProtein(unittest.TestCase):
    def test_contact_precision(self):
        coords = [(float(i * 2), 0.0, 0.0) for i in range(10)]
        dists = ca_distance_matrix(coords)
        probs = symmetrize_prob_map([[0.5] * 10 for _ in range(10)])
        p = precision_at_l(probs, dists, threshold=20.0, min_sep=2)
        self.assertGreaterEqual(p, 0.0)
        self.assertLessEqual(p, 1.0)

    def test_scoring(self):
        self.assertAlmostEqual(rmsd([(0, 0, 0)], [(0, 3, 4)]), 5.0)
        self.assertGreater(tm_score([0.5, 1.0, 1.2], 50), 0.0)
        bins = plddt_confidence_bins([95, 80, 55, 30])
        self.assertEqual(bins["very_high"], 1)
        self.assertEqual(bins["very_low"], 1)

    def test_hydropathy(self):
        self.assertGreater(gravy_score("ILV"), gravy_score("RDK"))


if __name__ == "__main__":
    unittest.main()
