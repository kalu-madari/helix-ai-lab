"""Risk-score cohort stratification."""

from __future__ import annotations

from typing import List, Sequence


def assign_risk_tertiles(scores: Sequence[float]) -> List[str]:
    """Assign each patient risk score to low, medium, or high tertile."""
    if not scores:
        return []
    ordered = sorted(scores)
    n = len(ordered)
    lo_cut = ordered[n // 3]
    hi_cut = ordered[(2 * n) // 3]
    labels: List[str] = []
    for s in scores:
        if s < lo_cut:
            labels.append("low")
        elif s < hi_cut:
            labels.append("medium")
        else:
            labels.append("high")
    return labels
