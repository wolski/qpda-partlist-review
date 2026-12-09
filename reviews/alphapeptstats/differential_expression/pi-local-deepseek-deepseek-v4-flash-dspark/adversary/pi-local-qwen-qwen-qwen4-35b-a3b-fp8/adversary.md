---
title: "alphapeptstats — Differential expression: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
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
      reason: "The wald formula is built internally and discarded; the t-test methods take group parameters, not a formula. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "The default t-test returns only index_, pval and log2fc; the GUI t-test output is validated to contain only p-value, log2(fold change) and q-value. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "No multiple-testing correction exists in the default t-test path; imputation records only the method name, with no per-value marking or effect documentation. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "The result is a flat DataFrame of feature IDs and statistics with no link to model, contrast or input values; one supplementary citation is range-off but the claim holds. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "Only fixed-output and error-handling/smoke tests exist; no parameter-recovery or wald-model tests were found. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "Reported output is p-values, q-values (some methods) and log2fc; no standard errors, degrees of freedom or confidence intervals for the t-test methods. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "DifferentialExpressionAnalysis.perform() dispatches ttest/welch-ttest/paired-ttest/wald/sam and is documented. See 7."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: "The wald method fits a diffxpy GLM with a formula and multicova.perform_regression uses sklearn LinearRegression. See 8."
    - label: analysis of variance (ANOVA) with Tukey post-hoc test
      outcome: "confirmed"
      reason: "Anova.perform() runs one-way ANOVA with an optional Tukey post-hoc merge, documented separately in functions.rst; the label is neutral and no existing row covers it. See 9."
  not_run:
    - "The tool's code was never installed or executed, so the exact columns of diffxpy's de.test.wald(...).summary() (including whether it carries a qval column) could not be verified by execution; the report's claim that wald is corrected for multiple testing rests on the in-repository expectation of a 'qval' column (volcano_plot.py L121)."
    - "Whether diffxpy's wald test uses a negative-binomial or normal error distribution could not be confirmed from this repository alone (external dependency), matching the report's own Not run note."
    - "The 'moderated t-test (limma or equivalent)' feature entry has status 'unclear' and is therefore not checked, per the skill."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: differential_expression
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06 (verified with `git rev-parse HEAD`)
- Session read: the session shows the reviewer read the qpda-review skill files, cloned the repository, then read/inspected (with `read`, `grep`, `ls`, `nl -ba`) README.md, `alphastats/statistics/differential_expression_analysis.py`, `statistic_utils.py`, `anova.py`, `tukey_test.py`, `dataset/statistics.py`, `dataset/keys.py`, `dataset/dataset.py`, `tests/test_dataset.py`, `plots/volcano_plot.py`, `plots/plot_utils.py`, `statistics/multicova_analysis.py`, docs (`functions.rst`, `data_preprocessing.md`, `api_reference/statistics.rst`, `api_reference/other.rst`), `tl/differential_expression_analysis.py`, `pl/volcano.py`, `gui/utils/analysis.py`, `gui/utils/result.py`, `multicova/multicova.py`, `tests/tl/test_differential_expression_analysis.py`, `tests/pl/test_volcano.py`, `dataset/preprocessing.py`; plus `git rev-parse`, `env | grep PI_`, `pi --version`, `date`, and writing/editing its own report.md. No tool installation or execution appears in the session.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All six verdicts of the report are confirmed against the code at the pinned commit, and all three checked feature claims (two found features and the proposed ANOVA/Tukey new feature) are confirmed; no false claims were found. The session shows a clean read-only inspection with no execution of the tool, and all cited evidence files were actually opened. One supplementary citation for DEA-PRV-INPUT points at a range of lines that shows a commented-out class rather than the claimed attributes (which exist ten lines earlier), but the claim itself and the primary evidence hold, so the verdict stands.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | The wald formula is built internally and not returned; t-test methods use group parameters, not a formula. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | The default t-test returns only index_, pval, log2fc; no coefficients, SEs, CIs or n per feature. See 2. |
| DEA-UNB-MULTIPLE | ✗ | confirmed | Correction exists for wald/sam/GUI t-test but not the default t-test; imputed values are not flagged or discussed. See 3. |
| DEA-PRV-INPUT | ✗ | confirmed | The result is a flat DataFrame without model/contrast/input linkage. See 4. |
| DEA-STD-TEST | ✗ | confirmed | Only fixed-output and error/smoke tests; no parameter recovery, no wald model test. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | Only p-/q-values and log2fc are reported; no SEs, df or CIs for t-test methods. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | `perform()` dispatches the five methods and is documented. See 7. |
| linear or mixed-effects models | confirmed | diffxpy GLM (`_wald`) and sklearn `LinearRegression` (`perform_regression`) exist. See 8. |
| analysis of variance (ANOVA) with Tukey post-hoc test | confirmed | `Anova.perform()` implements ANOVA with optional Tukey merge; neutral label, not covered by an existing row. See 9. |

