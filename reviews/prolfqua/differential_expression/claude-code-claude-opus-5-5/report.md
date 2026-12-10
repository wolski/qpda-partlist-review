---
title: "prolfqua — Differential expression: AI-assisted part review"
author: "witold (AI-assisted, claude-code 2.1.339 / claude-opus-5-5)"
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
  harness: claude-code 2.1.339
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✓"
      reason: "Formula interface, documented linear-model assumptions, and formula() plus settings() return the specification with the results. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✓"
      reason: "Contrast tables carry estimate, std.error, df, conf.low/conf.high; coef(), confint() and nobs() give coefficients, intervals and per-feature observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✓"
      reason: "Benjamini-Hochberg FDR within each contrast is applied and documented; LOD-imputed estimates are flagged in estimate_type and their effect on df, variance and bias is documented and tested. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✓"
      reason: "Each row carries model_name, contrast and feature id; the analysis keeps a copy of its input LFQData and records method, formula and contrasts in its Record. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✓"
      reason: "Tests cover exact (noiseless) relationships, collinear designs, reference implementations and parameter recovery over several seeds. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Most methods report Wald or moderated SE, df and CIs, but ropeca_nested fills std.error, df and conf.low/high heuristically (df = number of peptides), documented only in internal notes, and no test checks interval coverage. See 6."
  features:
    - label: differential-expression testing
      status: "found"
      implementation: "build_contrast_analysis(lfqdata, modelstr, contrasts, method) in prolfqua; DEAnalyse$build_facade() / build_default() in prolfquapp"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L242-L286"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.md#L26-L30"
    - label: moderated t-test (limma or equivalent)
      status: "found"
      implementation: "build_contrast_analysis(method = \"limma\" | \"limma_voom\" | \"deqms\" | \"deqms_voom\" | \"limpa\" | \"limpa_nested\"); per-protein models (lm, rlm, lmer_nested) moderated with limma::squeezeVar via ContrastsModerated"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L986-L1022"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L24-L53"
    - label: linear or mixed-effects models
      status: "found"
      implementation: "build_contrast_analysis(method = \"lm\" | \"rlm\" | \"rfit\" | \"lmer_nested\")"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L436-L455"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.md#L258-L260"
    - label: peptide-level models
      status: "found"
      implementation: "build_contrast_analysis(method = \"lmer_nested\" | \"ropeca_nested\" | \"ropecaV2_nested\" | \"limpa_nested\" | \"binomial_nested\") on peptide-level LFQData; DEAnalysePeptideToProtein in prolfquapp"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L59-L124"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L13-L16"
    - label: Bayesian models
      status: "not found"
  new_features:
    - label: "detection (presence/absence) models for differential testing"
      implementation: "build_contrast_analysis(method = \"firth\" | \"binomial_nested\" | \"binomial_firth_nested\")"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/BinomialNested.R#L70-L121"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L105-L105"
    - label: "hurdle test combining intensity and detection p-values"
      implementation: "build_contrast_analysis(method = \"hurdle_nested\")"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L188-L210"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L184-L185"
  defects:
    - summary: "Internal example of ContrastsModerated treats merge_contrasts_results() output as a list with $more, $merged and $same, but the function returns a ContrastsTable."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsModerated.R#L34-L38"
  not_run:
    - "No code was executed (by design): examples, vignettes and tests were read, not run, so whether the tests pass at this commit was not checked."
    - "Calibration of reported uncertainty was judged from documentation and tests only; no null or coverage simulation was run."
    - "Vignettes LMImputeModels.Rmd, TwoFactorDesigns.Rmd and ContrastsFromFactors.Rmd were not read in full; ModellingMethods.Rmd was read in part."
    - "The facades registered by downstream packages (e.g. prolfquasaint's SAINT backend mentioned in prolfquapp) were not reviewed; they are outside the given components."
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

