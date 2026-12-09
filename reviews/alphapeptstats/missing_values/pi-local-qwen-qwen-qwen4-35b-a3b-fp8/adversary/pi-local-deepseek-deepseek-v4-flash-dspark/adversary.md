---
title: "alphapeptstats — Missing values: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "Preprocessing and the decorated plotting functions check for NaN/inf, but diff_expression_analysis, tukey_test, anova and ancova pass the matrix into scipy/statsmodels with no missing-value check. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "preprocess(imputation=...) offers mean/median/knn/randomforest plus the None default, and unhandled NAs raise a diagnostic ValueError in the plotting functions; the only absent enumerated option (ignore-with-warning) is itself flagged by the report. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "_imputation fits sklearn imputers on self.mat.values only; no group/condition column enters the preprocess signature or the imputation path. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "After imputation self.mat is overwritten with the imputed array and only the method name is stored in preprocessing_info; no per-value observed/imputed flag exists. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "mean/median/knn/randomforest each have a known-value test with assert_frame_equal, an invalid-method test asserts ValueError, and the all-NA column case is covered by the synthetic fixture and drop_unmeasured_features. See 5."
  feature_checks:
    - label: matrix imputation
      outcome: "confirmed"
      reason: "DataSet.preprocess(imputation=...) dispatches to Preprocess._imputation (mean/median/knn/randomforest) and is exposed as a GUI selectbox; documented at data_preprocessing.md L45-L59. See 6."
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      outcome: "confirmed"
      reason: "impute_missing_values in alphastats.multicova.multicova implements down-shifted-normal imputation and is listed in other.rst via automodule; it is indeed not called by any workflow code. See 7."
    - label: kNN or random-forest imputation
      outcome: "confirmed"
      reason: "KNNImputer(n_neighbors=2) and IterativeImputer with HistGradientBoostingRegressor(random_state=0) at preprocessing.py L210-L223; documented at data_preprocessing.md L51-L53. See 8."
  not_run:
    - "The tool, its test suite and the Streamlit GUI were not executed (read-only adversary review by design); all behaviour was verified by source inspection at the pinned commit."
    - "The built Sphinx HTML API documentation was not generated; only the .rst source and docstrings were read, so the rendered members list was not confirmed."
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

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06 (git init + fetch --depth 1 + checkout --detach FETCH_HEAD; HEAD = cfcaf9092a3b45b701d24519ac5be031032f5b06)
- Session read: the reviewer opened the qpda-review skill and its references (SKILL.md, partlist.yaml, report-template.md, criteria.md, features.md, standards/general.md), then inspected the cloned tree via `ls`, `grep -rn/-ni`, `nl -ba ... | sed -n ...` and `head`. It never used the `read` tool on the source files, but its `nl -ba`/`grep` commands covered every cited line range in the local clone, so each cited evidence link corresponds to a range the session actually viewed. The reviewer ran no install and executed no code: no `pip`, no test run, no build. It ran `pi --version` (with a `|| echo` fallback in the session; the report's Method states it verbatim as `pi --version`, a minor self-description difference) and `date +%F`. Two `grep` calls returned no matches (callers/tests of `impute_missing_values`), which the report records as evidence.
- Prompt check: passed (quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt").

# Headline

All five verdicts are confirmed: the report correctly marks MIS-STD-CHECKS and MIS-PRV-MARK as unmet and MIS-STD-OPTIONS, MIS-UNB-LABELS and MIS-STD-TEST as met. All three "found" features (matrix imputation, left-censored/down-shifted-normal imputation, kNN or random-forest imputation) are confirmed to exist at the pinned commit and to do what their labels say. No false feature claims were found.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✗ | confirmed | Checks exist in preprocessing and the decorated plotting functions, but the statistical entry points (diff_expression_analysis, tukey_test, anova, ancova) carry no missing-value check. See 1. |
| MIS-STD-OPTIONS | ✓ | confirmed | Users choose imputation (four documented methods) or none, and unhandled NAs error in the visualisation steps; the absent ignore-with-warning option is acknowledged by the report. See 2. |
| MIS-UNB-LABELS | ✓ | confirmed | _imputation fits on the intensity matrix only; no group labels enter the preprocess signature or the imputation path. See 3. |
| MIS-PRV-MARK | ✗ | confirmed | No per-value observed/imputed marking; only the dataset-level method name is recorded. See 4. |
| MIS-STD-TEST | ✓ | confirmed | All four methods have known-value tests, an invalid-method test, and the all-NA column case is covered by the synthetic fixture. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | preprocess(imputation=...) → Preprocess._imputation (mean/median/knn/randomforest), exposed as a GUI selectbox, documented in data_preprocessing.md. See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | impute_missing_values implements down-shifted-normal imputation and is in the API reference, and is not called anywhere. See 7. |
| kNN or random-forest imputation | confirmed | KNNImputer(n_neighbors=2) and IterativeImputer with HistGradientBoostingRegressor(random_state=0). See 8. |

# Details

## 1. MIS-STD-CHECKS: checks in preprocessing and plotting, none in the analysis functions

The report's evidence is accurate. `check_for_missing_values` (utils.py L42-L52) raises a `ValueError` pointing to `preprocess(imputation='mean')` when `mat` has any NA. It decorates `plot_pca`, `plot_tsne`, `plot_umap`, `plot_clustermap` (dataset.py L278, L299, L328, L494) and `plot_dendrogram` (plotting.py L142). Infinite values are logged at matrix creation (`DataSetFactory._check_matrix_values`, factory.py L53-L57) and ±inf are replaced by NaN after log2 (preprocessing.py L337) and after normalisation (preprocessing.py L456).

The analysis entry points are plain wrappers with no missing-value guard. `diff_expression_analysis` (dataset.py L224-L242) forwards to `Statistics.diff_expression_analysis`, whose `DifferentialExpressionAnalysis._prepare_anndata` builds an `AnnData` directly from the reduced matrix (statistics/differential_expression_analysis.py L50-L82) with no `isna`/`dropna`; `anova` (dataset.py L255-L257) forwards to `Anova._perform_anova`, which passes each row into `scipy.stats.f_oneway` (statistics/anova.py L39-L51) with no NA check; `tukey_test` (dataset.py L244-L253) forwards to a `pingouin.pairwise_tukey` call that only catches a generic `ValueError` (statistics/tukey_test.py L36-L43); `ancova` (dataset.py L259-L263) forwards to the statistics object. The default `imputation=None` path keeps NAs, confirmed by `test_preprocess_do_nothing` (test_dataset.py L1045-L1049) which asserts 8 NaNs remain. The verdict ✗ (criterion only half met) is supported.

- [check_for_missing_values decorator](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/utils.py#L42-L52)
- [decorator applied to plot_pca](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L278-L297)
- [decorator on plot_dendrogram](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/plotting.py#L142-L158)
- [analysis functions without a check](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L224-L263)
- [diff_expression_analysis builds anndata with no NA check](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L50-L82)
- [anova passes rows into scipy f_oneway](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/anova.py#L39-L51)
- [inf check at matrix creation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L53-L57)
- [±inf replaced by NaN after log2 and normalisation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L335-L338)

## 2. MIS-STD-OPTIONS: impute or not, with an error path

Confirmed. `DataSet.preprocess`/`Preprocess.preprocess` expose `imputation: str = None` with documented options mean/median/knn/randomforest (preprocessing.py L363-L376, L398-L408; dataset.py L170-L197), dispatched at preprocessing.py L458-L459 to `_imputation`. When NAs are left in place, the decorated plotting functions raise a `ValueError` naming the imputation remedy. The GUI offers the same choice as a selectbox (preprocessing_helper.py L232-L234) handed to `dataset.preprocess` (preprocessing_helper.py L280-L290). The report notes the one enumerated option not offered is a distinct "ignore with warning" mode (leaving NAs proceeds silently until a decorated function errors); this is an honest, accurate caveat and does not overturn the ✓ because the tool does give users a real choice of how missing values are handled. The prose documentation describes the methods and recommends imputing (data_preprocessing.md L45-L59).

- [preprocess signature with imputation parameter and docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L363-L418)
- [dispatch to _imputation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L444-L469)
- [error message suggesting imputation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/utils.py#L42-L52)
- [documentation of the imputation methods](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L59)
- [GUI select box and hand-off to dataset.preprocess](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L232-L291)

## 3. MIS-UNB-LABELS: imputation never sees group labels

Confirmed. `_imputation` (preprocessing.py L185-L235) fits `SimpleImputer`/`KNNImputer`/`IterativeImputer` on `self.mat.values` only; neither `self.metadata` nor any group column is read. The `preprocess` signatures (dataset.py L170-L182, preprocessing.py L363-L376) carry no group/condition/contrast parameter; metadata enters only later, in the statistics and plotting layers. The completeness filter `_remove_na_values` (preprocessing.py L105-L146) counts NAs per protein column without reference to labels. No group-aware imputation exists, so there is nothing to account for in the test.

- [_imputation fits on the matrix only](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L185-L235)
- [preprocess signature carries no group labels](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L363-L376)
- [label-free completeness filter](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L105-L146)

## 4. MIS-PRV-MARK: no per-value observed/imputed marking

Confirmed. After imputation, `self.mat` is overwritten with the imputed array and the only record is `preprocessing_info.update({PreprocessingStateKeys.IMPUTATION: method})` (preprocessing.py L232-L235). `rawmat` is set at construction (dataset.py L102-L106) to the initial unprocessed matrix (factory.py L46-L51, inf replaced by NaN but not log2/normalised), so after any preprocessing beyond imputation it cannot be diffed against `mat` to recover which values were imputed; no such diff is performed or documented. No per-value observed/imputed flag exists in the design.

- [imputed array written back into self.mat; only the method name recorded](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L232-L235)
- [rawmat kept at construction, mat overwritten by preprocess](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L102-L106)

## 5. MIS-STD-TEST: known-value tests for every method, plus edge cases

Confirmed. `test_preprocess_imputation_mean_values`, `_median_values`, `_knn_values`, `_randomforest_values` (test_dataset.py L300-L342) each build a hand-built matrix and compare against the expected imputed result with `assert_frame_equal`. `test_preprocess_imputation_invalid_method` (L139-L141) asserts a `ValueError` for `imputation="wrong method"`. `test_imputation_mean/median/knn` (L143-L153) assert no NA remains after imputation. The all-NA column case is exercised by the synthetic fixture `TestSyntheticDataSet` (L1019-L1035), which loads `preprocessing_pentests.csv` containing an all-NaN protein (P6) and inherits the imputation tests, so the drop-all-NA-protein-groups path in `_imputation` (preprocessing.py L189-L195) runs during `test_imputation_mean/median/knn`; `test_preprocess_drop_unmeasured_features` (L1051-L1060) asserts exactly one all-NA column is removed. G5.4 and G5.8c are met. The report's separate note that the down-shifted `impute_missing_values` has no tests is accurate.

- [correctness tests against expected imputed matrices](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L300-L342)
- [invalid-method test and no-NA assertions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L139-L153)
- [all-NaN column handling tested on the synthetic fixture](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L1045-L1060)

## 6. matrix imputation: confirmed

Confirmed. `DataSet.preprocess` (dataset.py L170-L197) passes `imputation` to `Preprocess.preprocess`, which dispatches to `Preprocess._imputation` (preprocessing.py L185-L235). `_imputation` implements `mean`/`median` via `SimpleImputer`, `knn` via `KNNImputer(n_neighbors=2, weights="uniform")`, and `randomforest` via `IterativeImputer` over `HistGradientBoostingRegressor`. The GUI exposes it as an "Imputation" selectbox with `[None, "mean", "median", "knn", "randomforest"]` (preprocessing_helper.py L232-L234). The prose docs describe the four methods (data_preprocessing.md L45-L59).

- [DataSet.preprocess(imputation=...)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L197)
- [Preprocess._imputation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L185-L235)
- [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L59)

## 7. left-censored imputation: confirmed

Confirmed. `impute_missing_values` (multicova.py L904-L948) removes proteins with fewer than `percent_impute` valid values and imputes the rest by drawing from a normal distribution whose mean is shifted by `downshift_factor` standard deviations (via `get_replacement_vals`, multicova.py L895-L901), i.e. a down-shifted-normal (left-censored/MNAR) imputation. It is listed in the API reference via `.. automodule:: alphastats.multicova.multicova` with `:members:` (other.rst L10-L14). `grep -rn "impute_missing_values"` over the whole repository returns only the definition — no caller and no test — so the report's "not called by any workflow code" is correct and the function exists as an isolated, unused feature.

- [impute_missing_values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L904-L948)
- [API reference entry](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/other.rst#L10-L14)

## 8. kNN or random-forest imputation: confirmed

Confirmed. The `knn` branch uses `sklearn.impute.KNNImputer(n_neighbors=2, weights="uniform")` and the `randomforest` branch uses `sklearn.impute.IterativeImputer(random_state=0, estimator=HistGradientBoostingRegressor(max_depth=10, max_iter=100, random_state=0))` (preprocessing.py L210-L223). The documentation describes both kNN and Random Forest (data_preprocessing.md L51-L53). The report correctly identifies (as a defect) that the "randomforest" branch uses a gradient-boosting regressor while the prose docstring and docs describe a random forest; this is a naming/documentation mismatch, not an absence of the feature.

- [Preprocess._imputation, knn and randomforest branches](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L210-L223)
- [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L51-L53)

# Not run

- The tool, its test suite and the Streamlit GUI were not executed (read-only adversary review by design); all behaviour was verified by source inspection at the pinned commit.
- The built Sphinx HTML API documentation was not generated; only the .rst source and docstrings were read, so the rendered members list (e.g. whether `impute_missing_values` actually appears in the built reference) was not confirmed.
