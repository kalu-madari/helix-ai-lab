"""Residue contact map construction and symmetrization."""

from __future__ import annotations

import math
from typing import List, Sequence, Tuple

CONTACT_THRESHOLD_ANGSTROM = 8.0
MIN_SEQ_SEPARATION = 6


def ca_distance_matrix(coords: Sequence[Tuple[float, float, float]]) -> List[List[float]]:
    """Compute pairwise Euclidean distance matrix from CA atom coordinates."""
    n = len(coords)
    mat = [[0.0] * n for _ in range(n)]
    for i in range(n):
        x1, y1, z1 = coords[i]
        for j in range(i + 1, n):
            x2, y2, z2 = coords[j]
            d = math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2 + (z1 - z2) ** 2)
            mat[i][j] = d
            mat[j][i] = d
    return mat


def symmetrize_prob_map(probs: Sequence[Sequence[float]]) -> List[List[float]]:
    """Average upper and lower triangles and zero the diagonal."""
    n = len(probs)
    out = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            val = 0.5 * (probs[i][j] + probs[j][i])
            out[i][j] = val
            out[j][i] = val
    return out


def precision_at_l(
    pred_probs: Sequence[Sequence[float]],
    true_dists: Sequence[Sequence[float]],
    threshold: float = CONTACT_THRESHOLD_ANGSTROM,
    min_sep: int = MIN_SEQ_SEPARATION,
) -> float:
    """Compute top-L long-range contact precision."""
    n = len(pred_probs)
    if n == 0:
        return 0.0
    pairs: List[Tuple[float, int, int]] = []
    for i in range(n):
        for j in range(i + min_sep, n):
            pairs.append((pred_probs[i][j], i, j))
    if not pairs:
        return 0.0
    pairs.sort(key=lambda t: t[0], reverse=True)
    top_k = pairs[:n]
    hits = sum(1 for _, i, j in top_k if true_dists[i][j] <= threshold)
    return hits / len(top_k)
