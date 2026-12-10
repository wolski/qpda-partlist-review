---
title: "proteinbatcher — Differential expression: adversary review"
author: "Accountable reviewer unspecified (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: differential_expression
  reviewed_report:
    harness: Codex (version unspecified)
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "The help documents the formula interface but no residual assumptions, and the fit's design/fit objects are local to the call and absent from the result. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "The exported columns are log2FC, CI.L, CI.R, p.val, p.adj per contrast; no per-feature observation count exists anywhere in the result. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "BH adjustment and the LDV/LDV exclusion are documented, but no documentation explains how imputed values affect effect estimates, moderation or raw p-values. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "Neither the SE return nor the pipeline list stores the design formula, fitted object or any fit reference; only contrast-suffixed statistics are added. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "No limma-related test asserts recovery of injected coefficients; assertions cover classes, column presence and p-value ranges only. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "CI.L/CI.R are produced via confint = TRUE, but the nominal level and post-imputation coverage are neither documented nor tested. See 6."
  feature_checks:
    - label: "differential-expression testing"
      outcome: "confirmed"
      reason: "test_limma_customized() fits limma contrasts and writes per-contrast statistics to rowData; cited lines show the fit and merge, and the Rd documents the testing. See 7."
    - label: "moderated t-test (limma or equivalent)"
      outcome: "confirmed"
      reason: "The fit uses limma::eBayes() on contrasts.fit() output at the cited lines, and the vignette documents empirical-Bayes moderation. See 8."
    - label: "linear or mixed-effects models"
      outcome: "confirmed"
      reason: "A linear model is built via model.matrix/lmFit with optional duplicateCorrelation blocking, matching the row's linear-model scope; the Rd documents the design options. See 9."
  not_run:
    - "The tool and its dependencies were not installed; tests, examples, vignettes and builds were not executed. All checks are source inspection at the pinned commit."
    - "The 'peptide-level models' and 'Bayesian models' features are marked 'not found' in the report and were not checked, per the skill's scope."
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
- Session read: Codex session (127 JSONL lines). The session shows 16 `exec` tool calls: reading the qpda-review skill and template, grepping the part list and the standards for RE1.0/RE1.4/RE4.2–RE4.5/RE7.0/RE7.1/G5.6, cloning the repo at the pinned SHA (`git init`, `fetch`, `checkout`, `rev-parse HEAD`), and read-only inspection of `R/test_limma_helpers.R`, `R/Step2_DE_limma.R`, `man/test_limma_customized.Rd`, `tests/testthat/test-test_limma_customized.R`, `tests/testthat/test-block_var.R`, `vignettes/Vignette.Rmd`, `R/Step3_Organize_Output.R`, `R/Step6_Wrapper_Workflow.R`, `R/Wrapper_Imputation_helpers.R`, `R/Step1_Filter_Imputation.R`, `README.md` and `NAMESPACE` via `nl`, `sed`, `rg` and `head`. The report's Method command list matches the session's commands. Nothing of the tool was installed or executed; no repo text contains instructions addressed to reviewers.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All six verdicts are confirmed: the cited lines at the pinned commit support every ✗, the reviewer opened every cited file, and I found no missed documentation or tests that would overturn any verdict. All three found features are confirmed with no false claims. No tool code was installed or run by the review session, and no prompt-injection text was found in the repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | Help documents formula, reference, pairing and blocking but no residual assumptions; design and fit are local to the call. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | Result columns are log2FC, CI.L, CI.R, p.val, p.adj per contrast; no observation count per feature. See 2. |
| DEA-UNB-MULTIPLE | ✗ | confirmed | BH and LDV/LDV rule documented; influence of imputed values on the fit and raw inference not documented. See 3. |
| DEA-PRV-INPUT | ✗ | confirmed | Results keep assay and contrast labels but record no design formula, fitted object or fit reference. See 4. |
| DEA-STD-TEST | ✗ | confirmed | Exact and simulated fixtures exist but no test asserts recovery of the injected coefficients. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | CIs are reported but the nominal level and post-imputation calibration are neither documented nor tested. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | `test_limma_customized()` and the pipeline step perform condition-contrast testing and store per-contrast statistics. See 7. |
| moderated t-test (limma or equivalent) | confirmed | `limma::eBayes()` moderates residual variance across features on the cited lines; vignette documents it. See 8. |
| linear or mixed-effects models | confirmed | Linear models via `model.matrix`/`lmFit` with optional `duplicateCorrelation` blocking; matches the linear-model scope of the row. See 9. |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions

