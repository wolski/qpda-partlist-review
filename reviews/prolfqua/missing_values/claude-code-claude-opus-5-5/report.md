---
title: "prolfqua — Missing values: AI-assisted part review"
author: "unspecified reviewer (AI-assisted, claude-code (version not recorded) / claude-opus-5-5)"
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
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "Every fit and aggregation entry checks the response for Inf/-Inf/NaN and keys for NA with classed errors; NA is handled explicitly as a missing observation, and this is documented and tested. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "The method argument lets users drop missing responses per fit (reported) or impute (LOD refit, detection-weighted refit, impute_from_model), but there is no option to error on missing values (G2.14a declared not applicable by the authors). See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✓"
      reason: "LOD estimation and the imputed values use group labels (per-group counts, group means, empty groups); the tool accounts for it with borrowed variance, degrees of freedom from observed values only, the estimate_type and lod_weight_sum columns, and documents that the filled matrix is not for testing. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✓"
      reason: "impute_from_model() adds a per-cell imputed flag and per-feature imputation_route; contrasts carry estimate_type/lod_weight_sum; prolfquapp keeps transformedData (with NA) next to imputedData plus per-feature counts. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✓"
      reason: "Tests check imputed values against exact known values (group mean, additive paired design), LOD estimation against hand-computed quantiles, and edge cases (whole group missing, no observations, all-NA protein, complete data). See 5."
  features:
    - label: matrix imputation
      status: "found"
      implementation: "impute_from_model(model, lfqdata); prolfquapp make_SummarizedExperiment() assay imputedData for the lm_impute default model"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L658-L741"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L54-L68"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "found"
      implementation: "build_contrast_analysis(method = \"lm_impute\" | \"limma_impute\" | \"limma_voom_impute\" | \"rfit_impute\"), missing responses entered at the limit of detection (lod = NULL estimates it with MissingHelpers); lod_weight = \"tobit\" enters the mean below the detection threshold"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L1086-L1090"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L157-L202"
    - label: kNN or random-forest imputation
      status: "not found"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "found"
      implementation: "build_contrast_analysis(method = list(name = \"lm_impute\", lod_weight = \"detection\" | \"detection_p0_sample\" | \"tobit\" | \"posterior\")): each missing cell weighted by its probability of being censored rather than lost at random"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L261-L321"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L204-L234"
    - label: hierarchical or within-batch imputation
      status: "not found"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "found"
      implementation: "build_contrast_analysis(method = \"hurdle_nested\" | \"firth\" | \"binomial_nested\" | \"binomial_firth_nested\" | \"limpa_nested\"); default \"lm\"/\"limma\" drop missing responses per fit"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L167-L205"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L43-L57"
  new_features: []
  defects:
    - summary: "Vignette and glossary say the LOD is the median of the mean intensities of low-observation groups; the code takes the 10% (prob) quantile of the individual observed values of those groups."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L70"
    - summary: "impute_from_model() labels route 'fitted' as predictions from the observed-data fit, but for lm_impute with a curve lod_weight mode the stored fit of features with missing values is the LOD-weighted refit, so predictions come from that refit."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L578-L580"
    - summary: "ContrastsLMImputeFacade documentation says it calls build_model() with impute = TRUE; the code calls build_model_impute()."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L536-L545"
  not_run:
    - "No code, tests, vignettes or examples were executed (skill rule); all behaviour is source-traced."
    - "limpa's own DPC and imputeByExpTilt implementation (external package) was not read; only prolfqua's calls to it."
    - "The two source-traced defects about LOD wording and the fitted route were not confirmed by running code."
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

