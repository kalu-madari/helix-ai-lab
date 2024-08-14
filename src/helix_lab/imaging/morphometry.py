"""Cell mask morphometric feature calculations."""

from __future__ import annotations

import math


def circularity(area: float, perimeter: float) -> float:
    """Isoperimetric quotient circularity in [0, 1]."""
    if area <= 0.0 or perimeter <= 0.0:
        return 0.0
    return min(1.0, (4.0 * math.pi * area) / (perimeter * perimeter))
