---
title: "prolfqua — Differential expression: AI-assisted part review"
author: "pi coding agent (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✓"
      reason: "Formula interface, documented assumptions and returned model specification. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✓"
      reason: "Results and accessors expose coefficients, standard errors or confidence intervals and per-feature observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✓"
      reason: "Benjamini-Hochberg FDR per contrast is documented, and the influence of LOD-imputed values on test statistics is documented. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✓"
      reason: "Each result carries model, contrast and feature identity and the analysis retains its input and record. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✓"
      reason: "Exact-relationship, reference-implementation and parameter-recovery tests exist for the main backends. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✓"
      reason: "Standard errors, degrees of freedom and Wald/moderated confidence intervals are documented and null-calibrated. See 6."
  features:
    - label: differential-expression testing
      status: found
      implementation: "prolfqua::build_contrast_analysis(); prolfquapp::DEAnalyse / DEAnalyse$build_facade()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L242-L286; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L132-L164"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.md#L26-L28; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L20"
    - label: moderated t-test (limma or equivalent)
      status: found
      implementation: "method = \"limma\" (ContrastsLimma with limma::eBayes); ContrastsModerated via .moderated_p_limma; limma_voom, deqms"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L973-L1000; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L19-L66"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.md#L285-L287; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L79-L83"
    - label: linear or mixed-effects models
      status: found
      implementation: "linear models method = \"lm\", \"rlm\", \"rfit\"; mixed-effects model method = \"lmer_nested\" (lme4/lmerTest)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L834-L855; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L240-L273"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.md#L258-L263; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L76-L91"
    - label: peptide-level models
      status: found
      implementation: "methods taking nested (peptide-level) input: lmer_nested, ropeca_nested, ropecaV2_nested, limpa_nested, binomial_nested, binomial_firth_nested, hurdle_nested"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L843-L855"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L42-L43; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L88-L93"
    - label: Bayesian models
      status: not found
  new_features:
    - label: detection or dropout modelling (logistic / hurdle)
      implementation: "firth, binomial_nested, binomial_firth_nested, hurdle_nested (detection component)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L849-L855"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L87-L90; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L105"
    - label: robust or rank-based regression
      implementation: "rlm, rfit, rfit_impute"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L844-L845"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L76-L78"
  defects: []
  not_run:
    - "The package and its dependencies were not installed and no code, test, vignette or example was executed (per skill ground rules). Runtime behaviour, test pass/fail and rendered HTML vignettes were not verified; all evidence is source-traced."
    - "The docstring claims in build_contrast_analysis() comparing ropeca_nested with PECA::PECA_df and the reported benchmark timings could not be verified, because the comparison and benchmark code were not run and PECA is not installed."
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

qpda-review, local plugin (references at <repository>/skills/qpda-review).

# Method

- Components cloned:
  - prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
  - prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD` — exit 0, printed `2e5aca0ad442a849670ff4ea53c08882c1c2f038`
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD` — exit 0, printed `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`
  - Read-only inspection only (`ls`, `grep`, `sed -n`, `nl -ba`, `wc -l`) on the two repositories.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua's differential-expression part is a factory, `build_contrast_analysis()`, that fits a model per protein (or per peptide for nested methods) and computes requested contrasts, with 20 built-in backends sharing one result interface. The documented design provides a formula interface, returns coefficient/uncertainty/observation-count results, controls multiple testing, records provenance, and is validated by reference-implementation, exact-relationship and null-calibration tests; every criterion is met. One feature row ("Bayesian models") is not offered, and two method families not covered by any row (detection/dropout modelling and robust/rank-based regression) are proposed as new features.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✓ | Formula interface, documented assumptions and returned model specification. See 1. |
