---
title: "prolfqua — Missing values: AI-assisted part review"
author: "AI-assisted (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prolfqua
  part: missing_values
  components:
    - name: prolfqua
      repository: https://github.com/fgcz/prolfqua
      version: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
      commit: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
    - name: prolfquapp
      repository: https://github.com/prolfqua/prolfquapp
      version: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
      commit: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "Pre-processing checks for missing and undefined values and never assumes non-missingness. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Users choose drop-with-warning, imputation or detection modelling, but there is no error-on-NA option for the response. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✓"
      reason: "Group-aware imputation is accounted for in the test via borrowed variance, estimate_type flagging, down-weighting and information propagation. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✓"
      reason: "Each output value is marked observed or imputed (imputed column, estimate_type, imputation block). See 4."
    - criterion: MIS-STD-TEST
      verdict: "✓"
      reason: "Imputation is tested against known values and edge cases including all-missing groups and all-NA proteins. See 5."
  features:
    - label: matrix imputation
      status: "found"
      implementation: "prolfqua::impute_from_model(); prolfquapp writes the filled matrix as the imputedData assay"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L658-L741"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L54-L68"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "found"
      implementation: "build_model_impute() LOD imputation via the lod_weight modes (rescue/detection/detection_p0_sample/tobit/posterior); MissingHelpers estimates the LOD"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L156-L234"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L157-L164"
    - label: kNN or random-forest imputation
      status: "not found"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "found"
      implementation: "build_model_impute() lod_weight argument (distinguishes intensity-dependent censoring from random loss, per value or per sample); impute_from_model() per-feature routes (complete/fitted/lod_refit/none)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L156-L234"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L120-L126"
    - label: hierarchical or within-batch imputation
      status: "not found"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "found"
      implementation: "hurdle_nested (ContrastsHurdleNestedFacade) combines an intensity and a detection model; the detection models binomial_nested, binomial_firth_nested and firth model detection probability instead of imputing a matrix"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L188-L206"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L34-L36"
  new_features: []
  defects:
    - summary: "The ModelBasedImputation vignette states the LOD is 'the median of their mean intensities', but the code and the LMImputeModels vignette compute the LOD as the 10% quantile of the observed values of low-observation groups."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L70"
  not_run:
    - "The tool was not installed or executed; tests were read, not run. Runtime behaviour of the imputation methods was therefore not verified by execution; all verdicts rest on source and test evidence."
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

# Skill

qpda-review, from a local plugin (the skill at <repository>/skills/qpda-review).

# Method

- Components cloned:
  - prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
  - prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD` → exit 0, output `2e5aca0ad442a849670ff4ea53c08882c1c2f038`
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD` → exit 0, output `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`
  - Read-only inspection: `grep -rn`, `nl -ba`, `ls`. No build, install, test run or execution of the tool.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua handles missing values in two ways: it can fill a complete matrix with model predictions (`impute_from_model`, used for heatmaps and PCA), and it handles missingness inside the statistical model, either by LOD imputation with a borrowed variance (`lm_impute` and the `lod_weight` modes) or by modelling detection probability (the `hurdle_nested`, `binomial_nested`, `binomial_firth_nested` and `firth` methods). The checks for missing/undefined values, the marking of imputed values and the tests are sound; the one gap is that users cannot choose to error on an `NA` response (only drop or impute), and a vignette contradicts the code on how the LOD is computed.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Pre-processing checks for missing and undefined values and never assumes non-missingness. See 1. |
| MIS-STD-OPTIONS | ✗ | Users choose drop-with-warning, imputation or detection modelling, but there is no error-on-NA option for the response. See 2. |
| MIS-UNB-LABELS | ✓ | Group-aware imputation is accounted for in the test via borrowed variance, estimate_type flagging, down-weighting and information propagation. See 3. |
| MIS-PRV-MARK | ✓ | Each output value is marked observed or imputed (imputed column, estimate_type, imputation block). See 4. |
| MIS-STD-TEST | ✓ | Imputation is tested against known values and edge cases including all-missing groups and all-NA proteins. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [impute_from_model()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L658-L741), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L54-L68) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [build_model_impute() LOD imputation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L156-L234), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L157-L164) |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | found | [build_model_impute() lod_weight / impute_from_model() routes](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L156-L234), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L120-L126) |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | [hurdle_nested](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L188-L206), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L34-L36) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. MIS-STD-CHECKS: Functions check for missing and undefined values and never assume their absence

`.assert_model_input()` is the pre-processing gate before fitting and aggregation. It raises a classed error on `Inf`, `-Inf` and `NaN` responses, on `NA` in hierarchy/factor/sample key columns, on zero-row input, and on duplicate keys; an `NA` intensity is deliberately treated as a missing observation and passes (G2.13, G2.16). `which_missing()` rejects any `NA` input (G2.15). The LOD estimator filters `NA` before summarising and sets `na.rm` explicitly (its roxygen records `@srrstats {G2.15}`).

