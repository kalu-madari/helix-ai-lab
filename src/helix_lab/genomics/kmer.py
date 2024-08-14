"""K-mer tokenization, GC content, and CpG observed/expected ratio."""

from __future__ import annotations

from collections import Counter
from typing import Dict, List

DEFAULT_K = 6


def extract_kmers(seq: str, k: int = DEFAULT_K) -> List[str]:
    """Extract uppercase overlapping k-mers containing only ACGT."""
    clean = seq.upper()
    if k <= 0 or len(clean) < k:
        return []
    valid = set("ACGT")
    out: List[str] = []
    for i in range(len(clean) - k + 1):
        kmer = clean[i : i + k]
        if all(ch in valid for ch in kmer):
            out.append(kmer)
    return out


def kmer_frequencies(seq: str, k: int = DEFAULT_K) -> Dict[str, float]:
    kmers = extract_kmers(seq, k=k)
    if not kmers:
        return {}
    counts = Counter(kmers)
    total = float(len(kmers))
    return {km: c / total for km, c in counts.items()}


def gc_content(seq: str) -> float:
    clean = [c for c in seq.upper() if c in "ACGT"]
    if not clean:
        return 0.0
    gc = sum(1 for c in clean if c in "GC")
    return gc / len(clean)


def cpg_obs_exp(seq: str) -> float:
    """Compute CpG observed-to-expected ratio across a DNA window."""
    clean = seq.upper()
    n = len(clean)
    if n < 2:
        return 0.0
    c_count = clean.count("C")
    g_count = clean.count("G")
    cg_count = sum(1 for i in range(n - 1) if clean[i : i + 2] == "CG")
    denom = c_count * g_count
    if denom == 0:
        return 0.0
    return (cg_count * n) / denom
