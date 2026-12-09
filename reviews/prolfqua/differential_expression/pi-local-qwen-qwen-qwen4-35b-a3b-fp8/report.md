---
title: "prolfqua — Differential expression: AI-assisted part review"
author: "QPDA part-list review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prolfqua
  part: differential_expression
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
    - criterion: DEA-STD-SPEC
      verdict: "✓"
      reason: "Formula interface with documented assumptions; the fitted specification is returned via formula()/print()/settings() with the results. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✓"
      reason: "Contrast results carry estimate, std.error, df and Wald t confidence limits; nobs(analysis) gives per-feature observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✓"
      reason: "Benjamini-Hochberg FDR within contrast, documented and tested; imputation's effect on the test is flagged (estimate_type) and documented. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✓"
      reason: "Every result keeps a Record linking method, model formula, contrasts and the model/input steps; write_record() emits it as JSON. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✓"
      reason: "Simulated parameter recovery with tolerances and exact reference-implementation comparisons are in the test suite. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✓"
      reason: "Standard errors, degrees of freedom and confidence intervals are reported alongside p-values, documented, and calibrated by null-split and recovery tests. See 6."
  features:
    - label: differential-expression testing
      status: "found"
      implementation: "build_contrast_analysis() + $get_contrasts() (prolfqua); run_dea() / DEAnalyse (prolfquapp CLI pipeline)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L242-L286; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L240-L270"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/Comparing2Groups.Rmd#L127-L138; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L44-L68"
    - label: moderated t-test (limma or equivalent)
      status: "found"
      implementation: "method = \"limma\", \"limma_voom\", \"deqms\", \"deqms_voom\", \"limpa\", \"limpa_nested\"; empirical-Bayes moderation via .moderated_p_limma()/limma::squeezeVar()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L19-L66; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L838-L847"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L70-L95; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L19-L25"
    - label: linear or mixed-effects models
      status: "found"
      implementation: "method = \"lm\", \"rlm\", \"rfit\" (fixed effects per protein); method = \"lmer_nested\" (mixed model with peptide and sample random effects, Satterthwaite/Kenward-Roger df)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L836-L853; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_contrasts.R#L388-L420"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L70-L95"
    - label: peptide-level models
      status: "found"
      implementation: "nested methods taking peptide-level input and reporting protein-level contrasts: \"lmer_nested\", \"ropeca_nested\", \"ropecaV2_nested\", \"binomial_nested\", \"binomial_firth_nested\", \"limpa_nested\", \"hurdle_nested\""
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L59-L80; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L849-L856"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L26-L32; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L44-L68"
    - label: Bayesian models
      status: "not found"
  new_features:
    - label: "detection models (binomial or Firth logistic on detection counts)"
      implementation: "method = \"firth\", \"binomial_nested\", \"binomial_firth_nested\""
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L280-L300"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L105-L105"
    - label: "hurdle model combining intensity and detection tests"
      implementation: "method = \"hurdle_nested\" (Fisher combination of intensity and detection p-values, as msqrob2's hypothesisTestHurdle)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L3-L27"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L31-L32"
    - label: "limit-of-detection refit for proteins missing in a group"
      implementation: "method = \"lm_impute\", \"limma_impute\", \"limma_voom_impute\", \"rfit_impute\" (lod, df_method, borrow_method, lod_weight parameters)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L837-L837"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L19-L21"
    - label: "per-protein nested-model comparison (F-test / likelihood ratio test)"
      implementation: "nested_model_test()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_nested_model_test.R#L1-L40"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/nested_model_test.Rd#L1-L23"
  defects: []
  not_run:
    - "No tests were run (read-only review); pass/fail status of the test suites, including the extended suites gated by skip_if_not_extended(), was not observed."
    - "The runtime benchmark quoted in the build_contrast_analysis() details (srr/benchmark-runtime.R) was not executed or reproduced."
    - "The prolfquapp CLI shell scripts, Docker image and the rendered reports on the project website were not run; only their sources and vignette sources were read."
    - "Comparisons with MSstats, msqrob2 and proDA live in the separate prolfquabenchmark repository, which was not provided and not cloned."
    - "The prolfquasaint SAINTexpress adapter referenced by prolfquapp's DEAnalyse is an external package; its code was not inspected."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: differential_expression
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status (all exit 0):
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD`
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD`
  - read-only inspection: `ls`, `rg`, `grep -n`, `sed -n`, `wc` on the checked-out sources, tests, vignettes and man pages
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua offers differential-expression testing through one factory, `build_contrast_analysis()`, whose `method` key selects among per-protein linear models, robust and rank-based fits, limma-family empirical-Bayes moderated tests, LOD-imputation refits, peptide-level nested models, detection models and a hurdle combination; prolfquapp wraps the same facades in a CLI DEA pipeline with HTML/XLSX reports. All six criteria are met on the documented design: the model specification and its assumptions are documented and returned with results, outputs carry coefficients, standard errors, confidence intervals and per-feature observation counts, BH FDR is documented and tested, every result keeps a provenance Record, and the test suite includes simulated parameter recovery, reference-implementation equality and null calibration. Only the "Bayesian models" feature row is not found: the tool's Bayes-style step is empirical-Bayes variance moderation, already covered by the moderated t-test row.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✓ | Formula interface, assumptions documented, specification returned with results. See 1. |
| DEA-STD-OUTPUT | ✓ | Coefficients, SEs, CIs and per-feature observation counts in the results/accessors. See 2. |
| DEA-UNB-MULTIPLE | ✓ | BH FDR documented and tested; imputation influence flagged and documented. See 3. |
| DEA-PRV-INPUT | ✓ | Record links each result to method, formula, contrasts and input/model steps. See 4. |
| DEA-STD-TEST | ✓ | Simulated recovery and exact reference-implementation tests. See 5. |
| DEA-UNC-REPORT | ✓ | SEs, df and CIs reported, documented and calibration-tested. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [build_contrast_analysis() + $get_contrasts()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L242-L286), [run_dea()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L293-L364), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/Comparing2Groups.Rmd#L127-L138) |
| moderated t-test (limma or equivalent) | found | [method = "limma"/"limma_voom"/"deqms"/"limpa" registry](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L838-L847), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L70-L95) |
| linear or mixed-effects models | found | [lm/rlm/rfit and lmer_nested registry entries](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L836-L853), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L70-L95) |
| peptide-level models | found | [nested facades (lmer_nested etc.)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L59-L80), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L26-L32) |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| detection models (binomial or Firth logistic on detection counts) | [method = "firth", "binomial_nested", "binomial_firth_nested"](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L280-L300) |
| hurdle model combining intensity and detection tests | [method = "hurdle_nested"](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L3-L27) |
| limit-of-detection refit for proteins missing in a group | [method = "lm_impute" and variants](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L837-L837) |
| per-protein nested-model comparison (F-test / LRT) | [nested_model_test()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_nested_model_test.R#L1-L40) |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions documented and returned

The entry point `build_contrast_analysis(lfqdata, modelstr, contrasts, method)` takes a right-hand-side formula string (RE1.0); its help documents the method keys, per-method parameters, convergence controls and the design-matrix/contrast semantics, and the vignette "Comparing Two Groups" plus "All modelling methods at a glance" document each method. The fitted specification is returned with the results: `formula(analysis)` returns the fitted model formula, `print()` gives the model specification, and `settings(analysis)` records the method, class, `modelstr` and `contrasts` in the build step (prolfquapp additionally writes `formula` into its result list and report). Assumptions are documented in the package glossary ("Linear-model assumptions": linear mean, independent errors, constant residual variance, normal errors for exact t inference; robust/detection/imputation methods have different assumptions), in the method-parameter and convergence-control sections, and in the missing-value handling section of the builder help.

- [build_contrast_analysis() definition and method documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L18-L110)
- [Glossary: linear-model assumptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L157-L163)
- [Accessors documented: formula(), nobs(), coef(), confint()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/prolfqua_analysis_methods.Rd#L83-L88)
- [Vignette: comparing two groups, model and contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/Comparing2Groups.Rmd#L127-L138)
- [prolfquapp report generator carries the formula with the results](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L96-L103)

## 2. DEA-STD-OUTPUT: coefficients, standard errors or CIs, observations per feature

The Wald contrast machinery computes, per feature and contrast, `estimate`, `std.error`, `statistic`, `p.value`, `conf.low`/`conf.high` (Wald t limits), `df` and `sigma` (RE4.2, RE4.3); moderated methods keep both the moderated and the unmoderated `std.error`/`df` (`std.error.unmoderated`, `df.unmoderated`). The output columns are documented in the `column_description()` table and asserted in tests (`test-Contrasts.R` checks the column set and that `statistic = estimate / std.error`). Per-feature observation counts are available through `nobs(analysis)` (RE4.5), documented as "a feature-keyed observation-count table" that excludes LOD-filled responses, and demonstrated in the "Inspecting a fitted analysis" vignette section.

- [Wald contrast computation: estimate, std.error, statistic, p.value, conf.low/high](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_contrasts.R#L244-L284)
- [finalize_wald_contrasts: FDR column and unmoderated SE/df retention](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L72-L98)
- [column_description: documented output columns](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L227-L250)
- [Tests: expected columns and statistic identity](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Contrasts.R#L30-L37)
- [nobs()/confint() documented](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/prolfqua_analysis_methods.Rd#L83-L88)

## 3. DEA-UNB-MULTIPLE: multiple testing and imputation influence

Multiple testing is controlled by Benjamini-Hochberg adjustment within each contrast (`adjust_p_values()`, default `p.adjust` of the contrast classes), documented with its formula and an example asserting equality with `stats::p.adjust(method = "BH")`; the glossary defines FDR and states the independence assumption, and the prolfquapp DEA report section documents the BH step and the Smyth (2004) variance shrinkage with citations. The influence of imputed values on the test statistics is documented and flagged: results carry an `estimate_type` column (`observed` vs `lod_imputed`), the builder help documents the LOD refit models including borrowed variance, the `df_method` ("observed" vs "borrowed") and the `lod_weight` schemes with their weight semantics (`lod_weight_sum`), and the vignette "lm_impute: the models" states the imputation models the tests use.

- [adjust_p_values: BH within contrast, documented](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L169-L213)
- [Glossary: FDR entry](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L148-L152)
- [estimate_type stamping: observed vs lod_imputed](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L256-L270)
- [lod, df_method and lod_weight documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L54-L82)
- [lm_impute models vignette](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L19-L21)
- [prolfquapp report: BH and variance shrinkage documented](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L415-L417)

## 4. DEA-PRV-INPUT: results link to model, contrast and input values

Every facade stores a copy of its input (`self$.lfqdata <- lfqdata$get_copy()`) and its fitted model; its Record chains the `build_contrast_analysis` step (with method key, resolved parameters, facade class, model formula and contrasts) onto the model's own steps, which chain onto the input data's steps. `settings()` lists the steps with arguments and package versions, `provenance()` lists failures, dropped features and imputed values with reasons, and `write_record()` writes both as JSON against a published schema; prolfquapp's `write_DEA()` writes the analysis record next to the result workbook. The JSON record deliberately excludes result tables (documented), so the value-level link is the retained input copy plus the recorded step graph rather than the input values inside the JSON.

- [.setup records method, class, modelstr and contrasts; keeps the input copy](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L127-L163)
- [get_record(): build step chained onto the model steps](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L101-L119)
- [settings()/provenance() documented](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L31)
- [write_record() as JSON](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L243-L290)
- [prolfquapp writes the analysis record with the DEA results](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L182-L189)
- [Vignette: the record of an analysis](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L171-L180)

## 5. DEA-STD-TEST: exact and simulated relationship tests

The test suite contains parameter-recovery tests on simulated data with known group differences for every aggregated intensity method (bias, slope-on-truth and RMSE tolerances per seed, averaged over seeds; nested methods recover peptide-level truths in the extended suite), and checks that estimation error falls as group size grows. Exact relationships are tested against reference implementations: lm contrasts equal `stats::lm`, limma equals `lmFit`/`contrasts.fit`/`eBayes`, lmer equals `lmerTest::contest`, rlm/rfit equal `MASS::rlm`/`Rfit::rfit`, deqms equals stored DEqMS output, and IonStar spike-in fold changes are recovered. Null calibration is tested with `null_split_check()` (about 5% of p-values below 0.05 under a no-effect simulation). These cover RE7.0/RE7.1 (exact relationships against reference fits) and G5.6 (recovery of known effects); the RE7.1a sub-point on noiseless-fit speed was not found tested and is noted under Not run.

- [Recovery tests with tolerances (G5.6 srrstats)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-recovery.R#L1-L72)
- [Reference-implementation equality tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-reference-implementations.R#L46-L73)
- [IonStar spike-in recovery](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-reference-implementations.R#L165-L168)
- [Null-split p-value calibration tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-null_split.R#L99-L118)

## 6. DEA-UNC-REPORT: calibrated uncertainty beyond p-values

Reported uncertainty is not limited to p-values: the contrast table carries `std.error`, `df`, `conf.low`/`conf.high`, and moderated methods report moderated and unmoderated SE/df pairs plus the moderated posterior/prior variances; the glossary documents how to interpret the confidence interval (repeated-sampling coverage under the model assumptions) and the p-value. Calibration is tested rather than only asserted: the recovery tests check that the slope of estimates on truth is near 1 and that RMSE falls with group size at the 1/√N rate expected of standard errors, and the null-split tests check that p-values are uniformly calibrated under a no-effect simulation for lm, limma, deqms and rlm.

- [Moderated SE, df and confidence intervals computed](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L55-L66)
- [Glossary: confidence-interval interpretation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L153-L156)
- [Recovery: slope-on-truth and RMSE-vs-group-size tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-recovery.R#L35-L103)
- [Null calibration tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-null_split.R#L99-L118)

# Defects noticed

- none

# Not run

- No tests were run (read-only review); pass/fail status of the test suites, including the extended suites gated by `skip_if_not_extended()`, was not observed.
- The runtime benchmark quoted in the `build_contrast_analysis()` details (`srr/benchmark-runtime.R`) was not executed or reproduced.
- The prolfquapp CLI shell scripts, Docker image and the rendered reports on the project website were not run; only their sources and vignette sources were read.
- Comparisons with MSstats, msqrob2 and proDA live in the separate prolfquabenchmark repository, which was not provided and not cloned.
- The prolfquasaint SAINTexpress adapter referenced by prolfquapp's `DEAnalyse` is an external package; its code was not inspected.
- RE7.1a (noiseless fits at least as fast as noisy fits) was not found among the tests; it was not separately verified.