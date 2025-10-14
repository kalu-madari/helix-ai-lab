# Benchmark Log

| Date | Module | Metric | Score | Notes |
|---|---|---|---|---|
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
| 2025-09-25 | genomics | variant_f1 | 0.9650 | refine CpG observed/expected ratio cutoff (gen-12777) |
| 2025-09-26 | imaging | dice_score | 0.9575 | tune min cell area filter for confluent brightfield frames (ima-12822) |
| 2025-09-26 | drug | pearson_r_pKd | 0.9650 | calibrate learning rate on PDBbind refined set (dru-12830) |
| 2025-09-26 | drug | pearson_r_pKd | 0.9607 | update Lipinski/Veber screening thresholds for macrocycles (dru-12835) |
| 2025-09-27 | protein | contact_precision@L | 0.9602 | refine dropout schedule on CAMEO validation split (pro-12845) |
| 2025-09-27 | protein | contact_precision@L | 0.9650 | refine dropout schedule on CAMEO validation split (pro-12854) |
| 2025-09-28 | clinical | c_index | 0.9626 | tune L2 penalty for high-dimensional gene signature Cox model (cli-12877) |
| 2025-09-28 | clinical | c_index | 0.9650 | adjust Brier calibration horizon to 36-month survival (cli-12880) |
| 2025-09-28 | bio_rag | recall@10 | 0.9641 | adjust abstract chunk overlap for method-section context (bio-12885) |
| 2025-09-28 | drug | pearson_r_pKd | 0.9650 | sweep batch size for DTI cross-attention baseline (dru-12886) |
| 2025-09-28 | bio_rag | recall@10 | 0.9633 | benchmark token chunking latency on baseline corpus (bio-12889) |
| 2025-09-28 | protein | contact_precision@L | 0.9650 | tune MSA depth ceiling for orphan target families (pro-12898) |
| 2025-09-28 | bio_rag | recall@10 | 0.9650 | benchmark token chunking latency on baseline corpus (bio-12904) |
| 2025-09-28 | imaging | dice_score | 0.9650 | update intensity clipping quantiles for stain normalization (ima-12913) |
| 2025-09-29 | scrna | silhouette_score | 0.9650 | tighten mitochondrial fraction cutoff for PBMC batches (scr-12920) |
| 2025-09-29 | protein | contact_precision@L | 0.9645 | calibrate pLDDT confidence threshold for disordered loops (pro-12938) |
| 2025-09-29 | drug | pearson_r_pKd | 0.9650 | tune Morgan fingerprint radius for kinase scaffold split (dru-12944) |
| 2025-09-30 | scrna | silhouette_score | 0.9635 | tune CPM target sum for sparse ATAC/RNA co-assays (scr-12950) |
| 2025-10-01 | scrna | silhouette_score | 0.9631 | update HVG selection budget for atlas integration (scr-13000) |
| 2025-10-01 | scrna | silhouette_score | 0.9576 | tighten mitochondrial fraction cutoff for PBMC batches (scr-13008) |
| 2025-10-01 | clinical | c_index | 0.9506 | adjust Brier calibration horizon to 36-month survival (cli-13018) |
| 2025-10-02 | imaging | dice_score | 0.9650 | benchmark 256px vs 384px patch throughput on WSI crops (ima-13036) |
| 2025-10-02 | clinical | c_index | 0.9568 | re-evaluate proportional hazards residuals after scaling (cli-13050) |
| 2025-10-03 | clinical | c_index | 0.9566 | handle tied censoring timestamps in C-index numerator (cli-13062) |
| 2025-10-03 | protein | contact_precision@L | 0.9650 | tune MSA depth ceiling for orphan target families (pro-13068) |
| 2025-10-03 | clinical | c_index | 0.9565 | tune L2 penalty for high-dimensional gene signature Cox model (cli-13081) |
| 2025-10-04 | bio_rag | recall@10 | 0.9650 | tune BM25 k1/b saturation params for PubMed abstracts (bio-13104) |
| 2025-10-04 | bio_rag | recall@10 | 0.9650 | adjust abstract chunk overlap for method-section context (bio-13107) |
| 2025-10-04 | clinical | c_index | 0.9613 | re-evaluate proportional hazards residuals after scaling (cli-13109) |
| 2025-10-04 | bio_rag | recall@10 | 0.9631 | benchmark token chunking latency on baseline corpus (bio-13114) |
| 2025-10-04 | drug | pearson_r_pKd | 0.9640 | sweep batch size for DTI cross-attention baseline (dru-13120) |
| 2025-10-04 | genomics | variant_f1 | 0.9650 | adjust read depth gate for amplicon hotspot panels (gen-13132) |
| 2025-10-04 | protein | contact_precision@L | 0.9632 | calibrate pLDDT confidence threshold for disordered loops (pro-13138) |
| 2025-10-05 | genomics | variant_f1 | 0.9647 | tighten strand bias ceiling for low-VAF somatic calls (gen-13146) |
| 2025-10-05 | scrna | silhouette_score | 0.9648 | refine ambient RNA threshold on tumor microenvironment split (scr-13157) |
| 2025-10-05 | protein | contact_precision@L | 0.9618 | tune MSA depth ceiling for orphan target families (pro-13160) |
| 2025-10-05 | imaging | dice_score | 0.9556 | tighten circularity threshold for mitotic cell rejection (ima-13162) |
| 2025-10-06 | imaging | dice_score | 0.9611 | adjust tile overlap to eliminate boundary segmentation seams (ima-13191) |
| 2025-10-06 | clinical | c_index | 0.9623 | tune L2 penalty for high-dimensional gene signature Cox model (cli-13192) |
| 2025-10-06 | bio_rag | recall@10 | 0.9634 | refine top-k cutoff for citation grounding verifier (bio-13194) |
| 2025-10-06 | bio_rag | recall@10 | 0.9633 | update hybrid rerank alpha blending MeSH + lexical score (bio-13213) |
| 2025-10-06 | drug | pearson_r_pKd | 0.9644 | calibrate learning rate on PDBbind refined set (dru-13215) |
| 2025-10-06 | protein | contact_precision@L | 0.9618 | sweep learning rate decay for evoformer lite block (pro-13225) |
| 2025-10-07 | protein | contact_precision@L | 0.9589 | sweep learning rate decay for evoformer lite block (pro-13240) |
| 2025-10-07 | clinical | c_index | 0.9596 | refine minimum cohort size check for subgroup analysis (cli-13249) |
| 2025-10-07 | genomics | variant_f1 | 0.9650 | refine CpG observed/expected ratio cutoff (gen-13253) |
| 2025-10-08 | scrna | silhouette_score | 0.9646 | tighten mitochondrial fraction cutoff for PBMC batches (scr-13258) |
| 2025-10-08 | genomics | variant_f1 | 0.9646 | refine CpG observed/expected ratio cutoff (gen-13267) |
| 2025-10-08 | bio_rag | recall@10 | 0.9634 | expand MeSH synonym matching for oncology drug aliases (bio-13271) |
| 2025-10-09 | genomics | variant_f1 | 0.9650 | update base quality floor for nanopore polish pass (gen-13279) |
| 2025-10-09 | imaging | dice_score | 0.9650 | tighten circularity threshold for mitotic cell rejection (ima-13293) |
| 2025-10-09 | genomics | variant_f1 | 0.9595 | tune k-mer window size for promoter methylation scan (gen-13298) |
| 2025-10-09 | bio_rag | recall@10 | 0.9650 | refine top-k cutoff for citation grounding verifier (bio-13306) |
| 2025-10-09 | protein | contact_precision@L | 0.9650 | update recycle count preset for multimer evaluation (pro-13310) |
| 2025-10-11 | drug | pearson_r_pKd | 0.9650 | update Lipinski/Veber screening thresholds for macrocycles (dru-13358) |
| 2025-10-12 | drug | pearson_r_pKd | 0.9650 | adjust Huber delta for noisy BindingDB IC50 labels (dru-13384) |
| 2025-10-12 | protein | contact_precision@L | 0.9585 | tune MSA depth ceiling for orphan target families (pro-13419) |
| 2025-10-13 | scrna | silhouette_score | 0.9591 | guard z-score scaling against zero-variance genes (scr-13447) |
| 2025-10-13 | bio_rag | recall@10 | 0.9553 | refine top-k cutoff for citation grounding verifier (bio-13457) |
| 2025-10-13 | drug | pearson_r_pKd | 0.9602 | update Lipinski/Veber screening thresholds for macrocycles (dru-13463) |
| 2025-10-14 | scrna | silhouette_score | 0.9650 | adjust min_genes filter to drop empty droplets (scr-13473) |
| 2025-10-14 | clinical | c_index | 0.9620 | re-evaluate proportional hazards residuals after scaling (cli-13496) |
