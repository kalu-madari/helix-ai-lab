"""Sliding-window microscopy tile coordinate generator."""

from __future__ import annotations

from typing import List, Tuple

DEFAULT_TILE_SIZE = 256
DEFAULT_OVERLAP = 64


def generate_tile_coords(
    height: int,
    width: int,
    tile_size: int = DEFAULT_TILE_SIZE,
    overlap: int = DEFAULT_OVERLAP,
) -> List[Tuple[int, int, int, int]]:
    """Return (y0, x0, y1, x1) tile boxes covering an image."""
    if tile_size <= 0 or overlap >= tile_size:
        raise ValueError("Invalid tile_size/overlap configuration")
    stride = tile_size - overlap
    boxes: List[Tuple[int, int, int, int]] = []
    for y in range(0, max(height, 1), stride):
        y1 = min(y + tile_size, height)
        y0 = max(0, y1 - tile_size)
        for x in range(0, max(width, 1), stride):
            x1 = min(x + tile_size, width)
            x0 = max(0, x1 - tile_size)
            box = (y0, x0, y1, x1)
            if box not in boxes:
                boxes.append(box)
    return boxes
