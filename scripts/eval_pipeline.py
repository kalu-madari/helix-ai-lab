#!/usr/bin/env python3
"""Validate configuration loading for all domain pipelines."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from helix_lab.core.config import load_simple_yaml


def main() -> None:
    for cfg_path in sorted((ROOT / "configs").glob("*.yaml")):
        cfg = load_simple_yaml(cfg_path)
        print(f"{cfg_path.name}: {len(cfg)} keys")


if __name__ == "__main__":
    main()
