---
title: "alphapeptstats — Missing values: AI-assisted part review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✗"
      reason: "Preprocessing and plotting entry points check for missing/undefined values, but the statistical analysis functions (diff_expression_analysis, anova, tukey_test, ancova) neither check nor warn and can silently consume NAs. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✓"
      reason: "Users choose imputation (mean/median/knn/randomforest) or none via a documented parameter, and unhandled missing data raises a diagnostic error in the visualisation steps. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✓"
      reason: "All imputation fits on the intensity matrix only; no group labels or metadata enter the imputation step. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✗"
      reason: "Imputed values replace NAs in the matrix with no per-value observed/imputed flag; only the dataset-level method name is recorded. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✓"
      reason: "All four imputation methods are tested against expected imputed matrices, invalid methods raise, and all-missing columns are exercised by the synthetic test fixture. See 5."
  features:
    - label: matrix imputation
      status: found
      implementation: "DataSet.preprocess(imputation=...) with options mean, median, knn, randomforest; dispatched to Preprocess._imputation; exposed in the GUI as an Imputation select box"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L185-L235"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L59"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: found
      implementation: "impute_missing_values(data, percent_impute, percent_self_impute, downshift_factor) in alphastats.multicova.multicova, a standalone down-shifted-normal imputation function listed in the API reference; not called by any workflow code"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L904-L948"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/other.rst#L10-L14"
    - label: kNN or random-forest imputation
      status: found
      implementation: "DataSet.preprocess(imputation='knn') (sklearn KNNImputer, n_neighbors=2) and imputation='randomforest' (IterativeImputer with HistGradientBoostingRegressor, random_state=0)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L210-L223"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L51-L53"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: not found
    - label: hierarchical or within-batch imputation
      status: not found
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: not found
  new_features: []
  defects:
    - summary: "The 'randomforest' imputation option uses a gradient-boosting regressor (HistGradientBoostingRegressor), while the prose documentation and docstrings describe a random forest"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L216-L223"
    - summary: "impute_missing_values (down-shifted-normal imputation) is documented in the API reference but is called nowhere in the package and is not tested"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L904-L948"
    - summary: "For imputation='knn' the method variable is overwritten with 'k-Nearest Neighbor' before being recorded, so preprocessing_info stores a different string than the user-chosen option"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L210-L235"
    - summary: "The invalid-imputation-method error message does not interpolate the offending method (missing f-string), so it never tells the user what was wrong"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L225-L230"
  not_run:
    - "The tool, its tests and the GUI were not executed (read-only review by design); all claims about behaviour are source-traced."
    - "The rendered Sphinx API documentation was not built; only the .rst sources and docstrings were read, so it was not verified which members actually appear in the built docs."
    - "Whether the down-shifted impute_missing_values produces statistically valid left-censored imputations was not assessed against the literature; only its code and documentation were read."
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

