---
title: "proteinbatcher — Differential expression: adversary review"
author: "qpda automated adversary reviewer (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: "Codex version unavailable"
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "DEA-STD-SPEC"
      outcome: "confirmed"
      reason: "The formula interface is documented, but the fitted specification and its assumptions are absent from the results. See 1."
    - criterion: "DEA-STD-OUTPUT"
      outcome: "confirmed"
      reason: "The results include effects and confidence bounds but omit per-feature observation counts. See 2."
    - criterion: "DEA-UNB-MULTIPLE"
      outcome: "disputed"
      reason: "The code and docs support the adjustment, but the cited test does not verify recomputation over retained features. See 3."
    - criterion: "DEA-PRV-INPUT"
      outcome: "confirmed"
      reason: "The output retains contrast names and input assays but omits the fitted model specification. See 4."
    - criterion: "DEA-STD-TEST"
      outcome: "disputed"
      reason: "The reviewer never opened the cited blocking-test assertions, although source inspection supports the absence of parameter recovery. See 5."
    - criterion: "DEA-UNC-REPORT"
      outcome: "confirmed"
      reason: "Confidence bounds are documented and returned, while package evidence for calibration and degrees of freedom is absent. See 6."
  feature_checks:
    - label: "differential-expression testing"
      outcome: "confirmed"
      reason: "Both exported entry points route to the documented limma contrast testing. See 7."
    - label: "moderated t-test (limma or equivalent)"
      outcome: "confirmed"
      reason: "The contrast fit goes through limma empirical-Bayes moderation before extraction. See 8."
    - label: "linear or mixed-effects models"
      outcome: "confirmed"
      reason: "The implementation fits linear models with optional correlation-aware blocking. See 9."
    - label: "imputation-aware FDR recomputation"
      outcome: "confirmed"
      reason: "The helper and README show the documented LDV/LDV exclusion before BH. See 10."
    - label: "full-effect contrasts from interaction models"
      outcome: "false claim"
      reason: "The implementation fits the combined contrast, but the cited vignette documents the plotted sum only. See 11."
  not_run:
    - "Package execution, test pass/fail status and empirical calibration were not checked under the skill’s source-only rules. Limma’s internals were outside the pinned component."
    - "The exact Codex harness version and model variant were not exposed to this session."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteinbatcher
> Part: differential_expression
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Session read: The pi log shows the skill, part list, report template, and regression and general standards reads (lines 6–19). It records the pinned checkout and directory listings (20–23, 29–31), and full reads of `README.md`, `R/Step2_DE_limma.R`, `R/test_limma_helpers.R`, `R/Step6_Wrapper_Workflow.R`, `R/Step3_Organize_Output.R`, `vignettes/Vignette.Rmd`, `tests/testthat/test-test_limma_customized.R` and `tests/testthat/test-run_proteomics_pipeline.R` (24–41). The shell inspected excerpts or matches in those files and in `R/Step1_Filter_Imputation.R`, `R/Wrapper_Imputation_helpers.R`, `R/Step4_Volcano.R`, `R/Step5_Deregulogram.R`, `man/test_limma_customized.Rd`, `tests/testthat/test-block_var.R` and `tests/testthat/test-.pp_organize_effects.R` using `grep`, `nl`, `sed`, `head` and `wc` (34–69). The workflow help file was listed and counted. The reviewer also queried the environment, pi version and skill repository, wrote and edited the report, and attempted Python and Ruby YAML checks plus a Node availability probe (57–78). The final Ruby check passed. The claimed checkout and inspection commands are accounted for, but the log shows only partial inspection of the blocking tests.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Four verdicts are confirmed and two are disputed. One feature claim fails on its cited documentation, and four features are confirmed. The session shows no package installation or execution, and the inspected source showed no instructions addressed to the reviewing agent.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | The formula interface is documented, but the fitted specification and its assumptions are absent from the results. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | The results include effects and confidence bounds but omit per-feature observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✓ | disputed | The code and docs support the adjustment, but the cited test does not verify recomputation over retained features. See 3. |
| DEA-PRV-INPUT | ✗ | confirmed | The output retains contrast names and input assays but omits the fitted model specification. See 4. |
| DEA-STD-TEST | ✗ | disputed | The reviewer never opened the cited blocking-test assertions, although source inspection supports the absence of parameter recovery. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | Confidence bounds are documented and returned, while package evidence for calibration and degrees of freedom is absent. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | Both exported entry points route to the documented limma contrast testing. See 7. |
| moderated t-test (limma or equivalent) | confirmed | The contrast fit goes through limma empirical-Bayes moderation before extraction. See 8. |
| linear or mixed-effects models | confirmed | The implementation fits linear models with optional correlation-aware blocking. See 9. |
| imputation-aware FDR recomputation | confirmed | The helper and README show the documented LDV/LDV exclusion before BH. See 10. |
| full-effect contrasts from interaction models | false claim | The implementation fits the combined contrast, but the cited vignette documents the plotted sum only. See 11. |

# Details

## 1. DEA-STD-SPEC: Formula and assumptions

The help page documents the formula, reference level and blocking parameters. The helper builds the design matrix, and the entry point returns the input experiment with result columns. The formula, reference and blocking settings are local to the fit. The documented parameter requirements leave the model assumptions and implications of violating them unspecified. Session lines 28, 38, 51, 53 and 69 expose the cited code, metadata writes and help text.

