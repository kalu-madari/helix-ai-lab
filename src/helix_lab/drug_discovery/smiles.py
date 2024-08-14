"""Regex-based SMILES tokenizer."""

from __future__ import annotations

import re
from typing import List

SMILES_TOKEN_RE = re.compile(
    r"(\[[^\]]+\]|Br?|Cl?|N|O|S|P|F|I|b|c|n|o|s|p|\(|\)|\.|=|#|-|\+|\\|/|:|~|@|\?|>|\*|\$|\%[0-9]{2}|[0-9])"
)


def tokenize_smiles(smiles: str) -> List[str]:
    """Split a SMILES string into chemical tokens."""
    return SMILES_TOKEN_RE.findall(smiles.strip())
