"""Binary fingerprint Tanimoto similarity."""

from __future__ import annotations

from typing import Set


def tanimoto_set(fp_a: Set[int], fp_b: Set[int]) -> float:
    """Compute Jaccard/Tanimoto similarity over active fingerprint bit indices."""
    if not fp_a and not fp_b:
        return 1.0
    union = len(fp_a | fp_b)
    if union == 0:
        return 0.0
    return len(fp_a & fp_b) / union


def tanimoto_bitmask(mask_a: int, mask_b: int) -> float:
    """Fast bitwise Tanimoto similarity for integer-packed fingerprints."""
    union = (mask_a | mask_b).bit_count()
    if union == 0:
        return 1.0
    return (mask_a & mask_b).bit_count() / union
