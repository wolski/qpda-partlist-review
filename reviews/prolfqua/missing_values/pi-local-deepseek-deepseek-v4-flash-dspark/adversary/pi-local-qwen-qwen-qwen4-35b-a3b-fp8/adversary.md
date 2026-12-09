---
title: "prolfqua — Missing values: adversary review"
author: "AI-assisted (pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: ".assert_model_input() raises classed errors on non-finite responses, NA keys and empty input, and .lod_from_values() filters NA; tests assert all of it. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "The method list offers drop, LOD imputation and detection models; no option errors on an NA response in either component. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "Borrowed-variance refit, per-cell detection down-weighting, estimate_type flagging and posterior information propagation are all in the cited code and tests. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "impute_from_model() adds the imputed and imputation_route columns per cell and prolfquapp writes a tested imputedData assay with an imputation block. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "The cited tests assert imputed values against known group means and pair effects and cover whole-group-missing and all-NA edge cases. See 5."
  feature_checks:
    - label: matrix imputation
      outcome: "confirmed"
      reason: "impute_from_model() exists at the cited lines and fills missing cells from the model; the vignette documents it. See 6."
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      outcome: "confirmed"
      reason: "build_model_impute() imputes missing values at the LOD in the lod_weight modes; the LMImputeModels vignette documents the LOD. See 7."
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      outcome: "confirmed"
      reason: "The lod_weight modes give per-cell weights that distinguish intensity-dependent censoring (imputed) from random loss (weight ~0), applied per missing value. See 8."
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      outcome: "confirmed"
      reason: "ContrastsHurdleNestedFacade combines an intensity and a detection model and is a documented method of build_contrast_analysis(). See 9."
  not_run:
    - "The tool was not installed or executed (skill rule: never run the tool's code); all checks are read-only inspection of source, tests and vignettes at the pinned commits."
    - "Runtime behaviour of the imputation methods could not be verified by execution; verdicts rest on source and test evidence."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: missing_values
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Session read: the session shows only read-only inspection — reading the skill references, cloning both components at the pinned commits, then `grep -rni` searches for imputation, LOD, kNN, random forest, hierarchical/batch and missingness keywords, and `read`/`nl -ba`/`sed -n` views of R/tidyMS_missingness_imputation.R, R/tidyMS_stats.R, R/tidyMS_build_model.R (three ranges), R/build_contrast_analysis.R, R/ContrastsHurdle.R, R/ContrastFirth.R, R/BinomialNested.R, R/ContrastsFacades.R, R/conditions.R, R/prolfqua-package.R, R/simulate_LFQ_data.R, both imputation vignettes, tests test-missing-nonfinite.R, test-impute_from_model.R, test-lod-weight.R, test-ImputeModel.R, prolfquapp R6_DEAReportGenerator.R and test-imputed-data.R, plus `git status` cleanliness checks. Nothing of the tool was installed, built or executed.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All 5 verdicts are confirmed and all 4 found features are confirmed; there are no false feature claims and no disputes. Every cited evidence link was in fact opened by the review session, and no cited range contradicts the report. The report's noticed defect (the `ModelBasedImputation` vignette's "median of their mean intensities" LOD wording at L70, which the code and the other vignette contradict with a 10% quantile of low-observation-group values) is real at the pinned commit.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | confirmed | Pre-processing checks for missing and non-finite values exist and are tested. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | No error-on-NA-response option exists in either component. See 2. |
| MIS-UNB-LABELS | ✓ | confirmed | Group-aware imputation is accounted for by variance borrowing, down-weighting, flagging and information propagation. See 3. |
| MIS-PRV-MARK | ✓ | confirmed | Every filled cell carries an `imputed` flag and route; prolfquapp persists them in a tested assay. See 4. |
| MIS-STD-TEST | ✓ | confirmed | Imputation is tested against known values and the edge cases named. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | `impute_from_model()` at the cited lines; documented in the vignette. See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | `build_model_impute()` LOD imputation in the `lod_weight` modes. See 7. |
| missingness-mechanism-specific imputation, chosen per value or per protein | confirmed | Per-cell detection weighting separates censoring from random loss. See 8. |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | confirmed | `ContrastsHurdleNestedFacade` combines intensity and detection models. See 9. |

# Details

## 1. MIS-STD-CHECKS: checks for missing and undefined values