qpda-review, from local plugin (`.qpda-plugin/skills/qpda-review`) at commit not known.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6.
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD` (0)
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD` (0)
  - `ls` of the skill references (0)
  - `grep -n -A6 ... references/standards/general.md` for G2.13–G2.16, G5.4, G5.8 (0)
  - `grep -rn -i -l "imput" src/prolfqua src/prolfquapp --include=...` (1, zsh glob error; rerun without `--include`) and `grep -rn -i -l "imput" src/prolfqua src/prolfquapp` (0)
  - `nl -ba src/prolfqua/R/tidyMS_missingness_imputation.R` (0)
  - `grep -rn -i "imput\|hurdle\|dropout\|missing" src/prolfqua/R/build_contrast_analysis.R src/prolfqua/R/ContrastsFacades.R src/prolfqua/R/ContrastsFacadeMethods.R` (0)
  - `nl -ba src/prolfqua/R/build_contrast_analysis.R` (0)
  - `grep -rn -E "^[A-Za-z_.]+ <- function|^[A-Za-z_.]+ <- R6" ...` on four R files (0)
  - `sed -n 130,330p ... | nl -ba -v 130`, `sed -n 595,1000p`, `sed -n 1000,1145p`, `sed -n 470,594p` of `src/prolfqua/R/tidyMS_build_model.R` (0)
  - `grep -rn -i "imput" src/prolfquapp/R src/prolfquapp/inst/application/CMD_DEA_CD.R src/prolfquapp/README.md src/prolfquapp/vignettes/Grp2Analysis_V2_R6.qmd` (0)
  - `sed -n 290,445p src/prolfquapp/R/R6_DEAReportGenerator.R | nl -ba -v 290` (0)
  - `grep -n -i "finite\|is.na\|NaN\|Inf\b" ...` (0); `grep -rn -n "Missing and non-finite" src/prolfqua/R` (0); `nl -ba src/prolfqua/R/prolfqua-package.R` (0)
  - `grep -rn -E "G2\.1[3456]|G5\.8c|G5\.4\b" src/prolfqua/srr/standards-assessment.tsv src/prolfqua/R src/prolfqua/tests` (0)
  - `grep -rn -A30 "^.assert_model_input <- function" src/prolfqua/R` (0); `grep -rn ".assert_model_input(" src/prolfqua/R` (0)
  - `sed -n 120,160p src/prolfqua/R/ContrastsFacadeBase.R | nl -ba -v 120` (0)
  - `nl -ba src/prolfqua/tests/testthat/test-missing-nonfinite.R` (0)
  - `grep -n "test_that\|expect_" src/prolfqua/tests/testthat/test-impute_from_model.R src/prolfqua/tests/testthat/test-ImputeModel.R` (0)
  - `sed -n 1,110p src/prolfqua/tests/testthat/test-impute_from_model.R | nl -ba` (0)
  - `grep -rn -i "all-NA\|all NA\|all_na\|get_lod\|lod_from_values\|entire\|whole group" src/prolfqua/tests/testthat` (0)
  - `nl -ba src/prolfqua/tests/testthat/test-lod_from_values.R` (0)
  - `grep -n -i ... src/prolfqua/vignettes/LMImputeModels.Rmd src/prolfqua/vignettes/ModelBasedImputation.Rmd` (0); `nl -ba src/prolfqua/vignettes/ModelBasedImputation.Rmd` (0); `sed -n 134,235p src/prolfqua/vignettes/LMImputeModels.Rmd | nl -ba -v 134` (0)
  - ripgrep searches (Grep tool) for `lod_imputed|estimate_type`, `knn|randomForest|missForest|batch`, `dpc|DPC`, facade class definitions, `imput` in `tidyMS_null_split.R` (0)
  - `sed -n 250,280p src/prolfqua/R/Contrasts.R | nl -ba -v 250` (0)
  - `sed -n 1,60p src/prolfqua/R/ContrastsHurdle.R | nl -ba`, `sed -n 155,240p ...` (0); `sed -n 60,140p src/prolfqua/R/ContrastsLimpa.R | nl -ba -v 60` (0); `sed -n 380,470p src/prolfqua/R/ContrastsChildToParentFacades.R | nl -ba -v 380` (0); `sed -n 825,860p src/prolfqua/R/ContrastsFacades.R | nl -ba -v 825` (0); `sed -n 536,617p src/prolfqua/R/ContrastsFacades.R | nl -ba -v 536` (0)
  - `sed -n 1,60p src/prolfqua/R/tidyMS_null_split.R | nl -ba` (0)
  - `grep -n "test_that" src/prolfqua/tests/testthat/test-lod-weight.R` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua handles missing values inside its contrast analysis: `build_contrast_analysis(method = ...)` chooses between dropping missing responses per fit, refitting at an estimated limit of detection (LOD) with borrowed variance (`_impute` methods, including per-cell censoring-probability weights), and detection or hurdle models; `impute_from_model()` fills a matrix from the fitted models, and prolfquapp ships that matrix as an extra assay. Checks, group-label accounting, per-value marking and tests are met; the options criterion fails only because there is no "error on missing" choice. Three documentation/code inconsistencies were noticed.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Classed errors for Inf/-Inf/NaN responses and NA keys at every fit and aggregation entry; NA handled explicitly; documented and tested. See 1. |
