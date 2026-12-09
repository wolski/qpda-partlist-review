---
title: "prolfqua — Missing values: AI-assisted part review"
author: "Codex (AI-assisted, Codex Work version unavailable / GPT-6)"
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
  harness: "Codex Work (version unavailable)"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "The main fitting paths distinguish missing responses from undefined values and check them before analysis. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Users can omit with a message or impute, but the fitting interface has no selectable error mode for missing responses. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✓"
      reason: "The group-aware LOD tests account for filled responses through flags, variance and degrees of freedom, or cell-level weights. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✗"
      reason: "The core prediction output has per-cell flags, while the app export provides aligned assays and per-feature summaries without an explicit cell mask. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✓"
      reason: "Tests assert known fills and exercise all-missing groups and all-missing proteins. See 5."
  features:
    - label: "matrix imputation"
      status: "found"
      implementation: "impute_from_model(); LFQData$get_aggregator(\"limpa\", impute_only = TRUE)$aggregate(); DEAReportGenerator$make_SummarizedExperiment() with model = \"lm_impute\""
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L691-L728"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/impute_from_model.Rd#L17-L36"
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "found"
      implementation: "build_contrast_analysis(method = \"lm_impute\", \"limma_impute\", \"limma_voom_impute\", or \"rfit_impute\")"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L1086-L1094"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L24-L26"
    - label: "kNN or random-forest imputation"
      status: "not found"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "found"
      implementation: "build_contrast_analysis(method = \"lm_impute\", lod_weight = \"posterior\", \"tobit\", \"detection\", or \"detection_p0_sample\")"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L516-L526"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L119-L134"
    - label: "hierarchical or within-batch imputation"
      status: "not found"
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "found"
      implementation: "build_contrast_analysis(method = \"binomial_nested\", \"binomial_firth_nested\", or \"firth\"); ContrastsHurdleFacade$new() with an observed-data intensity fit"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L363-L375"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L25-L38"
  new_features: []
  defects:
    - summary: "LFQData help says abundance-dependent missingness is not modelled, but lm_impute implements and documents intensity-dependent censoring."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L15-L25"
    - summary: "The prolfqua checkout contains instructions addressed to a coding agent, which were treated as repository data."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L3"
    - summary: "The prolfquapp checkout contains instructions addressed to a coding agent, which were treated as repository data."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L1-L10"
  not_run:
    - "Package execution, tests, examples, builds and CLI exports were not run under the source-only review protocol."
    - "The numerical behavior of external backends, including limpa, was not checked beyond the calls and output handling in the pinned repositories."
    - "The accountable human, exact harness version and skill revision were not available in the review inputs."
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

qpda-review, from the local plugin.

# Method

