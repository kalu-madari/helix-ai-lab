"""Marker gene panel scoring."""

from __future__ import annotations

from typing import Dict, Mapping, Sequence


def score_gene_sets(
    expr_by_gene: Mapping[str, float],
    panels: Mapping[str, Sequence[str]],
) -> Dict[str, float]:
    """Mean expression score per cell-type marker panel."""
    out: Dict[str, float] = {}
    for label, genes in panels.items():
        vals = [expr_by_gene[g] for g in genes if g in expr_by_gene]
        out[label] = (sum(vals) / len(vals)) if vals else 0.0
    return out
