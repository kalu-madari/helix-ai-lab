"""Library-size normalization and log1p scaling for scRNA-seq matrices."""

from __future__ import annotations

import math
from typing import List, Sequence

DEFAULT_TARGET_SUM = 10000.0


def cpm_log1p(
    counts: Sequence[float],
    target_sum: float = DEFAULT_TARGET_SUM,
) -> List[float]:
    """Normalize a single cell vector to target_sum and apply log1p."""
    total = float(sum(counts))
    if total <= 0.0:
        return [0.0 for _ in counts]
    scale = target_sum / total
    return [math.log1p(max(c, 0.0) * scale) for c in counts]


def zscore_gene(values: Sequence[float], eps: float = 1e-8) -> List[float]:
    """Z-score a gene expression vector with zero-variance protection."""
    n = len(values)
    if n == 0:
        return []
    mu = sum(values) / n
    var = sum((v - mu) ** 2 for v in values) / n
    sd = math.sqrt(var)
    if sd < eps:
        return [0.0 for _ in values]
    return [(v - mu) / sd for v in values]