| MIS-STD-OPTIONS | ✗ | Drop (reported) and several imputation choices exist, but no option to error on missing values (G2.14a declared not applicable). See 2. |
| MIS-UNB-LABELS | ✓ | Group labels enter LOD estimation and imputed values; accounted for by borrowed variance, observed-only df, estimate_type/lod_weight_sum, and documented caveats. See 3. |
| MIS-PRV-MARK | ✓ | Per-cell `imputed` flag and `imputation_route`; estimate_type in contrasts; raw and imputed assays kept side by side in prolfquapp. See 4. |
| MIS-STD-TEST | ✓ | Exact known-value tests for imputed cells and the LOD; edge cases with empty groups, no observations, all-NA protein. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [impute_from_model()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L658-L741), [prolfquapp imputedData assay](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L423-L443), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L54-L68) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [`_impute` methods, values at the LOD](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L1086-L1090), [LOD estimate](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L96-L119), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L157-L202) |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | found | [`lod_weight` detection / tobit / posterior modes](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L261-L321), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L204-L234) |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | [hurdle_nested](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L167-L205), [detection and limpa methods in registry](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L836-L852), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L43-L57) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. MIS-STD-CHECKS: missing and non-finite values are checked

`.assert_model_input()` rejects zero-row input, Inf/-Inf/NaN responses (`prolfqua_error_nonfinite_response`, naming the features) and NA in sample, factor and hierarchy keys; it is called in the shared facade setup and by the model, limma, limpa and aggregator builders. NA in the response is treated as a missing observation, as the package documentation states. G2.15: LOD estimation works on observed values only and the borrowed variance uses `median(..., na.rm = TRUE)`. Tests cover each check. G2.16's "option to ignore or remove" non-finite values is not offered: the design raises an error, a limit the authors state; the criterion statement (check, never assume absence) is met.

