# Benchmark Log

| Date | Module | Metric | Score | Notes |
|---|---|---|---|---|
| 2025-03-26 | drug | pearson_r_pKd | 0.9601 | tune Morgan fingerprint radius for kinase scaffold split (dru-07041) |
| 2025-03-26 | scrna | silhouette_score | 0.9617 | update HVG selection budget for atlas integration (scr-07042) |
| 2025-03-26 | scrna | silhouette_score | 0.9572 | guard z-score scaling against zero-variance genes (scr-07055) |
| 2025-03-26 | protein | contact_precision@L | 0.9611 | tune MSA depth ceiling for orphan target families (pro-07060) |
| 2025-03-26 | clinical | c_index | 0.9626 | tune L2 penalty for high-dimensional gene signature Cox model (cli-07069) |
| 2025-03-27 | drug | pearson_r_pKd | 0.9642 | adjust Huber delta for noisy BindingDB IC50 labels (dru-07077) |
| 2025-03-27 | scrna | silhouette_score | 0.9574 | tighten mitochondrial fraction cutoff for PBMC batches (scr-07079) |
| 2025-03-27 | protein | contact_precision@L | 0.9633 | update recycle count preset for multimer evaluation (pro-07081) |
| 2025-03-27 | drug | pearson_r_pKd | 0.9628 | optimize bitmask Tanimoto screen for virtual library pass (dru-07084) |
| 2025-03-27 | imaging | dice_score | 0.9650 | benchmark 256px vs 384px patch throughput on WSI crops (ima-07113) |
| 2025-03-28 | bio_rag | recall@10 | 0.9650 | update hybrid rerank alpha blending MeSH + lexical score (bio-07139) |
| 2025-03-28 | clinical | c_index | 0.9602 | re-evaluate proportional hazards residuals after scaling (cli-07142) |
| 2025-03-28 | protein | contact_precision@L | 0.9628 | update recycle count preset for multimer evaluation (pro-07152) |
| 2025-03-28 | scrna | silhouette_score | 0.9650 | tighten mitochondrial fraction cutoff for PBMC batches (scr-07159) |
| 2025-03-29 | bio_rag | recall@10 | 0.9613 | update hybrid rerank alpha blending MeSH + lexical score (bio-07165) |
| 2025-03-29 | protein | contact_precision@L | 0.9650 | sweep learning rate decay for evoformer lite block (pro-07167) |
| 2025-03-29 | imaging | dice_score | 0.9650 | benchmark 256px vs 384px patch throughput on WSI crops (ima-07174) |
| 2025-03-29 | scrna | silhouette_score | 0.9650 | refine ambient RNA threshold on tumor microenvironment split (scr-07182) |
| 2025-03-30 | genomics | variant_f1 | 0.9650 | profile Smith-Waterman banding for indel flank checks (gen-07190) |
| 2025-03-30 | genomics | variant_f1 | 0.9650 | tighten strand bias ceiling for low-VAF somatic calls (gen-07217) |
| 2025-03-30 | scrna | silhouette_score | 0.9640 | tune CPM target sum for sparse ATAC/RNA co-assays (scr-07224) |
| 2025-03-31 | clinical | c_index | 0.9649 | adjust Brier calibration horizon to 36-month survival (cli-07228) |
| 2025-03-31 | imaging | dice_score | 0.9643 | benchmark 256px vs 384px patch throughput on WSI crops (ima-07243) |
| 2025-04-01 | protein | contact_precision@L | 0.9631 | adjust CA distance cutoff for long-range contact recall (pro-07268) |
| 2025-04-02 | clinical | c_index | 0.9641 | tune L2 penalty for high-dimensional gene signature Cox model (cli-07295) |
| 2025-04-02 | genomics | variant_f1 | 0.9650 | tune k-mer window size for promoter methylation scan (gen-07306) |
| 2025-04-03 | imaging | dice_score | 0.9650 | adjust tile overlap to eliminate boundary segmentation seams (ima-07330) |
| 2025-04-04 | scrna | silhouette_score | 0.9650 | tighten mitochondrial fraction cutoff for PBMC batches (scr-07369) |
| 2025-04-04 | clinical | c_index | 0.9586 | update risk tertile stratification on held-out cohort (cli-07375) |
| 2025-04-05 | genomics | variant_f1 | 0.9561 | update base quality floor for nanopore polish pass (gen-07383) |
| 2025-04-05 | clinical | c_index | 0.9573 | tune L2 penalty for high-dimensional gene signature Cox model (cli-07388) |
| 2025-04-05 | protein | contact_precision@L | 0.9650 | refine dropout schedule on CAMEO validation split (pro-07392) |
| 2025-04-05 | bio_rag | recall@10 | 0.9534 | tune BM25 k1/b saturation params for PubMed abstracts (bio-07402) |
| 2025-04-06 | protein | contact_precision@L | 0.9616 | tune MSA depth ceiling for orphan target families (pro-07427) |
| 2025-04-07 | protein | contact_precision@L | 0.9650 | calibrate pLDDT confidence threshold for disordered loops (pro-07443) |
| 2025-04-07 | clinical | c_index | 0.9624 | refine minimum cohort size check for subgroup analysis (cli-07454) |
| 2025-04-07 | imaging | dice_score | 0.9643 | refine Otsu histogram bins for low-contrast nuclei (ima-07465) |
| 2025-04-07 | imaging | dice_score | 0.9650 | adjust tile overlap to eliminate boundary segmentation seams (ima-07469) |
| 2025-04-09 | drug | pearson_r_pKd | 0.9544 | tune Morgan fingerprint radius for kinase scaffold split (dru-07512) |
| 2025-04-09 | bio_rag | recall@10 | 0.9446 | expand MeSH synonym matching for oncology drug aliases (bio-07538) |
| 2025-04-10 | clinical | c_index | 0.9620 | re-evaluate proportional hazards residuals after scaling (cli-07543) |
| 2025-04-10 | genomics | variant_f1 | 0.9600 | profile Smith-Waterman banding for indel flank checks (gen-07556) |
| 2025-04-11 | genomics | variant_f1 | 0.9650 | profile Smith-Waterman banding for indel flank checks (gen-07574) |
| 2025-04-11 | imaging | dice_score | 0.9616 | tune min cell area filter for confluent brightfield frames (ima-07585) |
| 2025-04-12 | clinical | c_index | 0.9650 | adjust Brier calibration horizon to 36-month survival (cli-07613) |
| 2025-04-12 | clinical | c_index | 0.9650 | tune L2 penalty for high-dimensional gene signature Cox model (cli-07623) |
| 2025-04-12 | drug | pearson_r_pKd | 0.9609 | calibrate learning rate on PDBbind refined set (dru-07624) |
| 2025-04-13 | drug | pearson_r_pKd | 0.9592 | optimize bitmask Tanimoto screen for virtual library pass (dru-07641) |
| 2025-04-13 | scrna | silhouette_score | 0.9647 | tighten mitochondrial fraction cutoff for PBMC batches (scr-07644) |
| 2025-04-13 | drug | pearson_r_pKd | 0.9570 | tune Morgan fingerprint radius for kinase scaffold split (dru-07648) |
| 2025-04-13 | scrna | silhouette_score | 0.9650 | update HVG selection budget for atlas integration (scr-07651) |
| 2025-04-13 | imaging | dice_score | 0.9601 | benchmark 256px vs 384px patch throughput on WSI crops (ima-07659) |
| 2025-04-13 | clinical | c_index | 0.9638 | refine minimum cohort size check for subgroup analysis (cli-07666) |
| 2025-04-13 | bio_rag | recall@10 | 0.9459 | adjust abstract chunk overlap for method-section context (bio-07668) |
| 2025-04-15 | bio_rag | recall@10 | 0.9530 | tune BM25 k1/b saturation params for PubMed abstracts (bio-07681) |
| 2025-04-16 | drug | pearson_r_pKd | 0.9590 | optimize bitmask Tanimoto screen for virtual library pass (dru-07739) |
| 2025-04-17 | clinical | c_index | 0.9645 | tune L2 penalty for high-dimensional gene signature Cox model (cli-07758) |
| 2025-04-17 | scrna | silhouette_score | 0.9620 | update HVG selection budget for atlas integration (scr-07764) |
| 2025-04-18 | clinical | c_index | 0.9650 | tune L2 penalty for high-dimensional gene signature Cox model (cli-07784) |
| 2025-04-20 | protein | contact_precision@L | 0.9647 | tune MSA depth ceiling for orphan target families (pro-07799) |
| 2025-04-20 | genomics | variant_f1 | 0.9609 | refine CpG observed/expected ratio cutoff (gen-07814) |
| 2025-04-20 | bio_rag | recall@10 | 0.9650 | refine top-k cutoff for citation grounding verifier (bio-07816) |
| 2025-04-20 | clinical | c_index | 0.9650 | tune L2 penalty for high-dimensional gene signature Cox model (cli-07830) |
| 2025-04-21 | protein | contact_precision@L | 0.9646 | refine dropout schedule on CAMEO validation split (pro-07848) |
| 2025-04-22 | genomics | variant_f1 | 0.9635 | profile Smith-Waterman banding for indel flank checks (gen-07885) |
| 2025-04-22 | protein | contact_precision@L | 0.9630 | adjust CA distance cutoff for long-range contact recall (pro-07901) |
| 2025-04-24 | scrna | silhouette_score | 0.9635 | adjust min_genes filter to drop empty droplets (scr-07941) |
| 2025-04-24 | protein | contact_precision@L | 0.9650 | sweep learning rate decay for evoformer lite block (pro-07950) |
| 2025-04-24 | imaging | dice_score | 0.9650 | refine Otsu histogram bins for low-contrast nuclei (ima-07960) |
| 2025-04-24 | clinical | c_index | 0.9650 | adjust Brier calibration horizon to 36-month survival (cli-07963) |
| 2025-04-24 | clinical | c_index | 0.9641 | refine minimum cohort size check for subgroup analysis (cli-07965) |
| 2025-04-25 | genomics | variant_f1 | 0.9596 | adjust read depth gate for amplicon hotspot panels (gen-07970) |
| 2025-04-25 | scrna | silhouette_score | 0.9649 | guard z-score scaling against zero-variance genes (scr-07975) |
| 2025-04-25 | imaging | dice_score | 0.9608 | benchmark 256px vs 384px patch throughput on WSI crops (ima-07999) |
| 2025-04-25 | scrna | silhouette_score | 0.9583 | update HVG selection budget for atlas integration (scr-08015) |
| 2025-04-26 | imaging | dice_score | 0.9612 | refine Otsu histogram bins for low-contrast nuclei (ima-08017) |
| 2025-04-26 | bio_rag | recall@10 | 0.9578 | update hybrid rerank alpha blending MeSH + lexical score (bio-08019) |
| 2025-04-26 | protein | contact_precision@L | 0.9498 | update recycle count preset for multimer evaluation (pro-08039) |
| 2025-04-26 | scrna | silhouette_score | 0.9558 | tighten mitochondrial fraction cutoff for PBMC batches (scr-08040) |
| 2025-04-26 | protein | contact_precision@L | 0.9479 | refine dropout schedule on CAMEO validation split (pro-08042) |
| 2025-04-27 | bio_rag | recall@10 | 0.9650 | adjust abstract chunk overlap for method-section context (bio-08056) |
| 2025-04-27 | clinical | c_index | 0.9613 | refine minimum cohort size check for subgroup analysis (cli-08073) |
| 2025-04-27 | protein | contact_precision@L | 0.9650 | update recycle count preset for multimer evaluation (pro-08078) |
| 2025-04-28 | drug | pearson_r_pKd | 0.9617 | adjust Huber delta for noisy BindingDB IC50 labels (dru-08084) |
| 2025-04-28 | scrna | silhouette_score | 0.9646 | refine ambient RNA threshold on tumor microenvironment split (scr-08096) |
| 2025-04-28 | bio_rag | recall@10 | 0.9629 | refine top-k cutoff for citation grounding verifier (bio-08104) |
| 2025-05-01 | drug | pearson_r_pKd | 0.9650 | tune Morgan fingerprint radius for kinase scaffold split (dru-08149) |
| 2025-05-01 | imaging | dice_score | 0.9635 | benchmark 256px vs 384px patch throughput on WSI crops (ima-08165) |
| 2025-05-02 | genomics | variant_f1 | 0.9650 | update base quality floor for nanopore polish pass (gen-08181) |
| 2025-05-02 | genomics | variant_f1 | 0.9650 | tighten strand bias ceiling for low-VAF somatic calls (gen-08189) |
| 2025-05-02 | genomics | variant_f1 | 0.9626 | tighten strand bias ceiling for low-VAF somatic calls (gen-08202) |
| 2025-05-03 | imaging | dice_score | 0.9636 | update intensity clipping quantiles for stain normalization (ima-08215) |
| 2025-05-03 | drug | pearson_r_pKd | 0.9613 | calibrate learning rate on PDBbind refined set (dru-08226) |
| 2025-05-03 | genomics | variant_f1 | 0.9650 | tune k-mer window size for promoter methylation scan (gen-08228) |
| 2025-05-03 | drug | pearson_r_pKd | 0.9640 | sweep batch size for DTI cross-attention baseline (dru-08250) |
| 2025-05-04 | imaging | dice_score | 0.9615 | tighten circularity threshold for mitotic cell rejection (ima-08264) |
| 2025-05-05 | clinical | c_index | 0.9650 | update risk tertile stratification on held-out cohort (cli-08294) |
| 2025-05-05 | imaging | dice_score | 0.9592 | adjust tile overlap to eliminate boundary segmentation seams (ima-08301) |
| 2025-05-05 | protein | contact_precision@L | 0.9630 | adjust CA distance cutoff for long-range contact recall (pro-08305) |
| 2025-05-05 | protein | contact_precision@L | 0.9650 | calibrate pLDDT confidence threshold for disordered loops (pro-08310) |
| 2025-05-05 | protein | contact_precision@L | 0.9650 | tune MSA depth ceiling for orphan target families (pro-08313) |
| 2025-05-05 | genomics | variant_f1 | 0.9650 | adjust read depth gate for amplicon hotspot panels (gen-08316) |
| 2025-05-06 | imaging | dice_score | 0.9603 | tune min cell area filter for confluent brightfield frames (ima-08332) |
| 2025-05-06 | clinical | c_index | 0.9633 | adjust Brier calibration horizon to 36-month survival (cli-08336) |
| 2025-05-06 | scrna | silhouette_score | 0.9579 | tighten mitochondrial fraction cutoff for PBMC batches (scr-08346) |
| 2025-05-07 | bio_rag | recall@10 | 0.9581 | adjust abstract chunk overlap for method-section context (bio-08365) |
| 2025-05-07 | clinical | c_index | 0.9605 | refine minimum cohort size check for subgroup analysis (cli-08366) |
| 2025-05-07 | bio_rag | recall@10 | 0.9542 | expand MeSH synonym matching for oncology drug aliases (bio-08375) |
| 2025-05-07 | bio_rag | recall@10 | 0.9571 | adjust abstract chunk overlap for method-section context (bio-08376) |
| 2025-05-08 | drug | pearson_r_pKd | 0.9563 | update Lipinski/Veber screening thresholds for macrocycles (dru-08408) |
| 2025-05-09 | genomics | variant_f1 | 0.9650 | profile Smith-Waterman banding for indel flank checks (gen-08422) |
| 2025-05-09 | genomics | variant_f1 | 0.9650 | profile Smith-Waterman banding for indel flank checks (gen-08436) |
| 2025-05-10 | imaging | dice_score | 0.9469 | refine Otsu histogram bins for low-contrast nuclei (ima-08464) |
| 2025-05-10 | imaging | dice_score | 0.9454 | tune min cell area filter for confluent brightfield frames (ima-08475) |
| 2025-05-10 | scrna | silhouette_score | 0.9614 | update HVG selection budget for atlas integration (scr-08479) |
| 2025-05-10 | scrna | silhouette_score | 0.9640 | update HVG selection budget for atlas integration (scr-08481) |
| 2025-05-10 | drug | pearson_r_pKd | 0.9645 | optimize bitmask Tanimoto screen for virtual library pass (dru-08497) |
| 2025-05-11 | scrna | silhouette_score | 0.9650 | tighten mitochondrial fraction cutoff for PBMC batches (scr-08502) |
| 2025-05-11 | bio_rag | recall@10 | 0.9650 | expand MeSH synonym matching for oncology drug aliases (bio-08505) |
| 2025-05-11 | protein | contact_precision@L | 0.9650 | adjust CA distance cutoff for long-range contact recall (pro-08513) |
