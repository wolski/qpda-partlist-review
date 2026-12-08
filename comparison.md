---
title: "QPDA tools compared part by part"
---

Assembled by `qpda assemble` from `partlist.yaml`, `tools/` and `reviews/`; do not edit by hand.

# Tool profiles

Repository history up to the pinned version; citations from OpenAlex. Measured on: alphapeptstats 2026-12-08; deprot 2026-12-08; msdap 2026-12-08; normalyzerde 2026-12-08; prolfqua 2026-12-08.

| Tool | Component | Version | Licence | Language | First commit | Last commit | Commits | Contributors | Tags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| alphapeptstats | alphapeptstats | cfcaf9092a3b45b701d24519ac5be031032f5b06 | Apache-2.0 | Python | 2022-04-07 | 2025-11-06 | 2180 | 13 | 37 |
| deprot | DEprot | aadef39325590ac0bb627adf658de331054ec857 | GPL-3.0-only | R | 2024-05-19 | 2026-12-05 | 457 | 4 | 13 |
| msdap | msdap | 8af39053b3b0df82601ee63d75eda275b7cedf6a | GPL-3.0-only | R | 2020-05-14 | 2026-05-09 | 60 | 3 | 31 |
| normalyzerde | NormalyzerDE | 172959e0bd190b656dd78f94e7cf3799df61f06d | Artistic-2.0 | R | 2016-10-31 | 2026-04-22 | 548 | 12 | 13 |
| prolfqua | prolfqua | 2e5aca0ad442a849670ff4ea53c08882c1c2f038 | MIT | R | 2018-09-15 | 2026-12-08 | 2663 | 9 | 48 |
| prolfqua | prolfquapp | ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 | MIT | R | 2022-01-18 | 2026-12-07 | 1121 | 8 | 40 |

| Tool | Paper (DOI) | Cited by |
| --- | --- | --- |
| alphapeptstats | 10.1093/bioinformatics/btad461 | 25 |
| deprot | 10.1093/nargab/lqag015 | 1 |
| msdap | 10.1021/acs.jproteome.2c00513 | 109 |
| normalyzerde | 10.1021/acs.jproteome.8b00523 | 244 |
| prolfqua | 10.1021/acs.jproteome.2c00441 | 102 |
| prolfqua | 10.1021/acs.jproteome.4c00911 | 13 |

# Features

What the reviews found, not judged. One column per tool. A cell lists one entry per run, in the order given below the table: the implementation, linked to its code, when the run found the feature; no when it looked and did not find it; ? when it could not decide; — no such run, or no entry for the row. † an adversary review found the claim false. Rows marked (new) were proposed by a review and are not yet in partlist.yaml.

## IO

No reviews yet.

## Filtering

No reviews yet.

## Normalisation

No reviews yet.

## Missing values

| Feature | prolfqua |
| --- | --- |
| matrix imputation | [impute_from_model](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L658-L741) |
| left-censored imputation (e.g. down-shifted normal, minimum) | [build_model_impute()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L1086-L1090 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L246-L264) |
| kNN or random-forest imputation | no |
| missingness-mechanism-specific imputation, chosen per value or per protein | [build_model_impute()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L261-L300 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L487-L520) |
| hierarchical or within-batch imputation | no |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | [build_contrast_analysis](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L188-L201 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L45-L110) |

Order: pi-local-deepseek-deepseek-v4-flash-dspark.

## Technical-effect correction

No reviews yet.

## Summarisation

No reviews yet.

## Differential expression

No reviews yet.

## Transparency

No reviews yet.

## Workflow

No reviews yet.

## UI

No reviews yet.

# Verdicts

One column per tool. A cell lists one verdict per run, in the order given below the table: ✓ met; ✗ not met; n/c not claimed, not offered in this part; † disputed by an adversary review; — no such run, or no verdict. Criteria marked (candidate) belong to a family not yet agreed. The reasons below each table link to the reports.

## IO

No reviews yet.

## Filtering

No reviews yet.

## Normalisation

No reviews yet.

## Missing values

| Criterion | prolfqua |
| --- | --- |
| MIS-STD-CHECKS | ✓ |
| MIS-STD-OPTIONS | ✓ |
| MIS-UNB-LABELS | ✓ |
| MIS-PRV-MARK | ✓ |
| MIS-STD-TEST | ✓ |