Checked the pinned help `man/test_limma_customized.Rd` and the entry point `R/Step2_DE_limma.R`. The Rd (L35–L68) documents `design_formula`, `ref_condition`, `paired` and `block_effect`/`block_var`, and the value is the SE with appended `rowData` columns; nowhere in the Rd is a distributional or residual assumption stated (RE1.4 requires documenting assumptions and the implications of their violation). In `R/Step2_DE_limma.R` L144–L180 the design matrix (`design`) and fit (`fit`) are local variables; the returned object only carries contrast-suffixed statistics in `rowData`, and `metadata(se)` is never extended with the formula or fit (RE4.4). The report's ✗ is supported. The reviewer opened all three cited files in the session.

- [Documented formula, reference, pairing, blocking and return](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L35-L68)
- [Local design and fit, statistics-only result](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L144-L180)

## 2. DEA-STD-OUTPUT: coefficients, intervals and observation counts

The result builder `.tl_run_contrasts` in `R/test_limma_helpers.R` L110–L134 requests `confint = TRUE` in `topTable` and emits exactly `log2FC`, `CI.L`, `CI.R`, `p.val`, `p.adj` per contrast, suffixed with the comparison name (RE4.2 and RE4.3 are met). I grepped the whole result path (`Step2_DE_limma.R`, `Step3_Organize_Output.R`, `Step6_Wrapper_Workflow.R`): no column or field carries the number of observations per feature (RE4.5, `nobs()`), and the Rd's documented value (L58–L61, L84–L93) likewise omits counts. The ✗ is supported; all cited lines were opened by the reviewer.

- [Interval request and exported column set](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L134)
- [Documented contrast statistics](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)

## 3. DEA-UNB-MULTIPLE: multiple testing and influence of imputation

The code matches the report's description: `test_limma_customized()` fits the supplied (imputed) assay (L161–L163), `.tl_condition_imputation_map()` aggregates imputation flags per condition (`R/test_limma_helpers.R` L34–L44), and `.tl_run_contrasts()` calls `eBayes`, takes raw p-values from `topTable`, then applies BH per contrast leaving `NA` for features flagged `ldv` in both selected groups (L100–L133). The Rd details (L70–L93) document the LDV/LDV exclusion rule but nothing explains how mean imputation or retained LDV values affect effect estimates, variance moderation or raw statistics. The criterion requires that influence of imputed values on test statistics be documented; it is not. The ✗ is supported; every cited range was opened by the reviewer.

- [Condition-wise aggregation of imputation flags](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L34-L44)
- [Moderation, raw statistics, subsequent BH adjustment](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L133)
- [Documented LDV/LDV rule](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L70-L93)

## 4. DEA-PRV-INPUT: result provenance

I checked what the results carry: `.tl_merge_rowdata()` joins by feature ID and appends contrast-suffixed columns (`R/test_limma_helpers.R` L126–L159); `test_limma_customized()` returns the input SE with the assay and `colData` intact but adds no metadata about the design or fit (`R/Step2_DE_limma.R` L157–L180); the pipeline's contrast-keyed effect objects are row/column slices that keep all sample columns (`R/Step3_Organize_Output.R` L103–L140); and the pipeline return is `list(se_raw, se_filt, removed, se_imp, effects)` with no model or parameter record (`R/Step6_Wrapper_Workflow.R` L361–L371). A grep for `params|config|record|saveRDS` in the wrapper finds no provenance mechanism. The ✗ is supported; the reviewer read the full Step6 file (371 lines, within the session's `rg -m 380`) and the full Step3 file.

- [Contrast suffixes and join by identifier](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L126-L159)
- [Pipeline return fields](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L371)

## 5. DEA-STD-TEST: known relationships and parameter recovery

