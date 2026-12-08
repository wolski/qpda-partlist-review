---
title: "prolfqua — Missing values: AI-assisted part review"
author: "qpda-review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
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
      reason: "Missing and undefined values are checked in pre-processing (NA keys, Inf/-Inf/NaN and empty input raise classed errors; NA intensity is a missing observation), and summaries never assume non-missingness. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✓"
      reason: "The method argument lets users choose how missing values are handled: dropped per fit with a reported message, imputed at the LOD, filled from fitted models, or modelled as detection; erroring on NA is documented as not applicable (NA is a missing observation). See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✓"
      reason: "Imputation is group-aware (group means, per-group LOD, detection curves on group values), and the tool accounts for it: imputed rows are flagged estimate_type 'lod_imputed', variance is borrowed and degrees of freedom adjusted, detection-weight modes down-weight by P and propagate information, and the vignette warns to use the lm_impute contrasts for tests. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✓"
      reason: "impute_from_model() returns a matrix in which every cell carries an `imputed` flag and each feature an `imputation_route`; prolfquapp's SummarizedExperiment carries an imputedData assay and an `imputation` rowData block; contrast results carry per-feature estimate_type. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✓"
      reason: "Imputation is tested against known values (group mean fill, P=0 equals observed-data lm, P=1 gives LOD group means, borrowed covariance/df) and edge cases (all-NA response absent and listed as missing, a feature missing a whole group refitted at the LOD). See 5."
  features:
    - label: matrix imputation
      status: "found"
      implementation: "impute_from_model(model, lfqdata); prolfquapp make_SummarizedExperiment() / .imputed_assay()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L658-L741"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/impute_from_model.Rd#L1-L35 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L56-L74"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "found"
      implementation: "build_model_impute() with lod_weight=\"rescue\" (default) via impute_refit_singular()/.impute_one_protein(); the \"tobit\" and \"posterior\" lod_weight modes compute down-shifted values; limma_impute / limma_voom_impute via .impute_limma_data()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L1086-L1090 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L246-L264"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L178-L202 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L62-L77"
    - label: kNN or random-forest imputation
      status: "not found"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "found"
      implementation: "build_model_impute() lod_weight modes \"detection\", \"detection_p0_sample\", \"tobit\", \"posterior\" via .detection_probability(), .posterior_cells(), .refit_lod_weighted(); impute_from_model() picks a per-protein route (fitted / lod_refit / none)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L261-L300 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L487-L520"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L120-L126 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L62-L77"
    - label: hierarchical or within-batch imputation
      status: "not found"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "found"
      implementation: "build_contrast_analysis(method = \"hurdle_nested\") via ContrastsHurdleNestedFacade / ContrastsHurdleFacade; detection models firth, binomial_nested, binomial_firth_nested"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L188-L201 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L45-L110"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L107-L114"
  new_features: []
  defects:
    - summary: "The ModelBasedImputation vignette describes the LOD as 'the median of their mean intensities', but the implementation takes the prob (0.1) quantile of collected observed values (5% then 1% fallback)."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L70 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L82-L96"
    - summary: "The prolfquapp Grp2Analysis vignette describes LOD estimation as 'the mean of the 1% smallest group averages', which differs from the tiered-quantile implementation and from the LMImputeModels vignette."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L412 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L96-L126"
  not_run:
    - "Nothing of the tool was installed, loaded or executed; all evidence is source-traced from documentation, source and test files."
    - "The actual numerical value produced by an imputation run on a dataset was not checked, because the tool's code is never executed."
    - "Whether the limpa-package imputation (imputeByExpTilt / voomaLmFitWithImputation) behaves as documented in the limpa package itself was not checked; prolfqua delegates to that external package."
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

qpda-review, from local plugin (the skill file at `<home>/projects/prolfqua_fml/qpda-partlist-review/skills/qpda-review/SKILL.md`).

# Method

