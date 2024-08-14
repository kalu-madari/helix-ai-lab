"""Multiple sequence alignment entropy and conservation utilities."""

from __future__ import annotations

import math
from collections import Counter
from typing import List, Sequence

GAP_PENALTY_CHAR = "-"


def column_shannon_entropy(aligned_seqs: Sequence[str]) -> List[float]:
    """Compute per-column Shannon entropy (bits) ignoring gap characters."""
    if not aligned_seqs:
        return []
    width = len(aligned_seqs[0])
    entropies: List[float] = []
    for col in range(width):
        residues = [s[col] for s in aligned_seqs if col < len(s) and s[col] != GAP_PENALTY_CHAR]
        if not residues:
            entropies.append(0.0)
            continue
        counts = Counter(residues)
        total = float(len(residues))
        h = -sum((c / total) * math.log2(c / total) for c in counts.values())
        entropies.append(h)
    return entropies