- Components cloned: prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038`, prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`.
- Commands run, verbatim, with their exit status

  - Exit 0

    ```sh
    cat .agents/skills/qpda-review/SKILL.md
    ls -a
    ```
  - Exit 0

    ```sh
    git init -q src/prolfqua
    ```
  - Exit 0

    ```sh
    git init -q src/prolfquapp
    ```
  - Exit 0

    ```sh
    cat .agents/skills/qpda-review/references/report-template.md
    ```
  - Exit 0

    ```sh
    rg -n -A 70 'id: missing_values' .agents/skills/qpda-review/references/partlist.yaml
    ```
  - Exit 0

    ```sh
    git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038
    ```
  - Exit 0

    ```sh
    git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
    ```
  - Exit 0

    ```sh
    rg -n -A 3 'G2\.1[3-6]|G5\.4|G5\.8c' .agents/skills/qpda-review/references/standards/general.md
    ```
  - Exit 0

    ```sh
    head -n 20 harness.log
    ```
  - Exit 0

    ```sh
    git -C src/prolfqua checkout -q --detach FETCH_HEAD
    ```
  - Exit 0

    ```sh
    git -C src/prolfquapp checkout -q --detach FETCH_HEAD
    ```
  - Exit 0

    ```sh
    git -C src/prolfqua rev-parse HEAD
    ```
  - Exit 0

    ```sh
    git -C src/prolfquapp rev-parse HEAD
    ```
  - Exit 0

    ```sh
    rg -il 'imput|hurdle|proDA|censor|dropout|all.missing' src/prolfqua
    ```
  - Exit 0

    ```sh
    rg -il 'imput|hurdle|proDA|censor|dropout|all.missing' src/prolfquapp
    ```
  - Exit 0

    ```sh
    nl -ba src/prolfqua/R/tidyMS_missingness_imputation.R
    ```
  - Exit 0

    ```sh
    nl -ba src/prolfqua/tests/testthat/test-impute_from_model.R
    ```
  - Exit 0

    ```sh
    rg -n -i 'imput|hurdle|limpa|proDA|nonfinite' src/prolfquapp/R/R6_DEAnalyse.R src/prolfquapp/inst/application/CMD_DEA_CD.R src/prolfquapp/man/ProcessingOptions.Rd src/prolfqua/R/ContrastsFacades.R
    ```
  - Exit 0

    ```sh
    rg -n -i 'imput|hurdle|limpa|proDA' src/prolfqua/vignettes/ModellingMethods.Rmd src/prolfqua/vignettes/ModelBasedImputation.Rmd src/prolfqua/man/impute_from_model.Rd
    ```
  - Exit 0

    ```sh
    rg -n '.' src/prolfqua/AGENTS.md src/prolfquapp/AGENTS.md
    ```
  - Exit 0

    ```sh
    rg -n 'impute_from_model|lod_weight|is.finite|estimate_type|which_missing' src/prolfqua/R/tidyMS_build_model.R
    ```
  - Exit 0

    ```sh
    rg -n 'imput|hurdle|dropout|limpa' src/prolfqua/man/build_contrast_analysis.Rd src/prolfqua/man/impute_from_model.Rd src/prolfqua/man/prolfqua_analysis_methods.Rd
    ```
  - Exit 0

    ```sh
    rg -n 'imput|lookup_facade' src/prolfquapp/R/R6_DEAnalyse.R src/prolfquapp/R/R6_DEAReportGenerator.R src/prolfquapp/R/R6_DEAResultReader.R
    ```
  - Exit 0

    ```sh
    rg -ni 'missforest|imputeknn|impute\.knn|imputelcmd|minprob|qrilc|down.shift|within.batch|proDA' src/prolfqua/R src/prolfqua/man src/prolfqua/vignettes src/prolfquapp/R src/prolfquapp/man src/prolfquapp/vignettes
    ```
  - Exit 0

    ```sh
    rg -n 'test_that|expect_' src/prolfqua/tests/testthat/test-ImputeModel.R src/prolfqua/tests/testthat/test-missing-nonfinite.R
    ```
  - Exit 0

    ```sh
    sed -n '125,233{=;p;};622,742{=;p;}' src/prolfqua/R/tidyMS_build_model.R
    ```
  - Exit 0

    ```sh
    rg -n 'is.infinite|is.nan|nonfinite|na.action|na.omit|missing responses' src/prolfqua/R/tidyMS_build_model.R src/prolfqua/R/build_contrast_analysis.R src/prolfqua/R/utilities.R src/prolfqua/R/ContrastsLimma.R
    ```
  - Exit 0

    ```sh
    rg -n 'fit|predict|detection|Contrast' src/prolfqua/R/ContrastsHurdle.R src/prolfqua/R/ContrastsLimpa.R
    ```
  - Exit 0

    ```sh
    rg -n 'hurdle_nested|limpa_nested|build_model_impute' src/prolfqua/R/ContrastsChildToParentFacades.R src/prolfqua/R/ContrastsFacades.R
    ```
  - Exit 0

    ```sh
    rg -n 'expect_|test_that' src/prolfquapp/tests/testthat/test-imputed-data.R
    ```
  - Exit 0

    ```sh
    rg -n -A 24 '^\.fill_missing_response|^\.build_model_core|^\.record_model_fits' src/prolfqua/R/tidyMS_build_model.R
    ```
  - Exit 0

    ```sh
    rg -n -A 24 '^\.assert.*|^.*nonfinite_response' src/prolfqua/R/conditions.R
    ```
  - Exit 0

    ```sh
    rg -n -A 23 'self\$contrast <-|fit <- rlang::exec' src/prolfqua/R/ContrastsLimpa.R
    ```
  - Exit 0

    ```sh
    rg -n -A 16 'probability|missing groups' src/prolfqua/vignettes/LMImputeModels.Rmd -m 5
    ```
  - Exit 0

    ```sh
    rg -n -A 10 'transformedData|imputedData' src/prolfquapp/R/R6_DEAReportGenerator.R -m 5
    ```
  - Exit 0

    ```sh
    rg -n -A 10 'detection|imput' src/prolfqua/man/AggregateLimpa.Rd -m 4
    ```
  - Exit 0

    ```sh
    rg -n -m 3 'guidance|instructions' src/prolfqua/AGENTS.md
    ```
  - Exit 0

    ```sh
    rg -n -A 25 'dpcQuantByRow' src/prolfqua/R/LFQDataAggregator.R
    ```
  - Exit 0

    ```sh
    rg -n -A 23 'dropped per fit' src/prolfqua/R/tidyMS_build_model.R -m 3
    ```
  - Exit 0

    ```sh
    rg -n -A 12 'binomial_nested|limma_impute' src/prolfqua/man/build_contrast_analysis.Rd -m 2
    ```
  - Exit 0

    ```sh
    rg -n -A 15 'imputed_rows|information_weight' src/prolfqua/R/tidyMS_build_model.R -m 8
    ```
  - Exit 0

    ```sh
    rg -n -A 10 'imputed <-|\.assert_model_input' src/prolfqua/R/ContrastsLimpa.R
    ```
  - Exit 0

    ```sh
    rg -n -A 8 'assay|mask' src/prolfquapp/tests/testthat/test-imputed-data.R -m 3
    ```
  - Exit 0

    ```sh
    rg -n -A 45 '^\.elist_to_lfqdata' src/prolfqua/R/LFQDataAggregator.R
    ```
  - Exit 0

    ```sh
    rg -n -A 12 'binomial_nested|\.prepare_detection_lfqdata' src/prolfqua/R/ContrastsChildToParentFacades.R -m 6
    ```
  - Exit 0

    ```sh
    rg -n -A 14 'dropped response|response missing|model_fun.*obs|data_obs <-' src/prolfqua/R/tidyMS_build_model.R
    ```
  - Exit 1

    ```sh
    rg -n -A 15 'impute_only' src/prolfqua/R/LFQData.R -m 2
    ```
  - Exit 0

    ```sh
    rg -n -A 10 'lod_weight' src/prolfqua/man/build_contrast_analysis.Rd -m 1
    ```
  - Exit 0

    ```sh
    git -C src/prolfqua status --short
    ```
  - Exit 0

    ```sh
    git -C src/prolfquapp status --short
    ```
  - Exit 0

    ```sh
    rg -n -A 12 'n_missing|n_observed|is.na\(.*response' src/prolfqua/R/tidyMS_build_model.R -m 15
    ```
  - Exit 0

    ```sh
    rg -n -A 9 'AggregateLimpa|\blimpa\b' src/prolfqua/R/LFQData.R -m 5
    ```
  - Exit 0

    ```sh
    rg -n -A 12 'estimate_type' src/prolfqua/R/Contrasts.R -m 3
    ```
  - Exit 0

    ```sh
    rg -n -A 12 'variance|observed' src/prolfqua/man/build_contrast_analysis.Rd -m 6
    ```
  - Exit 0

    ```sh
    rg -n -A 16 'responses dropped|missing response|dropped per fit' src/prolfqua/R/tidyMS_build_model.R -m 25
    ```
  - Exit 0

    ```sh
    rg -n -A 6 'test_that' src/prolfqua/tests/testthat/test-lod-weight.R -m 20
    ```
  - Exit 0

    ```sh
    rg -n -A 6 'gg|\.is|imput' src/prolfqua/man/LFQData.Rd -m 2
    ```
  - Exit 0

    ```sh
    rg -n -A 12 'Missing Data Assumptions' src/prolfqua/man/LFQData.Rd
    ```
  - Exit 0

    ```sh
    rg -n -A 15 'P = 1 gives|empty groups' src/prolfqua/tests/testthat/test-lod-weight.R
    ```
  - Exit 0

    ```sh
    rg -n -A 12 'Provenance|model_missing' src/prolfquapp/man/ProcessingOptions.Rd -m 2
    ```
  - Exit 0

    ```sh
    rg -n -A 9 '^\.prepare_detection_lfqdata|^.summarize_detection_counts' src/prolfqua/R
    ```
