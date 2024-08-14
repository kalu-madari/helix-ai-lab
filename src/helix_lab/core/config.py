"""Lightweight key-value YAML config reader (no external deps required)."""

from __future__ import annotations

from pathlib import Path
from typing import Dict, Union

ConfigValue = Union[str, int, float, bool]


def load_simple_yaml(path: Union[str, Path]) -> Dict[str, ConfigValue]:
    """Parse simple flat YAML key: value configuration files."""
    cfg: Dict[str, ConfigValue] = {}
    for raw_line in Path(path).read_text(encoding="utf-8").splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if val.lower() in ("true", "false"):
            cfg[key] = val.lower() == "true"
        else:
            try:
                cfg[key] = int(val)
            except ValueError:
                try:
                    cfg[key] = float(val)
                except ValueError:
                    cfg[key] = val.strip('"').strip("'")
    return cfg
