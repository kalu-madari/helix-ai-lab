"""Deterministic seed management."""

from __future__ import annotations

import random

DEFAULT_SEED = 42


def seed_everything(seed: int = DEFAULT_SEED) -> random.Random:
    """Seed Python RNG and return an isolated Random instance."""
    random.seed(seed)
    return random.Random(seed)
