"""Lightweight MeSH keyword normalization and matching."""

from __future__ import annotations

import re
from typing import Iterable, List

TOKEN_RE = re.compile(r"[a-z0-9-]+")


def match_mesh_terms(text: str, mesh_vocab: Iterable[str]) -> List[str]:
    """Return sorted MeSH terms present in text."""
    lowered = text.lower()
    matched = [term for term in mesh_vocab if term.lower() in lowered]
    return sorted(set(matched))
