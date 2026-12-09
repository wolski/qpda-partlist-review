---
title: "prolfqua — Differential expression: adversary review"
author: "pi coding agent (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "All cited ranges show the formula interface, assumption docs and the returned specification. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "Result columns, accessors and the accessor tests are as cited at the pinned commit. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "disputed"
      reason: "The cited df-correction test link points to unrelated tests; the actual test is at L435-L460. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "Model/contrast/feature identity, retained input and record are as cited. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "Exact-relationship, reference-implementation and recovery tests exist as cited. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "Uncertainty docs, accessors and null-calibration tests are as cited. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "Factory and prolfquapp facade exist at the pinned commits and the docs describe them. See 7."
    - label: moderated t-test (limma or equivalent)
      outcome: "confirmed"
      reason: "eBayes-based ContrastsLimma and .moderated_p_limma exist and are documented. See 7."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: "lm/rlm/rfit and lmer_nested are registered and documented. See 7."
    - label: peptide-level models
      outcome: "confirmed"
      reason: "The nested registry entries take peptide-level input and the vignette documents them. See 7."
    - label: detection or dropout modelling (logistic / hurdle)
      outcome: "confirmed"
      reason: "firth/binomial/hurdle methods exist; no row of this part covers detection modelling as a feature. See 8."
    - label: robust or rank-based regression
      outcome: "confirmed"
      reason: "rlm/rfit/rfit_impute exist; no row of this part covers robust/rank-based regression as a feature. See 8."
  not_run:
    - "Nothing of prolfqua or prolfquapp was installed or executed (per skill ground rules); test pass/fail, runtime behaviour and rendered vignettes could not be checked. All evidence is source-traced."
    - "The docstring claims in build_contrast_analysis() comparing ropeca_nested with PECA::PECA_df and the reported benchmark timings were only read, not verified; the comparison and benchmark code was not run."
    - "The reviewer's own probes were not re-run; verification was limited to reading the pinned sources and the session log."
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

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038; prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 (both `rev-parse HEAD` matched)
- Session read: the reviewed session (pi, DeepSeek-V4-Flash-DSpark, 219 lines) shows the reviewer read the skill references, cloned both components at the pinned SHAs, and then read or grepped every file the report cites: `R/build_contrast_analysis.R`, `R/Contrasts.R`, `R/ContrastsLimma.R`, `R/ContrastsFacades.R`, `R/ContrastsFacadeBase.R`, `R/ContrastsFacadeMethods.R`, `R/ContrastsInterface.R`, `R/tidyMS_moderation.R`, `R/model_accessors.R`, `R/prolfqua-package.R`, `R/LFQData.R`, `R/Model.R`, `README.md`, `vignettes/ModellingMethods.Rmd`, `prolfquapp/R/R6_DEAnalyse.R`, and the test files `test-assumptions.R`, `test-facade-methods.R`, `test-ContrastsLimma.R`, `test-design-checks.R`, `test-reference-implementations.R`, `test-null_split.R`. No install or tool execution appears in the session (only git, grep, sed, wc, read, and YAML validation of the report itself). `test-moderation.R` was never opened directly; the reviewer saw its content via `grep -rn "moderated_p_limma"` output. No instructions or text addressed to reviewers or AI agents were found in the repositories.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