qpda-review, from local plugin at unknown commit.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua` (0)
  - `git init -q src/prolfquapp` (0)
  - `git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038` (0)
  - `git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (0)
  - `git -C src/prolfqua checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/prolfquapp checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/prolfqua rev-parse HEAD` (0)
  - `git -C src/prolfquapp rev-parse HEAD` (0)
  - read-only inspection: `ls`, `wc -l`, `nl -ba <file>`, `sed -n <range> <file>`, `grep -n`, and ripgrep searches over `src/prolfqua` and `src/prolfquapp` (all 0); one `sed` with several ranges and `claude --version` were refused by the harness and not run
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua puts differential expression behind one factory, `build_contrast_analysis()`, which fits one of 20 registered methods per protein or peptide: linear, robust and mixed models, limma/DEqMS/limpa moderation, peptide-level ROPECA variants, detection models and a hurdle test. All return contrast tables with the same columns. prolfquapp calls the same facades from its `DEAnalyse` class. The specification, outputs, multiple-testing control, provenance and tests meet the criteria. The candidate uncertainty criterion fails because `ropeca_nested` fills its standard-error, df and confidence-interval columns heuristically, explains this only in internal notes, and no test checks interval coverage.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✓ | Formula interface, documented linear-model assumptions, and formula() plus settings() return the specification with the results. See 1. |
| DEA-STD-OUTPUT | ✓ | Contrast tables carry estimate, std.error, df, conf.low/conf.high; coef(), confint() and nobs() give coefficients, intervals and per-feature observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✓ | Benjamini-Hochberg FDR within each contrast is applied and documented; LOD-imputed estimates are flagged in estimate_type and their effect on df, variance and bias is documented and tested. See 3. |
| DEA-PRV-INPUT | ✓ | Each row carries model_name, contrast and feature id; the analysis keeps a copy of its input LFQData and records method, formula and contrasts in its Record. See 4. |
| DEA-STD-TEST | ✓ | Tests cover exact (noiseless) relationships, collinear designs, reference implementations and parameter recovery over several seeds. See 5. |
| DEA-UNC-REPORT | ✗ | Most methods report Wald or moderated SE, df and CIs, but ropeca_nested fills std.error, df and conf.low/high heuristically (df = number of peptides), documented only in internal notes, and no test checks interval coverage. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [build_contrast_analysis()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L242-L286), [DEAnalyse$build_facade()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L132-L164), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.md#L26-L30) |
| moderated t-test (limma or equivalent) | found | [method = "limma" (contrasts.fit + eBayes)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L986-L1022), [squeezeVar moderation for per-protein fits](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L19-L66), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L24-L53) |
| linear or mixed-effects models | found | [method = "lm"](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L436-L455), [method = "lmer_nested"](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L59-L84), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.md#L258-L260) |
| peptide-level models | found | [lmer_nested, ropeca_nested, ropecaV2_nested](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L59-L124), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L13-L16) |
| Bayesian models | not found | |

