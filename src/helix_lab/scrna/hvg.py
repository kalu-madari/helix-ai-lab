"""Highly variable gene (HVG) selection by dispersion."""

from __future__ import annotations

from typing import List, Sequence, Tuple


def select_top_hvgs(
    matrix: Sequence[Sequence[float]],
    top_n: int = 2000,
    eps: float = 1e-8,
) -> List[Tuple[int, float]]:
    """Rank genes by Fano factor (variance / mean) and return top_n indices."""
    if not matrix or not matrix[0]:
        return []
    n_cells = len(matrix)
    n_genes = len(matrix[0])
    scores: List[Tuple[int, float]] = []
    for g in range(n_genes):
        vals = [matrix[c][g] for c in range(n_cells)]
        mu = sum(vals) / n_cells
        if mu < eps:
            scores.append((g, 0.0))
            continue
        var = sum((v - mu) ** 2 for v in vals) / n_cells
        scores.append((g, var / mu))
    scores.sort(key=lambda t: t[1], reverse=True)
    return scores[:top_n]
