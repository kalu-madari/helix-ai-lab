import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from helix_lab.genomics.alignment import smith_waterman_score
from helix_lab.genomics.codon import translate_prefix
from helix_lab.genomics.kmer import cpg_obs_exp, extract_kmers, gc_content
from helix_lab.genomics.variants import VariantRecord, filter_variants


class TestGenomics(unittest.TestCase):
    def test_kmer_gc_cpg(self):
        self.assertEqual(len(extract_kmers("ACGTACGT", k=4)), 5)
        self.assertAlmostEqual(gc_content("GGCCAA"), 4 / 6)
        self.assertGreater(cpg_obs_exp("CGCGCG"), 1.0)

    def test_alignment(self):
        self.assertGreater(smith_waterman_score("ACGTAC", "GTTAC"), 0)

    def test_variants(self):
        recs = [
            VariantRecord("chr1", 100, "A", "G", depth=40, alt_count=12, strand_bias=10.0, base_qual=35.0),
            VariantRecord("chr1", 200, "C", "T", depth=8, alt_count=1, strand_bias=80.0, base_qual=15.0),
        ]
        kept = filter_variants(recs)
        self.assertEqual(len(kept), 1)

    def test_codon(self):
        self.assertEqual(translate_prefix("ATGTTTTAA"), "MF")


if __name__ == "__main__":
    unittest.main()
