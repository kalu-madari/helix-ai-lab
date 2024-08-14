#!/usr/bin/env python3
"""Run lightweight smoke benchmarks across helix_lab modules."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from helix_lab.bio_rag.retriever import bm25_rank
from helix_lab.clinical.survival import concordance_index
from helix_lab.drug_discovery.similarity import tanimoto_bitmask
from helix_lab.genomics.kmer import gc_content
from helix_lab.protein.scoring import plddt_confidence_bins


def main() -> None:
    print("gc_content:", round(gc_content("GCGCATATATGC"), 4))
    print("tanimoto:", round(tanimoto_bitmask(0b11011, 0b10111), 4))
    print("plddt_bins:", plddt_confidence_bins([95.2, 82.1, 61.0, 42.3]))
    print("c_index:", round(concordance_index([10, 20, 30], [1, 1, 0], [0.9, 0.5, 0.2]), 4))
    ranked = bm25_rank("EGFR kinase inhibitor", ["EGFR mutation in NSCLC", "Plant chlorophyll pathway"])
    print("bm25_top:", ranked[0])


if __name__ == "__main__":
    main()
