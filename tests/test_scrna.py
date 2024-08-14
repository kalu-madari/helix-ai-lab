import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from helix_lab.scrna.hvg import select_top_hvgs
from helix_lab.scrna.markers import score_gene_sets
from helix_lab.scrna.normalize import cpm_log1p, zscore_gene
from helix_lab.scrna.qc import cell_qc_metrics, pass_cell_qc


class TestScRNA(unittest.TestCase):
    def test_qc(self):
        m = cell_qc_metrics([10, 0, 5, 1], mito_indices=[3])
        self.assertEqual(m["n_genes"], 3.0)
        self.assertTrue(pass_cell_qc(m, min_genes=2, max_mito_pct=10.0))

    def test_normalize(self):
        norm = cpm_log1p([10, 10, 0], target_sum=100.0)
        self.assertAlmostEqual(norm[0], norm[1])
        self.assertEqual(zscore_gene([5.0, 5.0, 5.0]), [0.0, 0.0, 0.0])

    def test_hvg_and_markers(self):
        hvgs = select_top_hvgs([[0, 1], [10, 1], [0, 1]], top_n=1)
        self.assertEqual(hvgs[0][0], 0)
        scores = score_gene_sets({"CD3D": 2.0, "CD3E": 4.0}, {"T_cell": ["CD3D", "CD3E"]})
        self.assertAlmostEqual(scores["T_cell"], 3.0)


if __name__ == "__main__":
    unittest.main()