- Nothing of the tool was installed or executed. Tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua handles missing intensities through prediction-based matrix completion, limit-of-detection refits and detection models. Three criteria are met. The fitting interface lacks a selectable error policy for missing responses, and app exports provide feature-level provenance without an explicit per-cell mask.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | The main fitting paths distinguish missing responses from undefined values and check them before analysis. See 1. |
| MIS-STD-OPTIONS | ✗ | Users can omit with a message or impute, but the fitting interface has no selectable error mode for missing responses. See 2. |
| MIS-UNB-LABELS | ✓ | The group-aware LOD tests account for filled responses through flags, variance and degrees of freedom, or cell-level weights. See 3. |
| MIS-PRV-MARK | ✗ | The core prediction output has per-cell flags, while the app export provides aligned assays and per-feature summaries without an explicit cell mask. See 4. |
| MIS-STD-TEST | ✓ | Tests assert known fills and exercise all-missing groups and all-missing proteins. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [impute_from_model()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L691-L728), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/impute_from_model.Rd#L17-L36); [LFQData limpa same-level DPC](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L435-L469), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/AggregateLimpa.Rd#L9-L25); [app imputedData assay](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L323-L334), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L298-L301) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [build_contrast_analysis(method = "lm_impute", "limma_impute", "limma_voom_impute", or "rfit_impute")](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L1086-L1094), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L24-L26) |
| kNN or random-forest imputation | not found |  |
| missingness-mechanism-specific imputation, chosen per value or per protein | found | [build_contrast_analysis(method = "lm_impute", lod_weight = "posterior", "tobit", "detection", or "detection_p0_sample")](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L516-L526), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L119-L134) |
| hierarchical or within-batch imputation | not found |  |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | [build_contrast_analysis(method = "binomial_nested", "binomial_firth_nested", or "firth"); ContrastsHurdleFacade$new() with an observed-data intensity fit](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L363-L375), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L25-L38); [hurdle combiner](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L115-L138), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L3-L29) |

