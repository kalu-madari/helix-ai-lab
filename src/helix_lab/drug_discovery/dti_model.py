"""Drug-target interaction affinity loss and ranking metrics."""

from __future__ import annotations

from typing import Sequence

DEFAULT_HUBER_DELTA = 1.1


def huber_loss(
    y_true: Sequence[float],
    y_pred: Sequence[float],
    delta: float = DEFAULT_HUBER_DELTA,
) -> float:
    """Mean Huber loss for robust pKd / pIC50 regression."""
    if len(y_true) != len(y_pred) or not y_true:
        raise ValueError("y_true and y_pred must be non-empty and equal length")
    total = 0.0
    for yt, yp in zip(y_true, y_pred):
        err = abs(yt - yp)
        if err <= delta:
            total += 0.5 * err * err
        else:
            total += delta * (err - 0.5 * delta)
    return total / len(y_true)
