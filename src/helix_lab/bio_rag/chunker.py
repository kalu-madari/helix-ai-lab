"""Word-window abstract chunking with overlap."""

from __future__ import annotations

from typing import List

DEFAULT_CHUNK_SIZE = 180
DEFAULT_OVERLAP = 30


def chunk_words(
    text: str,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    overlap: int = DEFAULT_OVERLAP,
) -> List[str]:
    words = text.split()
    if not words:
        return []
    if chunk_size <= 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk_size/overlap")
    step = chunk_size - overlap
    chunks: List[str] = []
    for start in range(0, len(words), step):
        part = words[start : start + chunk_size]
        chunks.append(" ".join(part))
        if start + chunk_size >= len(words):
            break
    return chunks