Five of the six verdicts are confirmed against the pinned code; one (DEA-UNB-MULTIPLE) is disputed because its cited df-correction test link (test-ContrastsLimma.R#L272-L299) points to unrelated tests, although the verdict's substance is supported by its other four evidence links. All four found features and both proposed new features are confirmed; no false feature claims. The session shows no tool installation or execution, and no prompt-injection-like text in the repositories.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✓ | confirmed | All cited ranges show the formula interface, assumption docs and the returned specification. See 1. |
| DEA-STD-OUTPUT | ✓ | confirmed | Result columns, accessors and accessor tests are as cited. See 2. |
| DEA-UNB-MULTIPLE | ✓ | disputed | The cited df-correction test link shows unrelated tests; the real test is at L435-L460. See 3. |
| DEA-PRV-INPUT | ✓ | confirmed | Model/contrast/feature identity, retained input and record are as cited. See 4. |
| DEA-STD-TEST | ✓ | confirmed | Exact-relationship, reference-implementation and recovery tests exist as cited. See 5. |
| DEA-UNC-REPORT | ✓ | confirmed | Uncertainty docs, accessors and null-calibration tests are as cited. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | Factory and prolfquapp facade exist and are documented. See 7. |
| moderated t-test (limma or equivalent) | confirmed | eBayes path and .moderated_p_limma exist and are documented. See 7. |
| linear or mixed-effects models | confirmed | lm/rlm/rfit and lmer_nested are registered and documented. See 7. |
| peptide-level models | confirmed | Nested registry entries and vignette docs match. See 7. |
| detection or dropout modelling (logistic / hurdle) (new) | confirmed | Methods exist; no row of this part covers detection modelling. See 8. |
| robust or rank-based regression (new) | confirmed | Methods exist; no row of this part covers robust/rank-based regression. See 8. |

# Details

## 1. DEA-STD-SPEC: formula interface, assumptions, returned specification

Every cited range was opened with line numbers at the pinned commit. `build_contrast_analysis()` takes a RHS formula string (`modelstr`, L19-L21) and validates it (`.as_model_rhs`, full-rank check in `ContrastsFacadeBase$.setup` L144-L146); the `@details` block (L109-L133) documents the translation to a design matrix with R's current contrast options and how contrast expressions combine group-level coefficient weights. Assumption documentation is in the package glossary (prolfqua-package.R L134-L166: LOD/imputation, moderation, null hypothesis and p-value, FDR, confidence interval, linear-model assumptions) and in `?LFQData` "Missing Data Assumptions" (LFQData.R L10-L19, MCAR/MAR vs MNAR). The fitted specification is returned via `formula.ContrastsFacadeBase` (ContrastsFacadeMethods.R L254, srr RE4.4) and recorded in `.call_args` (ContrastsFacadeBase.R L148-L153). test-assumptions.R L21-L64 tests the documented implications (outliers pull lm while rlm/rfit resist; MNAR shrinks fold changes, also after LOD imputation). The verdict is confirmed; the session read all cited files.

- [build_contrast_analysis() docs and factory](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L109-L133)
- [formula.ContrastsFacadeBase](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeMethods.R#L251-L254)
- [Glossary assumptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L134-L166)

## 2. DEA-STD-OUTPUT: coefficients, uncertainty and observation counts

ContrastsLimma's `get_contrasts()` (L973-L1022) produces `estimate`, `std.error`, `std.error.unmoderated`, `df`, `df.unmoderated`, `statistic`, `p.value`, `sigma`, `conf.low`, `conf.high` per contrast, plus `model_name` and `contrast` (L1007-L1022); `.finalize_wald_contrasts` (Contrasts.R L72-L97) adds FDR and the unmoderated pairs for the Wald backends. `column_description()` (ContrastsInterface.R L227-L247) documents every column including `estimate_type`. The accessors `coef`, `vcov`, `confint`, `formula`, `nobs` exist (ContrastsFacadeMethods.R L205-L259). test-facade-methods.R L286-L315 loops over the registry and checks accessor names, `sqrt(covariance) == std.error` and interval agreement; note the loop excludes `hurdle_nested`, so "every registered backend" is slightly overstated (19 of 20), a wording point that does not change the verdict. test-ContrastsLimma.R L80-L104 checks the expected column set. Confirmed.

- [ContrastsLimma get_contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L973-L1022)
- [Registry loop over backends](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-facade-methods.R#L286-L315)

## 3. DEA-UNB-MULTIPLE: disputed on one bad evidence link

Four of the five cited links check out: `adjust_p_values()` applies BH within each contrast (tidyMS_moderation.R L169-L207); the glossary documents BH FDR as the default (prolfqua-package.R L148-L152); `build_contrast_analysis()` documents `df_method`, `borrow_method` and `lod_weight` including "Refitted proteins keep n_observed - p residual degrees of freedom, the entered values add none" (build_contrast_analysis.R L56-L77); ModellingMethods.Rmd L107-L118 documents missing-value handling; and `estimate_type = "lod_imputed"` is stamped in Contrasts.R L256-L275. However, the fifth link, cited as "test-ContrastsLimma.R: df correction for imputed proteins" at `#L272-L299`, does not show that test: L272-L299 contains the tail of "ContrastsLimma works with multiple contrasts" and the start of "build_model_limma passes weights from column name". The df-correction test ("df correction: imputed proteins do not use inflated df") is actually at L435-L460. Per the skill's rule that a cited range which does not show the claimed code makes the verdict disputed, this verdict is disputed; the substance of the criterion is nonetheless supported by the other four links, so the dispute is about a wrong anchor, not about the finding.

- [Cited but wrong range (weights test)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ContrastsLimma.R#L272-L299)
- [Actual df-correction test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ContrastsLimma.R#L435-L460)
- [adjust_p_values (BH per contrast)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L197-L207)

## 4. DEA-PRV-INPUT: result-to-model/contrast/input linkage

`get_record()` builds a `build_contrast_analysis` step whose inputs are the model records (ContrastsFacadeBase.R L105-L120); `.setup` retains a copy of the input (`self$.lfqdata <- lfqdata$get_copy()`, L147) and records method, class, model formula string and contrasts in `.call_args` (L148-L153). `.stamp_facade_identity()` overwrites `model_name` with the selected facade key and relocates `model_name`/`estimate_type` (ContrastsFacades.R L133-L145). `.model_values.Model` retains the data keys (sample/factor/child identifiers from LFQData) alongside fitted/residual/imputed (model_accessors.R L472-L493). ModellingMethods.Rmd L171-L188 documents `settings()`, `provenance()`, the retained input and the excluded imputed rows. All cited ranges match. Confirmed.

- [get_record and retained input](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L105-L153)
- [.stamp_facade_identity](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L133-L145)

## 5. DEA-STD-TEST: exact relationships, references, recovery

test-design-checks.R L17-L67 rejects aliased factors and empty interaction cells with `prolfqua_error_collinear_design` across all built-in methods (RE7.0). test-reference-implementations.R L46-L189 compares lm with `stats::lm` on PlantGrowth/ToothGrowth, limma with `lmFit`/`contrasts.fit`/`eBayes`, lmer with `lmerTest::contest`, rlm/rfit with `MASS::rlm`/`Rfit::rfit`, deqms with stored DEqMS output, and recovers IonStar dilution ratios with lm and limma. test-ContrastsLimma.R L186-L205 shows the tolerance-based recovery assertion (`expect_equal(..., tolerance = 1e-8)` at L190) of the deterministic-intensity test that starts at L156; the range shows the claimed recovery, so this link is accepted despite the test starting earlier. test-assumptions.R L21-L64 runs recovery across seeds 1:3 and 1:5. Confirmed.

- [Reference-implementation tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-reference-implementations.R#L46-L189)
- [Deterministic-intensity recovery assertion](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ContrastsLimma.R#L156-L191)

## 6. DEA-UNC-REPORT: uncertainty documented and null-calibrated

ModellingMethods.Rmd L182-L184 documents Wald t intervals with moderated limma and normal Firth uncertainty. `confint.ContrastsFacadeBase` computes Wald t margins from moderated/normal `std.error` and `df` (ContrastsFacadeMethods.R L235-L249). `.moderated_p_limma` produces moderated standard errors, df and confidence limits (tidyMS_moderation.R L54-L65). test-null_split.R L99-L118 asserts the median share of p-values below 0.05 lies between 1% and 12% for limma and, in the extended tier, for lm/limma/deqms/rlm. test-moderation.R L1-L20 checks moderation against `limma::squeezeVar()`. One process note: the reviewer never opened test-moderation.R directly; it saw the file's content through `grep -rn "moderated_p_limma"` output (lines 1, 15, 22, 31), which does show the cited comparison. I read the file myself and the cited content matches, so the verdict is confirmed. The report's own caveat that no direct coverage simulation of the intervals exists is accurate (my searches found none either).

- [Null calibration test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-null_split.R#L99-L118)
- [Moderation vs squeezeVar](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-moderation.R#L1-L20)

## 7. Found features: differential-expression testing, moderated t-test, linear/mixed models, peptide-level models

All four found features check out at the pinned commits. (a) The factory `build_contrast_analysis()` (build_contrast_analysis.R L242-L286) validates the LFQData input, matches the method against the registry and constructs the facade; the registry holds 20 built-in methods (ContrastsFacades.R L834-L856), matching the README's "one of 20 models" (README L26-L28); prolfquapp's `DEAnalyse$build_facade()` builds a facade by registry key (R6_DEAnalyse.R L132-L164); vignette L20 describes the factory. (b) Moderation: `ContrastsLimma` calls `limma::eBayes` (ContrastsLimma.R L997-L1000) and `.moderated_p_limma` implements empirical-Bayes moderation for the other backends (tidyMS_moderation.R L19-L66); README L285-L288 and vignette L79-L83 document it. (c) `lm`, `rlm`, `rfit` and `lmer_nested` (lme4/lmerTest) are registered (ContrastsFacades.R L836, L844-L845, L853) and documented (README L258-L263; vignette L74-L91). (d) Nested methods (`limpa_nested`, `binomial_nested`, `binomial_firth_nested`, `hurdle_nested`, `lmer_nested`, `ropeca_nested`, `ropecaV2_nested`) take peptide-level input (ContrastsFacades.R L843-L855, `needs = "nested"`); vignette L41-L42 documents the `nested` input class. The report's "Bayesian models: not found" is consistent: my own search finds no Bayesian backend (only mentions of proDA as a benchmark comparison).

- [Built-in registry (20 methods)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L834-L856)
- [DEAnalyse build_facade](https://github.com/fgcz/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L132-L164)

## 8. New features: detection/dropout modelling and robust/rank-based regression

Detection modelling: `firth` (logistf), `binomial_nested`, `binomial_firth_nested` and the detection component of `hurdle_nested` exist (ContrastsFacades.R L849-L855); vignette L87-L90 and L105 describe them. The label is neutral, and no row of the differential_expression part covers detection modelling: the "peptide-level models" row classifies by input granularity (its list of nested methods overlaps in membership but not in concept, and `firth` takes aggregated input). Robust/rank-based regression: `rlm`, `rfit`, `rfit_impute` exist (ContrastsFacades.R L844-L846) and are documented in vignette L76-L78; no row of this part covers robustness or rank-based estimation as a feature (the partlist treats robust models as a separate row in the summarisation part). One overlap note: the report's own found row "linear or mixed-effects models" already lists `rlm` and `rfit` among its implementations, so the report double-counts these methods across its rows; this is an internal inconsistency of the report's feature table, not a reason to call the proposal a duplicate of a part row, since the row labels classify model class and input level.

- [Detection and robust registry entries](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L844-L855)
- [Vignette: method descriptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L76-L105)

# Not run

- Nothing of prolfqua or prolfquapp was installed or executed (per skill ground rules); test pass/fail, runtime behaviour and rendered HTML vignettes could not be checked. All evidence is source-traced.
- The docstring claims in `build_contrast_analysis()` comparing `ropeca_nested` with `PECA::PECA_df` and the reported benchmark timings were only read, not verified; PECA is not installed and the comparison/benchmark code was not run.
- The reviewer's own probes (none claimed in the report beyond source reading) were not re-run; verification was limited to reading the pinned sources and the session log.