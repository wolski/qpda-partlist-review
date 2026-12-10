---
title: "proteinbatcher — Missing values: adversary review"
author: "Unspecified accountable reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: missing_values
  reviewed_report:
    harness: "Codex CLI (version unspecified)"
    model: "GPT-6"
  harness: "pi 1.8.0"
  model: "Qwen/Qwen4-35B-A3B-FP8"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "MIS-STD-CHECKS"
      outcome: "confirmed"
      reason: "The validator accepts Inf-valued numeric assays and the LDV reference has no finite-observation guard. See 1."
    - criterion: "MIS-STD-OPTIONS"
      outcome: "confirmed"
      reason: "No entry point offers an error or warn-and-ignore policy for missing assay intensities; imputation is unconditional. See 2."
    - criterion: "MIS-UNB-LABELS"
      outcome: "confirmed"
      reason: "Condition labels drive imputation and the per-condition flag aggregation excludes LDV/LDV proteins from BH adjustment in each contrast. See 3."
    - criterion: "MIS-PRV-MARK"
      outcome: "confirmed"
      reason: "imputation_map marks every assay cell and rowData$imputed flags proteins; cited ranges show exactly this. See 4."
    - criterion: "MIS-STD-TEST"
      outcome: "confirmed"
      reason: "No test asserts a known imputed mean or LDV value; assertions cover only NA absence, map contents and bounds. See 5."
  feature_checks:
    - label: "matrix imputation"
      outcome: "confirmed"
      reason: "impute_se() fills missing matrix entries in two documented steps. See 6."
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      outcome: "confirmed"
      reason: "Remaining NAs get rnorm draws around a low-intensity reference, per code and docs. See 7."
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      outcome: "confirmed"
      reason: "The per-protein missing fraction switches between mean and LDV imputation, as the vignette describes. See 8."
    - label: "within-condition mean imputation"
      outcome: "duplicate"
      reason: "Covered by the existing 'matrix imputation' row (fills missing entries in a quantification matrix); within-condition mean is one such method. See 9."
  not_run:
    - "Runtime behaviour (Inf inputs, all-NA condition LDV reference, reproducibility) was not executed; all checks are source-only, as the skill requires."
    - "The harness version and accountable reviewer of the reviewed report were unavailable in the supplied metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: missing_values
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35` (verified with `git rev-parse HEAD`).
- Session read: the session (Codex format, 108 lines) shows the reviewer cloned the repo, read the part list and standards, and read only: `man/impute_se.Rd`, `R/Step1_Filter_Imputation.R`, `R/Wrapper_Imputation_helpers.R`, `tests/testthat/test-impute_se.R`, `tests/testthat/test-wrapper_imputation_helpers.R`, `tests/testthat/test-test_limma_customized.R`, `R/test_limma_helpers.R`, `R/Step2_DE_limma.R`, `R/Step6_Wrapper_Workflow.R`, `man/run_proteomics_pipeline.Rd`, `vignettes/Vignette.Rmd`, `DESCRIPTION`, plus repo-wide `rg` searches. No installation or execution of the tool appears; every file the report cites was opened by the reviewer. The command list in the report's Method section matches the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from input/prompt_check.txt).

# Headline

All five verdict checks are confirmed and all three found features are confirmed; no verdict or feature claim is refuted. The one new feature, "within-condition mean imputation", is a duplicate of the existing "matrix imputation" row. The reviewed session read every file it cited and never executed the tool.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✗ | confirmed | The cited validator accepts infinities and the per-condition LDV reference has no finite-observation guard; nothing else in the imputation path screens undefined values. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | Neither `impute_se()` nor `run_proteomics_pipeline()` offers an error or warn-and-ignore option for missing intensities. See 2. |
| MIS-UNB-LABELS | ✓ | confirmed | Condition labels drive both imputation stages and the flags reach the contrast-level BH adjustment. See 3. |
| MIS-PRV-MARK | ✓ | confirmed | `metadata(se)$imputation_map` marks every cell and `rowData(se)$imputed` flags proteins; the NA-condition edge case is disclosed in the report. See 4. |
| MIS-STD-TEST | ✗ | confirmed | No test compares an imputed matrix against known mean or LDV values anywhere in the test suite. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | `impute_se()` fills missing entries of the assay matrix, documented in `impute_se.Rd` and `run_proteomics_pipeline.Rd`. See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | Step 2 replaces remaining NAs with normal draws centred on the (global or per-condition) minimum intensity. See 7. |
| missingness-mechanism-specific imputation, chosen per value or per protein | confirmed | The per-protein missing fraction selects mean vs LDV imputation per protein, matching the vignette's description. See 8. |
| within-condition mean imputation (new feature) | duplicate | Subsumed by the existing "matrix imputation" row, whose scope is filling missing entries in a quantification matrix. See 9. |

# Details

## 1. MIS-STD-CHECKS: undefined values and the LDV reference

`.impute_validate_inputs()` checks that the assay is numeric but never screens `Inf`/`-Inf`; `is.numeric` accepts them. A repo-wide search for `is.finite` finds only the SD-fallback helper's own guard (lines 78-82), not any input or assay screening. `.impute_ldv_mu()` computes per-condition references with `min(X1[, idx], na.rm = TRUE)`; for a protein whose observations in a condition are all missing this yields a non-finite reference with no guard, and `.impute_ldv_fill()` draws from it directly. The report's ✗ rests on the documented code path, not on its own probes, and the cited ranges (validator L4-L17, summaries L38-L83, LDV use L89-L102) say what the report claims. Confirmed.

- [Validator](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L4-L17)
- [LDV means without a finite-observation guard](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L62-L70)

## 2. MIS-STD-OPTIONS: no error or warn-and-ignore policy

`impute_se()` (Step1 L249-L267) unconditionally runs the two-step imputation; its only arguments tune the imputation itself (`threshold`, `ldv_source`, `sd_fallback`, `lower_bound`). `run_proteomics_pipeline()` (Step6 L274-L301) adds a missingness filter and forwards `threshold`/`ldv_source`; no `...` reaches `impute_se()` (the code comments say so explicitly). The only warn-and-exclude message in the imputation path concerns missing condition labels (`.impute_exclude_na_condition`, L23-L32), not missing intensities. No option anywhere in the documented entry points chooses error-on-missing or ignore-with-warning for assay NAs, so the criterion's minimal set (G2.14a/b/c) is not met. Confirmed.

- [impute_se signature and flow](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L267)
- [Workflow filter and imputation calls](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L301)

## 3. MIS-UNB-LABELS: group-aware imputation accounted for in the test

`.impute_mean_within_condition()` and `.impute_ldv_mu()` (Wrapper L38-L70) both select observations by `cond`. `test_limma_customized()` (Step2 L157-L168) builds `cond_imp_map` via `.tl_condition_imputation_map()` (test_limma_helpers L34-L45), which aggregates each cell's flag per condition (any `ldv` → `ldv`, else any `mean` → `mean`, else `none`). `.tl_run_contrasts()` (L110-L124) fetches the two contrast conditions' flags, sets `adj.P.Val` to `NA` for proteins flagged `ldv` in both, and computes BH on the retained proteins only. The fit uses the imputed assay directly (Step2 L161-L163) and raw p-values are computed before the exclusion; the report discloses both facts. This satisfies the criterion's "imputed values flagged … in the test". All four cited ranges match. Confirmed.

- [Flag aggregation by condition](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L34-L45)
- [Contrast-level LDV/LDV exclusion from BH](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L124)

## 4. MIS-PRV-MARK: per-cell map and protein flag

`impute_se()` initialises `imp_map` to `"none"` (Step1 L258-L259), the mean step writes `"mean"` (Wrapper L51), the LDV step writes `"ldv"` (L99), and `.impute_write_back()` (L108-L124) stores the map in `metadata(se_out)$imputation_map` and derives `rowData(se_out)$imputed`. For samples dropped for missing condition labels, the map is expanded and those columns stay `"none"`, which the report correctly discloses (such a column can hold `"none"` alongside a still-missing intensity). `run_proteomics_pipeline()` returns the annotated object as `se_imp` (Step6 L364-L370). The documentation (`impute_se.Rd` L49-L50) describes the same mechanism. Confirmed.

- [Map initialisation and write-back](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L254-L267)
- [Write-back and row flag](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L108-L124)

## 5. MIS-STD-TEST: no correctness tests against known values

`test-impute_se.R` L26-L61 builds a fixture with a partially missing protein and all-missing protein-by-condition groups, but the only assertions are `!anyNA(X1)`, that `imputation_map` exists with allowed labels, and that `rowData` has an `imputed` column; `X2` from the second call is extracted and never compared. The helper tests (test-wrapper L360-L389) check the SD fallback value and the LDV lower-bound inequality and `ldv` flag, but no imputed assay value is ever compared to an expected mean or LDV-derived number. I also searched all test files mentioning `impute`: the remaining hits only assert the presence of the `imputed` column downstream. No correctness test against known values exists, so G5.4 is unmet. Confirmed.

- [Imputation fixture and assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L26-L61)
- [Fallback and lower-bound tests](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L360-L389)

## 6. Feature: matrix imputation

`impute_se()` exists at Step1 L249-L267 and replaces every remaining NA in the assay matrix; `man/impute_se.Rd` L34-L47 describes the two-step strategy, and `man/run_proteomics_pipeline.Rd` L45-L53 documents the workflow's filter threshold and imputation switch. The cited evidence and documentation links show what the label claims. Confirmed.

- [impute_se implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L249-L267)
- [Documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L47)

## 7. Feature: left-censored imputation

`.impute_ldv_mu()` (Wrapper L62-L70) computes the LDV reference as the global or per-condition minimum intensity, and `.impute_ldv_fill()` (L89-L103) fills remaining NAs with `rnorm(1, mean = LDV, sd = sd_protein)`, optionally clipped by `lower_bound`. `impute_se.Rd` L34-L47 documents exactly this second step. The implementation does what the label says. Confirmed.

- [LDV means and fill](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L62-L103)

## 8. Feature: missingness-mechanism-specific imputation

`.impute_mean_within_condition()` (Wrapper L38-L56) computes the per-protein missing fraction per condition (`prop_na <- rowMeans(is.na(sub))`) and imputes with the within-condition mean only when `prop_na < threshold`; proteins at or above the threshold fall through to LDV draws. That is a per-protein choice of imputation method driven by an inferred missingness proxy, and `vignettes/Vignette.Rmd` L339-L343 describes the same choice in words ("only partially missing … mean" vs "essentially absent … left-censored"). The cited evidence range contains the selection logic (line 44), so the label is supported. Confirmed.

- [Per-protein missingness switch](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L56)
- [Vignette description](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L339-L343)

## 9. New feature: within-condition mean imputation

The implementation exists (Wrapper L38-L56) and the label is neutral, but the part list already has a "matrix imputation" row whose scope is "Fills missing entries in a quantification matrix". Within-condition mean imputation is one way of filling missing matrix entries, so the proposal is covered by that row; the report also already checks "matrix imputation" as found on the same implementation. Duplicate of the "matrix imputation" row.

- [Mean-imputation step](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L38-L56)

# Not run

- Runtime behaviour (Inf inputs to the validator, an all-missing condition under `ldv_source = "per-condition"`, seeded reproducibility) was not executed; the skill permits only read-only inspection, so those claims were assessed from source only.
- The harness version and the accountable reviewer of the reviewed report were not available in the supplied metadata and could not be checked.