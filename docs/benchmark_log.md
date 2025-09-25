# Benchmark Log

| Date | Module | Metric | Score | Notes |
|---|---|---|---|---|
| 2025-07-25 | genomics | variant_f1 | 0.9573 | tighten strand bias ceiling for low-VAF somatic calls (gen-10816) |
| 2025-07-25 | imaging | dice_score | 0.9400 | tighten circularity threshold for mitotic cell rejection (ima-10836) |
| 2025-07-26 | bio_rag | recall@10 | 0.9634 | expand MeSH synonym matching for oncology drug aliases (bio-10843) |
| 2025-07-27 | protein | contact_precision@L | 0.9650 | sweep learning rate decay for evoformer lite block (pro-10897) |
| 2025-07-27 | scrna | silhouette_score | 0.9640 | refine ambient RNA threshold on tumor microenvironment split (scr-10914) |
| 2025-07-28 | genomics | variant_f1 | 0.9650 | tighten strand bias ceiling for low-VAF somatic calls (gen-10926) |
| 2025-07-28 | genomics | variant_f1 | 0.9650 | update base quality floor for nanopore polish pass (gen-10937) |
| 2025-07-28 | clinical | c_index | 0.9650 | refine minimum cohort size check for subgroup analysis (cli-10946) |
| 2025-07-29 | clinical | c_index | 0.9650 | update risk tertile stratification on held-out cohort (cli-10955) |
| 2025-07-29 | scrna | silhouette_score | 0.9650 | adjust min_genes filter to drop empty droplets (scr-10965) |
| 2025-07-29 | protein | contact_precision@L | 0.9632 | adjust CA distance cutoff for long-range contact recall (pro-10973) |
| 2025-07-29 | scrna | silhouette_score | 0.9616 | tune CPM target sum for sparse ATAC/RNA co-assays (scr-10979) |
| 2025-07-29 | protein | contact_precision@L | 0.9650 | calibrate pLDDT confidence threshold for disordered loops (pro-10984) |
| 2025-07-29 | genomics | variant_f1 | 0.9608 | tune k-mer window size for promoter methylation scan (gen-10989) |
| 2025-07-30 | scrna | silhouette_score | 0.9578 | tighten mitochondrial fraction cutoff for PBMC batches (scr-11025) |
| 2025-07-30 | scrna | silhouette_score | 0.9604 | tighten mitochondrial fraction cutoff for PBMC batches (scr-11031) |
| 2025-07-31 | bio_rag | recall@10 | 0.9578 | update hybrid rerank alpha blending MeSH + lexical score (bio-11054) |
| 2025-07-31 | drug | pearson_r_pKd | 0.9650 | optimize bitmask Tanimoto screen for virtual library pass (dru-11057) |
| 2025-07-31 | clinical | c_index | 0.9549 | tune L2 penalty for high-dimensional gene signature Cox model (cli-11063) |
| 2025-07-31 | drug | pearson_r_pKd | 0.9650 | sweep batch size for DTI cross-attention baseline (dru-11064) |
| 2025-07-31 | genomics | variant_f1 | 0.9620 | refine CpG observed/expected ratio cutoff (gen-11067) |
| 2025-08-01 | clinical | c_index | 0.9547 | tune L2 penalty for high-dimensional gene signature Cox model (cli-11103) |
| 2025-08-02 | bio_rag | recall@10 | 0.9546 | expand MeSH synonym matching for oncology drug aliases (bio-11111) |
| 2025-08-03 | drug | pearson_r_pKd | 0.9632 | sweep batch size for DTI cross-attention baseline (dru-11146) |
| 2025-08-07 | imaging | dice_score | 0.9613 | update intensity clipping quantiles for stain normalization (ima-11203) |
| 2025-08-07 | imaging | dice_score | 0.9630 | benchmark 256px vs 384px patch throughput on WSI crops (ima-11217) |
| 2025-08-08 | protein | contact_precision@L | 0.9650 | calibrate pLDDT confidence threshold for disordered loops (pro-11239) |
| 2025-08-08 | imaging | dice_score | 0.9568 | benchmark 256px vs 384px patch throughput on WSI crops (ima-11240) |
| 2025-08-08 | imaging | dice_score | 0.9535 | adjust tile overlap to eliminate boundary segmentation seams (ima-11241) |
| 2025-08-08 | drug | pearson_r_pKd | 0.9650 | sweep batch size for DTI cross-attention baseline (dru-11249) |
| 2025-08-08 | scrna | silhouette_score | 0.9627 | tighten mitochondrial fraction cutoff for PBMC batches (scr-11255) |
| 2025-08-09 | drug | pearson_r_pKd | 0.9650 | optimize bitmask Tanimoto screen for virtual library pass (dru-11268) |
| 2025-08-09 | imaging | dice_score | 0.9542 | tighten circularity threshold for mitotic cell rejection (ima-11276) |
| 2025-08-09 | protein | contact_precision@L | 0.9650 | refine dropout schedule on CAMEO validation split (pro-11291) |
| 2025-08-11 | genomics | variant_f1 | 0.9611 | profile Smith-Waterman banding for indel flank checks (gen-11369) |
| 2025-08-11 | scrna | silhouette_score | 0.9650 | tighten mitochondrial fraction cutoff for PBMC batches (scr-11386) |
| 2025-08-12 | scrna | silhouette_score | 0.9623 | update HVG selection budget for atlas integration (scr-11388) |
| 2025-08-12 | protein | contact_precision@L | 0.9494 | update recycle count preset for multimer evaluation (pro-11408) |
| 2025-08-13 | bio_rag | recall@10 | 0.9470 | expand MeSH synonym matching for oncology drug aliases (bio-11420) |
| 2025-08-13 | bio_rag | recall@10 | 0.9455 | adjust abstract chunk overlap for method-section context (bio-11430) |
| 2025-08-15 | drug | pearson_r_pKd | 0.9533 | optimize bitmask Tanimoto screen for virtual library pass (dru-11489) |
| 2025-08-15 | drug | pearson_r_pKd | 0.9530 | tune Morgan fingerprint radius for kinase scaffold split (dru-11493) |
| 2025-08-15 | imaging | dice_score | 0.9639 | tune min cell area filter for confluent brightfield frames (ima-11495) |
| 2025-08-15 | drug | pearson_r_pKd | 0.9496 | calibrate learning rate on PDBbind refined set (dru-11496) |
| 2025-08-16 | clinical | c_index | 0.9573 | handle tied censoring timestamps in C-index numerator (cli-11498) |
| 2025-08-16 | clinical | c_index | 0.9562 | update risk tertile stratification on held-out cohort (cli-11527) |
| 2025-08-17 | bio_rag | recall@10 | 0.9535 | update hybrid rerank alpha blending MeSH + lexical score (bio-11576) |
| 2025-08-19 | genomics | variant_f1 | 0.9650 | profile Smith-Waterman banding for indel flank checks (gen-11638) |
| 2025-08-20 | bio_rag | recall@10 | 0.9532 | benchmark token chunking latency on baseline corpus (bio-11649) |
| 2025-08-21 | protein | contact_precision@L | 0.9559 | tune MSA depth ceiling for orphan target families (pro-11676) |
| 2025-08-22 | genomics | variant_f1 | 0.9650 | adjust read depth gate for amplicon hotspot panels (gen-11712) |
| 2025-08-22 | drug | pearson_r_pKd | 0.9650 | calibrate learning rate on PDBbind refined set (dru-11731) |
| 2025-08-23 | clinical | c_index | 0.9550 | handle tied censoring timestamps in C-index numerator (cli-11745) |
| 2025-08-23 | bio_rag | recall@10 | 0.9650 | tune BM25 k1/b saturation params for PubMed abstracts (bio-11757) |
| 2025-08-24 | imaging | dice_score | 0.9650 | tighten circularity threshold for mitotic cell rejection (ima-11773) |
| 2025-08-24 | drug | pearson_r_pKd | 0.9650 | calibrate learning rate on PDBbind refined set (dru-11774) |
| 2025-08-24 | drug | pearson_r_pKd | 0.9640 | update Lipinski/Veber screening thresholds for macrocycles (dru-11790) |
| 2025-08-24 | genomics | variant_f1 | 0.9628 | refine CpG observed/expected ratio cutoff (gen-11805) |
| 2025-08-24 | bio_rag | recall@10 | 0.9633 | refine top-k cutoff for citation grounding verifier (bio-11808) |
| 2025-08-24 | scrna | silhouette_score | 0.9621 | update HVG selection budget for atlas integration (scr-11809) |
| 2025-08-26 | bio_rag | recall@10 | 0.9572 | benchmark token chunking latency on baseline corpus (bio-11833) |
| 2025-08-26 | clinical | c_index | 0.9650 | handle tied censoring timestamps in C-index numerator (cli-11852) |
| 2025-08-26 | bio_rag | recall@10 | 0.9577 | tune BM25 k1/b saturation params for PubMed abstracts (bio-11854) |
| 2025-08-27 | protein | contact_precision@L | 0.9591 | update recycle count preset for multimer evaluation (pro-11868) |
| 2025-08-27 | drug | pearson_r_pKd | 0.9559 | adjust Huber delta for noisy BindingDB IC50 labels (dru-11875) |
| 2025-08-27 | bio_rag | recall@10 | 0.9645 | update hybrid rerank alpha blending MeSH + lexical score (bio-11880) |
| 2025-08-28 | bio_rag | recall@10 | 0.9650 | tune BM25 k1/b saturation params for PubMed abstracts (bio-11915) |
| 2025-08-28 | clinical | c_index | 0.9650 | tune L2 penalty for high-dimensional gene signature Cox model (cli-11919) |
| 2025-08-30 | scrna | silhouette_score | 0.9650 | refine ambient RNA threshold on tumor microenvironment split (scr-11938) |
| 2025-08-30 | imaging | dice_score | 0.9599 | update intensity clipping quantiles for stain normalization (ima-11953) |
| 2025-09-02 | imaging | dice_score | 0.9650 | tune min cell area filter for confluent brightfield frames (ima-11998) |
| 2025-09-03 | clinical | c_index | 0.9601 | adjust Brier calibration horizon to 36-month survival (cli-12043) |
| 2025-09-03 | imaging | dice_score | 0.9650 | update intensity clipping quantiles for stain normalization (ima-12052) |
| 2025-09-04 | protein | contact_precision@L | 0.9539 | sweep learning rate decay for evoformer lite block (pro-12092) |
| 2025-09-04 | protein | contact_precision@L | 0.9580 | calibrate pLDDT confidence threshold for disordered loops (pro-12104) |
| 2025-09-05 | drug | pearson_r_pKd | 0.9561 | calibrate learning rate on PDBbind refined set (dru-12117) |
| 2025-09-05 | genomics | variant_f1 | 0.9572 | refine CpG observed/expected ratio cutoff (gen-12122) |
| 2025-09-05 | genomics | variant_f1 | 0.9650 | profile Smith-Waterman banding for indel flank checks (gen-12125) |
| 2025-09-05 | bio_rag | recall@10 | 0.9538 | tune BM25 k1/b saturation params for PubMed abstracts (bio-12130) |
| 2025-09-06 | protein | contact_precision@L | 0.9650 | tune MSA depth ceiling for orphan target families (pro-12151) |
| 2025-09-06 | imaging | dice_score | 0.9637 | tune min cell area filter for confluent brightfield frames (ima-12169) |
| 2025-09-07 | bio_rag | recall@10 | 0.9502 | adjust abstract chunk overlap for method-section context (bio-12198) |
| 2025-09-07 | scrna | silhouette_score | 0.9544 | guard z-score scaling against zero-variance genes (scr-12199) |
| 2025-09-07 | imaging | dice_score | 0.9552 | tighten circularity threshold for mitotic cell rejection (ima-12203) |
| 2025-09-07 | clinical | c_index | 0.9636 | handle tied censoring timestamps in C-index numerator (cli-12213) |
| 2025-09-07 | genomics | variant_f1 | 0.9645 | update base quality floor for nanopore polish pass (gen-12214) |
| 2025-09-07 | clinical | c_index | 0.9611 | handle tied censoring timestamps in C-index numerator (cli-12216) |
| 2025-09-08 | drug | pearson_r_pKd | 0.9621 | calibrate learning rate on PDBbind refined set (dru-12229) |
| 2025-09-08 | imaging | dice_score | 0.9586 | refine Otsu histogram bins for low-contrast nuclei (ima-12233) |
| 2025-09-08 | drug | pearson_r_pKd | 0.9627 | adjust Huber delta for noisy BindingDB IC50 labels (dru-12242) |
| 2025-09-09 | imaging | dice_score | 0.9580 | adjust tile overlap to eliminate boundary segmentation seams (ima-12266) |
| 2025-09-09 | scrna | silhouette_score | 0.9561 | tighten mitochondrial fraction cutoff for PBMC batches (scr-12270) |
| 2025-09-09 | drug | pearson_r_pKd | 0.9629 | update Lipinski/Veber screening thresholds for macrocycles (dru-12274) |
| 2025-09-09 | genomics | variant_f1 | 0.9598 | tune k-mer window size for promoter methylation scan (gen-12286) |
| 2025-09-10 | imaging | dice_score | 0.9567 | refine Otsu histogram bins for low-contrast nuclei (ima-12322) |
| 2025-09-11 | bio_rag | recall@10 | 0.9605 | expand MeSH synonym matching for oncology drug aliases (bio-12370) |
| 2025-09-12 | bio_rag | recall@10 | 0.9559 | adjust abstract chunk overlap for method-section context (bio-12391) |
| 2025-09-13 | imaging | dice_score | 0.9595 | adjust tile overlap to eliminate boundary segmentation seams (ima-12418) |
| 2025-09-13 | drug | pearson_r_pKd | 0.9524 | tune Morgan fingerprint radius for kinase scaffold split (dru-12428) |
| 2025-09-13 | imaging | dice_score | 0.9650 | refine Otsu histogram bins for low-contrast nuclei (ima-12439) |
| 2025-09-13 | bio_rag | recall@10 | 0.9650 | adjust abstract chunk overlap for method-section context (bio-12453) |
| 2025-09-15 | scrna | silhouette_score | 0.9634 | refine ambient RNA threshold on tumor microenvironment split (scr-12490) |
| 2025-09-17 | drug | pearson_r_pKd | 0.9648 | update Lipinski/Veber screening thresholds for macrocycles (dru-12521) |
| 2025-09-17 | clinical | c_index | 0.9474 | update risk tertile stratification on held-out cohort (cli-12532) |
| 2025-09-18 | clinical | c_index | 0.9505 | re-evaluate proportional hazards residuals after scaling (cli-12550) |
| 2025-09-18 | bio_rag | recall@10 | 0.9628 | update hybrid rerank alpha blending MeSH + lexical score (bio-12587) |
| 2025-09-19 | genomics | variant_f1 | 0.9606 | update base quality floor for nanopore polish pass (gen-12602) |
| 2025-09-19 | scrna | silhouette_score | 0.9650 | tighten mitochondrial fraction cutoff for PBMC batches (scr-12613) |
| 2025-09-19 | clinical | c_index | 0.9452 | tune L2 penalty for high-dimensional gene signature Cox model (cli-12614) |
| 2025-09-19 | clinical | c_index | 0.9500 | update risk tertile stratification on held-out cohort (cli-12615) |
| 2025-09-20 | protein | contact_precision@L | 0.9650 | sweep learning rate decay for evoformer lite block (pro-12649) |
| 2025-09-21 | protein | contact_precision@L | 0.9635 | tune MSA depth ceiling for orphan target families (pro-12662) |
| 2025-09-21 | clinical | c_index | 0.9619 | re-evaluate proportional hazards residuals after scaling (cli-12666) |
| 2025-09-21 | genomics | variant_f1 | 0.9650 | tighten strand bias ceiling for low-VAF somatic calls (gen-12671) |
| 2025-09-22 | clinical | c_index | 0.9650 | handle tied censoring timestamps in C-index numerator (cli-12691) |
| 2025-09-22 | drug | pearson_r_pKd | 0.9609 | adjust Huber delta for noisy BindingDB IC50 labels (dru-12699) |
| 2025-09-22 | scrna | silhouette_score | 0.9650 | tune CPM target sum for sparse ATAC/RNA co-assays (scr-12715) |
| 2025-09-23 | bio_rag | recall@10 | 0.9601 | benchmark token chunking latency on baseline corpus (bio-12726) |
| 2025-09-23 | imaging | dice_score | 0.9564 | tighten circularity threshold for mitotic cell rejection (ima-12732) |
| 2025-09-25 | scrna | silhouette_score | 0.9561 | refine ambient RNA threshold on tumor microenvironment split (scr-12766) |