- [`.assert_model_input()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L262-L300)
- [`.lod_from_values()` filters NA and records G2.15](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L94-L119)
- [Tests: Inf/-Inf/NaN, NA keys, empty input, all-NA protein](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L21-L67)
- [Test: which_missing rejects NA](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L230-L232)
- [Package docs on missing and non-finite values](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L43-L57)

## 2. MIS-STD-OPTIONS: Users can choose how missing values are handled (error, ignore with a warning, or impute)

The `method` argument of `build_contrast_analysis()` lets the user choose: `lm`/`limma` drop missing responses per fit and report them (G2.14b), the `_impute` methods replace them at the LOD (G2.14c), and the detection methods model them as detection. There is no method or option that makes the analysis error on an `NA` response (G2.14a); erroring is reserved for non-finite values and `NA` in key columns. Because the criterion lists error, ignore-with-warning and impute as the available choices and the tool offers only ignore-with-warning and impute (plus detection modelling), this is half met.

- [`build_contrast_analysis()` method list](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L24-L36)
- [`build_model()` drops missing responses (G2.14b)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L34-L36)
- [`build_model_impute()` imputes (G2.14, G2.14c)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L151-L156)
- [Package docs: the method argument decides how missing observations are handled](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L44-L49)

## 3. MIS-UNB-LABELS: Group-aware imputation is accounted for in the test

The imputation is group-aware: the value at a missing cell is the observed-data fit's value, in `~ group_` the observed mean of the cell's group, and `impute_from_model()` fills cells with the model's group prediction. The tool accounts for this in the test. The `lm_impute` refit borrows variance from successful fits so that variance is not underestimated by the constant imputation, weights each missing value by its detection probability (so values missing at random get ~0 weight), flags imputed rows in `estimate_type = "lod_imputed"`, and for the `posterior` mode carries each missing cell's information fraction into the standard errors. The `ModelBasedImputation` vignette explicitly warns that the filled matrix adds the model's group structure and directs users to the `lm_impute` contrasts for tests.

- [`build_model_impute()` refits at the LOD and borrows variance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L194-L216)
- [`.detection_probability()` down-weights by censoring probability, excluding random loss](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L261-L317)
- [`.posterior_cells()` propagates information into the standard errors](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L385-L414)
- [estimate_type marks lod_imputed rows](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ImputeModel.R#L103-L127)
- [Vignette Caveats: group structure is added; use lm_impute for tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L120-L122)

## 4. MIS-PRV-MARK: Each value in the output is marked as observed or imputed

`impute_from_model()` returns an `LFQData` with the added columns `imputed` (TRUE for a filled cell) and `imputation_route` (complete/fitted/lod_refit/none). The `lm_impute` facade surfaces imputed rows via `estimate_type = "lod_imputed"` and the `lod_weight_sum` column. In prolfquapp the `SummarizedExperiment` carries an `imputedData` assay and a rowData block `imputation` with `n_observed`, `n_imputed` and `route` per feature, and its test asserts these.

- [`impute_from_model()` adds `imputed` and `imputation_route`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L644-L646)
- [`.fill_missing_response()` sets the `imputed` flag](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L750-L771)
- [prolfquapp writes the imputedData assay and imputation block](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L425-L443)
- [prolfquapp test: imputedData and imputation block](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-imputed-data.R#L1-L23)

## 5. MIS-STD-TEST: Imputation is tested against known values and edge cases

`impute_from_model()` is tested against known results (a missing cell is filled with the group mean; a paired design fills with group plus pair effect; complete features keep route `complete`) and against edge cases (a feature missing a whole group is refitted at the LOD via `lod_refit`; a model that cannot predict the missing cells gives route `none`). `lm_impute` is tested across the `lod_weight` modes (P = 0 gives the observed-data `lm`, P = 1 gives group means with every missing value at the LOD, missing-at-random gives no weight, complete data gives the `lm` results). `test-missing-nonfinite.R` covers all-NA proteins and zero-residual-variance (all-identical) data (G5.8c).

- [Imputation tests: group mean, paired, whole-group missing, route none](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-impute_from_model.R#L33-L209)
- [lod_weight tests: P=0, P=1, complete data, random loss](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod-weight.R#L158-L199)
- [Edge case: all-NA protein and zero residual variance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L87-L145)

# Defects noticed

- The `ModelBasedImputation` vignette states "the LOD is the median of their mean intensities", but the code and the `LMImputeModels` vignette compute the LOD as the 10% quantile of the observed values of low-observation groups, not a median of group means. [ModelBasedImputation.Rmd#L70](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L70) vs [LMImputeModels.Rmd#L161-L163](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L161-L163) and [tidyMS_missingness_imputation.R#L96-L119](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L96-L119).

# Not run

- The tool was not installed or executed; tests were read, not run. Runtime behaviour of the imputation methods was therefore not verified by execution; all verdicts rest on source and test evidence.
