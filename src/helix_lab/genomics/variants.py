"""Variant calling QC filters."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List

MIN_DEPTH = 20
MIN_VAF = 0.12
MAX_STRAND_BIAS = 60.0
MIN_BASE_QUAL = 25.0


@dataclass(frozen=True)
class VariantRecord:
    chrom: str
    pos: int
    ref: str
    alt: str
    depth: int
    alt_count: int
    strand_bias: float
    base_qual: float

    @property
    def vaf(self) -> float:
        return (self.alt_count / self.depth) if self.depth > 0 else 0.0


def filter_variants(
    records: Iterable[VariantRecord],
    min_depth: int = MIN_DEPTH,
    min_vaf: float = MIN_VAF,
    max_strand_bias: float = MAX_STRAND_BIAS,
    min_base_qual: float = MIN_BASE_QUAL,
) -> List[VariantRecord]:
    """Filter candidate SNVs/indels by depth, allele fraction, and quality."""
    passed: List[VariantRecord] = []
    for rec in records:
        if (
            rec.depth >= min_depth
            and rec.vaf >= min_vaf
            and rec.strand_bias <= max_strand_bias
            and rec.base_qual >= min_base_qual
        ):
            passed.append(rec)
    return passed