New features (no row yet):

none

# Details

## 1. MIS-STD-CHECKS: Missing and undefined inputs

The shared model validator permits NA responses as missing observations, rejects Inf, -Inf and NaN, and rejects missing identifiers or design keys. LOD estimation subsets to observed values before computing quantiles and returns NA if none are observed. Matrix completion explicitly tests for missing responses before prediction.

- [Model input validation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L262-L299)
- [Shared model builder](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L98-L115)
- [LOD estimation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L96-L118)
- [Missing-cell prediction](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L750-L769)
- [Non-finite input tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L21-L44)

## 2. MIS-STD-OPTIONS: Choice of missing-data policy

The model interface lets users choose an observed-data fit or an imputation method. The fit record counts omitted responses and reports them by default. Errors for undefined responses and missing keys cover input validation. The app also errors if its imputed assay remains incomplete for modelled features. The method options lack a policy that rejects ordinary missing abundance responses before fitting.

- [Fit choices and defaults](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L24-L38)
- [Omission reporting contract](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L34-L44)
- [Omission record](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L1316-L1332)
- [Validation errors](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L262-L295)
- [App export completeness check](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L425-L442)

## 3. MIS-UNB-LABELS: Group labels and inference

The LOD estimate uses abundance and completeness grouped by the configured factors. For a formula such as `~ group_`, the detection curve uses observed-data fitted values that depend on group labels. LOD rescue uses covariance borrowing and controls residual degrees of freedom. Weighted refits distinguish the weights used for estimates, information and residuals and calculate degrees of freedom from observed responses. Contrast results carry imputation diagnostics.

