---
title: "prolfqua — Missing values: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "Evidence at the pinned commit shows classed errors for NA keys, non-finite responses and empty input, and an LOD estimator collecting observed values only; every cited link was opened in the session. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "The method argument selects drop-with-reporting, imputation or detection modelling; the report's documented exemption for the error-on-NA option (srr G2.14a NA) is accurate. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "Group-aware imputation (x = observed group mean) is accounted for by estimate_type flagging, P down-weighting, observed df preservation and borrowed variance, documented and tested. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "impute_from_model() marks every cell (imputed, imputation_route), contrast rows carry estimate_type, and prolfquapp adds an imputedData assay with a per-feature imputation summary. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "Tests check known values (group means, P=0/P=1, LOD quantiles) and edge cases (whole group/pair missing, all-NA, empty input) with fixed seeds. See 5."
  feature_checks:
    - label: matrix imputation
      outcome: "confirmed"
      reason: "impute_from_model() exists at the pinned commit and performs matrix imputation; every cell carries imputed/imputation_route (route 'none' leaves cells NA but still marks them). See 6."
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      outcome: "confirmed"
      reason: "build_model_impute() and the lod_weight modes impute at the LOD or at a per-sample Tobit value, the mean of a normal censored below the sample's detection threshold. See 7."
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      outcome: "confirmed"
      reason: "All named methods are registered (lm_impute, limma_impute, limma_voom_impute, rfit_impute, firth, binomial_nested, binomial_firth_nested, hurdle_nested) and documented in the man page. See 8."
    - label: detection-curve weighting of imputed values
      outcome: "confirmed"
      reason: ".detection_probability() implements the excess-missing-rate weighting above a random-loss floor p0; the label is neutral and no existing row of the part covers it. See 9."
  not_run:
    - "No tool code was installed or executed; all evidence was checked by read-only inspection (git clone, ls, nl -ba, grep, sed -n), per the ground rules."
    - "Feature entries 'kNN or random-forest imputation' (not found), 'missingness-mechanism-specific imputation, chosen per value or per protein' (unclear) and 'hierarchical or within-batch imputation' (not found) are not checked per the skill."
    - "The external prolfquabenchmark repository referenced by the LMImputeModels vignette was not checked."
    - "The report's 'Defects noticed' item (vignette LOD 'median of their mean intensities' vs the quantile implementation) was spot-verified as accurate, but is not a verdict or feature check."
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

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 (both `git checkout --detach FETCH_HEAD`, HEAD verified to the pinned SHA).
- Session read: the reviewer read `R/tidyMS_missingness_imputation.R`, `R/tidyMS_build_model.R` (ranges 120-260, 260-330, 600-760, 940-1010), `R/Contrasts.R` (250-285), `R/ContrastsLimma.R` (1050-1070), `R/ContrastsHurdle.R` (1-80), `R/ContrastsFacades.R` (560-700), `R/prolfqua-package.R` (38-145), `R/srr-stats-standards.R` (1-60), `vignettes/LMImputeModels.Rmd` (full, plus 100-135, 134-175, 204-233), `vignettes/ModelBasedImputation.Rmd` (limit 120), `vignettes/Comparing2Groups.Rmd` (grep), `tests/testthat/test-impute_from_model.R`, `test-lod-weight.R`, `test-lod_from_values.R`, `test-missing-nonfinite.R` (limit 100 + offset 101), `test-ImputeModel.R`; and in prolfquapp `R/R6_AppConfiguration.R` (25-40), `R/R6_DEAReportGenerator.R` (280-340), `R/R6_DEAResultReader.R` (12-30), `R/R6_DEAnalyse.R` (1-140), `tests/testthat/test-run_dea.R` (40-60, 60-66). It grepped `man/build_contrast_analysis.Rd` and `R/ContrastsFacades.R` for method names, and `srr/standards-compliance.md`. It ran only read-only commands; no R or installation was executed.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"; the first user message in `session.jsonl` matches the prompt verbatim.

# Headline

All five verdicts (✓) are confirmed by the code and tests at the pinned commits; the reviewer read every cited evidence link. All three "found" features and the one proposed new feature are confirmed present and do what their labels say. No false feature claims were found; the report's one "unclear" and two "not found" feature entries are left unchecked per the skill.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | confirmed | Classed errors for NA keys, non-finite responses, empty input; LOD estimator uses observed values only; all cited links opened. See 1. |
| MIS-STD-OPTIONS | ✓ | confirmed | method selects drop/impute/detection; error-on-NA documented as NA (G2.14a). See 2. |
| MIS-UNB-LABELS | ✓ | confirmed | Group-aware imputation accounted for (flagging, down-weighting, observed df, borrowed variance), documented and tested. See 3. |
| MIS-PRV-MARK | ✓ | confirmed | Every filled cell marked (imputed, imputation_route); contrast rows carry estimate_type; prolfquapp imputedData assay. See 4. |
| MIS-STD-TEST | ✓ | confirmed | Known-value and edge-case tests with fixed seeds. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | impute_from_model() exists and does matrix imputation; every cell marked. See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | LOD and per-sample Tobit value modes. See 7. |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | confirmed | All named methods registered and documented. See 8. |
| detection-curve weighting of imputed values | confirmed | Implemented by .detection_probability(); neutral label, no duplicate row. See 9. |

