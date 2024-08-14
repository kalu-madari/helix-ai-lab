"""Harrell's concordance index and Kaplan-Meier estimator."""

from __future__ import annotations

from typing import List, Sequence, Tuple


def concordance_index(
    times: Sequence[float],
    events: Sequence[int],
    risk_scores: Sequence[float],
) -> float:
    """Compute Harrell's C-index (higher risk score should correspond to shorter time)."""
    n = len(times)
    if not (n == len(events) == len(risk_scores)) or n < 2:
        return 0.5
    concordant = 0.0
    permissible = 0.0
    for i in range(n):
        if events[i] != 1:
            continue
        for j in range(n):
            if times[i] < times[j]:
                permissible += 1.0
                if risk_scores[i] > risk_scores[j]:
                    concordant += 1.0
                elif risk_scores[i] == risk_scores[j]:
                    concordant += 0.5
    return (concordant / permissible) if permissible > 0 else 0.5


def kaplan_meier(
    times: Sequence[float],
    events: Sequence[int],
) -> List[Tuple[float, float]]:
    """Compute step-wise Kaplan-Meier survival curve (time, survival_prob)."""
    if len(times) != len(events) or not times:
        return []
    pairs = sorted(zip(times, events), key=lambda p: p[0])
    n_at_risk = len(pairs)
    surv = 1.0
    curve: List[Tuple[float, float]] = []
    i = 0
    while i < len(pairs):
        t = pairs[i][0]
        d = 0
        c = 0
        while i < len(pairs) and pairs[i][0] == t:
            if pairs[i][1] == 1:
                d += 1
            else:
                c += 1
            i += 1
        if d > 0 and n_at_risk > 0:
            surv *= 1.0 - (d / n_at_risk)
            curve.append((t, surv))
        n_at_risk -= d + c
    return curve
