---
title: "alphapeptstats — Missing values: AI-assisted part review"
author: "Unattended reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: missing_values
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "Analysis entry points check for missing values via an informative error, and undefined values (Inf/-Inf) are converted to NaN and warned about at load and in preprocessing. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Users can impute (G2.14c) and analyses error on missing values (G2.14a), but there is no option to ignore missing values with a default warning (G2.14b); the main t-test omits them silently. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✓"
      reason: "Imputation operates only on the expression matrix and never consults group labels or metadata. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✗"
      reason: "Only the imputation method is recorded; no per-value observed/imputed flag is kept in the output. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✗"
      reason: "Imputation is tested against known expected matrices, but the all-missing edge case is not exercised through the imputation path. See 5."
  features:
    - label: matrix imputation
      status: "found"
      implementation: "DataSet.preprocess(imputation=...) -> Preprocess.preprocess(imputation=...) -> Preprocess._imputation(method) (methods 'mean', 'median', 'knn', 'randomforest')"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L187-L235"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L59"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "not found"
    - label: kNN or random-forest imputation
      status: "found"
      implementation: "Preprocess._imputation(method='knn') (KNNImputer) and method='randomforest' (IterativeImputer over HistGradientBoostingRegressor)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L210-L223"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L49-L59"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "not found"
    - label: hierarchical or within-batch imputation
      status: "not found"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "not found"
  new_features: []
  defects:
    - summary: "The 'randomforest' imputation is implemented with sklearn.ensemble.HistGradientBoostingRegressor (gradient boosting), while the docstring and the documentation describe it as Random Forest and link to RandomForestRegressor."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L216-L223"
    - summary: "The error message for an invalid imputation method uses a non-f-string placeholder, so the message prints the literal '{method}' instead of the invalid method name."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L225-L230"
  not_run:
    - "Nothing was installed, executed or run; all evidence is source-traced from documentation, source and test files."
    - "Runtime behaviour of the preprocessing pipeline on data that still contains NaN when normalization is applied before imputation was not verified (code not executed), so it is not asserted here."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: missing_values
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06 (`git -C src/alphapeptstats rev-parse HEAD` = cfcaf9092a3b45b701d24519ac5be031032f5b06).
- Commands run, verbatim, with their exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD` → exit 0
  - `git -C src/alphapeptstats rev-parse HEAD` → exit 0, printed cfcaf9092a3b45b701d24519ac5be031032f5b06
  - Read-only inspection only (`find`, `grep`, `nl -ba`, `sed -n`, `head`).
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats handles missing values by imputing the expression matrix inside `DataSet.preprocess()`: the user picks a method (`mean`, `median`, `knn`, `randomforest`) and the whole matrix is filled; the analysis entry points that need complete data raise an informative error when missing values remain. The tool offers a solid matrix imputation with correctness tests, but it records only the imputation method (not per-value observed/imputed flags), does not offer a documented "ignore missing values with a warning" option, and does not exercise the all-missing edge case through the imputation path.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Checks for missing values (informative error before analysis) and for undefined values (Inf/-Inf → NaN with a warning). See 1. |
| MIS-STD-OPTIONS | ✗ | Impute and error are offered; the "ignore with a default warning" option is missing, and the main t-test omits missing values silently. See 2. |
| MIS-UNB-LABELS | ✓ | Imputation uses only the expression matrix; group labels/metadata are never consulted. See 3. |
| MIS-PRV-MARK | ✗ | The output records the imputation method, not which values were imputed. See 4. |
| MIS-STD-TEST | ✗ | Imputation is tested against known values, but the all-missing edge case is not tested through the imputation path. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [DataSet.preprocess(imputation=...) → Preprocess._imputation()](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L187-L235), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L59) |
| left-censored imputation (e.g. down-shifted normal, minimum) | not found | |
| kNN or random-forest imputation | found | [Preprocess._imputation(method='knn'/'randomforest')](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L210-L223), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L49-L59) |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

None.

# Details

## 1. MIS-STD-CHECKS: missing and undefined values are checked, not assumed

The tool checks for missing values before the analysis entry points that need complete data. `check_for_missing_values` is a decorator that raises an informative `ValueError` ("Data contains missing values. Consider Imputation...") whenever `self.mat` contains any NaN; it is applied to `plot_pca`, `plot_tsne`, `plot_umap`, `plot_clustermap` and `plot_dendrogram`. Within preprocessing, `_remove_na_values` filters proteins below a completeness cutoff, `_imputation` removes all-NaN protein groups before filling, and `drop_unmeasured_features` drops all non-finite features. Undefined values are handled explicitly: at load time `create_matrix_from_rawinput` replaces `Inf`/`-Inf` with NaN and `_check_matrix_values` warns on infinite values, and `_log2_transform`/`_normalization`/the t-test replace `Inf`/`-Inf` with NaN.

- [check_for_missing_values decorator (raises ValueError)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/utils.py#L42-L52)
- [decorator applied to plot_pca / plot_tsne / plot_umap / plot_clustermap](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L278-L330)
- [drop_unmeasured_features and log2/normalization Inf handling in preprocess](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L335-L338)
- [drop_unmeasured_features removes non-finite features](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L461-L468)
- [create_matrix_from_rawinput replaces Inf/-Inf with NaN and warns](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L46-L57)

## 2. MIS-STD-OPTIONS: impute and error are offered, but "ignore with a warning" is not

Users can replace missing values (G2.14c) by passing `imputation=` to `preprocess`, choosing among `mean`, `median`, `knn` and `randomforest`. Users also get an error (G2.14a) when they leave missing values in the matrix and call an analysis entry point that requires complete data, via `check_for_missing_values`. However, there is no documented option to ignore missing values with a default warning (G2.14b): the main differential-expression t-test omits NaN values silently with `nan_policy="omit"` and the whole analysis is wrapped in `@ignore_warning(RuntimeWarning)`. (The separate `tl` differential-expression module does issue warnings when it drops all-NaN proteins, but that is not the user-facing `DataSet.diff_expression_analysis` path.)

- [imputation parameter and dispatch in preprocess](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L416-L459)
- [error on missing values via decorator](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/utils.py#L42-L52)
- [main t-test omits NaN silently with nan_policy='omit'](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L170-L182)
- [diff_expression_analysis wraps the analysis in ignore_warning(RuntimeWarning)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L42-L66)
- [tl module warns on all-NaN protein removal (different path)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L444-L460)

## 3. MIS-UNB-LABELS: imputation does not use group labels

`Preprocess._imputation` receives only `self.mat` (samples × protein groups) and never references `self.metadata` or any group/condition factor. The mean/median/kNN/iterative imputation is computed over all samples in the matrix, irrespective of the experimental group, so group labels cannot enter this step.

- [_imputation operates only on self.mat](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L187-L235)
- [Preprocess constructor receives both self.metadata and self.mat, but _imputation uses only self.mat](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L47-L61)

## 4. MIS-PRV-MARK: values are not marked observed vs imputed

The preprocessing state records that imputation was applied and which method was used (`PreprocessingStateKeys.IMPUTATION`), but no per-value observed/imputed flag is stored in the output matrix or in the result. The only place that would have distinguished imputed from non-imputed values, `Plot.plot_imputed_values`, is commented out and unused.

- [preprocessing_info stores only the imputation method](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L232-L235)
- [plot_imputed_values is commented out / not used](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/plotting.py#L174-L207)

## 5. MIS-STD-TEST: correctness tested, all-missing edge case not tested through imputation

Imputation is tested against known expected matrices for all four methods (`test_preprocess_imputation_mean_values`, `_median_values`, `_knn_values`, `_randomforest_values`), which satisfies G5.4. For the all-missing edge case (G5.8c), `_imputation` removes all-NaN protein groups in code, but no test feeds an all-NaN column through the imputation path; the only all-NA column test in the suite exercises `drop_unmeasured_features` instead.

- [imputation correctness tests against known values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tests/test_dataset.py#L300-L340)
- [_imputation removes all-NaN protein groups in code](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L188-L195)
- [all-NA column test exercises drop_unmeasured_features, not imputation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tests/test_dataset.py#L1051-L1060)

# Defects noticed

- The `randomforest` imputation is implemented with `sklearn.ensemble.HistGradientBoostingRegressor` (gradient boosting) inside an `IterativeImputer`, but the function docstring and the documentation describe it as "Random Forest" and link to `sklearn.ensemble.RandomForestRegressor`. ([code](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L216-L223), [docstring links](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L407-L408), [docs](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L53))
- The error message for an invalid imputation method uses a non-f-string placeholder, so it prints the literal `{method}` rather than the invalid method name. ([code](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L225-L230))

# Not run

- Nothing was installed, executed or run; all evidence is source-traced from documentation, source and test files.
- Runtime behaviour of the preprocessing pipeline when data still contains NaN at the point where normalization is applied before imputation was not verified (code not executed), so it is not asserted here.
