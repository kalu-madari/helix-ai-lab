# Dataset Notes

Reference schemas and preprocessing expectations (no raw data committed to git):

- **CASP / CAMEO Protein Targets**: PDB chains filtered to resolution <= 2.5 A, CA-CA distance matrix threshold 8.0 A.
- **PBMC 10k / Tabula Sapiens (scRNA-seq)**: Raw UMI counts, min 200 genes/cell, max 15% mitochondrial fraction.
- **PDBbind / BindingDB (DTI)**: SMILES canonicalized, log-transformed pKd/pIC50 labels, Bemis-Murcko scaffold split.
- **TCGA Clinical Cohorts**: Overall survival time in months, binary event indicator (`1=event`, `0=censored`).
- **PubMed Baseline Abstracts**: Title + abstract sections with MeSH headings and PMID provenance.