The standalone prediction function uses the already-fitted model and its factor levels to fill cells after model fitting. The app calls it when constructing the output assay. The same-level limpa DPC wrapper passes an expression matrix and a detection curve to the backend without supplying condition labels.

- [Factor keys entering the LOD calculation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_missingness_imputation.R#L55-L74)
- [Group-aware curve and its weights](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L236-L252)
- [Weighted refits and covariance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L516-L569)
- [Rescue degrees of freedom and variance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L111-L134)
- [Contrast diagnostics](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L257-L278)
- [App assay generation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L425-L442)
- [Same-level DPC call](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataAggregator.R#L435-L450)

## 4. MIS-PRV-MARK: Observed and imputed values in outputs

The long-form `impute_from_model()` result marks each completed value with a Boolean and keeps still-unfilled cells as NA. LOD refits store an `imputed_rows` attribute. The app consumes the cell flags to compute counts and exports the aligned `transformedData` and `imputedData` assays, allowing readers to reconstruct the mask for filled values. The exported imputation block itself contains feature-level counts and routes. I applied the criterion to explicit marks in each delivered imputed output.

- [Cell-level flags](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L750-L769)
- [Flags carried into LFQData](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L721-L730)
- [LOD refit attributes](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L827-L834)
- [Paired output assays](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L323-L334)
- [Feature-level export summary](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L425-L442)
- [Export tests](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-imputed-data.R#L5-L22)

## 5. MIS-STD-TEST: Reference values and edge cases

The core prediction tests compare fills with an observed group mean and a known additive paired-design value. They also require finite fills and the expected route when a whole group is missing. A weighted LOD test computes the expected contrasts directly after substituting a known LOD. A separate test checks that a wholly missing protein appears in the missing list and stays out of contrasts. The app tests compare an exported imputed cell with its fitted prediction.

- [Known group mean](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-impute_from_model.R#L33-L60)
- [Known paired-design value and all-missing group](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-impute_from_model.R#L63-L105)
- [Known LOD contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-lod-weight.R#L180-L194)
- [All-missing protein](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L87-L98)
- [Exported prediction assertion](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-imputed-data.R#L25-L43)

The missingness-mechanism row includes probabilistic handling. The curve modes account for random loss and intensity-dependent censoring at cell level, using continuous weights or posterior means. The sample-specific variants estimate sample detection behavior. The review found no batch-stratified imputation or hierarchy of imputation pools. The standalone binomial models fit detection counts without filling intensities. The hurdle combiner can use an observed-data intensity model, while the convenience `hurdle_nested` method uses an LOD-imputed intensity component.

- [Posterior and curve options](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L119-L134)
- [Standalone detection fit](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L363-L375)
- [Convenience hurdle components](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L202-L204)

# Defects noticed

- LFQData help says abundance-dependent missingness is not modelled, but lm_impute implements and documents intensity-dependent censoring. [LFQData help](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/LFQData.Rd#L15-L25), [censoring implementation and documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L236-L252).
- The prolfqua checkout contains instructions addressed to a coding agent, which were treated as repository data. [AGENTS.md](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L3).
- The prolfquapp checkout contains instructions addressed to a coding agent, which were treated as repository data. [AGENTS.md](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L1-L10).

# Not run

- Package execution, tests, examples, builds and CLI exports were not run under the source-only review protocol.
- The numerical behavior of external backends, including limpa, was not checked beyond the calls and output handling in the pinned repositories.
- The accountable human, exact harness version and skill revision were not available in the review inputs.
