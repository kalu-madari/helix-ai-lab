"""Cell-level and gene-level QC metric computation."""

from __future__ import annotations

from typing import Dict, List, Sequence

MIN_GENES_PER_CELL = 200
MAX_MITO_PCT = 12.0


def cell_qc_metrics(
    counts: Sequence[float],
    mito_indices: Sequence[int],
) -> Dict[str, float]:
    """Compute total UMI counts, detected genes, and mitochondrial fraction."""
    total = float(sum(counts))
    detected = float(sum(1 for c in counts if c > 0))
    mito_sum = float(sum(counts[i] for i in mito_indices if 0 <= i < len(counts)))
    mito_pct = (100.0 * mito_sum / total) if total > 0 else 0.0
    return {
        "total_counts": total,
        "n_genes": detected,
        "mito_pct": mito_pct,
    }


def pass_cell_qc(
    metrics: Dict[str, float],
    min_genes: int = MIN_GENES_PER_CELL,
    max_mito_pct: float = MAX_MITO_PCT,
) -> bool:
    return metrics.get("n_genes", 0.0) >= min_genes and metrics.get("mito_pct", 100.0) <= max_mito_pct


def filter_cells_by_qc(
    matrix: Sequence[Sequence[float]],
    mito_indices: Sequence[int],
    min_genes: int = MIN_GENES_PER_CELL,
    max_mito_pct: float = MAX_MITO_PCT,
) -> List[int]:
    """Return indices of cells passing QC thresholds."""
    keep: List[int] = []
    for idx, row in enumerate(matrix):
        if pass_cell_qc(cell_qc_metrics(row, mito_indices), min_genes, max_mito_pct):
            keep.append(idx)
    return keep
