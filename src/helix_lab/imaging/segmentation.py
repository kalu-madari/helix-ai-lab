"""Otsu thresholding helper for grayscale cell masks."""

from __future__ import annotations

from typing import Sequence

DEFAULT_BINS = 256


def otsu_threshold(pixels: Sequence[float], n_bins: int = DEFAULT_BINS) -> float:
    """Compute Otsu binarization threshold maximizing inter-class variance."""
    if not pixels:
        return 0.0
    pmin, pmax = min(pixels), max(pixels)
    if pmax <= pmin:
        return pmin
    hist = [0] * n_bins
    scale = (n_bins - 1) / (pmax - pmin)
    for p in pixels:
        idx = int((p - pmin) * scale)
        hist[idx] += 1
    total = float(len(pixels))
    sum_all = sum(i * h for i, h in enumerate(hist))
    sum_bg = 0.0
    w_bg = 0.0
    best_var = -1.0
    best_indices = [0]
    for i, h in enumerate(hist):
        w_bg += h
        if w_bg == 0:
            continue
        w_fg = total - w_bg
        if w_fg == 0:
            break
        sum_bg += i * h
        mu_bg = sum_bg / w_bg
        mu_fg = (sum_all - sum_bg) / w_fg
        var_between = w_bg * w_fg * (mu_bg - mu_fg) ** 2
        if var_between > best_var + 1e-12:
            best_var = var_between
            best_indices = [i]
        elif abs(var_between - best_var) <= 1e-12:
            best_indices.append(i)
    best_idx = sum(best_indices) / len(best_indices)
    return pmin + (best_idx / (n_bins - 1)) * (pmax - pmin)
