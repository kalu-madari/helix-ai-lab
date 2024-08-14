#!/usr/bin/env python3
"""Screen example compounds with Lipinski/Veber rules."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from helix_lab.drug_discovery.descriptors import MolecularProperties, is_drug_like


def main() -> None:
    panel = {
        "aspirin_like": MolecularProperties(mw=180.2, logp=1.2, hbd=1, hba=4, rot_bonds=3, tpsa=63.6),
        "macrocycle_like": MolecularProperties(mw=840.5, logp=6.3, hbd=7, hba=12, rot_bonds=14, tpsa=210.0),
    }
    for name, props in panel.items():
        print(f"{name}: drug_like={is_drug_like(props)}")


if __name__ == "__main__":
    main()
