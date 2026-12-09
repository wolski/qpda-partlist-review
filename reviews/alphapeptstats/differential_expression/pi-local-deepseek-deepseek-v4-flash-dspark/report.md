---
title: "alphapeptstats — Differential expression: AI-assisted part review"
author: "AI-assisted part review (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: differential_expression
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "The model specification is built internally (wald formula) but not returned with the results, and no formula interface is used for the t-test methods. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "Results are flat DataFrames of p-values/q-values and log2 fold change; the default t-test returns no coefficients, standard errors, confidence intervals or number of observations. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✗"
      reason: "Multiple testing is corrected for wald, sam and the new GUI t-test, but not for the default diff_expression_analysis t-test; the influence of imputed values on test statistics is not documented. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "The result DataFrame records feature IDs and statistics only; it does not link to the model, the contrast or the input values. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "The t-test has fixed-output correctness tests, but there is no parameter-recovery test on simulated model relationships and no test of the wald/regression model. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Only p-values (and q-values for some methods) and log2 fold change are reported; no standard errors, degrees of freedom or confidence intervals. See 6."
  features:
    - label: differential-expression testing
      status: "found"
      implementation: "DataSet.diff_expression_analysis() / Statistics.diff_expression_analysis() -> DifferentialExpressionAnalysis.perform() (methods: ttest, welch-ttest, paired-ttest, wald, sam); also DataSet.plot_volcano() / VolcanoPlot._perform_differential_expression_analysis()"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L203-L224"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L42-L45"
    - label: moderated t-test (limma or equivalent)
      status: "unclear"
      implementation: "multicova.perform_ttest() (SAM's s0-regularised t-test, used via DifferentialExpressionAnalysis.sam())"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L31-L55"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L392"
      note: "No limma implementation is present. The SAM method applies a regularised t-statistic by adding an s0 constant to the denominator, which is a form of moderation but not limma's empirical-Bayes variance shrinkage; this only partly matches the row."
    - label: linear or mixed-effects models
      status: "found"
      implementation: "DifferentialExpressionAnalysis._wald() (diffxpy generalized linear model with a formula); multicova.perform_regression() (sklearn LinearRegression) used by multicova_analysis/full_regression_analysis"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L127-L137"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L68"
    - label: peptide-level models
      status: "not found"
    - label: Bayesian models
      status: "not found"
  new_features:
    - label: analysis of variance (ANOVA) with Tukey post-hoc test
      implementation: "DataSet.anova() / Statistics.anova() -> Anova.perform(); also used by VolcanoPlot with method='anova'"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/anova.py#L97-L105"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L69"
  defects:
    - summary: "The Statistics.diff_expression_analysis docstring lists 'qval', 'grad', 'coef_mle', 'coef_sd' and 'll' as columns of the returned DataFrame, but the default t-test path returns only 'index_', 'pval' and 'log2fc'."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L50-L57"
  not_run:
    - "The tool's code was never installed or executed. The exact columns produced by diffxpy's de.test.wald(...).summary() could not be verified by execution; the wald output columns (coef_mle, coef_sd, grad, ll) are taken from the docstring in alphastats/dataset/statistics.py."
    - "Whether diffxpy's wald test uses a negative-binomial or normal error distribution could not be confirmed from this repository alone (it depends on the external diffxpy package), so the distributional assumptions of the wald model are reported only as not documented in-repository."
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

# Skill

qpda-review, from a local plugin at `<repository>/skills/qpda-review`.

# Method

