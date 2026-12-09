---
title: "prolfqua — Differential expression: adversary review"
author: "QPDA part-list adversary review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "Formula interface, documented assumptions (glossary), and the fitted specification returned by formula()/print()/settings(); all cited lines match. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "Wald results carry estimate/std.error/statistic/p.value/conf.low/conf.high/df/sigma, unmoderated SE/df retained, nobs() gives per-feature counts; all verified. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "adjust_p_values() does BH within contrast (default), glossary states FDR/independence, estimate_type stamps lod_imputed, builder and vignette document LOD refit. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: ".setup() stores the input copy and records method/class/modelstr/contrasts, get_record() chains build_contrast_analysis, write_record() emits JSON. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "test-recovery.R and test-reference-implementations.R contain recovery and reference-equality tests; test-null_split.R checks null calibration. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "Moderated SE/df and CIs are reported and documented; recovery slope/RMSE and null-split calibration tests exist. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "build_contrast_analysis()/get_contrasts() and prolfquapp run_dea()/DEAnalyse exist at the pinned commits; evidence and docs match. See 7."
    - label: moderated t-test (limma or equivalent)
      outcome: "confirmed"
      reason: "limma/limma_voom/deqms/deqms_voom/limpa/limpa_nested registered; .moderated_p_limma()/limma::squeezeVar() implement EB moderation. See 8."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: "lm/rlm/rfit and lmer_nested registered; .compute_lmer_contrast() uses lmerTest::contest with Satterthwaite/Kenward-Roger df. See 9."
    - label: peptide-level models
      outcome: "confirmed"
      reason: "Nested facades (lmer_nested, ropeca*, binomial*, limpa_nested, hurdle_nested) take peptide-level input and report protein contrasts. See 10."
    - label: detection models (binomial or Firth logistic on detection counts)
      outcome: "confirmed"
      reason: "firth/binomial_nested/binomial_firth_nested exist and are documented as detection models; no existing row covers them. See 11."
    - label: hurdle model combining intensity and detection tests
      outcome: "confirmed"
      reason: "ContrastsHurdle.R documents Fisher combination of intensity and detection p-values; no existing row covers it. See 12."
    - label: limit-of-detection refit for proteins missing in a group
      outcome: "confirmed"
      reason: "lm_impute/limma_impute/limma_voom_impute/rfit_impute registered with lod/df_method/borrow_method/lod_weight; documented. See 13."
    - label: per-protein nested-model comparison (F-test / likelihood ratio test)
      outcome: "confirmed"
      reason: "nested_model_test() implements F-test/LRT per feature; no existing row covers it. See 14."
  not_run:
    - "No tests or tool code were executed (read-only per ground rules); I did not observe runtime pass/fail. Verdicts were verified from the source at the pinned commits."
    - "The runtime benchmark srr/benchmark-runtime.R was not executed or reproduced."
    - "The prolfquabenchmark comparisons (MSstats, msqrob2, proDA) live in an external repository not provided; not inspected."
    - "The prolfquasaint SAINTexpress adapter is an external package; not inspected."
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

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 (both verified by `git rev-parse HEAD`).
- Session read: the reviewing session cloned both repositories, read 14 files (tidyMS_contrasts.R, Comparing2Groups.Rmd, ModellingMethods.Rmd, build_contrast_analysis.R, tidyMS_moderation.R, Contrasts.R, R6_DEAnalyse.R, run_dea.Rd, test-recovery.R, ContrastsInterface.R, record_accessors.R, ContrastsFacadeBase.R, R6_DEAReportGenerator.R, ContrastsFacades.R) and ran 65 read-only bash inspection commands (`ls`, `rg`, `grep`, `sed`, `wc`, `head`, `tail`) over sources, tests, vignettes and man pages. It wrote report.md and validated its YAML with python3 and ruby. It never installed or executed the tool.
- Prompt check: passed (quoted from input/prompt_check.txt): "passed: the session's first user message equals the rendered prompt".

# Headline