| DEA-STD-OUTPUT | ✓ | Coefficients, standard errors/confidence intervals and per-feature observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✓ | BH FDR per contrast documented; influence of imputed values documented. See 3. |
| DEA-PRV-INPUT | ✓ | Result carries model, contrast, feature identity; input and record retained. See 4. |
| DEA-STD-TEST | ✓ | Exact-relationship, reference-implementation and parameter-recovery tests. See 5. |
| DEA-UNC-REPORT | ✓ | Uncertainty documented and null-calibrated, not only p-values. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [build_contrast_analysis()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L242-L286), [DEAnalyse/build_facade](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L132-L164); [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.md#L26-L28) |
| moderated t-test (limma or equivalent) | found | [ContrastsLimma (eBayes)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L973-L1000), [.moderated_p_limma](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L19-L66); [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L79-L83) |
| linear or mixed-effects models | found | [lm/rlm/rfit and lmer_nested registry](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L834-L855), [Contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L240-L273); [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L76-L91) |
| peptide-level models | found | [nested facades (lmer_nested, ropeca_nested, limpa_nested, binomial_nested, hurdle_nested)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L843-L855); [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L42-L43) |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| detection or dropout modelling (logistic / hurdle) | [firth, binomial_nested, binomial_firth_nested, hurdle_nested](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L849-L855) |
| robust or rank-based regression | [rlm, rfit, rfit_impute](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L844-L845) |

# Details

## 1. DEA-STD-SPEC: model specification and its assumptions are documented and returned

The factory takes an RHS formula string (RE1.0) and validates and parses it into a full model formula. `build_contrast_analysis()` accepts `modelstr` such as `"~ group_"` or `"~ group_ + (1 | peptide_Id) + (1 | sampleName)"`, and its `@details` documents how the formula is translated into a design matrix with R's current contrast options, including how contrast expressions combine group-level coefficient weights. Assumptions are documented in the package glossary (linear-model, moderation, null-hypothesis/p-value, FDR, confidence-interval) and in `?LFQData` (Missing Data Assumptions, MCAR/MAR vs MNAR). The fitted specification is returned with the results via `formula()` and recorded in the analysis record. Tests demonstrate the documented implications of violating the assumptions (outliers pulling `lm` while `rlm`/`rfit` resist; intensity-dependent missingness shrinking fold changes toward zero, also after LOD imputation).

- [build_contrast_analysis()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L19-L46)
- [build_contrast_analysis() formula/details docs](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L109-L190)
- [formula.ContrastsFacadeBase](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeMethods.R#L254)
- [Glossary: Linear-model assumptions, Moderation, Confidence interval](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L134-L166)
- [LFQData Missing Data Assumptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L10-L22)
- [test-assumptions.R: documented implications of violating assumptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-assumptions.R#L21-L64)

## 2. DEA-STD-OUTPUT: coefficients, uncertainty and observation counts in the results

The result table of every backend (`get_contrasts()`) exposes `estimate`, `std.error` (and `std.error.unmoderated`), `df` (and `df.unmoderated`), `statistic`, `p.value`, `conf.low`, `conf.high`, `sigma`, `avg_abundance`, plus `model_name`, `estimate_type`, `contrast` and the feature identifiers. Standard R accessors are provided and tested: `coef()` returns a feature-keyed coefficient table (term, estimate, std.error, df), `confint()` returns Wald t intervals (moderated for limma, normal Wald for Firth), and `nobs()` returns a feature-keyed observation-count table (excluding imputed responses for LOD refits). The `column_description()` documents every column. Tests iterate over every registered backend and verify the accessors, covariance consistency (`sqrt(covariance) == std.error`) and interval agreement with the underlying fit.

- [ContrastsLimma get_contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L973-L1022)
- [Contrasts get_contrasts / _finalize_wald_contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L72-L105; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L240-L273)
- [coef/confint/formula/nobs accessors](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeMethods.R#L205-L262)
- [column_description](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L227-L246)
- [test-facade-methods.R: registry loop validates accessors across backends](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-facade-methods.R#L280-L310)
- [test-ContrastsLimma.R: expected result columns](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ContrastsLimma.R#L82-L113)

## 3. DEA-UNB-MULTIPLE: multiple testing controlled and imputation influence documented

P-values are adjusted with the Benjamini-Hochberg method within each contrast (`adjust_p_values()`), which the glossary documents as the default FDR adjustment applied within contrast. The influence of imputed values on test statistics is documented in `build_contrast_analysis()`: the `_impute` methods refit otherwise unestimable features at the limit of detection, borrow variance from successful fits, and the `df_method`, `lod_weight` and `borrow_method` parameters state how imputed values enter the estimate and the standard errors ("Refitted proteins keep `n_observed - p` residual degrees of freedom, the entered values add none"). Imputed rows are flagged `estimate_type = "lod_imputed"`, and `nobs()` excludes imputed observations. Tests confirm imputed proteins do not use inflated degrees of freedom.

- [adjust_p_values (BH per contrast)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L171-L207)
- [Glossary: FDR](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L148-L151)
- [build_contrast_analysis: df_method, lod_weight, borrow_method](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L57-L80)
- [ModellingMethods.Rmd: missing values and imputation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L107-L118)
- [test-ContrastsLimma.R: df correction for imputed proteins](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ContrastsLimma.R#L272-L299)

## 4. DEA-PRV-INPUT: each result links to model, contrast and the producing input

Each result row carries the selected facade key in `model_name` (stamped by the facade, overwriting the inner class name), the contrast in `contrast`, the feature identifiers, and the `estimate_type` (observed vs `lod_imputed`). The analysis retains a snapshot of the input LFQData (`analysis$.lfqdata`) and its record (`get_record()`/`settings()`/`provenance()`) stores the method and parameters, the model formula and the contrasts as a `build_contrast_analysis` step with the model records as inputs. The fitted-value and residual accessors retain the sample, factor and available child-feature identifiers, and the modelling call retains its input; the record also lists dropped values, failed fits and proteins absent from a contrast.

- [ContrastsFacadeBase get_record](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L105-L127)
- [ContrastsFacadeBase .setup / retained .lfqdata](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L131-L153)
- [.stamp_facade_identity (model_name/estimate_type)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L133-L145)
- [.model_values retains sample/factor/child identifiers](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/model_accessors.R#L472-L493)
- [ModellingMethods.Rmd: the record of an analysis](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L173-L184)

## 5. DEA-STD-TEST: exact-relationship, reference-implementation and parameter-recovery tests

Exact predictor relationships (RE7.0) are tested for every built-in method: a factor aliased with another and an empty interaction cell are rejected with `prolfqua_error_collinear_design` before fitting. Noiseless exact response relationships and parameter recovery (RE7.1, G5.6) are tested against reference implementations and data with known properties: `lm` contrasts equal `stats::lm` on PlantGrowth, limma equals `lmFit`/`contrasts.fit`/`eBayes`, `lmer_nested` equals `lmerTest::contest`, `rlm`/`rfit` equal `MASS::rlm`/`Rfit::rfit`, `deqms` equals stored DEqMS output, and the IonStar spike-in dataset recovers the known dilution ratios with `lm` and `limma`. Parameter-recovery tests run across several random seeds.

- [test-design-checks.R: collinear designs rejected](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-design-checks.R#L17-L67)
- [test-reference-implementations.R: lm/limma/lmer/rlm/rfit/deqms and IonStar recovery](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-reference-implementations.R#L46-L189)
- [test-ContrastsLimma.R: deterministic intensities recovered to tolerance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ContrastsLimma.R#L186-L205)
- [test-assumptions.R: recovery across seeds](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-assumptions.R#L21-L64)

## 6. DEA-UNC-REPORT: uncertainty is reported and calibrated, not only p-values

The results and accessors report standard errors, degrees of freedom and confidence intervals, not only p-values: `coef()` gives `std.error` and `df`, `confint()` gives Wald t intervals (moderated standard errors and degrees of freedom for limma, normal Wald for Firth), and `vcov()` gives the coefficient covariance. These are documented in `column_description()` and the ModellingMethods vignette. Calibration is checked under the null: `null_split_check()` on no-effect simulated data asserts the median proportion of p-values below 0.05 lies between 1% and 12% (for `lm`, `limma`, `deqms`, `rlm`), and the moderation is compared with `limma::squeezeVar()`. Note that I found no direct simulated coverage test of the confidence intervals themselves; the intervals are validated against reference implementations and the p-values are null-calibrated.

- [Confidence interval / uncertainty docs in ModellingMethods vignette](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L182-L184)
- [confint.ContrastsFacadeBase](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeMethods.R#L235-L252)
- [.moderated_p_limma: moderated standard errors, df, intervals](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L56-L65)
- [test-null_split.R: null calibration](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-null_split.R#L99-L118)
- [test-moderation.R: moderation vs limma::squeezeVar](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-moderation.R#L1-L32)

# Defects noticed

none

# Not run

- The package and its dependencies were not installed and no code, test, vignette or example was executed (per skill ground rules). Runtime behaviour, test pass/fail and rendered HTML vignettes were not verified; all evidence is source-traced.
- The docstring claims in `build_contrast_analysis()` comparing `ropeca_nested` with `PECA::PECA_df` and the reported benchmark timings could not be verified, because the comparison and benchmark code were not run and PECA is not installed.
- `list_facades()` was not executed; the built-in method set was read from `.builtin_facade_entries()` in source.