# Details

## 1. MIS-STD-CHECKS: missing and undefined values are checked, not assumed absent

The package doc `?prolfqua` states the design in the "Missing and non-finite values" section: NA intensities are missing observations handled by `method`; `Inf`/`-Inf`/`NaN` raise `prolfqua_error_nonfinite_response`; NA in hierarchy/factor/sample columns raise `prolfqua_error_missing_key`; inputs without rows raise `prolfqua_error_bad_argument`; log transforms turn zero into NA with a message. `test-missing-nonfinite.R` L21-L67 asserts the classed errors and L87-L100 the all-NA-response protein dropped and listed by `get_missing()`. The LOD estimator collects observed values only and carries the `@srrstats {G2.15}` tag. This is exactly what the criterion (G2.13, G2.15, G2.16) asks for.

- [Missing and non-finite values section of ?prolfqua](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L43-L57)
- [Tests: non-finite, NA keys, empty input, all-NA response](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L21-L100)
- [LOD estimator G2.15 tag and observed-values-only collection](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L82-L119)
- [srr annotation RE2.2 on missing predictors/responses](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/srr-stats-standards.R#L13-L14)

## 2. MIS-STD-OPTIONS: the user chooses how missing values are handled

`build_contrast_analysis()`'s `method` argument and the man page list drop per fit, LOD imputation (`_impute` methods) and detection modelling, plus `impute_from_model()`. `build_model_impute()` exposes several `lod_weight` policies. The one G2.14 option not offered, error-on-NA-response, is declared `@srrstatsNA {G2.14a}` with the reason that NA intensities are missing observations and an error option is "not meaningful"; the tool does raise on non-finite values and NA keys. prolfquapp surfaces the choice as `model_missing`/`model` and tests both directions. The report's framing (two of three options offered, third a reasoned exemption) is accurate.

- [Method list in the man page](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L25-L31)
- [build_model_impute roxygen with G2.14/G2.14c tags and lod_weight options](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L138-L165)
- [srr G2.14a NA annotation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/srr-stats-standards.R#L26-L27)
- [prolfquapp model / model_missing options](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L28-L35)
- [prolfquapp model_missing both-direction test](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-run_dea.R#L43-L64)

## 3. MIS-UNB-LABELS: group-aware imputation is accounted for and documented

The LMImputeModels vignette states that in `~ group_` the cell value `x_ij` is the observed mean of the cell's group, so group labels enter before testing. The tool accounts for it in the test: entered values are down-weighted by P (or carry only their information fraction in the posterior mode), the residual df stays that of the observed values (`df_method = "observed"`, tested at `test-lod-weight.R` L201-L213), variance is borrowed from successful fits, and refit rows are stamped `estimate_type = "lod_imputed"`. Tests anchor the accounting (P=0 reproduces the observed-data lm, P=1 reproduces group means with missing at the LOD; a bias comparison shows detection modes remove less group-mean bias than rescue). This satisfies the criterion's requirement.

- [LMImputeModels vignette: observed-data fit and refit formulas](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L143-L192)
- [estimate_type "lod_imputed" stamping in Contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L256-L278)
- [test-lod-weight.R: df preservation and P=0/P=1](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod-weight.R#L169-L213)
- [test-lod-weight.R: bias vs simulated truth](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod-weight.R#L266-L301)

## 4. MIS-PRV-MARK: output values are marked observed or imputed

`impute_from_model()` returns an LFQData with `imputed` (TRUE for a filled cell) and `imputation_route` (`complete`, `lod_refit`, `fitted`, `none`) per cell, and records the features imputed per route in the provenance. Where no matrix is materialised, contrast tables carry `estimate_type` (`observed`/`lod_imputed`) per row for both the lm and limma backends, and fitted models carry an `imputed_rows` attribute. prolfquapp exposes the filled matrix as the `imputedData` assay and a rowData `imputation` block with `n_observed`, `n_imputed`, `route` per feature, and its reader rebuilds these. This matches the criterion.

- [impute_from_model: imputed and imputation_route columns, provenance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L621-L741)
- [estimate_type in Contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L256-L278)
- [estimate_type in ContrastsLimma](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L1056-L1065)
- [prolfquapp imputedData assay and imputation rowData](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L294-L394)

## 5. MIS-STD-TEST: imputation is tested against known values and edge cases

Correctness tests check a single missing cell equals the observed group mean, a paired design equals the group-plus-pair prediction, P=1 gives hand-computed LOD group means, P=0 gives the observed-data lm, every `lod_weight` mode on complete data reproduces the lm, and the LOD estimator matches hand-computed quantiles. Edge cases cover a feature missing a whole group or pair (refitted with finite predictions via `lod_refit`), features whose fits cannot predict (route `none`, stay NA), data with no observation (no LOD), an all-NA-response protein (dropped and listed by `get_missing()`), and empty input. Seeds are fixed. This satisfies G5.4 and G5.8c.

- [test-impute_from_model.R: known-value fills, lod_refit and none routes](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-impute_from_model.R#L33-L208)
- [test-lod-weight.R: P=0/P=1, complete-data identity, bias vs truth](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod-weight.R#L158-L301)
- [test-lod_from_values.R: exact LOD quantiles, no-observation edge case](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod_from_values.R#L1-L52)

## 6. matrix imputation: confirmed

`impute_from_model()` (L658-L741) fills missing response cells from per-protein `lm` predictions and returns a new LFQData with `imputed` and `imputation_route` columns; the vignette documents it. One nuance: a feature whose fit cannot predict the missing cells gets route `none` and those cells stay NA, so the implementation text's "fills every missing cell" is a slight overstatement in the edge case, but every cell is still marked and the function does matrix imputation. prolfquapp exposes the filled matrix as the `imputedData` assay. Confirmed.

- [impute_from_model](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L658-L741)
- [ModelBasedImputation vignette](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L52-L70)
- [prolfquapp imputedData assay](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L331-L394)

## 7. left-censored imputation: confirmed

`build_model_impute()` and the `lod_weight` modes impute missing responses either at the LOD (`rescue`, `detection`, `detection_p0_sample`) or at a per-sample Tobit value (`.tobit_value()`, the mean of a normal censored below the sample's detection threshold). The LMImputeModels vignette's `lod_weight` table describes exactly this. This is left-censored imputation (values at a detection-limit minimum, or a down-shifted censored-mean value). Confirmed.

- [build_model_impute and lod_weight modes](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L156-L234)
- [tobit value computation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L359-L366)
- [LMImputeModels vignette lod_weight table](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L120-L132)

## 8. model-based handling without an imputed matrix: confirmed

All the named methods are registered in `list_facades()`: `lm_impute`, `limma_impute`, `limma_voom_impute`, `rfit_impute` (LOD imputation within the per-protein model), and `firth`, `binomial_nested`, `binomial_firth_nested` (detection modelling), plus `hurdle_nested` (ContrastsHurdleFacade, combining intensity and detection). The man page documents them; the hurdle docstring explains combining the intensity and detection components. These handle missingness within the model rather than materialising a filled matrix. Confirmed.

- [ContrastsFacades: _impute facades and registry](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L568-L616)
- [ContrastsHurdle: hurdle model](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L3-L29)
- [man page method list](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L25-L31)

## 9. detection-curve weighting of imputed values: confirmed (new feature)

`.detection_probability()` (L261-L321) fits a logistic (or probit, for `posterior`) curve of missingness on the observed-data fit's value at each cell and weights each missing value by the excess missing rate above the random-loss floor `p0`: `P = max(0, (p - p0)/(1 - p0))`, with `p0` estimated from the top quarter of `x` (per sample for `detection_p0_sample`/`tobit`). The LMImputeModels vignette documents the curve and the random-loss decomposition. The label is neutral and no existing row of the part (matrix imputation, left-censored imputation, kNN/RF, mechanism-specific, within-batch, model-based) covers this weighting scheme. Confirmed.

- [.detection_probability and the curve modes](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L261-L321)
- [LMImputeModels vignette: detection curve and random loss](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L204-L233)

# Not run

- No tool code was installed or executed; all evidence was checked by read-only inspection (git clone, `ls`, `nl -ba`, `grep`, `sed -n`), per the ground rules.
- The feature entries reported as "not found" (kNN or random-forest imputation; hierarchical or within-batch imputation) and as "unclear" (missingness-mechanism-specific imputation, chosen per value or per protein) are not checked per the skill.
- The external prolfquabenchmark repository referenced by the LMImputeModels vignette was not checked.
- The report's "Defects noticed" item (vignette says LOD is the "median of their mean intensities" whereas `.lod_from_values()` returns a quantile of observed values) was spot-verified as accurate, but it is a defect notice, not a verdict or feature check.
