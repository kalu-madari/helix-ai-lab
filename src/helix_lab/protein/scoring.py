"""Protein structure quality scoring (RMSD, TM-score, pLDDT calibration)."""

from __future__ import annotations

import math
from typing import Dict, Sequence, Tuple

PLDDT_VERY_HIGH = 90.0
PLDDT_CONFIDENT = 72.0
PLDDT_LOW = 50.0


def rmsd(
    coords_a: Sequence[Tuple[float, float, float]],
    coords_b: Sequence[Tuple[float, float, float]],
) -> float:
    """Compute coordinate RMSD between two aligned backbone traces."""
    if len(coords_a) != len(coords_b) or not coords_a:
        raise ValueError("Coordinate traces must be non-empty and equal length")
    sq = sum(
        (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2
        for a, b in zip(coords_a, coords_b)
    )
    return math.sqrt(sq / len(coords_a))


def tm_score(distances: Sequence[float], target_length: int) -> float:
    """Compute approximate TM-score given aligned residue distances."""
    if target_length <= 0 or not distances:
        return 0.0
    d0 = 1.24 * ((max(target_length, 16) - 15) ** (1.0 / 3.0)) - 1.8
    d0 = max(d0, 0.5)
    total = sum(1.0 / (1.0 + (d / d0) ** 2) for d in distances)
    return total / target_length


def plddt_confidence_bins(scores: Sequence[float]) -> Dict[str, int]:
    """Bucket per-residue pLDDT scores into AlphaFold confidence tiers."""
    bins = {"very_high": 0, "confident": 0, "low": 0, "very_low": 0}
    for s in scores:
        if s >= PLDDT_VERY_HIGH:
            bins["very_high"] += 1
        elif s >= PLDDT_CONFIDENT:
            bins["confident"] += 1
        elif s >= PLDDT_LOW:
            bins["low"] += 1
        else:
            bins["very_low"] += 1
    return bins