- Components cloned: `alphapeptstats` at `cfcaf9092a3b45b701d24519ac5be031032f5b06` (verified with `git rev-parse HEAD`).
- Commands run, verbatim, with exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/alphapeptstats rev-parse HEAD` — exit 0, output `cfcaf9092a3b45b701d24519ac5be031032f5b06`
  - Read-only inspection with `ls`, `grep`, `rg`, `nl -ba`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats offers differential expression through `DataSet.diff_expression_analysis()` / `DataSet.plot_volcano()` (methods `ttest`, `welch-ttest`, `paired-ttest`, `wald`, `sam`, `anova`) and through a newer GUI-driven two-group t-test pipeline. It reports p-values and log2 fold change (adding q-values for wald, sam and the new GUI t-test), but it does not return the model specification, standard errors/confidence intervals or the number of observations per feature, and it does not document the influence of imputed values on test statistics, so most of the DEA criteria are not met.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | The wald formula is built internally but not returned with the results; no formula interface is used for the t-test methods. See 1. |
| DEA-STD-OUTPUT | ✗ | The default t-test returns only p-value and log2 fold change; no coefficients, standard errors, confidence intervals or number of observations. See 2. |
| DEA-UNB-MULTIPLE | ✗ | Multiple-testing correction is present for wald, sam and the new GUI t-test, but not for the default t-test; the influence of imputed values is undocumented. See 3. |
| DEA-PRV-INPUT | ✗ | The result DataFrame records feature IDs and statistics only, without the model, contrast or input values. See 4. |
| DEA-STD-TEST | ✗ | Fixed-output correctness tests exist for the t-test, but no parameter-recovery test on simulated model relationships and no test of the wald model. See 5. |
| DEA-UNC-REPORT | ✗ | Only p-values (and q-values for some methods) and log2 fold change are reported, with no standard errors, degrees of freedom or confidence intervals. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [DifferentialExpressionAnalysis.perform()](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L203-L224), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L42-L45) |
| moderated t-test (limma or equivalent) | unclear | SAM's s0-regularised t-statistic exists ([multicova.perform_ttest](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L31-L55)) but there is no limma empirical-Bayes moderation, so it only partly matches the row |
| linear or mixed-effects models | found | [DifferentialExpressionAnalysis._wald()](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L127-L137), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L68) |
| peptide-level models | not found | |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| analysis of variance (ANOVA) with Tukey post-hoc test | [Anova.perform()](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/anova.py#L97-L105), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L69) |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions

The model specification is not returned with the results. The `wald` method constructs a formula internally, `formula_loc = "~ 1 +" + self.column`, and passes it to `diffxpy`'s `de.test.wald`, but only the summary DataFrame `test.summary()` is returned, so the formula/model specification is discarded. The t-test methods take `group1`/`group2`/`column` parameters rather than a formula interface, and no documented reason is given for not using a formula. Assumptions are only partly documented: the t-test docstring states the log-normal assumption, but the distributional assumptions of the wald GLM are not described (only that it "will fit a generalized linear model").

- [DifferentialExpressionAnalysis._wald(): formula built then discarded](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L127-L137)
- [_generic_ttest docstring documents log-normal assumption](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L149-L159)
- [Statistics.diff_expression_analysis docstring: "wald test will fit a generalized linear model"](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L37)

## 2. DEA-STD-OUTPUT: coefficients, standard errors/CI, number of observations

The default t-test path returns a DataFrame with only `index_`, `pval` and `log2fc`, so there are no coefficients, standard errors, confidence intervals or number of observations per feature. The newer GUI t-test result is validated to contain exactly `p-value`, `log2(fold change)` and `q-value`. The wald result is documented to include `coef_mle` and `coef_sd` (a coefficient and its standard deviation) but no confidence interval and no number of observations.

- [t-test returns only index_, pval, log2fc](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L184-L195)
- [GUI t-test output validation requires only p-value, q-value, log2(fold change)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L143-L147)
- [docstring lists wald output columns (coef_mle, coef_sd, grad, ll)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L50-L57)

## 3. DEA-UNB-MULTIPLE: multiple testing and imputed values

Multiple-testing correction is applied in some methods: the wald test returns a `qval` (used as the pvalue column in the volcano plot), the SAM method annotates a `qval`/`FDR` column, and the new GUI t-test applies `statsmodels.stats.multitest.multipletests` with `fdr_bh` or `bonferroni`. However, the default `DataSet.diff_expression_analysis(method="ttest"/"welch-ttest"/"paired-ttest")` returns only `pval` with no multiple-testing correction. The influence of imputed values on test statistics is not documented: `_imputation` fills missing values in-place and records only the imputation method name in `preprocessing_info`, with no per-value observed/imputed marking and no statement about the effect on the test.

- [t-test returns pval with no multiple-testing correction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L184-L195)
- [volcano plot uses pval (not qval) as the p-value column for t-test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/plots/volcano_plot.py#L120-L121)
- [GUI t-test applies multipletests (fdr_bh / bonferroni)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L482-L489)
- [_imputation fills values without flagging them](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L187-L233)

## 4. DEA-PRV-INPUT: link to model, contrast and input values

The result of `diff_expression_analysis` is a flat DataFrame of feature IDs and statistics. It does not record which model was fitted, the contrast (group1 vs group2) or the input values that produced the result. The volcano plot stores `plotting_data`, `preprocessing` and `method` on the returned plot object, but not the contrast or model specification.

- [diff_expression_analysis returns the flat result DataFrame](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L59-L70)
- [plot object stores plotting_data, preprocessing and method only](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/plots/plot_utils.py#L38-L48)

## 5. DEA-STD-TEST: tests with exact or simulated relationships and parameter recovery

The t-test is tested against fixed expected outputs: `test_dea_ttest_perform_runs` and `test_dea_ttest_perform_runs_log` assert exact p-values, log2 fold change and q-values on small constructed data. The `test_dataset.py` tests only check error handling (invalid method, missing column) and a smoke run with a sample list. There is no parameter-recovery test on a simulated model relationship (G5.6) and no noiseless exact-relationship test (RE7.0/RE7.1), and the wald/regression model has no parameter-recovery test at all.

- [t-test fixed-output correctness test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/tl/test_differential_expression_analysis.py#L294-L317)
- [log2-transformation correctness test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/tl/test_differential_expression_analysis.py#L320-L343)
- [error-handling and smoke tests in test_dataset.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L669-L697)

## 6. DEA-UNC-REPORT: calibrated, documented uncertainty

The reported output is p-values (and q-values for some methods) plus log2 fold change. No standard errors, degrees of freedom or confidence intervals are reported for the t-test methods; the wald result reports a coefficient standard deviation (`coef_sd`) but no confidence interval or degrees of freedom. There is no documentation of the calibration of the reported uncertainty.

- [t-test result contains only pval and log2fc](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L184-L195)
- [GUI t-test output columns (p-value, log2(fold change), q-value)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L473-L489)

# Defects noticed

- The `Statistics.diff_expression_analysis` docstring lists `qval`, `grad`, `coef_mle`, `coef_sd` and `ll` as columns of the returned DataFrame, but the default t-test path returns only `index_`, `pval` and `log2fc`. The documented output therefore contradicts the actual output for the t-test method. ([docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L50-L57), [t-test output](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L184-L195))

# Not run

- The tool's code was never installed or executed. The exact columns produced by diffxpy's `de.test.wald(...).summary()` could not be verified by execution; the wald output columns (`coef_mle`, `coef_sd`, `grad`, `ll`) are taken from the docstring in `alphastats/dataset/statistics.py`.
- Whether diffxpy's wald test uses a negative-binomial or normal error distribution could not be confirmed from this repository alone (it depends on the external diffxpy package), so the distributional assumptions of the wald model are reported only as not documented in-repository.
