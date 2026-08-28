# Benchmark Log

| Date | Module | Metric | Score | Notes |
|---|---|---|---|---|
| 2026-07-14 | genomics | variant_f1 | 0.9628 | tune k-mer window size for promoter methylation scan (gen-22342) |
| 2026-07-15 | bio_rag | recall@10 | 0.9616 | expand MeSH synonym matching for oncology drug aliases (bio-22358) |
| 2026-07-15 | scrna | silhouette_score | 0.9650 | tighten mitochondrial fraction cutoff for PBMC batches (scr-22362) |
| 2026-07-15 | drug | pearson_r_pKd | 0.9650 | optimize bitmask Tanimoto screen for virtual library pass (dru-22365) |
| 2026-07-15 | scrna | silhouette_score | 0.9650 | refine ambient RNA threshold on tumor microenvironment split (scr-22371) |
| 2026-07-16 | imaging | dice_score | 0.9650 | update intensity clipping quantiles for stain normalization (ima-22400) |
| 2026-07-16 | imaging | dice_score | 0.9650 | adjust tile overlap to eliminate boundary segmentation seams (ima-22419) |
| 2026-07-16 | clinical | c_index | 0.9639 | re-evaluate proportional hazards residuals after scaling (cli-22430) |
| 2026-07-16 | scrna | silhouette_score | 0.9650 | adjust min_genes filter to drop empty droplets (scr-22436) |
| 2026-07-17 | bio_rag | recall@10 | 0.9650 | update hybrid rerank alpha blending MeSH + lexical score (bio-22440) |
| 2026-07-17 | scrna | silhouette_score | 0.9650 | guard z-score scaling against zero-variance genes (scr-22443) |
| 2026-07-17 | imaging | dice_score | 0.9650 | tune min cell area filter for confluent brightfield frames (ima-22448) |
| 2026-07-17 | bio_rag | recall@10 | 0.9626 | tune BM25 k1/b saturation params for PubMed abstracts (bio-22451) |
| 2026-07-17 | protein | contact_precision@L | 0.9629 | tune MSA depth ceiling for orphan target families (pro-22465) |
| 2026-07-17 | protein | contact_precision@L | 0.9643 | sweep learning rate decay for evoformer lite block (pro-22474) |
| 2026-07-18 | imaging | dice_score | 0.9650 | update intensity clipping quantiles for stain normalization (ima-22490) |
| 2026-07-18 | bio_rag | recall@10 | 0.9650 | expand MeSH synonym matching for oncology drug aliases (bio-22501) |
| 2026-07-19 | drug | pearson_r_pKd | 0.9587 | calibrate learning rate on PDBbind refined set (dru-22534) |
| 2026-07-19 | scrna | silhouette_score | 0.9650 | refine ambient RNA threshold on tumor microenvironment split (scr-22538) |
| 2026-07-20 | drug | pearson_r_pKd | 0.9644 | sweep batch size for DTI cross-attention baseline (dru-22543) |
| 2026-07-20 | drug | pearson_r_pKd | 0.9650 | calibrate learning rate on PDBbind refined set (dru-22554) |
| 2026-07-20 | protein | contact_precision@L | 0.9650 | adjust CA distance cutoff for long-range contact recall (pro-22555) |
| 2026-07-20 | protein | contact_precision@L | 0.9650 | adjust CA distance cutoff for long-range contact recall (pro-22556) |
| 2026-07-20 | drug | pearson_r_pKd | 0.9650 | tune Morgan fingerprint radius for kinase scaffold split (dru-22571) |
| 2026-07-21 | protein | contact_precision@L | 0.9650 | calibrate pLDDT confidence threshold for disordered loops (pro-22611) |
| 2026-07-21 | clinical | c_index | 0.9532 | re-evaluate proportional hazards residuals after scaling (cli-22616) |
| 2026-07-23 | bio_rag | recall@10 | 0.9614 | expand MeSH synonym matching for oncology drug aliases (bio-22645) |
| 2026-07-25 | drug | pearson_r_pKd | 0.9633 | tune Morgan fingerprint radius for kinase scaffold split (dru-22665) |
| 2026-07-25 | genomics | variant_f1 | 0.9650 | profile Smith-Waterman banding for indel flank checks (gen-22667) |
| 2026-07-26 | drug | pearson_r_pKd | 0.9615 | sweep batch size for DTI cross-attention baseline (dru-22721) |
| 2026-07-27 | drug | pearson_r_pKd | 0.9607 | optimize bitmask Tanimoto screen for virtual library pass (dru-22732) |
| 2026-07-27 | clinical | c_index | 0.9434 | adjust Brier calibration horizon to 36-month survival (cli-22733) |
| 2026-07-28 | genomics | variant_f1 | 0.9647 | update base quality floor for nanopore polish pass (gen-22769) |
| 2026-07-29 | bio_rag | recall@10 | 0.9650 | refine top-k cutoff for citation grounding verifier (bio-22786) |
| 2026-07-29 | imaging | dice_score | 0.9650 | update intensity clipping quantiles for stain normalization (ima-22797) |
| 2026-07-29 | drug | pearson_r_pKd | 0.9650 | sweep batch size for DTI cross-attention baseline (dru-22801) |
| 2026-07-30 | clinical | c_index | 0.9555 | adjust Brier calibration horizon to 36-month survival (cli-22828) |
| 2026-07-30 | genomics | variant_f1 | 0.9636 | refine CpG observed/expected ratio cutoff (gen-22832) |
| 2026-07-30 | genomics | variant_f1 | 0.9650 | tune k-mer window size for promoter methylation scan (gen-22835) |
| 2026-07-31 | clinical | c_index | 0.9547 | adjust Brier calibration horizon to 36-month survival (cli-22872) |
| 2026-08-01 | protein | contact_precision@L | 0.9533 | sweep learning rate decay for evoformer lite block (pro-22897) |
| 2026-08-01 | drug | pearson_r_pKd | 0.9586 | calibrate learning rate on PDBbind refined set (dru-22916) |
| 2026-08-02 | clinical | c_index | 0.9613 | refine minimum cohort size check for subgroup analysis (cli-22930) |
| 2026-08-02 | imaging | dice_score | 0.9610 | refine Otsu histogram bins for low-contrast nuclei (ima-22932) |
| 2026-08-04 | genomics | variant_f1 | 0.9650 | update base quality floor for nanopore polish pass (gen-22978) |
| 2026-08-04 | protein | contact_precision@L | 0.9650 | update recycle count preset for multimer evaluation (pro-23007) |
| 2026-08-04 | scrna | silhouette_score | 0.9576 | guard z-score scaling against zero-variance genes (scr-23019) |
| 2026-08-05 | drug | pearson_r_pKd | 0.9552 | calibrate learning rate on PDBbind refined set (dru-23024) |
| 2026-08-05 | protein | contact_precision@L | 0.9632 | tune MSA depth ceiling for orphan target families (pro-23030) |
| 2026-08-05 | imaging | dice_score | 0.9600 | update intensity clipping quantiles for stain normalization (ima-23031) |
| 2026-08-05 | genomics | variant_f1 | 0.9627 | tighten strand bias ceiling for low-VAF somatic calls (gen-23036) |
| 2026-08-05 | bio_rag | recall@10 | 0.9618 | expand MeSH synonym matching for oncology drug aliases (bio-23041) |
| 2026-08-06 | bio_rag | recall@10 | 0.9650 | tune BM25 k1/b saturation params for PubMed abstracts (bio-23066) |
| 2026-08-06 | protein | contact_precision@L | 0.9650 | calibrate pLDDT confidence threshold for disordered loops (pro-23073) |
| 2026-08-06 | protein | contact_precision@L | 0.9547 | refine dropout schedule on CAMEO validation split (pro-23081) |
| 2026-08-06 | imaging | dice_score | 0.9650 | tighten circularity threshold for mitotic cell rejection (ima-23086) |
| 2026-08-06 | genomics | variant_f1 | 0.9628 | profile Smith-Waterman banding for indel flank checks (gen-23088) |
| 2026-08-06 | scrna | silhouette_score | 0.9648 | guard z-score scaling against zero-variance genes (scr-23093) |
| 2026-08-06 | imaging | dice_score | 0.9650 | refine Otsu histogram bins for low-contrast nuclei (ima-23094) |
| 2026-08-07 | genomics | variant_f1 | 0.9650 | adjust read depth gate for amplicon hotspot panels (gen-23124) |
| 2026-08-07 | bio_rag | recall@10 | 0.9618 | tune BM25 k1/b saturation params for PubMed abstracts (bio-23131) |
| 2026-08-07 | clinical | c_index | 0.9650 | adjust Brier calibration horizon to 36-month survival (cli-23137) |
| 2026-08-09 | genomics | variant_f1 | 0.9650 | update base quality floor for nanopore polish pass (gen-23166) |
| 2026-08-09 | genomics | variant_f1 | 0.9650 | profile Smith-Waterman banding for indel flank checks (gen-23168) |
| 2026-08-09 | imaging | dice_score | 0.9639 | adjust tile overlap to eliminate boundary segmentation seams (ima-23177) |
| 2026-08-10 | genomics | variant_f1 | 0.9650 | profile Smith-Waterman banding for indel flank checks (gen-23202) |
| 2026-08-11 | clinical | c_index | 0.9650 | re-evaluate proportional hazards residuals after scaling (cli-23214) |
| 2026-08-11 | protein | contact_precision@L | 0.9479 | sweep learning rate decay for evoformer lite block (pro-23218) |
| 2026-08-11 | bio_rag | recall@10 | 0.9633 | update hybrid rerank alpha blending MeSH + lexical score (bio-23219) |
| 2026-08-11 | protein | contact_precision@L | 0.9488 | calibrate pLDDT confidence threshold for disordered loops (pro-23245) |
| 2026-08-11 | imaging | dice_score | 0.9650 | refine Otsu histogram bins for low-contrast nuclei (ima-23246) |
| 2026-08-13 | protein | contact_precision@L | 0.9502 | update recycle count preset for multimer evaluation (pro-23276) |
| 2026-08-13 | scrna | silhouette_score | 0.9620 | refine ambient RNA threshold on tumor microenvironment split (scr-23285) |
| 2026-08-13 | imaging | dice_score | 0.9650 | refine Otsu histogram bins for low-contrast nuclei (ima-23287) |
| 2026-08-14 | protein | contact_precision@L | 0.9439 | tune MSA depth ceiling for orphan target families (pro-23311) |
| 2026-08-16 | imaging | dice_score | 0.9650 | adjust tile overlap to eliminate boundary segmentation seams (ima-23322) |
| 2026-08-16 | drug | pearson_r_pKd | 0.9650 | calibrate learning rate on PDBbind refined set (dru-23326) |
| 2026-08-16 | drug | pearson_r_pKd | 0.9636 | update Lipinski/Veber screening thresholds for macrocycles (dru-23329) |
| 2026-08-16 | bio_rag | recall@10 | 0.9650 | benchmark token chunking latency on baseline corpus (bio-23332) |
| 2026-08-16 | drug | pearson_r_pKd | 0.9647 | tune Morgan fingerprint radius for kinase scaffold split (dru-23338) |
| 2026-08-16 | bio_rag | recall@10 | 0.9650 | update hybrid rerank alpha blending MeSH + lexical score (bio-23341) |
| 2026-08-17 | bio_rag | recall@10 | 0.9650 | refine top-k cutoff for citation grounding verifier (bio-23352) |
| 2026-08-17 | bio_rag | recall@10 | 0.9615 | tune BM25 k1/b saturation params for PubMed abstracts (bio-23359) |
| 2026-08-17 | scrna | silhouette_score | 0.9609 | update HVG selection budget for atlas integration (scr-23361) |
| 2026-08-17 | clinical | c_index | 0.9586 | adjust Brier calibration horizon to 36-month survival (cli-23372) |
| 2026-08-17 | scrna | silhouette_score | 0.9592 | tighten mitochondrial fraction cutoff for PBMC batches (scr-23375) |
| 2026-08-17 | clinical | c_index | 0.9614 | adjust Brier calibration horizon to 36-month survival (cli-23376) |
| 2026-08-19 | imaging | dice_score | 0.9565 | update intensity clipping quantiles for stain normalization (ima-23413) |
| 2026-08-19 | genomics | variant_f1 | 0.9603 | tighten strand bias ceiling for low-VAF somatic calls (gen-23436) |
| 2026-08-20 | imaging | dice_score | 0.9567 | benchmark 256px vs 384px patch throughput on WSI crops (ima-23453) |
| 2026-08-20 | clinical | c_index | 0.9611 | refine minimum cohort size check for subgroup analysis (cli-23456) |
| 2026-08-20 | genomics | variant_f1 | 0.9650 | update base quality floor for nanopore polish pass (gen-23464) |
| 2026-08-20 | imaging | dice_score | 0.9590 | refine Otsu histogram bins for low-contrast nuclei (ima-23475) |
| 2026-08-20 | protein | contact_precision@L | 0.9642 | refine dropout schedule on CAMEO validation split (pro-23478) |
| 2026-08-20 | genomics | variant_f1 | 0.9636 | refine CpG observed/expected ratio cutoff (gen-23479) |
| 2026-08-21 | genomics | variant_f1 | 0.9650 | profile Smith-Waterman banding for indel flank checks (gen-23489) |
| 2026-08-21 | scrna | silhouette_score | 0.9566 | tighten mitochondrial fraction cutoff for PBMC batches (scr-23492) |
| 2026-08-21 | scrna | silhouette_score | 0.9539 | adjust min_genes filter to drop empty droplets (scr-23502) |
| 2026-08-22 | drug | pearson_r_pKd | 0.9650 | calibrate learning rate on PDBbind refined set (dru-23510) |
| 2026-08-22 | clinical | c_index | 0.9587 | re-evaluate proportional hazards residuals after scaling (cli-23528) |
| 2026-08-22 | protein | contact_precision@L | 0.9649 | calibrate pLDDT confidence threshold for disordered loops (pro-23530) |
| 2026-08-23 | genomics | variant_f1 | 0.9629 | profile Smith-Waterman banding for indel flank checks (gen-23543) |
| 2026-08-23 | clinical | c_index | 0.9625 | adjust Brier calibration horizon to 36-month survival (cli-23556) |
| 2026-08-23 | imaging | dice_score | 0.9650 | update intensity clipping quantiles for stain normalization (ima-23561) |
| 2026-08-23 | scrna | silhouette_score | 0.9635 | update HVG selection budget for atlas integration (scr-23563) |
| 2026-08-23 | drug | pearson_r_pKd | 0.9602 | tune Morgan fingerprint radius for kinase scaffold split (dru-23565) |
| 2026-08-24 | drug | pearson_r_pKd | 0.9579 | adjust Huber delta for noisy BindingDB IC50 labels (dru-23598) |
| 2026-08-24 | bio_rag | recall@10 | 0.9526 | adjust abstract chunk overlap for method-section context (bio-23599) |
| 2026-08-24 | scrna | silhouette_score | 0.9621 | tune CPM target sum for sparse ATAC/RNA co-assays (scr-23603) |
| 2026-08-25 | scrna | silhouette_score | 0.9539 | adjust min_genes filter to drop empty droplets (scr-23624) |
| 2026-08-26 | genomics | variant_f1 | 0.9644 | adjust read depth gate for amplicon hotspot panels (gen-23635) |
| 2026-08-27 | bio_rag | recall@10 | 0.9631 | benchmark token chunking latency on baseline corpus (bio-23664) |
| 2026-08-28 | scrna | silhouette_score | 0.9650 | refine ambient RNA threshold on tumor microenvironment split (scr-23706) |
| 2026-08-28 | drug | pearson_r_pKd | 0.9549 | adjust Huber delta for noisy BindingDB IC50 labels (dru-23711) |
| 2026-08-28 | scrna | silhouette_score | 0.9650 | refine ambient RNA threshold on tumor microenvironment split (scr-23715) |
| 2026-08-28 | bio_rag | recall@10 | 0.9650 | expand MeSH synonym matching for oncology drug aliases (bio-23717) |
| 2026-08-28 | protein | contact_precision@L | 0.9494 | sweep learning rate decay for evoformer lite block (pro-23727) |
| 2026-08-28 | imaging | dice_score | 0.9650 | tune min cell area filter for confluent brightfield frames (ima-23735) |
| 2026-08-28 | imaging | dice_score | 0.9614 | adjust tile overlap to eliminate boundary segmentation seams (ima-23736) |
| 2026-08-28 | imaging | dice_score | 0.9620 | adjust tile overlap to eliminate boundary segmentation seams (ima-23741) |
