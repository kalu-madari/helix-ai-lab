"""Pairwise dynamic programming alignment (Smith-Waterman local score)."""

from __future__ import annotations

DEFAULT_MATCH = 2
DEFAULT_MISMATCH = -1
DEFAULT_GAP = -2


def smith_waterman_score(
    seq_a: str,
    seq_b: str,
    match: int = DEFAULT_MATCH,
    mismatch: int = DEFAULT_MISMATCH,
    gap: int = DEFAULT_GAP,
) -> int:
    """Return optimal Smith-Waterman local alignment score."""
    a = seq_a.upper()
    b = seq_b.upper()
    m, n = len(a), len(b)
    if m == 0 or n == 0:
        return 0
    prev = [0] * (n + 1)
    best = 0
    for i in range(1, m + 1):
        curr = [0] * (n + 1)
        ai = a[i - 1]
        for j in range(1, n + 1):
            diag = prev[j - 1] + (match if ai == b[j - 1] else mismatch)
            up = prev[j] + gap
            left = curr[j - 1] + gap
            val = max(0, diag, up, left)
            curr[j] = val
            if val > best:
                best = val
        prev = curr
    return best