- [Formula and design options](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L35-L56)
- [Design matrix](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L66-L74)
- [Fit and return](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L181)
- [Imputation metadata](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L120)
- [Import metadata](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L558-L559)

## 2. DEA-STD-OUTPUT: Per-feature results

The statistic block emits the coefficient, interval bounds and raw and adjusted p-values. The workflow returns experiments and organized effects without explicit per-feature observation counts. The intervals satisfy the criterion’s uncertainty alternative. Missing standard errors are therefore immaterial to the verdict. The session exposes the cited helper, documentation and workflow return.

- [Contrast statistics](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L134)
- [Documented columns](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)
- [Workflow return](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L370)

## 3. DEA-UNB-MULTIPLE: What the LDV test asserts

The helper requests unadjusted p-values, sets aside the LDV/LDV rows for the selected groups and applies BH to the remaining values. The help page explains the rationale. The reviewer opened the implementation, documentation and test. The test accepts either NA or an adjusted p-value of at least 0.05 for p2 and never checks the adjusted p-value for p1. It can pass with p2 retained in the adjustment, so the report’s claim that the recomputation is tested exceeds the evidence. The implementation and documentation still support the criterion itself.

- [Adjustment implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L124)
- [Documented rationale](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L70-L75)
- [Test assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L209-L215)

## 4. DEA-PRV-INPUT: Model provenance

The contrast suffix identifies the tested expression, and the direct result preserves the assay that was fitted. The workflow also returns the imputed experiment with the effects. The model settings are supplied to the fit and dropped from the outputs. The session shows the reviewer opened the relevant helper, fitting entry point and workflow code.

- [Contrast suffixes](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L126-L133)
- [Fit and result](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L157-L180)
- [Workflow return](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L370)

## 5. DEA-STD-TEST: Extent of test inspection

The reviewer cited lines 48–171 of test-block_var.R. The session shows a list of test names and a preview ending at line 59, before the successful-run assertions and the later error assertions. The source supports the report’s characterization of those tests, but the session never displays the cited assertions. The reviewer did open the direct DE and pipeline tests. The exact fixture checks only LDV/LDV nonsignificance or NA. The blocking fixtures use random values for smoke checks, and inspection of the test suite found no assertion recovering a known DE coefficient.

- [Blocking smoke and error assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L48-L171)
- [Exact fixture and assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L158-L215)
- [Pipeline checks](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L55-L78)

## 6. DEA-UNC-REPORT: Uncertainty reporting

The opened helper passes confint = TRUE to topTable and returns both bounds. The opened help page names those bounds, and the vignette identifies limma as the modelling engine. The package documentation and tests supply no interval coverage check or account of the degrees of freedom. This finding concerns the wrapper’s documentation and evidence. Limma’s own calibration was outside the pinned component.

- [Interval computation and output](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L133)
- [Documented bounds](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)
- [Modelling delegation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L45-L46)

## 7. differential-expression testing: Public testing entry points

The function constructs the design, fits the input assay and stores the contrast statistics. The help page describes this path, and the workflow calls the same function with the imputed experiment.

- [Exports](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L8-L9)
- [Direct entry point](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L181)
- [Workflow call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L302-L311)
- [Help page](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L62-L93)

## 8. moderated t-test (limma or equivalent): Empirical-Bayes moderation

The helper applies eBayes to contrasts.fit before calling topTable for each contrast. The vignette explicitly documents the delegation to limma for empirical-Bayes moderation.

- [Moderation and extraction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L112)
- [Vignette](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L56-L60)

## 9. linear or mixed-effects models: Linear fitting and blocking

The ordinary path uses lmFit with the design matrix. The blocking path estimates a consensus correlation with duplicateCorrelation and supplies it and the named block column to lmFit. The cited help text describes the same option and donor_id default.

- [Fitting helper](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L95)
- [Blocking documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L77-L82)

## 10. imputation-aware FDR recomputation: Imputation-aware adjustment

The code initializes adjusted p-values to NA and calls BH on the retained rows. The README describes the rule. The neutral label identifies an adjustment procedure outside the scope of the five existing differential-expression feature rows.

- [Adjustment implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L124)
- [README description](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L33-L36)

## 11. full-effect contrasts from interaction models: Documentation for the combined contrast

The neutral label concerns the automatic testing of a combined main-plus-interaction contrast. The helper creates it and the entry point tests and stores it. The cited vignette passage explains the axes of the deregulogram, whose implementation computes the sum from the individual fold changes. It does not describe the additional fitted contrast or its statistics. The report’s implementation claim is accurate, but its documentation link fails to establish the testing feature as submitted. The part list has no specific row for automatic construction and testing of a combined interaction contrast.

- [Combined contrast expression](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L165-L170)
- [Additional fitted contrast](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L171-L178)
- [Cited plot description](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L409-L412)
- [Plot calculation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step5_Deregulogram.R#L148-L156)

# Not run

- Package execution, test pass/fail status and empirical calibration were not checked under the skill’s source-only rules. Limma’s internals were outside the pinned component.
- The exact Codex harness version and model variant were not exposed to this session.