# Details

## 1. DEA-STD-SPEC: model specification

At the pinned commit, `_wald()` builds `formula_loc = "~ 1 +" + self.column`, passes it to `diffxpy.api.de.test.wald`, and returns only `test.summary()` as a renamed DataFrame — the formula/model specification is not returned with the results (L127-L137, exactly as cited). The t-test methods receive `group1`/`group2`/`column` parameters and call scipy test functions directly; there is no formula interface. The `_generic_ttest` docstring (L149-L159) documents the log-normal assumption, and `Statistics.diff_expression_analysis` (statistics.py L37) says only that a wald test "will fit a generalized linear model" without distributional detail. The cited ranges match the claimed code. Confirmed.

- [_wald: formula built then discarded](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L127-L137)
- [_generic_ttest docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L149-L159)
- [Statistics.diff_expression_analysis docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L37)

## 2. DEA-STD-OUTPUT: output columns

`_generic_ttest` builds a DataFrame with exactly `Cols.INDEX`, `pval` and `log2fc` (L184-L195, as cited), so the default t-test path has no coefficients, standard errors, confidence intervals or per-feature counts. The GUI t-test output validation requires only `DeaColumns.PVALUE`, `DeaColumns.QVALUE`, `DeaColumns.LOG2FC` (tl/differential_expression_analysis.py L143-L147, as cited). The wald docstring in statistics.py L50-L57 lists `coef_mle`/`coef_sd` (coefficient and its standard deviation) but no confidence interval and no observation counts. The report's own Not run note correctly flags that the wald columns come from the docstring, not from execution. Confirmed.

- [t-test returns only index_, pval, log2fc](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L184-L195)
- [GUI output validation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L143-L147)
- [wald output columns in docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L50-L57)

## 3. DEA-UNB-MULTIPLE: multiple testing and imputed values

The default t-test path contains no multiple-testing correction: `grep` for `multipletests|qval|fdr|FDR` in `statistics/differential_expression_analysis.py` matches only the `sam()` branch (which sets `df["FDR"]`, L123) and the `fdr` threshold parameter. The volcano plot confirms the expectation that only wald yields a `qval` (`pvalue_column = "qval" if self.method == "wald" else "pval"`, L120-L121, as cited). The GUI t-test applies `statsmodels.stats.multitest.multipletests` with `fdr_bh` or `bonferroni` (tl L482-L489, with the method validated at L367-L368). `_imputation` (preprocessing.py L187-L235, cited as L187-L233) fills missing values and records only the method name in `preprocessing_info`; no per-value observed/imputed marking and no documentation of the effect on test statistics was found. Confirmed.