All six verdicts are confirmed against the code at the pinned commits; no verdict was refuted and no cited evidence link is one the reviewer never opened. All four found features and all four proposed new features are confirmed: each implementation exists, the evidence lines show it, the documentation describes it, and the labels are neutral and not covered by an existing row. There are no false feature claims. Two minor citation-range imprecisions were found (the `statistic = estimate / std.error` assertion in test-Contrasts.R is at line 76, outside the cited L30-L37; the reference-equality link test-reference-implementations.R#L46-L73 is narrower than the set of reference tests the reason enumerates), but both claims are true and the reviewer inspected the files, so neither is disputed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✓ | confirmed | Formula interface, glossary assumptions, and formula()/print()/settings() return of the specification all verified. |
| DEA-STD-OUTPUT | ✓ | confirmed | Coefficients, SEs, Wald CIs, df, sigma and nobs() observation counts verified; unmoderated SE/df retained. |
| DEA-UNB-MULTIPLE | ✓ | confirmed | BH within contrast (default adjust_p_values), FDR/independence glossary, estimate_type stamp, LOD-refit documentation verified. |
| DEA-PRV-INPUT | ✓ | confirmed | Input copy retained, record chains build_contrast_analysis onto model/data steps, write_record() emits JSON. |
| DEA-STD-TEST | ✓ | confirmed | Recovery and reference-equality tests exist; null-split calibration test exists; RE7.1a honestly noted as untested. |
| DEA-UNC-REPORT | ✓ | confirmed | Moderated SE/df/CIs reported and documented; slope/RMSE recovery and null-calibration tests exist. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | build_contrast_analysis()/get_contrasts() and run_dea()/DEAnalyse at pinned commits. |
| moderated t-test (limma or equivalent) | confirmed | limma family registered; .moderated_p_limma() uses limma::squeezeVar(). |
| linear or mixed-effects models | confirmed | lm/rlm/rfit and lmer_nested; lmerTest::contest Satterthwaite/Kenward-Roger. |
| peptide-level models | confirmed | Nested facades take peptide-level input, report protein-level contrasts. |
| detection models (binomial or Firth logistic on detection counts) | confirmed | firth/binomial_nested/binomial_firth_nested; documented as detection models. |
| hurdle model combining intensity and detection tests | confirmed | ContrastsHurdle.R Fisher combination; documented in build_contrast_analysis.Rd. |
| limit-of-detection refit for proteins missing in a group | confirmed | _impute methods registered with lod/df_method/borrow_method/lod_weight. |
| per-protein nested-model comparison (F-test / likelihood ratio test) | confirmed | nested_model_test() implements F-test/LRT per feature. |

# Details

## 1. DEA-STD-SPEC

`build_contrast_analysis(lfqdata, modelstr, contrasts, method)` takes an RHS formula string (RE1.0); the man/roxygen docs enumerate method keys, per-method parameters, convergence controls and design/contrast semantics. The package glossary documents the linear-model assumptions. `formula.ContrastsFacadeBase()` returns the fitted specification (RE4.4), `summary()`/`print()` report it, and `settings()` records method, class, modelstr and contrasts via `.setup()`. prolfquapp's report generator carries the formula. No counter-evidence found.

- [build_contrast_analysis() definition and docs](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L18-L110)
- [Glossary: linear-model assumptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L157-L165)
- [formula.ContrastsFacadeBase (RE4.4)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeMethods.R#L251-L254)
- [.setup() records method/class/modelstr/contrasts and stores the input copy](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L127-L157)
- [prolfquapp report carries formula](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L94-L103)

## 2. DEA-STD-OUTPUT

`.compute_contrast()` produces estimate, std.error, statistic, p.value, conf.low/conf.high, df and sigma. `.finalize_wald_contrasts()` adds FDR and retains `std.error.unmoderated`/`df.unmoderated`. `column_description()` documents the columns. `nobs.ContrastsFacadeBase()` returns a feature-keyed observation-count table via `.model_nobs()`, and the man page states counts exclude LOD-filled responses. The column set is asserted in test-Contrasts.R; the `statistic = estimate / std.error` identity is asserted at line 76 (the cited range L30-L37 shows the column set, not the identity — a minor range imprecision, but the claim is true).

- [Wald contrast computation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_contrasts.R#L244-L284)
- [finalize_wald_contrasts: FDR and unmoderated SE/df](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L72-L97)
- [column_description](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L227-L247)
- [test-Contrasts.R column set and statistic identity (line 76)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Contrasts.R#L30-L37)
- [nobs() documented (RE4.5)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/prolfqua_analysis_methods.Rd#L83-L90)

## 3. DEA-UNB-MULTIPLE

`adjust_p_values()` applies BH within each contrast and is the default `p.adjust` of the contrast classes; its roxygen example asserts equality with `p.adjust(method = "BH")`. The glossary defines FDR and the independence/positive-dependence assumption. Results are stamped with `estimate_type` (`observed`/`lod_imputed`) and carry `lod_weight_sum`. The builder docs cover lod, df_method, borrow_method and the lod_weight schemes; the LMImputeModels vignette states the models; the prolfquapp report documents BH and Smyth (2004) variance shrinkage. No counter-evidence.

- [adjust_p_values: BH within contrast, with example](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L169-L207)
- [Glossary: FDR entry](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L148-L152)
- [estimate_type stamping (observed / lod_imputed)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L255-L278)
- [builder docs: lod, df_method, borrow_method, lod_weight](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L54-L77)
- [prolfquapp report: BH and variance shrinkage](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L412-L416)

## 4. DEA-PRV-INPUT

`.setup()` stores `self$.lfqdata <- lfqdata$get_copy()` and records method, class, modelstr and contrasts in `.call_args`; `get_record()` chains a `build_contrast_analysis` step onto the models' records. `settings()`/`provenance()` list steps with arguments, package versions and failure/imputation events; `write_record()` writes both as JSON against a schema version and deliberately excludes result tables. prolfquapp's `write_DEA()` writes the analysis record next to the workbook. The value-level link is the retained input copy plus the recorded step graph, as the report states.

- [get_record(): build step chained onto model steps](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L101-L120)
- [.setup(): input copy and recorded args](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L127-L157)
- [settings()/provenance()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L33)
- [write_record() as JSON, result tables excluded](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L240-L290)
- [prolfquapp writes the analysis record](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L181-L187)

## 5. DEA-STD-TEST

`test-recovery.R` runs parameter recovery with bias/slope/RMSE tolerances per seed and averaged over seeds for every aggregated method (and nested methods in the extended suite), and checks RMSE falls as group size grows. `test-reference-implementations.R` asserts equality with `stats::lm`, `lmFit`/`contrasts.fit`/`eBayes`, `lmerTest::contest`, `MASS::rlm`/`Rfit::rfit`, stored DEqMS output and IonStar spike-in recovery. `test-null_split.R` checks null calibration. The report honestly notes RE7.1a was not found tested. The cited range L46-L73 is narrower than the full set of reference tests the reason enumerates, but the tests exist and the reviewer inspected the file.

- [test-recovery.R recovery and group-size tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-recovery.R#L1-L106)
- [test-reference-implementations.R reference equality](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-reference-implementations.R#L46-L168)
- [test-null_split.R null calibration](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-null_split.R#L99-L118)

## 6. DEA-UNC-REPORT

`.moderated_p_limma()` computes moderated SE/df and Wald CIs and the posterior/prior variances; the glossary documents confidence-interval interpretation. `test-recovery.R` checks the slope of estimate on truth near 1 and RMSE falling with group size at the expected 1/√N rate; `test-null_split.R` checks p-value calibration under a no-effect simulation for lm, limma, deqms and rlm.

- [Moderated SE, df and CIs computed](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L52-L66)
- [Glossary: confidence-interval interpretation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L153-L156)
- [test-recovery.R slope-on-truth and RMSE-vs-group-size](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-recovery.R#L36-L106)
- [test-null_split.R calibration](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-null_split.R#L99-L118)

## 7. differential-expression testing

`build_contrast_analysis()` dispatches to a registered facade and `get_contrasts()` returns the contrast table; prolfquapp's `run_dea()` (cmd_helpers.R#L293-L364) and `DEAnalyse` wrap the same facades in a CLI DEA pipeline. Docs in Comparing2Groups.Rmd and ModellingMethods.Rmd.

- [build_contrast_analysis()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L242-L286)
- [get_contrasts()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L240-L282)
- [run_dea()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L293-L364)

## 8. moderated t-test (limma or equivalent)

The built-in registry lists limma, limma_voom, deqms, deqms_voom, limpa, limpa_nested. `.moderated_p_limma()` performs empirical-Bayes variance moderation via `.squeeze_var()`, which calls `limma::squeezeVar()`.

- [builtin facade registry](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L834-L856)
- [.moderated_p_limma()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L19-L66)
- [.squeeze_var() -> limma::squeezeVar()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L79-L83)

## 9. linear or mixed-effects models

Registry lists lm, rlm, rfit (fixed effects per protein) and lmer_nested. `.compute_lmer_contrast()` calls `lmerTest::contest()` with Satterthwaite or Kenward-Roger df.

- [registry entries lm/rlm/rfit/lmer_nested](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L836-L853)
- [.compute_lmer_contrast()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_contrasts.R#L388-L417)

## 10. peptide-level models

Nested facades (lmer_nested, ropeca_nested, ropecaV2_nested, binomial_nested, binomial_firth_nested, limpa_nested, hurdle_nested) take peptide-level input and report protein-level contrasts.

- [nested facades](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L59-L80)
- [registry nested entries](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L849-L855)

## 11. detection models (binomial or Firth logistic on detection counts)

firth, binomial_nested and binomial_firth_nested are registered and documented as detection models. The label is neutral and no existing row covers detection-count modelling.

- [ContrastsBinomialNestedFacade](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L280-L300)
- [ModellingMethods.Rmd detection models](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L105)

## 12. hurdle model combining intensity and detection tests

`ContrastsHurdle.R` documents Fisher's method combining intensity and detection p-values, as in msqrob2's `hypothesisTestHurdle`; `hurdle_nested` is documented in build_contrast_analysis.Rd. No existing row covers this combination.

- [ContrastsHurdle.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L1-L29)
- [build_contrast_analysis.Rd hurdle entry](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L31-L32)

## 13. limit-of-detection refit for proteins missing in a group

lm_impute, limma_impute, limma_voom_impute and rfit_impute are registered; the facades take lod, df_method, borrow_method and lod_weight parameters, documented in the builder and the LMImputeModels vignette. No existing row covers LOD refit.

- [registry _impute entries](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L837-L846)
- [LMImputeModels vignette](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/LMImputeModels.Rmd#L19-L23)

## 14. per-protein nested-model comparison (F-test / likelihood ratio test)

`nested_model_test()` compares two nested models per feature via F-test (lm), LRT (lmer) or a boundary LRT, and is documented in man/nested_model_test.Rd. No existing row covers per-protein nested-model comparison.

- [nested_model_test()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_nested_model_test.R#L1-L44)
- [nested_model_test.Rd](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/nested_model_test.Rd#L1-L23)

# Not run

- No tests or tool code were executed (read-only per ground rules); runtime pass/fail was not observed. All verdicts and features were verified from the source at the pinned commits.
- The runtime benchmark `srr/benchmark-runtime.R` was not executed or reproduced.
- The prolfquabenchmark comparisons (MSstats, msqrob2, proDA) live in an external repository not provided; not inspected.
- The prolfquasaint SAINTexpress adapter is an external package; not inspected.
- The "Bayesian models" feature row (status "not found") is not a checked feature per the skill; I did not formally verify the absence of a full Bayesian model, but the report's claim that the only Bayes-style step is empirical-Bayes moderation is consistent with the source (no Stan/brms/MCMC backend found).
