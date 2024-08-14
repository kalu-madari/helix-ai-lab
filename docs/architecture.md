# Architecture Overview

`helix-ai-lab` is structured as a modular monorepo where each life-science domain exposes pure, testable Python functions with minimal runtime dependencies so pipelines remain runnable on constrained hardware as well as GPU clusters.

## Design Principles

1. **Deterministic Seeds**: Every stochastic routine routes through `helix_lab.core.reproducibility`.
2. **Numerical Stability**: Log-space transforms, epsilon guards, and explicit zero-variance checks across omics and survival estimators.
3. **Config-Driven Experiments**: Domain hyperparameters live in `configs/*.yaml` and outcomes are recorded in `experiments/runs.jsonl`.
4. **Zero-Leakage Evaluation**: Cohort splits and target-scaffold groupings are validated before scoring.