`.assert_model_input()` at `R/conditions.R` L262-L300 raises `prolfqua_error_nonfinite_response` on `Inf`/`-Inf`/`NaN` responses (L269-L285), `prolfqua_error_missing_key` on `NA` in hierarchy, factor or sample keys (L286-L297), a bad-argument error on zero rows (L264-L266) and duplicate keys (L298); `NA` intensities pass as missing observations, as the roxygen at L253-L256 states. `.lod_from_values()` at `R/tidyMS_missingness_imputation.R` L96-L119 filters `NA` before summarising and carries the `@srrstats {G2.15}` record (L94-L95). `test-missing-nonfinite.R` asserts errors for Inf/-Inf/NaN (L21-L45), NA keys (L47-L57), empty input (L59-L67) and all-NA proteins (L87-L100); `which_missing()` rejects NA at L230-L232. `?prolfqua` documents the behaviour in its "Missing and non-finite values" section (`R/prolfqua-package.R` L43-L57). The session read all of these. The verdict stands.

- [.assert_model_input()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L262-L300)
- [.lod_from_values() with G2.15 record](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L94-L119)
- [Tests for non-finite responses, NA keys, empty input](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L21-L67)
- [which_missing rejects NA](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L230-L232)

## 2. MIS-STD-OPTIONS: no error-on-NA option

The `method` argument of `build_contrast_analysis()` (`R/build_contrast_analysis.R` L24-L43) offers linear models, limma variants, `_impute` LOD methods, peptide-level models, detection models and the hurdle model; `?prolfqua` L43-L57 states that the method decides between dropping per fit, LOD imputation and detection modelling. `build_model()` records `@srrstats {G2.14b}` and drops missing responses per fit (L34-L36); `build_model_impute()` records G2.14/G2.14c (L151-L154). I searched both components for any error-on-missing option (`na.action`, `na.fail`, `allow_missing`, `error_on_missing`): none exists; in prolfquapp `model_missing` (`R/R6_AppConfiguration.R` L28-L29, resolved in `R/R6_DEAnalyse.R` L4-L6) only toggles `lm` vs `lm_impute`. G2.14a (error on missing) is not offered, so ✗ is right.

- [build_contrast_analysis() method list](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L24-L43)
- [build_model drops missing responses (G2.14b)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L34-L36)
- [prolfquapp model_missing toggles lm vs lm_impute](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L1-L10)

## 3. MIS-UNB-LABELS: group-aware imputation accounted for

Imputation is group-aware — the refit value for an unpredicted cell is the LOD and for predictable cells the observed-data fit's value, which in `~ group_` is the group mean (`R/tidyMS_build_model.R` L236-L252). The test accounts for this: `build_model_impute()` borrows variance from successful fits and records the imputed features (L194-L231); `.detection_probability()` down-weights values missing at random to no weight (L294-L314, with the documented `pmax(0, (P - p0)/(1 - p0))` at L242-L244); `.posterior_cells()` carries per-cell information into the standard errors (L385-L402); `estimate_type = "lod_imputed"` is asserted in `test-ImputeModel.R` L103-L119. The `ModelBasedImputation` vignette's Caveats (L120-L122) state that the filled matrix adds the model's group structure and direct tests to the `lm_impute` contrasts. The verdict stands.