Order: pi-local-deepseek-deepseek-v4-flash-dspark.

Reasons:

- MIS-STD-CHECKS, prolfqua: ✓ [pi/local-deepseek/DeepSeek-V4-Flash-DSpark](reviews/prolfqua/missing_values/pi-local-deepseek-deepseek-v4-flash-dspark/report.md) — Missing and undefined values are checked in pre-processing (NA keys, Inf/-Inf/NaN and empty input raise classed errors; NA intensity is a missing observation), and summaries never assume non-missingness. See 1.
- MIS-STD-OPTIONS, prolfqua: ✓ [pi/local-deepseek/DeepSeek-V4-Flash-DSpark](reviews/prolfqua/missing_values/pi-local-deepseek-deepseek-v4-flash-dspark/report.md) — The method argument lets users choose how missing values are handled: dropped per fit with a reported message, imputed at the LOD, filled from fitted models, or modelled as detection; erroring on NA is documented as not applicable (NA is a missing observation). See 2.
- MIS-UNB-LABELS, prolfqua: ✓ [pi/local-deepseek/DeepSeek-V4-Flash-DSpark](reviews/prolfqua/missing_values/pi-local-deepseek-deepseek-v4-flash-dspark/report.md) — Imputation is group-aware (group means, per-group LOD, detection curves on group values), and the tool accounts for it: imputed rows are flagged estimate_type 'lod_imputed', variance is borrowed and degrees of freedom adjusted, detection-weight modes down-weight by P and propagate information, and the vignette warns to use the lm_impute contrasts for tests. See 3.
- MIS-PRV-MARK, prolfqua: ✓ [pi/local-deepseek/DeepSeek-V4-Flash-DSpark](reviews/prolfqua/missing_values/pi-local-deepseek-deepseek-v4-flash-dspark/report.md) — impute_from_model() returns a matrix in which every cell carries an `imputed` flag and each feature an `imputation_route`; prolfquapp's SummarizedExperiment carries an imputedData assay and an `imputation` rowData block; contrast results carry per-feature estimate_type. See 4.
- MIS-STD-TEST, prolfqua: ✓ [pi/local-deepseek/DeepSeek-V4-Flash-DSpark](reviews/prolfqua/missing_values/pi-local-deepseek-deepseek-v4-flash-dspark/report.md) — Imputation is tested against known values (group mean fill, P=0 equals observed-data lm, P=1 gives LOD group means, borrowed covariance/df) and edge cases (all-NA response absent and listed as missing, a feature missing a whole group refitted at the LOD). See 5.

## Technical-effect correction

No reviews yet.

## Summarisation

No reviews yet.

## Differential expression

No reviews yet.

## Transparency

No reviews yet.

## Workflow

No reviews yet.

## UI

No reviews yet.

# Details

1. prolfqua, Missing values: [pi-local-deepseek-deepseek-v4-flash-dspark](reviews/prolfqua/missing_values/pi-local-deepseek-deepseek-v4-flash-dspark/report.md), pi 1.8.0 / local-deepseek/DeepSeek-V4-Flash-DSpark. Adversary reviews: none.

# Defects noticed

Code or output that contradicts a tool's documented design, noticed by the reviews and reported to the tool's authors; a defect never changes a verdict.

## prolfqua

- Missing values, [pi/local-deepseek/DeepSeek-V4-Flash-DSpark](reviews/prolfqua/missing_values/pi-local-deepseek-deepseek-v4-flash-dspark/report.md): The ModelBasedImputation vignette describes the LOD as 'the median of their mean intensities', but the implementation takes the prob (0.1) quantile of collected observed values (5% then 1% fallback). (evidence: https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L70 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L82-L96)
- Missing values, [pi/local-deepseek/DeepSeek-V4-Flash-DSpark](reviews/prolfqua/missing_values/pi-local-deepseek-deepseek-v4-flash-dspark/report.md): The prolfquapp Grp2Analysis vignette describes LOD estimation as 'the mean of the 1% smallest group averages', which differs from the tiered-quantile implementation and from the LMImputeModels vignette. (evidence: https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L412 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L96-L126)
