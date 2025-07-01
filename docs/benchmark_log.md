# Benchmark Log

| Date | Module | Metric | Score | Notes |
|---|---|---|---|---|
| 2025-05-10 | imaging | dice_score | 0.9454 | tune min cell area filter for confluent brightfield frames (ima-08475) |
| 2025-05-10 | scrna | silhouette_score | 0.9614 | update HVG selection budget for atlas integration (scr-08479) |
| 2025-05-10 | scrna | silhouette_score | 0.9640 | update HVG selection budget for atlas integration (scr-08481) |
| 2025-05-10 | drug | pearson_r_pKd | 0.9645 | optimize bitmask Tanimoto screen for virtual library pass (dru-08497) |
| 2025-05-11 | scrna | silhouette_score | 0.9650 | tighten mitochondrial fraction cutoff for PBMC batches (scr-08502) |
| 2025-05-11 | bio_rag | recall@10 | 0.9650 | expand MeSH synonym matching for oncology drug aliases (bio-08505) |
| 2025-05-11 | protein | contact_precision@L | 0.9650 | adjust CA distance cutoff for long-range contact recall (pro-08513) |
| 2025-05-11 | genomics | variant_f1 | 0.9640 | tighten strand bias ceiling for low-VAF somatic calls (gen-08515) |
| 2025-05-11 | clinical | c_index | 0.9650 | handle tied censoring timestamps in C-index numerator (cli-08523) |
| 2025-05-11 | clinical | c_index | 0.9607 | adjust Brier calibration horizon to 36-month survival (cli-08529) |
| 2025-05-12 | drug | pearson_r_pKd | 0.9615 | update Lipinski/Veber screening thresholds for macrocycles (dru-08560) |
| 2025-05-12 | clinical | c_index | 0.9600 | re-evaluate proportional hazards residuals after scaling (cli-08564) |
| 2025-05-13 | imaging | dice_score | 0.9566 | refine Otsu histogram bins for low-contrast nuclei (ima-08590) |
| 2025-05-14 | drug | pearson_r_pKd | 0.9634 | calibrate learning rate on PDBbind refined set (dru-08596) |
| 2025-05-16 | scrna | silhouette_score | 0.9650 | update HVG selection budget for atlas integration (scr-08628) |
| 2025-05-16 | clinical | c_index | 0.9650 | adjust Brier calibration horizon to 36-month survival (cli-08629) |
| 2025-05-17 | scrna | silhouette_score | 0.9650 | guard z-score scaling against zero-variance genes (scr-08654) |
| 2025-05-17 | bio_rag | recall@10 | 0.9609 | update hybrid rerank alpha blending MeSH + lexical score (bio-08669) |
| 2025-05-18 | imaging | dice_score | 0.9527 | benchmark 256px vs 384px patch throughput on WSI crops (ima-08713) |
| 2025-05-18 | genomics | variant_f1 | 0.9638 | tighten strand bias ceiling for low-VAF somatic calls (gen-08722) |
| 2025-05-18 | imaging | dice_score | 0.9619 | refine Otsu histogram bins for low-contrast nuclei (ima-08733) |
| 2025-05-18 | imaging | dice_score | 0.9630 | adjust tile overlap to eliminate boundary segmentation seams (ima-08735) |
| 2025-05-19 | drug | pearson_r_pKd | 0.9650 | calibrate learning rate on PDBbind refined set (dru-08757) |
| 2025-05-19 | scrna | silhouette_score | 0.9612 | adjust min_genes filter to drop empty droplets (scr-08758) |
| 2025-05-21 | imaging | dice_score | 0.9617 | refine Otsu histogram bins for low-contrast nuclei (ima-08802) |
| 2025-05-21 | clinical | c_index | 0.9597 | tune L2 penalty for high-dimensional gene signature Cox model (cli-08803) |
| 2025-05-21 | drug | pearson_r_pKd | 0.9650 | update Lipinski/Veber screening thresholds for macrocycles (dru-08823) |
| 2025-05-21 | scrna | silhouette_score | 0.9614 | tune CPM target sum for sparse ATAC/RNA co-assays (scr-08832) |
| 2025-05-22 | scrna | silhouette_score | 0.9577 | adjust min_genes filter to drop empty droplets (scr-08838) |
| 2025-05-22 | genomics | variant_f1 | 0.9639 | tune k-mer window size for promoter methylation scan (gen-08861) |
| 2025-05-23 | scrna | silhouette_score | 0.9572 | tune CPM target sum for sparse ATAC/RNA co-assays (scr-08876) |
| 2025-05-23 | protein | contact_precision@L | 0.9650 | sweep learning rate decay for evoformer lite block (pro-08886) |
| 2025-05-23 | genomics | variant_f1 | 0.9650 | refine CpG observed/expected ratio cutoff (gen-08909) |
| 2025-05-24 | protein | contact_precision@L | 0.9630 | update recycle count preset for multimer evaluation (pro-08947) |
| 2025-05-25 | protein | contact_precision@L | 0.9643 | adjust CA distance cutoff for long-range contact recall (pro-08948) |
| 2025-05-25 | imaging | dice_score | 0.9650 | benchmark 256px vs 384px patch throughput on WSI crops (ima-08958) |
| 2025-05-25 | protein | contact_precision@L | 0.9621 | adjust CA distance cutoff for long-range contact recall (pro-08972) |
| 2025-05-25 | bio_rag | recall@10 | 0.9638 | benchmark token chunking latency on baseline corpus (bio-08978) |
| 2025-05-26 | genomics | variant_f1 | 0.9650 | tune k-mer window size for promoter methylation scan (gen-08999) |
| 2025-05-26 | genomics | variant_f1 | 0.9650 | profile Smith-Waterman banding for indel flank checks (gen-09004) |
| 2025-05-27 | genomics | variant_f1 | 0.9639 | refine CpG observed/expected ratio cutoff (gen-09018) |
| 2025-05-27 | scrna | silhouette_score | 0.9576 | adjust min_genes filter to drop empty droplets (scr-09020) |
| 2025-05-27 | scrna | silhouette_score | 0.9611 | adjust min_genes filter to drop empty droplets (scr-09026) |
| 2025-05-27 | clinical | c_index | 0.9650 | update risk tertile stratification on held-out cohort (cli-09046) |
| 2025-05-28 | bio_rag | recall@10 | 0.9650 | benchmark token chunking latency on baseline corpus (bio-09049) |
| 2025-05-28 | genomics | variant_f1 | 0.9650 | tighten strand bias ceiling for low-VAF somatic calls (gen-09061) |
| 2025-05-28 | imaging | dice_score | 0.9643 | refine Otsu histogram bins for low-contrast nuclei (ima-09082) |
| 2025-05-29 | drug | pearson_r_pKd | 0.9615 | tune Morgan fingerprint radius for kinase scaffold split (dru-09104) |
| 2025-05-29 | clinical | c_index | 0.9626 | adjust Brier calibration horizon to 36-month survival (cli-09118) |
| 2025-06-01 | protein | contact_precision@L | 0.9650 | sweep learning rate decay for evoformer lite block (pro-09149) |
| 2025-06-01 | imaging | dice_score | 0.9650 | adjust tile overlap to eliminate boundary segmentation seams (ima-09152) |
| 2025-06-01 | clinical | c_index | 0.9621 | re-evaluate proportional hazards residuals after scaling (cli-09166) |
| 2025-06-01 | drug | pearson_r_pKd | 0.9613 | sweep batch size for DTI cross-attention baseline (dru-09175) |
| 2025-06-02 | drug | pearson_r_pKd | 0.9650 | sweep batch size for DTI cross-attention baseline (dru-09207) |
| 2025-06-05 | bio_rag | recall@10 | 0.9630 | benchmark token chunking latency on baseline corpus (bio-09244) |
| 2025-06-06 | clinical | c_index | 0.9650 | refine minimum cohort size check for subgroup analysis (cli-09271) |
| 2025-06-06 | clinical | c_index | 0.9645 | tune L2 penalty for high-dimensional gene signature Cox model (cli-09272) |
| 2025-06-06 | clinical | c_index | 0.9650 | re-evaluate proportional hazards residuals after scaling (cli-09276) |
| 2025-06-06 | drug | pearson_r_pKd | 0.9637 | optimize bitmask Tanimoto screen for virtual library pass (dru-09280) |
| 2025-06-06 | bio_rag | recall@10 | 0.9605 | tune BM25 k1/b saturation params for PubMed abstracts (bio-09304) |
| 2025-06-07 | drug | pearson_r_pKd | 0.9603 | calibrate learning rate on PDBbind refined set (dru-09328) |
| 2025-06-08 | genomics | variant_f1 | 0.9650 | tune k-mer window size for promoter methylation scan (gen-09333) |
| 2025-06-08 | scrna | silhouette_score | 0.9618 | refine ambient RNA threshold on tumor microenvironment split (scr-09335) |
| 2025-06-10 | clinical | c_index | 0.9610 | re-evaluate proportional hazards residuals after scaling (cli-09381) |
| 2025-06-11 | protein | contact_precision@L | 0.9649 | sweep learning rate decay for evoformer lite block (pro-09395) |
| 2025-06-11 | protein | contact_precision@L | 0.9650 | update recycle count preset for multimer evaluation (pro-09416) |
| 2025-06-11 | imaging | dice_score | 0.9601 | refine Otsu histogram bins for low-contrast nuclei (ima-09419) |
| 2025-06-12 | imaging | dice_score | 0.9630 | tune min cell area filter for confluent brightfield frames (ima-09425) |
| 2025-06-12 | genomics | variant_f1 | 0.9650 | update base quality floor for nanopore polish pass (gen-09446) |
| 2025-06-12 | bio_rag | recall@10 | 0.9579 | tune BM25 k1/b saturation params for PubMed abstracts (bio-09458) |
| 2025-06-12 | protein | contact_precision@L | 0.9629 | adjust CA distance cutoff for long-range contact recall (pro-09461) |
| 2025-06-12 | clinical | c_index | 0.9650 | re-evaluate proportional hazards residuals after scaling (cli-09462) |
| 2025-06-14 | genomics | variant_f1 | 0.9612 | update base quality floor for nanopore polish pass (gen-09487) |
| 2025-06-15 | imaging | dice_score | 0.9637 | benchmark 256px vs 384px patch throughput on WSI crops (ima-09529) |
| 2025-06-16 | protein | contact_precision@L | 0.9586 | tune MSA depth ceiling for orphan target families (pro-09560) |
| 2025-06-17 | imaging | dice_score | 0.9621 | adjust tile overlap to eliminate boundary segmentation seams (ima-09576) |
| 2025-06-17 | imaging | dice_score | 0.9650 | tune min cell area filter for confluent brightfield frames (ima-09591) |
| 2025-06-17 | clinical | c_index | 0.9612 | re-evaluate proportional hazards residuals after scaling (cli-09596) |
| 2025-06-18 | scrna | silhouette_score | 0.9636 | tighten mitochondrial fraction cutoff for PBMC batches (scr-09605) |
| 2025-06-18 | imaging | dice_score | 0.9587 | tighten circularity threshold for mitotic cell rejection (ima-09617) |
| 2025-06-18 | drug | pearson_r_pKd | 0.9554 | calibrate learning rate on PDBbind refined set (dru-09619) |
| 2025-06-18 | imaging | dice_score | 0.9554 | tune min cell area filter for confluent brightfield frames (ima-09624) |
| 2025-06-18 | genomics | variant_f1 | 0.9650 | profile Smith-Waterman banding for indel flank checks (gen-09633) |
| 2025-06-18 | imaging | dice_score | 0.9628 | adjust tile overlap to eliminate boundary segmentation seams (ima-09635) |
| 2025-06-19 | scrna | silhouette_score | 0.9641 | guard z-score scaling against zero-variance genes (scr-09657) |
| 2025-06-19 | drug | pearson_r_pKd | 0.9650 | calibrate learning rate on PDBbind refined set (dru-09681) |
| 2025-06-20 | scrna | silhouette_score | 0.9650 | update HVG selection budget for atlas integration (scr-09697) |
| 2025-06-20 | protein | contact_precision@L | 0.9616 | update recycle count preset for multimer evaluation (pro-09703) |
| 2025-06-21 | genomics | variant_f1 | 0.9626 | tighten strand bias ceiling for low-VAF somatic calls (gen-09731) |
| 2025-06-21 | genomics | variant_f1 | 0.9650 | refine CpG observed/expected ratio cutoff (gen-09732) |
| 2025-06-21 | imaging | dice_score | 0.9592 | tighten circularity threshold for mitotic cell rejection (ima-09733) |
| 2025-06-21 | protein | contact_precision@L | 0.9650 | refine dropout schedule on CAMEO validation split (pro-09755) |
| 2025-06-21 | scrna | silhouette_score | 0.9650 | guard z-score scaling against zero-variance genes (scr-09762) |
| 2025-06-21 | protein | contact_precision@L | 0.9563 | update recycle count preset for multimer evaluation (pro-09770) |
| 2025-06-22 | protein | contact_precision@L | 0.9634 | refine dropout schedule on CAMEO validation split (pro-09792) |
| 2025-06-23 | scrna | silhouette_score | 0.9602 | tune CPM target sum for sparse ATAC/RNA co-assays (scr-09817) |
| 2025-06-23 | protein | contact_precision@L | 0.9650 | tune MSA depth ceiling for orphan target families (pro-09834) |
| 2025-06-23 | protein | contact_precision@L | 0.9650 | sweep learning rate decay for evoformer lite block (pro-09841) |
| 2025-06-24 | imaging | dice_score | 0.9650 | refine Otsu histogram bins for low-contrast nuclei (ima-09862) |
| 2025-06-24 | protein | contact_precision@L | 0.9650 | refine dropout schedule on CAMEO validation split (pro-09872) |
| 2025-06-25 | bio_rag | recall@10 | 0.9583 | refine top-k cutoff for citation grounding verifier (bio-09889) |
| 2025-06-25 | imaging | dice_score | 0.9650 | update intensity clipping quantiles for stain normalization (ima-09894) |
| 2025-06-25 | drug | pearson_r_pKd | 0.9638 | tune Morgan fingerprint radius for kinase scaffold split (dru-09896) |
| 2025-06-25 | clinical | c_index | 0.9589 | refine minimum cohort size check for subgroup analysis (cli-09901) |
| 2025-06-27 | protein | contact_precision@L | 0.9650 | sweep learning rate decay for evoformer lite block (pro-09911) |
| 2025-06-27 | imaging | dice_score | 0.9624 | tighten circularity threshold for mitotic cell rejection (ima-09914) |
| 2025-06-27 | bio_rag | recall@10 | 0.9602 | adjust abstract chunk overlap for method-section context (bio-09928) |
| 2025-06-27 | clinical | c_index | 0.9561 | tune L2 penalty for high-dimensional gene signature Cox model (cli-09941) |
| 2025-06-28 | imaging | dice_score | 0.9614 | tune min cell area filter for confluent brightfield frames (ima-09949) |
| 2025-06-28 | bio_rag | recall@10 | 0.9628 | refine top-k cutoff for citation grounding verifier (bio-09957) |
| 2025-06-28 | protein | contact_precision@L | 0.9587 | refine dropout schedule on CAMEO validation split (pro-09958) |
| 2025-06-29 | bio_rag | recall@10 | 0.9626 | adjust abstract chunk overlap for method-section context (bio-09980) |
| 2025-06-29 | imaging | dice_score | 0.9615 | update intensity clipping quantiles for stain normalization (ima-10000) |
| 2025-06-29 | drug | pearson_r_pKd | 0.9586 | adjust Huber delta for noisy BindingDB IC50 labels (dru-10003) |
| 2025-06-30 | protein | contact_precision@L | 0.9645 | sweep learning rate decay for evoformer lite block (pro-10017) |
| 2025-06-30 | clinical | c_index | 0.9594 | re-evaluate proportional hazards residuals after scaling (cli-10022) |
| 2025-06-30 | scrna | silhouette_score | 0.9571 | refine ambient RNA threshold on tumor microenvironment split (scr-10033) |
| 2025-06-30 | protein | contact_precision@L | 0.9650 | update recycle count preset for multimer evaluation (pro-10038) |
| 2025-06-30 | scrna | silhouette_score | 0.9631 | tighten mitochondrial fraction cutoff for PBMC batches (scr-10040) |
| 2025-07-01 | scrna | silhouette_score | 0.9611 | tune CPM target sum for sparse ATAC/RNA co-assays (scr-10047) |
