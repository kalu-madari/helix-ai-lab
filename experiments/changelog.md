# Experiment Changelog

Running log of hyperparameter sweeps, ablations, and calibration updates.

- `2024-08-14` (`core`): bootstrap helix-ai-lab workspace
- `2024-08-14` (`imaging`): adjust tile overlap to eliminate boundary segmentation seams — `dice_score=0.7454`
- `2024-08-14` (`protein`): tune MSA depth ceiling for orphan target families — `contact_precision@L=0.6903`
- `2024-08-14` (`clinical`): update risk tertile stratification on held-out cohort — `c_index=0.6919`
- `2024-08-14` (`clinical`): update risk tertile stratification on held-out cohort — `c_index=0.6956`
- `2024-08-14` (`genomics`): profile Smith-Waterman banding for indel flank checks — `variant_f1=0.8168`
- `2024-08-14` (`genomics`): adjust read depth gate for amplicon hotspot panels — `variant_f1=0.8165`
- `2024-08-15` (`clinical`): update risk tertile stratification on held-out cohort — `c_index=0.6925`
- `2024-08-15` (`clinical`): tune L2 penalty for high-dimensional gene signature Cox model — `c_index=0.6892`
- `2024-08-15` (`clinical`): adjust Brier calibration horizon to 36-month survival — `c_index=0.6888`
- `2024-08-15` (`protein`): sweep learning rate decay for evoformer lite block — `contact_precision@L=0.6928`
- `2024-08-15` (`clinical`): update risk tertile stratification on held-out cohort — `c_index=0.6907`
- `2024-08-15` (`bio_rag`): refine top-k cutoff for citation grounding verifier — `recall@10=0.7535`
- `2024-08-15` (`clinical`): adjust Brier calibration horizon to 36-month survival — `c_index=0.6871`
- `2024-08-15` (`clinical`): re-evaluate proportional hazards residuals after scaling — `c_index=0.6920`
- `2024-08-15` (`clinical`): re-evaluate proportional hazards residuals after scaling — `c_index=0.6907`
- `2024-08-15` (`clinical`): re-evaluate proportional hazards residuals after scaling — `c_index=0.6913`
- `2024-08-15` (`scrna`): refine ambient RNA threshold on tumor microenvironment split — `silhouette_score=0.5508`
- `2024-08-15` (`clinical`): handle tied censoring timestamps in C-index numerator — `c_index=0.6953`
- `2024-08-16` (`genomics`): tighten strand bias ceiling for low-VAF somatic calls — `variant_f1=0.8175`
- `2024-08-16` (`clinical`): re-evaluate proportional hazards residuals after scaling — `c_index=0.6947`
- `2024-08-16` (`bio_rag`): expand MeSH synonym matching for oncology drug aliases — `recall@10=0.7480`
- `2024-08-16` (`protein`): adjust CA distance cutoff for long-range contact recall — `contact_precision@L=0.6976`
- `2024-08-16` (`clinical`): update risk tertile stratification on held-out cohort — `c_index=0.6987`
- `2024-08-16` (`drug`): adjust Huber delta for noisy BindingDB IC50 labels — `pearson_r_pKd=0.6807`
- `2024-08-16` (`clinical`): re-evaluate proportional hazards residuals after scaling — `c_index=0.7053`
- `2024-08-16` (`protein`): adjust CA distance cutoff for long-range contact recall — `contact_precision@L=0.6940`
- `2024-08-16` (`imaging`): refine Otsu histogram bins for low-contrast nuclei — `dice_score=0.7575`
- `2024-08-16` (`scrna`): guard z-score scaling against zero-variance genes — `silhouette_score=0.5578`
- `2024-08-16` (`bio_rag`): benchmark token chunking latency on baseline corpus — `recall@10=0.7436`
- `2024-08-16` (`clinical`): refine minimum cohort size check for subgroup analysis — `c_index=0.7141`
- `2024-08-16` (`protein`): refine dropout schedule on CAMEO validation split — `contact_precision@L=0.6879`
- `2024-08-16` (`protein`): refine dropout schedule on CAMEO validation split — `contact_precision@L=0.6926`
- `2024-08-16` (`clinical`): refine minimum cohort size check for subgroup analysis — `c_index=0.7178`
- `2024-08-16` (`clinical`): re-evaluate proportional hazards residuals after scaling — `c_index=0.7233`
- `2024-08-17` (`genomics`): update base quality floor for nanopore polish pass — `variant_f1=0.8244`
