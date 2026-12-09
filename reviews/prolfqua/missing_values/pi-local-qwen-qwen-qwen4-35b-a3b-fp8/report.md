---
title: "prolfqua — Missing values: AI-assisted part review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "NA keys, non-finite responses and empty inputs raise classed errors before fitting; NA responses are missing observations handled per method, with the checks documented in ?prolfqua and tested. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✓"
      reason: "The method argument selects drop-with-reporting, LOD/model imputation or detection modelling; an error-on-NA-response option is declared not applicable with a documented reason. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✓"
      reason: "Imputation is group-aware by design (x is the observed group mean), and the tool flags imputed estimates, down-weights or information-weights entered values, keeps observed df and borrows variance, documented in the LMImputeModels vignette. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✓"
      reason: "impute_from_model() marks every cell (imputed, imputation_route); contrast tables mark every row estimate_type observed/lod_imputed; prolfquapp carries an imputedData assay with per-feature imputation provenance. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✓"
      reason: "Imputation is tested against known values (group means, LOD group means at P = 1, exact LOD quantiles, recovery of lm at P = 0) and edge cases (whole groups missing, all-NA data, empty input), with fixed seeds. See 5."
  features:
    - label: matrix imputation
      status: "found"
      implementation: "impute_from_model() fills every missing cell of an LFQData from per-protein model predictions; prolfquapp's make_SummarizedExperiment() exposes the filled matrix as the imputedData assay"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L658-L741"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L52-L70"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "found"
      implementation: "build_contrast_analysis(method = \"lm_impute\", lod_weight = ...) and build_model_impute(): missing values enter at the LOD (impute_refit_singular, rescue mode) or at a per-sample Tobit value, the mean of a normal censored below the sample's detection threshold"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L156-L234"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L120-L132"
    - label: kNN or random-forest imputation
      status: "not found"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "unclear"
      implementation: "lm_impute lod_weight = \"posterior\" / \"detection\" modes: .detection_probability() and .posterior_cells() assign each missing cell a censoring-vs-random-loss weight (P, w) and value from a detection curve"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L261-L321"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L120-L126"
      note: "The mechanism (censored vs lost at random) is inferred per value in the posterior and detection modes, but the user chooses one lod_weight mode for the whole analysis, not a mechanism per value or per protein; the row's 'chosen per value or per protein' matches only partly."
    - label: hierarchical or within-batch imputation
      status: "not found"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "found"
      implementation: "build_contrast_analysis() methods \"lm_impute\", \"limma_impute\", \"limma_voom_impute\", \"rfit_impute\" impute within the per-protein model; \"binomial_nested\", \"binomial_firth_nested\", \"firth\" model missingness as detection; \"hurdle_nested\" (ContrastsHurdleFacade) combines intensity and detection tests"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L3-L29"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L25-L31"
  new_features:
    - label: "detection-curve weighting of imputed values"
      implementation: "lm_impute lod_weight modes \"detection\", \"detection_p0_sample\", \"tobit\", \"posterior\": a logistic (or probit) curve of missingness on the observed-data fit's value, fitted over all cells, weights each missing value by the excess missing rate above a random-loss floor p0"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L261-L321"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L204-L233"
  defects:
    - summary: "The ModelBasedImputation vignette says the LOD is 'the median of their mean intensities', but MissingHelpers$get_lod()/.lod_from_values() compute a quantile (default 10%) of the observed values of low-observation groups, as the get_lod() docstring itself states"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L70"
  not_run:
    - "No code was installed or executed; all tests were read, not run (per the skill's ground rules)."
    - "The prolfquabenchmark article on simulated missingness referenced by the LMImputeModels vignette is an external repository outside the reviewed components and was not checked."
    - "Rendered HTML vignettes and the pkgdown site were not checked; only the Rmd sources in the repositories at the pinned commits."
    - "The prolfqua srr/ self-assessment files (standards-compliance.md etc.) were skimmed for context but their claims were not independently re-verified beyond the cited code and tests."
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