qpda-review, from local plugin (no repository URL or commit known).

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Commands run, verbatim, with their exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD && git -C src/alphapeptstats rev-parse HEAD` (exit 0, HEAD = cfcaf9092a3b45b701d24519ac5be031032f5b06)
  - `ls`, `grep`, `nl -ba ... | sed -n ...` inspections of the cloned tree (exit 0; two greps exited 1 because they found no matches, which is itself evidence recorded below)
  - `pi --version` (exit 0, 1.8.0) and `date +%F` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats handles missing values by imputing the intensity matrix in `DataSet.preprocess` (mean, median, kNN, or a gradient-boosting iterated imputer offered as "randomforest"), plus a completeness filter; a down-shifted-normal imputation function exists in the multicova module but is wired to nothing. The part is well tested against expected values and group labels never enter imputation, but imputed values are not flagged per value, and the statistical analysis functions do not check for missing values.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | Checks exist in preprocessing and the visualisation steps, but the statistical entry points neither check for missing nor undefined values. See 1. |
| MIS-STD-OPTIONS | ✓ | Users choose to impute (four documented methods) or not; unimputed data errors with a diagnostic message in the visualisation steps. See 2. |
| MIS-UNB-LABELS | ✓ | Imputation fits on the matrix only; no group labels enter the step. See 3. |
| MIS-PRV-MARK | ✗ | No per-value observed/imputed marking; only the dataset-level method name is recorded. See 4. |
| MIS-STD-TEST | ✓ | All four methods tested against expected imputed matrices; invalid-method and all-missing-column cases covered. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [DataSet.preprocess(imputation=...)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L197), [Preprocess._imputation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L185-L235), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L59) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [impute_missing_values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L904-L948), [API reference entry](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/other.rst#L10-L14) |
| kNN or random-forest imputation | found | [Preprocess._imputation, knn and randomforest branches](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L210-L223), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L51-L53) |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. MIS-STD-CHECKS: checks in preprocessing and plotting, none in the statistical functions

The tool does check for missing and undefined values in several places. The `check_for_missing_values` decorator raises a `ValueError` with a diagnostic message pointing to `preprocess(imputation='mean')` when the matrix contains NAs, and is applied to `plot_pca`, `plot_tsne`, `plot_umap` and `plot_clustermap` in `dataset.py`, and to `plot_dendrogram` in `plotting.py`. Infinite values are checked at matrix creation (`DataSetFactory._check_matrix_values` logs "Data contains infinite values."), and ±inf values are replaced by NaN after log2 transformation and after normalisation. `_imputation` removes all-NA protein groups before imputing, and `drop_unmeasured_features` removes all-NaN/inf columns.

However, the criterion is universal ("functions check ... and never assume their absence"), and the analysis functions do not: `diff_expression_analysis`, `tukey_test`, `anova` and `ancova` in `dataset.py` carry no missing-value check and pass the matrix straight into scipy/statsmodels-based code, so a matrix that still contains NAs (the default `imputation=None` path, which the tests confirm keeps NAs in the matrix) is silently consumed. This is half met, hence ✗.

- [check_for_missing_values decorator](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/utils.py#L42-L52)
- [decorator applied to plot_pca](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L278-L297)
- [decorator on plot_dendrogram](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/plotting.py#L142-L158)
- [analysis functions without a check](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L224-L263)
- [inf check at matrix creation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L53-L57)
- [±inf replaced by NaN after log2 and normalisation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L335-L338)

## 2. MIS-STD-OPTIONS: impute or not, user-chosen, with an error path

Missing-value handling is a user choice through the documented `imputation` parameter of `DataSet.preprocess` / `Preprocess.preprocess`: `None` (default, missing values kept), `"mean"`, `"median"`, `"knn"` or `"randomforest"`; the prose documentation describes each method and recommends imputing. Related choices exist in the same entry point: `replace_zeroes`, a `data_completeness` cut-off that removes proteins with too many missing values, and `drop_unmeasured_features`. When missing values are left in place, the visualisation entry points raise a `ValueError` with a message that names the imputation remedy, so "error on missing data" is available as an outcome. What is not offered is a distinct "ignore with warning" mode (leaving NAs proceeds silently until a decorated function errors), and there are no per-function handling options; the choice is global at the preprocessing step. On the criterion as written — users can choose how missing values are handled — this is met.

- [preprocess signature with imputation parameter and docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L363-L418)
- [dispatch to _imputation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L444-L469)
- [error message suggesting imputation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/utils.py#L42-L52)
- [documentation of the imputation methods](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L59)
- [GUI select box and hand-off to dataset.preprocess](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L232-L291)

## 3. MIS-UNB-LABELS: imputation never sees group labels

`_imputation` fits scikit-learn imputers on `self.mat.values` only (mean/median via `SimpleImputer`, kNN via `KNNImputer`, iterated via `IterativeImputer`); neither `self.metadata` nor any group column is read in the imputation path. The `preprocess` signature has no group, condition or contrast parameter, and the metadata enters only later, in the statistics and plotting layers. The completeness filter (`_remove_na_values`) likewise counts NAs per protein column without reference to labels. No group-aware imputation is offered, so there is nothing to account for in the test.

- [_imputation fits on the matrix only](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L185-L235)
- [preprocess signature carries no group labels](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L363-L376)
- [label-free completeness filter](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L105-L146)

## 4. MIS-PRV-MARK: no per-value observed/imputed marking

After imputation, `self.mat` is overwritten with the imputed values and returned as a plain numeric matrix; nothing in the output marks which values were imputed. The only record is dataset-level: `preprocessing_info["Imputation"]` stores the method name used. The `DataSet` does keep `rawmat` (the initial unprocessed matrix) alongside `mat`, but `rawmat` is the pre-log2, pre-normalisation matrix, so after any preprocessing beyond imputation it cannot be diffed against `mat` to recover which values were imputed; and no such diff is performed or documented anywhere I read. Per-value provenance therefore does not exist in the design.

- [imputed array written back into self.mat; only the method name recorded](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L232-L235)
- [rawmat kept at construction, mat overwritten by preprocess](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L102-L106)

## 5. MIS-STD-TEST: known-value tests for every method, plus edge cases

Each of the four imputation methods has a correctness test against a hand-built matrix with a known expected imputed result (`test_preprocess_imputation_mean_values`, `_median_values`, `_knn_values`, `_randomforest_values`, all comparing with `assert_frame_equal`), an invalid-method test asserts a `ValueError`, and `test_imputation_mean/median/knn` assert that no NA remains afterwards. The all-missing-column edge case is covered indirectly but concretely: `TestSyntheticDataSet` loads a fixture with an all-NaN column and inherits the imputation tests, exercising the drop-all-NA-protein-groups path in `_imputation`, and `test_preprocess_drop_unmeasured_features` asserts the count of removed all-NaN columns. G5.4 and G5.8c are met. (The down-shifted `impute_missing_values` function in the multicova module has no tests at all — noted under Defects, but it is not part of the documented preprocessing entry point.)

- [correctness tests against expected imputed matrices](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L300-L342)
- [invalid-method test and no-NA assertions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L139-L153)
- [all-NaN column handling tested on the synthetic fixture](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L1045-L1060)

# Defects noticed

- The "randomforest" imputation option builds an `IterativeImputer` with `HistGradientBoostingRegressor` (gradient boosting), while the prose documentation ("Random Forest: Applies the machine learning algorithm random forest ...") and the docstring links to `RandomForestRegressor` describe a random forest. [preprocessing.py L216-L223](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L216-L223) vs [data_preprocessing.md L53](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L53) and [preprocessing.py L407-L408](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L407-L408).
- `impute_missing_values` (down-shifted-normal imputation) is included in the API reference via `automodule ... :members:` but `grep -rn "impute_missing_values"` over the whole repository finds no caller and no test; the feature exists only as an isolated, unused function. [multicova.py L904-L948](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L904-L948), [other.rst L10-L14](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/other.rst#L10-L14).
- For `imputation="knn"` the local `method` variable is reassigned to `"k-Nearest Neighbor"` before `preprocessing_info` is updated, so the recorded provenance string differs from the user-chosen option (visible e.g. in the getting-started notebook output). [preprocessing.py L210-L235](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L210-L235).
- The `ValueError` for an invalid imputation method is not an f-string, so the message prints the literal `{method}` instead of the offending value. [preprocessing.py L225-L230](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L225-L230).

# Not run

- The tool, its test suite and the Streamlit GUI were not executed (read-only review by design); all behavioural claims are source-traced from the pinned commit.
- The built Sphinx HTML documentation was not generated, so it was not verified which module members (e.g. `impute_missing_values`) actually appear in the rendered API reference; only the `.rst` sources and docstrings were read.
- The statistical validity of the down-shifted-normal imputation in `impute_missing_values` was not assessed against the MNAR-imputation literature; only its code, docstring and documentation entry were read.