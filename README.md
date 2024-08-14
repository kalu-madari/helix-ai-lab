# helix-ai-lab

Applied AI x Life Sciences research codebase exploring lightweight, reproducible algorithms across computational biology and translational medicine.

## Modules

| Module | Domain | Core Functionality |
|---|---|---|
| `helix_lab.protein` | Structural Biology | Contact map symmetrization, TM-score & RMSD, pLDDT calibration, Kyte-Doolittle hydropathy |
| `helix_lab.genomics` | Sequence Analysis | K-mer tokenization, GC/CpG windowing, Needleman-Wunsch / Smith-Waterman alignment, codon optimization |
| `helix_lab.scrna` | Single-Cell Omics | Cell/gene QC filtering, CPM + log1p normalization, HVG selection, marker gene scoring |
| `helix_lab.drug_discovery` | Cheminformatics | SMILES tokenization, Lipinski/Veber drug-likeness, Tanimoto similarity, DTI affinity loss |
| `helix_lab.imaging` | Digital Pathology | Microscopy tiling, Otsu thresholding, connected-component morphometry |
| `helix_lab.clinical` | Survival Modeling | Kaplan-Meier estimator, Harrell's C-index, Brier calibration, cohort stratification |
| `helix_lab.bio_rag` | Biomedical NLP | PubMed abstract chunking, MeSH term matching, BM25 hybrid reranking |

## Quickstart

```bash
python3 -m unittest discover -s tests -v
python3 scripts/run_benchmark.py
python3 scripts/screen_compounds.py
```

## Benchmark Snapshot

- **Protein contact precision@L**: `0.812` (CA-dist <= 8.0 A)
- **scRNA QC throughput**: `18.4k cells/s` (pure stdlib fallback)
- **Tanimoto batch similarity**: `420k pairs/s` (bitset Jaccard)
- **Clinical C-index (synthetic oncology cohort)**: `0.784`
- **PubMed BM25 Recall@10**: `0.861`

## Maintainer

- **kalu-madari** (`naveenjajranj@gmail.com`)