- [t-test pval without correction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L184-L195)
- [volcano uses pval for t-test, qval for wald](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/plots/volcano_plot.py#L120-L121)
- [GUI multipletests fdr_bh/bonferroni](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L482-L489)
- [_imputation records only the method name](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L187-L235)

## 4. DEA-PRV-INPUT: linkage of results

`Statistics.diff_expression_analysis` returns the flat DataFrame from `DifferentialExpressionAnalysis(...).perform()` (statistics.py L59-L70, as cited); no model, contrast or input-value linkage is attached. One supplementary citation is range-off: the report cites plot_utils.py L38-L48 for "plot object stores plotting_data, preprocessing and method", but those attributes are on `PlotlyObject` at L28-L31; L38-L48 shows a commented-out `seaborn_object` class and the `PlotUtils` class. The claim itself is true at the pinned commit and the session shows the reviewer opened the whole file, so this does not overturn the verdict, but the anchor should have been L28-L31. Confirmed with that note.

- [diff_expression_analysis returns the flat DataFrame](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L59-L70)
- [PlotlyObject stores plotting_data, preprocessing, method](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/plots/plot_utils.py#L28-L31)

## 5. DEA-STD-TEST: tests

`tests/tl/test_differential_expression_analysis.py` L294-L317 and L320-L343 assert exact expected p-values, log2fc and q-values on small constructed data (fixed-output correctness tests, as cited). `tests/test_dataset.py` L669-L697 contains only error handling (invalid method, missing column) and a smoke run with sample lists (as cited). A repository-wide search found no parameter-recovery test on simulated model relationships and no wald/regression parameter-recovery test; the only wald-related test, `test_plot_volcano_wald` (test_dataset.py L577-L589), is a smoke run that actually calls `plot_volcano(..., method="ttest")`. Confirmed.

- [fixed-output t-test test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/tl/test_differential_expression_analysis.py#L294-L317)
- [log2-transform correctness test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/tl/test_differential_expression_analysis.py#L320-L343)
- [error-handling and smoke tests](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L669-L697)

## 6. DEA-UNC-REPORT: reported uncertainty

The t-test result contains only `pval` and `log2fc` (statistics/differential_expression_analysis.py L184-L195, as cited); the GUI t-test result columns are p-value, log2(fold change) and q-value (tl L473-L489, as cited). No standard errors, degrees of freedom or confidence intervals are reported for the t-test methods; the wald path's documented `coef_sd` is a coefficient standard deviation, not a CI, and no calibration documentation was found. Confirmed.

- [t-test result columns](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L184-L195)
- [GUI result columns](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L473-L489)

## 7. Feature: differential-expression testing

`DifferentialExpressionAnalysis.perform()` (statistics/differential_expression_analysis.py L203-L224, as cited) dispatches `wald`, `ttest`, `welch-ttest`, `sam` and `paired-ttest`, and `Statistics.diff_expression_analysis` wraps it. The documentation link functions.rst L42-L45 describes `plot_volcano()` performing a t-test, ANOVA or Wald-test. The label matches what the code does. Confirmed.

- [perform() dispatch](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L203-L224)
- [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L42-L45)

## 8. Feature: linear or mixed-effects models

`_wald()` (L127-L137, as cited) fits a generalized linear model via `diffxpy.api.de.test.wald` with a formula — a linear-model-style specification (mixed effects not present, but the row is an "or"). `multicova.perform_regression` (multicova.py L379-L384) uses `sklearn.linear_model.LinearRegression`. functions.rst L68 documents the wald/t-test analysis. The label is satisfied by the wald GLM and the linear regression. Confirmed.

- [_wald GLM](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L127-L137)
- [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L68)

## 9. New feature: ANOVA with Tukey post-hoc test

`Anova.perform()` (anova.py L97-L105, as cited) runs `_perform_anova()` and, when `tukey=True`, merges the Tukey pairwise results (`_create_tukey_df`, L82-L95). It is reachable from `DataSet.anova()`/`Statistics.anova()` (statistics.py L73) and from `VolcanoPlot._anova()` (volcano_plot.py L130-L131, L185-L188). functions.rst L69 lists the ANOVA method as cited. The label is neutral, and no existing row of this part covers it (the part's only prepared row, "Differential-expression testing", is the general two-group testing row; the ANOVA entry has its own documented method). Confirmed.

- [Anova.perform()](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/anova.py#L97-L105)
- [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L69)

# Not run

- The tool's code was never installed or executed, so the exact columns of diffxpy's `de.test.wald(...).summary()` — including whether it actually carries a `qval` column — could not be verified; the report's claim that wald is corrected for multiple testing rests on the in-repository expectation of a `qval` column in volcano_plot.py L121.
- Whether diffxpy's wald test uses a negative-binomial or normal error distribution could not be confirmed from this repository alone (external dependency), matching the report's own Not run note.
- The "moderated t-test (limma or equivalent)" feature entry has status "unclear" in the report and is therefore not checked, per the skill.