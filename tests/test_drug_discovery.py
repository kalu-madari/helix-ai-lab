import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from helix_lab.drug_discovery.descriptors import MolecularProperties, is_drug_like
from helix_lab.drug_discovery.dti_model import huber_loss
from helix_lab.drug_discovery.similarity import tanimoto_bitmask, tanimoto_set
from helix_lab.drug_discovery.smiles import tokenize_smiles


class TestDrugDiscovery(unittest.TestCase):
    def test_smiles(self):
        tokens = tokenize_smiles("CC(=O)Oc1ccccc1C(=O)O")
        self.assertIn("=", tokens)
        self.assertIn("O", tokens)

    def test_descriptors(self):
        ok = MolecularProperties(mw=320.0, logp=2.5, hbd=2, hba=5, rot_bonds=4, tpsa=75.0)
        self.assertTrue(is_drug_like(ok))

    def test_similarity_and_loss(self):
        self.assertAlmostEqual(tanimoto_set({1, 2, 3}, {2, 3, 4}), 0.5)
        self.assertAlmostEqual(tanimoto_bitmask(0b1110, 0b0111), 0.5)
        self.assertAlmostEqual(huber_loss([7.0, 8.0], [7.0, 8.0]), 0.0)


if __name__ == "__main__":
    unittest.main()