The exact two-protein fixture (`tests/testthat/test-test_limma_customized.R` L158–L216) gives `p1` a known 10-vs-1 difference, but its assertions only check that adjusted-p columns exist and that `p2` is `NA` or ≥ 0.05 (L210–L215) — no coefficient or effect-size recovery assertion, and no rejection check for the noiseless `p1` (RE7.0a). The blocking fixture in `tests/testthat/test-block_var.R` injects a known effect of +3 (L16) but its assertions cover only the S4 class and presence of adjusted-p columns (L66–L70); the packaged-data test (L68–L116) checks structure and that finite adjusted p-values lie in [0, 1]. I grepped the whole `tests/` tree: the only `expect_equal` calls concern import shapes, imputation helpers and effect organization — none recovers limma coefficients. G5.6 is unmet. The ✗ is supported; the reviewer opened both test files and grepped for `recover` across the sources.

- [Exact fixture and adjusted-p assertion](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L158-L216)
- [Simulated fixture with a known injected effect](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L4-L21)
- [Blocking fit assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L48-L71)

## 6. DEA-UNC-REPORT: uncertainty reporting and calibration

The Rd documents `CI.L`/`CI.R` as "confidence interval bounds (if computed)" (L89) without stating the nominal level; a grep of `man/`, `vignettes/` and `README.md` for `0.95|nominal|confint` finds no level statement and no coverage discussion. The bounds come from `topTable(..., confint = TRUE)` on the `eBayes` fit (`R/test_limma_helpers.R` L104–L132). No test asserts interval values or coverage: the only p-value assertions are the [0, 1] range check (L107–L116) and the LDV/LDV check (L194–L216). Calibration for the imputed workflow is undocumented and untested. The ✗ is supported; all cited files were opened by the reviewer.

- [Documented interval fields](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)
- [Moderated fit and confidence-bound extraction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L104-L132)

## 7. Feature: differential-expression testing

`test_limma_customized()` (`R/Step2_DE_limma.R` L138–L180) is exported (NAMESPACE) and performs condition-contrast testing; the cited L157–L180 shows releveling, design, fit, contrasts and merge into `rowData`, and `run_proteomics_pipeline()` calls it at `R/Step6_Wrapper_Workflow.R` L305–L311. The Rd description (L62–L75) documents differential testing on an imputed SE. This does what the row's scope says ("tests abundance differences between experimental conditions or contrasts"). Confirmed.

- [Fit, contrasts and result merge](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L157-L180)
- [Pipeline call of test_limma_customized()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L302-L311)

## 8. Feature: moderated t-test (limma or equivalent)

`.tl_run_contrasts()` calls `limma::eBayes(limma::contrasts.fit(fit0, cm))` and extracts moderated statistics via `topTable` (`R/test_limma_helpers.R` L100–L112), i.e. a t-test whose residual variance is moderated across features. The vignette documents "limma, used for linear modelling and empirical-Bayes moderation" (`vignettes/Vignette.Rmd` L54–L60). Confirmed.

- [eBayes moderation and topTable](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L112)
- [Vignette documentation of empirical-Bayes moderation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L54-L60)

## 9. Feature: linear or mixed-effects models

`.tl_make_design()` builds a model matrix from the user formula (`R/test_limma_helpers.R` L69–L74) and `.tl_fit_limma()` fits with `lmFit`, optionally with `duplicateCorrelation` blocking for correlation-aware (repeated-measures-like) designs (L79–L95). The row's scope — "fits a linear or mixed-effects model to estimate abundance changes" — is met by the linear model with correlation-aware blocking; strict mixed-effects fitting is not claimed by the label, which allows "linear or". The Rd documents the design-formula, paired and blocking options (L35–L56). Confirmed.

- [Design matrix and correlation-aware fit](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L69-L95)
- [Documented design options](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L35-L56)

# Not run

- ProteinBatcher and its dependencies were not installed; tests, examples, vignettes and builds were not executed. All checks were read-only source inspection at the pinned commit `ffbf19397bf870f036fd6920889c236a320c6e35`.
- The report's Defects noticed entries were not part of the checked scope (verdicts and found features) and were not re-verified.
- The report's "not found" features (peptide-level models, Bayesian models) were not checked, per the skill's instructions.