- [`.assert_model_input()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L262-L285)
- [Facade setup calls it](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L131-L146)
- [Package doc: Missing and non-finite values](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L43-L57)
- [LOD from observed values only](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L94-L119)
- [Borrowed variance with na.rm](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L896-L903)
- [Tests: non-finite, NA keys, empty input](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L21-L67)
- [Authors' stated G2.16 limit](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-assessment.tsv#L38)

## 2. MIS-STD-OPTIONS: choice of handling, without an error option

The `method` argument is the documented missing-value control: drop per fit (`lm`, `limma`, ...; dropped responses are counted in the provenance and reported in one message, G2.14b), impute (`lm_impute`, `limma_impute`, `limma_voom_impute`, `rfit_impute` with `lod`, `lod_weight`, `borrow_method`, `df_method`; `impute_from_model()` for a filled matrix, G2.14c), or model detection (`firth`, `binomial_nested`, `hurdle_nested`). prolfquapp exposes the model choice in its configuration (default `lm_impute`). What is missing is G2.14a: no method or flag makes NA responses an error; the authors mark G2.14a not applicable because NA is expected in LFQ data. Two of the three options listed in the criterion are met, so ✗.

- [build_contrast_analysis `method` and impute parameters](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L24-L77)
- [srrstats tags G2.14 / G2.14c on build_model_impute](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L151-L154)
- [G2.14b drop-and-report tag](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L34-L35)
- [G2.14a declared not applicable](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/srr-stats-standards.R#L26-L27)
- [prolfquapp model option, default lm_impute](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L32-L35)

## 3. MIS-UNB-LABELS: group labels used, and accounted for

Group labels enter in three places: the LOD groups values by hierarchy and factor keys to find groups observed at most half of the time; the rescue refits exactly the proteins with a group without observations and puts the LOD into that group; the curve modes read P at `x`, the observed-data fit at the cell, which in `~ group_` is the group mean. The tool accounts for this in the test: refitted proteins get borrowed variance and only `n_observed - p` residual degrees of freedom (entered values add none), and the results carry `estimate_type = "lod_imputed"` and `lod_weight_sum`. For the filled matrix, the vignette says that imputation adds the model's group structure, that the values carry no noise, and that tests should use the `lm_impute` contrasts. `null_split_check()` gives a label-free calibration check for any method.

- [LOD grouped by factor keys](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L65-L75)
- [x from the observed-data fit (group mean)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L270-L294)
- [Rescue: LOD fill, df from observed values, borrowed variance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L1076-L1124)
- [Documented refit variance and df](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L182-L202)
- [Caveats on circularity of the filled matrix](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L120-L122)
- [estimate_type stamping](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L256-L278)
- [null_split_check](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_null_split.R#L1-L42)

## 4. MIS-PRV-MARK: values marked observed or imputed

`impute_from_model()` returns every feature × sample row with a logical `imputed` column (TRUE for a filled cell) and an `imputation_route` per feature, and records the imputed features per route in the provenance. Contrast tables carry `estimate_type` (`observed` / `lod_imputed`) and `lod_weight_sum`; the refit object holds `imputed_rows`. prolfquapp's SummarizedExperiment keeps `transformedData` (with NA) next to `imputedData`, plus a rowData block with `n_observed`, `n_imputed` and `route`, and its report documents `estimate_type`.

- [Per-cell imputed flag](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L750-L771)
- [Return value documented, provenance recorded](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L644-L646)
- [imputed_rows on refit model](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L827-L835)
- [prolfquapp assays and imputation summary](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L294-L334)
- [prolfquapp imputation summary builder](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L423-L443)
- [prolfquapp report: estimate_type](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L413)

## 5. MIS-STD-TEST: tests against known values and edge cases

`test-impute_from_model.R` asserts that a missing cell equals the observed group mean and, in a paired additive design built from exact effects, equals 20 + 1 + 1; that a feature missing a whole group gets finite LOD-refit values; that observed values are unchanged; and that fits unable to predict leave route `none`. `test-lod_from_values.R` checks the LOD against hand-computed quantiles for each tier and returns NA when nothing is observed. `test-lod-weight.R` covers P = 0 and P = 1 limits, complete data and observed-only df. `test-ImputeModel.R` checks borrowed covariance and the `lod_imputed` flag. An all-NA protein is tested for `lm` and `limma`.

- [Known-value imputation tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-impute_from_model.R#L33-L106)
- [LOD tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod_from_values.R#L13-L52)
- [Detection-weight tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod-weight.R#L64-L266)
- [estimate_type flag test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ImputeModel.R#L88-L124)
- [All-NA protein test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L87-L100)

# Defects noticed

- The ModelBasedImputation vignette says "the LOD is the median of their mean intensities", and the package glossary says the LOD is "estimated from low-observation group means". The code takes the `prob` quantile (default 0.1) of the individual observed values, falling back to 5% and 1% quantiles. The LMImputeModels vignette describes the code correctly. [vignette](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L70), [glossary](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L134-L137), [code](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L96-L119)
- `impute_from_model()` documents route `fitted` as "the observed-data fit ... predictions fill them" and records "predicted by the observed-data fit". For an `lm_impute` model with `lod_weight` set to a curve mode, `.refit_lod_weighted()` replaces `linear_model` of every feature with missing values by the LOD-weighted refit, while `imputed` stays FALSE unless the observed-data fit failed. So those cells are predicted from the weighted refit but labelled `fitted`. Source-traced, not run. [doc](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L628-L636), [refit replaces fit](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L578-L580), [route choice](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L750-L763)
- The `ContrastsLMImputeFacade` documentation says it calls `build_model` with `impute = TRUE`; the code calls `build_model_impute()`. [doc](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L536-L545), [code](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L603-L613)
- The repository contains agent-instruction files (`AGENTS.md`, `CLAUDE.md`) with developer guidance (build, changelog, API policy). They are not addressed to reviewers; they were treated as data and not followed.

# Not run

- No code, tests, vignettes or examples were executed (skill rule); all behaviour is source-traced.
- limpa's own DPC and `imputeByExpTilt` implementation (external package) was not read; only prolfqua's calls to it ([ContrastsLimpa.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimpa.R#L119-L129)).
- The two source-traced defects about the LOD wording and the `fitted` route were not confirmed by running code.
