"""Probabilistic risk calibration metrics."""

from __future__ import annotations

from typing import Sequence


def brier_score(y_true: Sequence[int], probs: Sequence[float]) -> float:
    """Mean squared probability error (lower is better)."""
    if len(y_true) != len(probs) or not y_true:
        raise ValueError("y_true and probs must be non-empty and equal length")
    return sum((float(y) - p) ** 2 for y, p in zip(y_true, probs)) / len(y_true)
