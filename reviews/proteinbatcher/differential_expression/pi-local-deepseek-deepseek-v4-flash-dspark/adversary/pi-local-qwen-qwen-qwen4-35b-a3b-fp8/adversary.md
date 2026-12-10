---
title: "proteinbatcher — Differential expression: adversary review"
author: "qpda adversary reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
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
      reason: "Formula interface exists but design_formula is never written to the output and no distributional assumptions are documented. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "Output block carries log2FC, CI.L, CI.R, p.val, p.adj and no per-feature observation count anywhere in the package. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "BH-FDR recomputation after LDV/LDV exclusion is implemented, documented in README and man page, and the imputed-value influence is documented. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "Contrast is encoded in column names and results ride on the input SE, but no model record is stored in the output. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "The 58 test_that blocks contain structural, error-handling and FDR checks but no noiseless exact-relationship or parameter-recovery test. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "CIs are reported but SE/df columns are absent from the output block and calibration is not documented. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "test_limma_customized() at the cited lines fits the model and writes per-contrast statistics into rowData(). See 7."
    - label: moderated t-test (limma or equivalent)
      outcome: "confirmed"
      reason: ".tl_run_contrasts() runs limma::eBayes on contrasts.fit of lmFit and takes topTable statistics. See 8."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: ".tl_fit_limma() uses limma::lmFit with duplicateCorrelation for blocked repeats, a linear (correlation-aware) model. See 9."
    - label: imputation-aware multiple-testing correction
      outcome: "confirmed"
      reason: "BH p-values are recomputed after excluding LDV/LDV-imputed features; neutral label, not covered by the part-list rows. See 10."
  not_run:
    - "The exact column set of limma::topTable(..., confint = TRUE) was not executed; SE/df absence in the output was verified only from the block the helper builds."
    - "No R code was installed or executed in this adversary review; all verification is read-only inspection of the pinned commit."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: differential_expression
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`
- Session read: the session shows the reviewer cloned the repo at the pinned SHA (`git init`/`fetch --depth 1`/`checkout --detach FETCH_HEAD`, `rev-parse HEAD` -> the pinned SHA), then read with `nl -ba`/`read`: `R/Step2_DE_limma.R`, `R/test_limma_helpers.R`, `R/Step6_Wrapper_Workflow.R`, `R/Step3_Organize_Output.R`, `man/test_limma_customized.Rd`, `man/run_proteomics_pipeline.Rd`, `vignettes/Vignette.Rmd`, `README.md`, `NEWS.md`, `R/Volcano_helpers.R`, and the test files `test-test_limma_customized.R`, `test-block_var.R`, `test-.pp_organize_effects.R`, `test-optional_columns.R`, `test-run_proteomics_pipeline.R`, `test-pipeline_plots.R`; ran read-only `grep -rni` searches for assumption/distribution terms and for `design_formula`/`metadata(se)` writes. Nothing of the tool was installed or executed; no instruction text aimed at reviewers or agents was found in the repository.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All six verdicts of the report are confirmed and all four checked features (three found, one new) are confirmed with no false claims; no verdict rests on a link the session never opened. The reviewer's evidence links all resolve at the pinned commit to the cited code, the only notable imprecision is that the output column is named `log2FC` while the cited documentation names it `diff`. One report defect (README `block_effect` wording vs the `block_var` code) was re-verified and is accurate.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | Formula interface present; design_formula never stored in the output and no assumptions documented. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | log2FC and CIs present, no nobs column anywhere. See 2. |
| DEA-UNB-MULTIPLE | ✓ | confirmed | LDV/LDV-aware BH-FDR implemented and documented. See 3. |
| DEA-PRV-INPUT | ✗ | confirmed | Contrast and input assay linked, model not recorded. See 4. |
| DEA-STD-TEST | ✗ | confirmed | No parameter-recovery or noiseless exact-relationship test exists. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | CI.L/CI.R reported; no SE/df, calibration undocumented. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | Entry point exists and does what the label says. See 7. |
| moderated t-test (limma or equivalent) | confirmed | limma::eBayes on contrasts.fit; vignette documents it. See 8. |
| linear or mixed-effects models | confirmed | limma::lmFit (+ duplicateCorrelation for blocks); linear model covers the row scope. See 9. |
| imputation-aware multiple-testing correction (new) | confirmed | Implemented and documented; neutral label; not a duplicate of an existing row. See 10. |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions

Checked `test_limma_customized()` at the pinned commit. The `design_formula` parameter (default `~ 0 + condition`) exists at the cited lines, so RE1.0 is met. The function returns the input SE with augmented `rowData()`; a package-wide grep for `metadata(se)` writes shows only `imputation_map` is stored/read and no model or formula record is written to `metadata(se)` anywhere in `R/`, so RE4.4 is not met. A grep for assumption/distribution terms (`assumption`, `normality`, `Gaussian`, `distributional`, `homosced`, etc.) across README, vignette and R sources found only the vignette line 58 mention of "empirical-Bayes moderation"; RE1.4 is not met. The verdict ✗ stands. The session ran both searches and opened every cited file, so the rule about unopened evidence does not apply.

- [formula parameter and default](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L34-L38)
- [return: rowData only, no model record](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L165-L181)
- [only "empirical-Bayes moderation" mention](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L58-L60)

## 2. DEA-STD-OUTPUT: coefficients, uncertainty, observations

The output block built in `.tl_run_contrasts()` contains `log2FC`, `CI.L`, `CI.R`, `p.val`, `p.adj` (report criterion names RE4.2 and RE4.3 are met). A package-wide grep for `nobs`, `n_obs`, `number of observations` returned nothing, so RE4.5 is not met and the ✗ verdict stands. One imprecision: the report's reason and man-page citation name the coefficient column `diff` while the code writes `log2FC` (the man page itself lists `diff`, which is a documentation defect of the tool, not of the report's verdict, which only relies on presence of coefficients).

- [output block columns](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L128-L134)
- [documented stored statistics](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)

## 3. DEA-UNB-MULTIPLE: multiple testing and imputation influence

`.tl_run_contrasts()` recomputes BH-adjusted p-values after excluding features imputed as `ldv` in both groups of a contrast (`keep <- !(m1 == "ldv" & m2 == "ldv")`, then `stats::p.adjust(..., method = "BH")` on kept rows only). This is documented in README line 36, in the man-page details (L71-75), and in the roxygen block of `Step2_DE_limma.R` (L10-14). Multiple testing is controlled and the influence of imputed values on the FDR is documented and accounted for, so the ✓ verdict stands.

- [BH recomputation after LDV/LDV exclusion](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L124)
- [README documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L36)
- [man-page details](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L71-L75)

## 4. DEA-PRV-INPUT: links from result to model, contrast, input

Contrasts are encoded in the output column names (`paste0(colnames(block), "_", comp_name)`) and the results are merged into the `rowData()` of the same SE whose assay carries the (imputed) input values, so the contrast and input-value links hold. No model record exists in the output (see 1), so the model link fails and the ✗ verdict stands.

- [contrast in column names](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L133)
- [merge into the input SE's rowData](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L165-L181)

## 5. DEA-STD-TEST: exact/simulated relationships and parameter recovery

I read the cited test files and scanned all 14 test files (58 `test_that` blocks). The limma tests check structure (new numeric columns, contrast-name heuristics, p.adj in [0,1]), clean errors (missing/one-level block variable), and the LDV/LDV FDR property (an LDV/LDV feature's adjusted p-value is NA or >= 0.05). The LDV/LDV test uses a synthetic matrix with a "true signal" label, but asserts no coefficient values, so it is not parameter recovery. No test simulates data with a known relationship and checks recovered coefficients. The ✗ verdict stands.

- [structural tests on extdata](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L1-L117)
- [LDV/LDV FDR test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L158-L216)
- [block_var error tests](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L100-L145)

## 6. DEA-UNC-REPORT: calibration and documentation of uncertainty

The output block carries `CI.L`/`CI.R` (from `topTable(..., confint = TRUE)`) but no standard-error or degrees-of-freedom column, and the man page lists the stored statistics without any calibration note (e.g. that the intervals derive from limma's moderated t-statistic). The ✗ verdict stands.

- [CI columns, no SE/df](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L128-L134)
- [man-page value listing without calibration note](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)

## 7. Feature: differential-expression testing

`test_limma_customized()` exists at the cited lines (L138-181), validates inputs, builds the design, fits limma and merges per-contrast statistics into `rowData(se)`; `run_proteomics_pipeline()` forwards to it (`R/Step6_Wrapper_Workflow.R` L307). The cited man-page description (L62-69) documents the function. Confirmed.

- [test_limma_customized()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L181)
- [man-page description](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L62-L69)

## 8. Feature: moderated t-test (limma or equivalent)

`.tl_run_contrasts()` at the cited lines applies `limma::eBayes(limma::contrasts.fit(fit0, cm))` and pulls `topTable` statistics, i.e. a moderated t-test whose residual variance is moderated across features — exactly the part-list row's scope. The vignette (L58-60) documents limma as "used for linear modelling and empirical-Bayes moderation". Confirmed.

- [.tl_run_contrasts()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L144)
- [vignette documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L58-L60)

## 9. Feature: linear or mixed-effects models

`.tl_fit_limma()` at the cited lines uses `limma::lmFit` (linear model), with `limma::duplicateCorrelation()` and a `block`/`correlation` term when `block_effect = TRUE`. `duplicateCorrelation` is a correlation-aware linear model rather than a full mixed-effects model, but the row's scope ("linear or mixed-effects") is covered by the linear part, and the report's implementation note states this correctly. The vignette (L56-60) documents the modelling. Confirmed.

- [.tl_fit_limma()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L95)
- [vignette documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L56-L60)

## 10. New feature: imputation-aware multiple-testing correction

The implementation exists at the cited lines: after excluding features imputed as LDV in both groups of the contrast, `stats::p.adjust(..., method = "BH")` is recomputed and only kept rows receive an adjusted value (`adj[keep]`; excluded features get `NA`). README line 36 and the man page document it. The label is neutral and descriptive. Compared with the part-list feature rows: "differential-expression testing" covers testing conditions in general, and the LDV/LDV FDR adjustment is a distinct correction mechanism not covered by any row, so it is not a duplicate. Confirmed as a new feature.

- [.tl_run_contrasts() BH recomputation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L124)
- [README documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L36)

## 11. Report defect: README block_effect wording

Re-verified: README line 43 says `block_effect = TRUE` "uses `limma::duplicateCorrelation()` with `colData(se)$block`", while `.tl_fit_limma()` reads the `block_var` parameter (default `"donor_id"`, L84-94) and a grep shows no `colData(se)$block` read anywhere in `R/`. NEWS.md (L11-16) confirms the hardcoded `block` column was replaced by `block_var`. The report's defect entry is accurate.

- [README claim](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L43)
- [code using block_var](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L84-L92)
- [NEWS entry](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NEWS.md#L11-L16)

# Not run

- The exact column set returned by `limma::topTable(..., confint = TRUE)` was not executed; the absence of SE/df in the tool's output was verified only from the block `.tl_run_contrasts()` builds.
- No R code was installed or executed in this adversary review; every verdict and feature check rests on read-only inspection of the pinned commit.
- The review session's grep output payloads were not re-inspected line by line; the greps themselves were confirmed present in the session with the quoted commands, and I reproduced equivalent searches independently.