import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from helix_lab.bio_rag.chunker import chunk_words
from helix_lab.bio_rag.mesh import match_mesh_terms
from helix_lab.bio_rag.retriever import bm25_rank


class TestBioRAG(unittest.TestCase):
    def test_chunk_and_mesh(self):
        text = " ".join(f"w{i}" for i in range(50))
        chunks = chunk_words(text, chunk_size=20, overlap=5)
        self.assertGreaterEqual(len(chunks), 3)
        terms = match_mesh_terms("KRAS mutation in pancreatic neoplasm", ["KRAS", "Diabetes", "Neoplasm"])
        self.assertEqual(terms, ["KRAS", "Neoplasm"])

    def test_bm25(self):
        ranked = bm25_rank("CRISPR base editing", ["CRISPR Cas9 base editing review", "Cardiac ECG signal"])
        self.assertEqual(ranked[0][0], 0)


if __name__ == "__main__":
    unittest.main()
