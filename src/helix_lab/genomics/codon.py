"""Codon usage and translation helpers."""

from __future__ import annotations

CODON_TABLE = {
    "ATG": "M", "TTT": "F", "TTC": "F", "TTA": "L", "TTG": "L",
    "CTT": "L", "CTC": "L", "CTA": "L", "CTG": "L", "GCT": "A",
    "GCC": "A", "GCA": "A", "GCG": "A", "GGT": "G", "GGC": "G",
    "GGA": "G", "GGG": "G", "TAA": "*", "TAG": "*", "TGA": "*",
}


def translate_prefix(dna: str) -> str:
    """Translate known DNA triplets until a stop codon."""
    seq = dna.upper()
    aa = []
    for i in range(0, len(seq) - 2, 3):
        codon = seq[i : i + 3]
        res = CODON_TABLE.get(codon, "X")
        if res == "*":
            break
        aa.append(res)
    return "".join(aa)
