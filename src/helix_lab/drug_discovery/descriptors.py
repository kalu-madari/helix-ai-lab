"""Rule-of-Five (Lipinski) and Veber drug-likeness evaluators."""

from __future__ import annotations

from dataclasses import dataclass

MAX_MW = 500.0
MAX_LOGP = 5.0
MAX_HBD = 5
MAX_HBA = 10
MAX_ROT_BONDS = 10
MAX_TPSA = 140.0


@dataclass(frozen=True)
class MolecularProperties:
    mw: float
    logp: float
    hbd: int
    hba: int
    rot_bonds: int = 0
    tpsa: float = 0.0


def lipinski_violations(props: MolecularProperties) -> int:
    """Count Lipinski Rule-of-Five violations."""
    violations = 0
    if props.mw > MAX_MW:
        violations += 1
    if props.logp > MAX_LOGP:
        violations += 1
    if props.hbd > MAX_HBD:
        violations += 1
    if props.hba > MAX_HBA:
        violations += 1
    return violations


def is_drug_like(props: MolecularProperties, max_violations: int = 1) -> bool:
    return lipinski_violations(props) <= max_violations and props.rot_bonds <= MAX_ROT_BONDS and props.tpsa <= MAX_TPSA