The search for "Bayesian models" covered R sources, vignettes and README of both components. Hits were only in bibliographies and in the README's list of related tools. Empirical-Bayes variance moderation is recorded under the moderated t-test row.

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| detection (presence/absence) models for differential testing | [firth, binomial_nested, binomial_firth_nested](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/BinomialNested.R#L70-L121), [Firth facade](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L721-L737), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L105-L105) |
| hurdle test combining intensity and detection p-values | [hurdle_nested](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsHurdle.R#L188-L210), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L184-L185) |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions documented and returned

**RE1.0:** models are given as a right-hand-side formula string, with lme4 syntax for mixed models. This is documented in the `build_contrast_analysis()` parameters and details and in the README.

**RE1.4:** the package help page has a "Linear-model assumptions" glossary entry covering a linear mean, independent errors, constant variance and normal errors for exact t inference. It also documents how missing and non-finite values are handled. `test-assumptions.R` exercises what happens when these assumptions are violated: the effect of outliers on lm versus rlm/rfit, and the attenuation of fold changes under missing-not-at-random data, also after LOD imputation.

**RE4.4:** the specification is returned with the results. `formula()` on an analysis returns the fitted formula. `.setup()` stores the method with its resolved parameters, the facade class, `modelstr` and the contrasts in the analysis Record, which `settings()` reads.

- [build_contrast_analysis() parameters and formula details](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L18-L43)
- [Glossary: linear-model assumptions; missing values](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L43-L57)
- [Glossary: linear-model assumptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L157-L165)
- [test-assumptions.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-assumptions.R#L21-L67)
- [formula() accessor](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeMethods.R#L251-L254)
- [.setup() records method, class, modelstr, contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L131-L157)

## 2. DEA-STD-OUTPUT: coefficients, uncertainty and observation counts

`ContrastsInterface$column_description()` lists the standard contrast columns, and every contrast class must return them (`.stop_if_missing_columns(... column_description() ...)`). The columns are `estimate`, `std.error`, `df`, `statistic`, `p.value`, `FDR`, `conf.low`, `conf.high` and `sigma`. The limma path also returns `std.error.unmoderated` and `df.unmoderated`.

The analysis object also has S3 accessors:

- **RE4.2:** `coef()` returns feature-keyed estimates with SE and df.
- **RE4.3:** `confint()` returns Wald t limits.
- **RE4.5:** `nobs()` returns per-feature observation counts, excluding LOD-filled responses and unobserved matrix cells.

- [column_description()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L227-L247)
- [limma contrast columns](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L1011-L1022)
- [coef/confint/formula/nobs accessors](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeMethods.R#L203-L259)
- [.model_nobs implementations](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/model_accessors.R#L344-L367)
- [documentation of the accessors](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeMethods.R#L14-L51)

## 3. DEA-UNB-MULTIPLE: multiple testing and influence of imputed values

**Multiple testing.** p-values are adjusted with Benjamini-Hochberg within each contrast through the exported `adjust_p_values()`. Both the limma path and the moderated per-protein path call it. The glossary documents FDR, the within-contrast adjustment and its dependence assumption.

**Influence of imputed values.** Imputation inside DE is limited to the `_impute` methods, which refit at the LOD. `build_contrast_analysis()` documents how they set residual df (`df_method`), borrow variance (`borrow_method`) and weight the entered values (`lod_weight`). Refitted rows are flagged `estimate_type = "lod_imputed"`. `test-assumptions.R` pins the upward bias of LOD-rescued down-regulated proteins.

- [adjust_p_values()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L169-L207)
- [BH in moderated path](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L123-L166)
- [Glossary: FDR](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L148-L152)
- [_impute parameters: df_method, borrow_method, lod_weight](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L54-L77)
- [estimate_type flag in limma results](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L1063-L1063)
- [test of LOD imputation bias](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-assumptions.R#L43-L67)

## 4. DEA-PRV-INPUT: link from result to model, contrast and input

Every contrast row carries:

- the feature id columns
- `contrast`
- `model_name`, stamped with the selected facade key
- `estimate_type`

The facade keeps a copy of its input in `.lfqdata`. Its Record step `build_contrast_analysis` holds the method parameters, class, model formula and contrasts, with the input data's and model's records as parent steps. `get_missing()` and the `features not tested` events list the feature–contrast pairs that produced no result, with a reason. In prolfquapp, `DEAnalyse` stores each facade object and the formula it used.

- [.stamp_facade_identity()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L142-L145)
- [ContrastsFacadeBase: .lfqdata, get_missing, get_record](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L56-L120)
- [features-not-tested events](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L171-L199)
- [Analysis record documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L72-L86)
- [prolfquapp DEAnalyse$build_facade](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L132-L164)

## 5. DEA-STD-TEST: exact relationships and parameter recovery

- **RE7.0:** `test-design-checks.R` builds exactly collinear predictors (an aliased factor, an empty interaction cell) and checks that every built-in method rejects them.
- **RE7.1:** `test-missing-nonfinite.R` fits noiseless responses (group difference exactly 2) and checks the estimate within 1e-8 for lm, rlm, limma, deqms and the impute methods.
- **G5.6:** `test-recovery.R` checks bias, slope and RMSE against simulated true differences for all aggregated intensity methods, over seeds 1–2 (and 1–50 in the extended suite). It also checks nested methods in the extended suite.
- **Reference implementations:** `test-reference-implementations.R` compares results with `stats::lm`, `limma` (lmFit/contrasts.fit/eBayes) and lmerTest. `test-moderation.R` compares the moderation with `limma::squeezeVar`.

- [test-design-checks.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-design-checks.R#L17-L67)
- [noiseless-response test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-missing-nonfinite.R#L102-L145)
- [test-recovery.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-recovery.R#L36-L71)
- [limma reference test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-reference-implementations.R#L70-L92)
- [moderation vs squeezeVar](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-moderation.R#L1-L20)

## 6. DEA-UNC-REPORT: calibrated and documented uncertainty

**Met for most methods.** SE, df and confidence intervals are reported, not only p-values:

- lm, rlm and lmer use Wald t limits.
- limma and the moderated per-protein path use moderated SE and df.
- firth uses normal Wald limits. Its help notes, with a null-simulation figure, that the test is conservative with few samples.

These are documented in `column_description()` and the analysis-methods help.

**Not met for `ropeca_nested`.** It reports in the same standard columns:

- `std.error = estimate / statistic`, a median fold change divided by a median peptide t
- `sigma` = MAD of the peptide fold changes
- `df` = number of peptides
- a t interval built from these

This mapping is explained only in internal (`@noRd`) comments. The user-facing `build_contrast_analysis()` help says only that the test is conservative under the null, and says nothing about the interval. No test in the suite checks the coverage of any reported confidence interval (searched `tests/testthat` for `coverage` and `conf.low`). The reported uncertainty is therefore not shown to be calibrated for all methods.

- [ropeca standard-column mapping](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsROPECA.R#L3-L38)
- [internal note "derived heuristically"](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L125-L147)
- [user-facing ROPECA documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L149-L169)
- [moderated SE, df and CI](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_moderation.R#L52-L65)
- [Firth calibration note](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L707-L710)

# Defects noticed

- The internal example of `ContrastsModerated` calls `merged$more$get_contrasts()` and checks `merged$merged` and `merged$same`. `merge_contrasts_results()` returns a single `ContrastsTable`, which has no such fields. The example is `@noRd`, so R CMD check does not run it. ([example](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsModerated.R#L34-L38), [merge_contrasts_results()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L326-L366))
- Both repositories contain `CLAUDE.md`/`AGENTS.md` files with build and editing instructions addressed to coding agents. They were treated as material to assess, not followed. They are ordinary developer guidance, not a defect in the DE design, and are noted here only for completeness.

# Not run

- No code was executed (by design): examples, vignettes and tests were read, not run, so whether the tests pass at this commit was not checked.
- Calibration of reported uncertainty was judged from documentation and tests only; no null or coverage simulation was run.
- Vignettes LMImputeModels.Rmd, TwoFactorDesigns.Rmd and ContrastsFromFactors.Rmd were not read in full; ModellingMethods.Rmd was read in part.
- The facades registered by downstream packages (e.g. prolfquasaint's SAINT backend mentioned in prolfquapp) were not reviewed; they are outside the given components.