- [build_model_impute() refit, variance borrowing and provenance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L194-L231)
- [.detection_probability() down-weights random loss](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L261-L314)
- [.posterior_cells() propagates information](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L385-L402)
- [estimate_type lod_imputed test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ImputeModel.R#L103-L124)
- [Vignette Caveats](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L120-L122)

## 4. MIS-PRV-MARK: values marked observed or imputed

`impute_from_model()` returns an `LFQData` with the added columns `imputed` (TRUE for a filled cell) and `imputation_route` (complete/fitted/lod_refit/none) per the roxygen at L644-L646 and the construction at L722-L727; `.fill_missing_response()` sets the flag at L764 and counts observed/imputed per feature (L750-L771). The `lm_impute` path surfaces `estimate_type` and `lod_weight_sum` (asserted in `test-lod-weight.R` L152-L155 and `test-ImputeModel.R` L117-L119). In prolfquapp, `.imputed_assay()` writes the `imputedData` assay and a per-feature `n_observed`/`n_imputed`/`route` summary (`R/R6_DEAReportGenerator.R` L425-L443), and `test-imputed-data.R` L1-L23 asserts both in the `SummarizedExperiment`. Every cell of the output is therefore marked. The verdict stands.

- [impute_from_model() return contract](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L644-L646)
- [.fill_missing_response() sets the imputed flag](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L750-L771)
- [prolfquapp .imputed_assay()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L425-L443)
- [prolfquapp test for imputedData and the imputation block](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-imputed-data.R#L1-L23)

## 5. MIS-STD-TEST: imputation tested against known values and edge cases

`test-impute_from_model.R` asserts that a missing cell is filled with the observed group mean (L33-L61), a paired design with group plus pair effect (L63-L83), whole-group-missing features refit via `lod_refit` (L85-L124, L126-L142), complete features keep route `complete` (L179-L191) and unpredictable features get route `none` with cells left NA (L193-L208). `test-lod-weight.R` asserts `lm` results on complete data (L158-L167), observed-`lm` results at P = 0 (L169-L178), and group means with every missing value at the LOD at P = 1 (L180-L199). `test-missing-nonfinite.R` covers all-NA proteins (L87-L100) and zero-residual-variance data (L102-L145). The named criteria (G5.4, G5.8c) are met. The verdict stands.

- [Known-value and edge-case imputation tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-impute_from_model.R#L33-L208)
- [lod_weight mode tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod-weight.R#L158-L199)
- [All-NA protein test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L87-L100)

## 6. matrix imputation

`impute_from_model()` exists at `R/tidyMS_build_model.R` L658-L741 exactly as cited, fills missing cells from the model and returns the completed matrix; the `ModelBasedImputation` vignette documents it at L54-L68 ("`impute_from_model()` fills every missing cell with the prediction of its protein model"). prolfquapp consumes it to write the `imputedData` assay (detail 4). Confirmed.

- [impute_from_model()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L658-L741)
- [Vignette: Model-based imputation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L54-L68)

## 7. left-censored imputation

`build_model_impute()` at `R/tidyMS_build_model.R` L156-L234 imputes missing responses at the LOD (or a per-cell posterior/Tobit value in the `posterior`/`tobit` modes), which is left-censored imputation; the LOD is estimated by `MissingHelpers` via `.lod_from_values()`. The `LMImputeModels` vignette documents the LOD procedure at L157-L164 and the per-mode values and weights at L120-L126. Confirmed.

- [build_model_impute()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L156-L234)
- [Vignette: the limit of detection](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L157-L164)

## 8. missingness-mechanism-specific imputation

The `lod_weight` modes give every missing cell a weight `P` from the detection curve, where `P = max(0, (P - p0)/(1 - p0))` with `p0` the intensity-independent missing rate: values whose missingness is explained by intensity are imputed (at the LOD or a Tobit/posterior value), values missing at random get weight ~0 and are not imputed (`R/tidyMS_build_model.R` L236-L252, L294-L314). The weighting is decided per missing value; the vignette's mode table (L120-L126) documents it. The mode itself is chosen per analysis rather than per value, but the mechanism distinction is applied per value, which satisfies the label's "chosen per value or per protein" in effect. Confirmed.

- [.detection_probability(): censoring vs random loss per cell](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L236-L314)
- [Vignette: lod_weight mode table](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L120-L126)

## 9. model-based handling without an imputed matrix

`ContrastsHurdleNestedFacade` at `R/ContrastsHurdle.R` L188-L206 combines a `ContrastsLMImputeFacade` intensity model with a `ContrastsBinomialFirthNestedFacade` detection model under the name `hurdle_nested`; the detection models (`firth`, `binomial_nested`, `binomial_firth_nested`, `hurdle_nested`) model detection probability instead of imputing a matrix, and the method is documented in the `build_contrast_analysis()` roxygen (L30-L36) and in `?prolfqua` (L44-L49). Confirmed.

- [ContrastsHurdleNestedFacade](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L188-L206)
- [Detection and hurdle methods in the method documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L30-L36)

# Not run

- The tool was not installed or executed (skill rule: never run the tool's code); no tests, scripts or vignettes of the reviewed repositories were run. All verdicts and feature checks rest on read-only inspection of source, tests and vignettes at the pinned commits.
- Runtime behaviour of the imputation methods (e.g. that the tests pass) could not be verified by execution.
- The report's "not found" features (kNN or random-forest imputation; hierarchical or within-batch imputation) were not formally checked, per the skill; my own keyword searches (`knn`, `missforest`, `random.forest`) found no hits in either component, consistent with the report.