- Components cloned:
  - prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038` (git rev-parse HEAD = `2e5aca0ad442a849670ff4ea53c08882c1c2f038`)
  - prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (git rev-parse HEAD = `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`)
- Commands run (all exit status 0):
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD`
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD`
  - Read-only inspection: `ls`, `rg`, `grep -n`, `nl -ba`, `sed -n`, `wc`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua handles missing values both by imputing a matrix (`impute_from_model()`, which returns a complete `LFQData` with per-value `imputed` flags and per-feature `imputation_route`) and within the statistical model (the `_impute` methods refit features at the limit of detection with borrowed variance, and the detection / hurdle models handle dropout without imputing). The part is well covered: all five criteria are met, and four of the six feature rows are found; kNN/random-forest and hierarchical/within-batch imputation are not offered.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Missing and undefined values are checked in pre-processing, and summaries never assume non-missingness. See 1. |
| MIS-STD-OPTIONS | ✓ | Users choose drop-per-fit (with a reported message), LOD imputation, model-based fill, or detection modelling; erroring on NA is documented as not applicable. See 2. |
| MIS-UNB-LABELS | ✓ | Imputation is group-aware, and the tool accounts for it in the test (estimate_type flag, borrowed variance, adjusted df, detection-probability weights, information propagation). See 3. |
| MIS-PRV-MARK | ✓ | impute_from_model() marks each value observed/imputed; prolfquapp carries imputedData plus an imputation rowData block; contrasts carry estimate_type. See 4. |
| MIS-STD-TEST | ✓ | Imputation is tested against known values and the all-NA and empty-group edge cases. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [impute_from_model()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L658-L741), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/impute_from_model.Rd#L1-L35) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [build_model_impute() / .impute_one_protein()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L1086-L1090), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L178-L202) |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | found | [.detection_probability()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L261-L300), [.refit_lod_weighted()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L487-L520), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L120-L126) |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | [ContrastsHurdleNestedFacade](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L188-L201), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L107-L114) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. MIS-STD-CHECKS: missing and undefined values are checked, and never assumed absent

The pre-processing check `.assert_model_input()` is the gate for every model and aggregation path. It rejects zero-row input, raises a classed `prolfqua_error_nonfinite_response` for any `Inf`, `-Inf` or `NaN` response, raises `prolfqua_error_missing_key` for `NA` in hierarchy, factor or sample key columns, and only then does it treat `NA` intensities as missing observations (which pass through, to be dropped or imputed).

- [.assert_model_input() in R/conditions.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L262-L300)
- [G2.13, G2.15, G2.16 assessment in srr/standards-compliance.md](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-compliance.md#L165-L171)

The tool never assumes non-missingness: summaries over possibly-missing values either set `na.rm` explicitly or filter `NA` first. The LOD estimator filters observed values first (`observed <- data[!is.na(data[[response]]), ]`), and `which_missing()` rejects `NA` input. The G2.15 standard is annotated directly on `.lod_from_values()`.

- [.lod_from_values() in R/tidyMS_missingness_imputation.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L94-L126)
- [which_missing() rejects NA, test-missing-nonfinite.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L230-L232)
- [Inf/-Inf/NaN and NA-key behaviour is tested in test-missing-nonfinite.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L21-L57)

For undefined values the design raises a classed error rather than silently ignoring or removing them; this limit is recorded as "no option to ignore or remove non-finite values, by design". The criterion is met: checks exist, and the tool does not pass possibly-missing data to base routines that assume non-missingness.

## 2. MIS-STD-OPTIONS: users choose how missing values are handled

The `method` argument of `build_contrast_analysis()` is the documented control: `lm`, `rlm`, `rfit`, `limma`, `limma_voom`, `deqms`, `lmer_nested`, `ropeca_nested` drop the missing responses per fit; the `_impute` methods (`lm_impute`, `limma_impute`, `limma_voom_impute`, `rfit_impute`) impute at the limit of detection; `impute_from_model()` fills the matrix from the fitted models; `firth`, `binomial_nested`, `binomial_firth_nested` and `hurdle_nested` model the missingness as detection. This choice is stated in the Modelling methods vignette and annotated with G2.14/G2.14c on `build_model_impute()`.

- [Method list in build_contrast_analysis()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L30-L77)
- [Missing-values section in vignettes/ModellingMethods.Rmd](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L107-L118)
- [G2.14 / G2.14c tags on build_model_impute()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L151-L154)

The "ignore with a warning" option is the drop-per-fit path, which reports dropped responses: `.record_model_fits()` records `"responses dropped"` ("NA response (missing observation) left out of the fit") with a count, and this is surfaced through `provenance()`. The impute path is `build_model_impute()` and the limma `_impute` builders. G2.14a (error on missing data) is deliberately not offered for `NA` intensities: `srr-stats-standards.R` annotates it as not applicable, on the grounds that an `NA` intensity is a missing observation in LFQ data, while non-finite values and `NA` keys do raise errors.

- [Drop-per-fit recorded in .record_model_fits()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L1286-L1331)
- [G2.14a marked not applicable in R/srr-stats-standards.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/srr-stats-standards.R#L25-L28)

## 3. MIS-UNB-LABELS: group-aware imputation, and how the tool accounts for it

The imputation is group-aware. `MissingHelpers` computes per-group statistics and derives the LOD from groups at most half observed; the LOD-imputation `_impute` methods refit features missing a whole group; `impute_from_model()` fills each missing cell with the model's group-specific prediction; and the `lod_weight` detection modes set the predictor `x` to the observed mean of the cell's group. The tool accounts for this in the test in several ways:

- Imputed estimates are flagged: `estimate_type` is set to `"lod_imputed"` for refit rows (per-feature) and `"observed"` otherwise.
- Variance is not underestimated: refits borrow variance from successful fits (`compute_borrowed_variance()`), and `df_method` chooses `max(n_observed - p, 1)` or the borrowed median df.
- The detection-weight modes weight a missing value by its detection probability `P` and, in the `"posterior"` mode, carry the cell's information fraction `f` into the standard errors, so a value likely lost at random adds almost nothing.
- The ModelBasedImputation vignette states the caveat explicitly: imputation adds the group structure of the model to the data, the filled values carry no noise, and "for tests use the contrasts of `lm_impute`, which account for the imputation."

- [estimate_type stamping in R/Contrasts.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L255-L278)
- [estimate_type stamping for the limma family in R/ContrastsLimma.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L1055-L1066)
- [Borrowed variance in compute_borrowed_variance()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L887)
- [Caveats in vignettes/ModelBasedImputation.Rmd](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L120-L122)

## 4. MIS-PRV-MARK: each value is marked as observed or imputed

`impute_from_model()` returns a new `LFQData` in which every cell is marked: the `imputed` column is `TRUE` for a filled cell and `FALSE` for an observed cell, and each feature carries one `imputation_route` (`complete`, `fitted`, `lod_refit`, or `none`). The `model_df` of the `_impute` builders likewise carries an `imputed` column and a `lod_weight_sum`. On the contrast output, each row is marked by `estimate_type`. prolfquapp's `make_SummarizedExperiment()` carries an `imputedData` assay built with `prolfqua::impute_from_model()` and a rowData block `imputation` with `n_observed`, `n_imputed` and `route` per feature.

- [imputed and imputation_route columns in impute_from_model()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L722-L726)
- [.fill_missing_response() sets the per-cell imputed flag](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L750-L769)
- [prolfquapp imputedData assay and imputation rowData block](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L293-L306)
- [prolfquapp .imputed_assay() summary](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L423-L442)

The per-value flag is on the matrix-imputation output and the per-feature `estimate_type` is on the contrast output; both make the observed/imputed origin of an output value explicit.

## 5. MIS-STD-TEST: imputation is tested against known values and edge cases

Correctness tests cover the documented behaviour. `test-impute_from_model.R` verifies that a missing cell is filled with the group mean of the observed values, that an additive paired design fills the cell with the group plus pair effect, that a feature missing a whole group gets finite predictions through the `lod_refit` route, and that observed values are unchanged. `test-lod-weight.R` verifies that `P = 0` reproduces the observed-data `lm`, that `P = 1` gives the group means with every missing value at the LOD, that values missing at random get no weight, and that the weighted modes are invariant to multiplying observation weights by a constant. `test-ImputeModel.R` verifies that imputed coefficient tables use the borrowed covariance and df.

- [Known-value fill tests in test-impute_from_model.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-impute_from_model.R#L33-L62)
- [LOD-refit and whole-group edge case in test-impute_from_model.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-impute_from_model.R#L85-L105)
- [P=0 / P=1 correctness in test-lod-weight.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod-weight.R#L169-L199)
- [Borrowed covariance and df in test-ImputeModel.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ImputeModel.R#L3-L23)

The all-NA edge case is tested: a protein with an all-`NA` response is absent from the contrasts and listed as missing, for both `lm` and `limma`; the LOD estimator is tested for empty data and for the tiered quantile fallbacks in `test-lod_from_values.R`.

- [All-NA response edge case in test-missing-nonfinite.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L87-L105)
- [LOD estimator edge cases in test-lod_from_values.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod_from_values.R#L13-L45)

# Defects noticed

- [ModelBasedImputation.Rmd describes the LOD as "the median of their mean intensities", but the implementation takes the `prob` (default 0.1) quantile of the collected observed values, with 5% and 1% fallbacks.](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L70)
- [prolfquapp's Grp2Analysis vignette describes LOD estimation as "the mean of the 1% smallest group averages", which differs from the tiered-quantile implementation and from the LMImputeModels vignette.](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L412)

# Not run

- Nothing of the tool was installed, loaded or executed; all evidence is source-traced from documentation, source and test files.
- The actual numerical value produced by an imputation run on a dataset was not checked, because the tool's code is never executed.
- Whether the limpa-package imputation (`imputeByExpTilt` / `voomaLmFitWithImputation`) behaves as documented in the limpa package itself was not checked; prolfqua delegates to that external package.