qpda-review, local plugin at <repository>/skills/qpda-review (commit not recorded).

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD` — exit 0, printed 2e5aca0ad442a849670ff4ea53c08882c1c2f038
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD` — exit 0, printed ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
  - read-only inspection only: `ls`, `nl -ba`, `grep -n`/`grep -rin`, `wc -l` on the clones — all exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua handles missing values in two places: within the statistical model (`lm_impute`, `limma_impute`, `limma_voom_impute`, `rfit_impute` refit failed or missing-group proteins at a limit of detection, with detection-curve weighting, Tobit values and a posterior-mean mode; plus binomial detection and hurdle models) and as a filled matrix (`impute_from_model()`). All five criteria are met: the design checks missing and undefined values up front, lets the user choose drop-with-reporting, imputation or detection modelling, flags and down-weights group-aware imputed values, marks every output value or row as observed or imputed, and tests imputation against known values and all-missing edge cases. No kNN/random-forest imputation and no within-batch imputation are offered; per-value mechanism-specific imputation exists in the posterior mode but the mechanism is not chosen per value or per protein.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | NA keys, non-finite responses and empty inputs raise classed errors before fitting; NA responses are missing observations handled per method. See 1. |
| MIS-STD-OPTIONS | ✓ | The `method` argument selects drop-with-reporting, imputation or detection modelling; error-on-NA-response is declared not applicable with a documented reason. See 2. |
| MIS-UNB-LABELS | ✓ | Imputation is group-aware by design; the tool flags imputed estimates, down-weights entered values, keeps observed df and borrows variance, documented in the vignette. See 3. |
| MIS-PRV-MARK | ✓ | Every filled cell carries `imputed`/`imputation_route`; every contrast row carries `estimate_type` observed/lod_imputed. See 4. |
| MIS-STD-TEST | ✓ | Known-value tests (group means, P = 1 LOD group means, P = 0 recovers lm, exact LOD quantiles) and edge cases (whole groups missing, all-NA data, empty input) with fixed seeds. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [impute_from_model()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L658-L741), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L52-L70) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [build_model_impute() / lod_weight modes](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L156-L234), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L120-L132) |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | unclear | The posterior/detection modes infer the mechanism (censored vs random loss) per cell, but `lod_weight` selects one mode per analysis, not per value or per protein. See note above. |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | [lm_impute and other _impute facades](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L568-L616), [hurdle_nested](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L3-L29), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L25-L31) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| detection-curve weighting of imputed values | [lod_weight "detection"/"detection_p0_sample"/"tobit"/"posterior" via .detection_probability()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L261-L321) |

# Details

## 1. MIS-STD-CHECKS: missing and undefined values are checked, not assumed absent

The package documentation (`?prolfqua`, section "Missing and non-finite values") states the design: an `NA` intensity is a missing observation whose handling is decided by the `method` argument; `Inf`, `-Inf` and `NaN` intensities stop fitting and aggregation with `prolfqua_error_nonfinite_response`; `NA` in hierarchy, factor or sample columns raises `prolfqua_error_missing_key`; inputs without rows raise `prolfqua_error_bad_argument`; log transforms turn zero intensities into `NA` with a message. The tests demonstrate every one of these: [test-missing-nonfinite.R L21-L67](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L21-L67) checks the classed errors for non-finite responses (in facades, model building and aggregation), NA keys and empty input, and L87-L100 checks that a protein with an all-NA response is absent from the contrasts and listed by `get_missing()`. The imputation helpers do not assume non-missingness: the LOD estimator collects observed values only and carries an `@srrstats {G2.15}` tag ([tidyMS_missingness_imputation.R L94-L100](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L94-L100)), and the srr annotations record that missing predictors raise and missing responses are dropped or imputed ([srr-stats-standards.R L13-L14](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/srr-stats-standards.R#L13-L14)).

- [Missing and non-finite values section of ?prolfqua](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L43-L57)
- [Tests: non-finite, NA keys, empty input, all-NA response](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L21-L100)
- [srr annotations RE2.2 and G2.14a](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/srr-stats-standards.R#L13-L27)

## 2. MIS-STD-OPTIONS: the user chooses how missing values are handled

The `method` argument of `build_contrast_analysis()` is the handling choice, documented in `?prolfqua` and the man page: dropped per fit (`lm`, `limma`, ...), imputed at the limit of detection (the `_impute` methods), or modelled as detection (`firth`, `binomial_nested`, `hurdle_nested`), with `impute_from_model()` filling a matrix from fitted models. Dropping is the "ignore with reporting" option: the model's provenance records missing responses dropped per fit, unestimable feature/contrast pairs are returned by `get_missing()` and listed in the analysis provenance, and the tests assert this (a protein with an all-NA response is absent from the contrasts and listed as missing). Imputation offers several selectable policies (`lod_weight`: rescue, detection, detection_p0_sample, tobit, posterior). The one option from G2.14 not offered is error-on-missing-response: the package declares G2.14a not applicable with the reason that NA intensities are missing observations in LFQ data and an error option "is not meaningful" ([srr-stats-standards.R L26-L27](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/srr-stats-standards.R#L26-L27)); undefined (non-finite) values do raise, and NA keys raise. In prolfquapp the choice surfaces as `processing_options$model_missing` (default TRUE) and `processing_options$model` (default `"lm_impute"`), tested in both directions in [test-run_dea.R L43-L64](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-run_dea.R#L43-L64). Given the standard's "where possible" framing and the documented, tested choice between ignore-with-reporting and several imputation policies, this is met; the missing error-on-NA option is a declared, reasoned exemption rather than an oversight.

- [Method list and imputation options in the man page](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L25-L31)
- [build_model_impute roxygen, including the G2.14/G2.14c srr tags](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L138-L165)
- [prolfquapp processing options model / model_missing](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L28-L35)

## 3. MIS-UNB-LABELS: group-aware imputation is accounted for and documented

Imputation in this part is group-aware by construction: every mode starts from a per-protein fit whose value at a cell `x_ij` is the design prediction of that cell — in `~ group_` the observed mean of the cell's group — and the detection curve regresses missingness on that `x`, so group labels enter before testing. The tool accounts for this in the test, as the criterion requires: entered values are down-weighted by P (the excess missing rate above the random-loss floor) or enter with weight 1 but only their information fraction `f_ij` in the standard errors (posterior mode); the residual degrees of freedom stay those of the observed values (`df_method = "observed"`, tested at [test-lod-weight.R L201-L213](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod-weight.R#L201-L213)); variance is borrowed from successful fits so it is not underestimated by the constant imputation ([build_model_impute docstring](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L120-L124)); and refit rows are flagged `estimate_type = "lod_imputed"` ([Contrasts.R L256-L278](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L256-L278)). The LMImputeModels vignette states the whole design in formulas, including that `x` follows the design and that the refit adds residuals but no degrees of freedom, and tests anchor the accounting: P = 0 reproduces the observed-data lm exactly and P = 1 reproduces group means with missing values at the LOD ([test-lod-weight.R L169-L199](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod-weight.R#L169-L199)), and a bias comparison against the simulated truth shows the detection modes remove less group-mean bias than the rescue ([test-lod-weight.R L266-L301](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod-weight.R#L266-L301)).

- [LMImputeModels vignette: observed-data fit, refit formulas, df and borrowing](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L143-L192)
- [estimate_type "lod_imputed" stamping in Contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L256-L278)
- [Comparing2Groups vignette: lm_impute and estimate_type explained to users](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/Comparing2Groups.Rmd#L130-L141)

## 4. MIS-PRV-MARK: output values are marked observed or imputed

`impute_from_model()` returns a new LFQData in which every cell carries two added columns: `imputed` (TRUE for a filled cell) and `imputation_route` (`complete`, `lod_refit`, `fitted`, `none`), and its provenance records the features imputed per route ([tidyMS_build_model.R L644-L646, L722-L739](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L644-L739)); the tests check the flag counts and routes ([test-impute_from_model.R L33-L61](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-impute_from_model.R#L33-L61)). Where no matrix is materialised, the marking is per estimate: contrast tables carry `estimate_type` (`observed` / `lod_imputed`) and `lod_weight_sum` per row for both the lm and limma backends ([Contrasts.R L256-L278](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L256-L278), [ContrastsLimma.R L1056-L1065](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L1056-L1065)), tested in [test-ImputeModel.R L88-L145](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ImputeModel.R#L88-L145); fitted models additionally carry an `imputed_rows` attribute identifying the entered rows ([test-ImputeModel.R L227-L239](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ImputeModel.R#L227-L239)). prolfquapp carries the marking into its outputs: the SummarizedExperiment gets an `imputedData` assay plus a rowData `imputation` block with `n_observed`, `n_imputed` and `route` per feature ([R6_DEAReportGenerator.R L294-L334](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L294-L334)), and the result reader rebuilds the imputed LFQData and per-feature imputation summary ([R6_DEAResultReader.R L13-L24](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAResultReader.R#L13-L24)).

- [impute_from_model: imputed and imputation_route columns, provenance records](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L621-L741)
- [prolfquapp imputedData assay and imputation rowData](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L294-L334)

## 5. MIS-STD-TEST: imputation is tested against known values and edge cases

Correctness tests (G5.4) check imputation against analytically known results: a single missing cell is filled with the exact group mean of the observed values, and a paired design with the exact group-plus-pair prediction ([test-impute_from_model.R L33-L83](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-impute_from_model.R#L33-L83)); with P = 1 forced, the estimates equal group means computed by hand with every missing value at the LOD; with P = 0 they equal the observed-data lm; on complete data every `lod_weight` mode reproduces the lm results; and the LOD estimator is checked against hand-computed quantiles on small constructed data ([test-lod-weight.R L158-L199](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod-weight.R#L158-L199), [test-lod_from_values.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod_from_values.R#L1-L52)). Edge cases (G5.8c) are covered: a feature missing a whole group is refitted through the `lod_refit` route with finite predictions, a feature missing a whole pair likewise, features whose fits cannot predict get route `none` and stay NA, data without any observation yield no LOD (NA), an all-NA-response protein is dropped and listed by `get_missing()`, and empty input raises. Simulations use fixed seeds (`seed = 42`, `withr::with_seed`), and a parameter-recovery-style test compares group-mean bias against the simulated truth.

- [test-impute_from_model.R: known-value fills, lod_refit and none routes](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-impute_from_model.R#L33-L208)
- [test-lod-weight.R: P = 0 / P = 1 known results, df preservation, bias vs truth](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod-weight.R#L158-L301)
- [test-lod_from_values.R: exact LOD quantiles, no-observation edge case](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod_from_values.R#L1-L52)

# Defects noticed

- The ModelBasedImputation vignette describes the LOD as "the median of their mean intensities" of the least-observed groups ([vignettes/ModelBasedImputation.Rmd L70](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L70)), but the implementation `.lod_from_values()` returns a quantile (default `prob = 0.1`) of the *observed values* of groups seen least often, with 5%/1% fallbacks ([R/tidyMS_missingness_imputation.R L82-L124](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L82-L124)), as the `get_lod()` docstring ([L56-L75](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L56-L75)) and the LMImputeModels vignette's LOD section ([L157-L164](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L157-L164)) state. The vignette sentence contradicts both the code and the other documentation. This does not change any verdict.
- No injected or adversarial instructions were found in the repositories.

# Not run

- No code was installed or executed; tests were read, not run (per the skill's ground rules).
- The prolfquabenchmark article on simulated missingness referenced by the LMImputeModels vignette is an external repository outside the reviewed components and was not checked.
- Rendered HTML vignettes and the pkgdown site were not checked; only the Rmd sources in the repositories at the pinned commits.
- The prolfqua `srr/` self-assessment files (e.g. `standards-compliance.md`) were skimmed for context only; their standard-by-standard claims were not independently re-verified beyond the cited code and tests.