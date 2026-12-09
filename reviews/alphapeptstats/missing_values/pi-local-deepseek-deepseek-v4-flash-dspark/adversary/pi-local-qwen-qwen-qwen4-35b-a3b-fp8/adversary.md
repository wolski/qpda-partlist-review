---
title: "alphapeptstats — Missing values: adversary review"
author: "Unattended adversary (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "The check_for_missing_values decorator and the Inf/NaN handling exist exactly as cited, though two secondary claims in the detail are imprecise. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "Imputation and error options exist; no ignore-with-warning option was found anywhere in the user-facing paths, and the t-test does omit NaN silently. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "_imputation touches only self.mat; metadata and group factors are never referenced in the imputation path. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "Only the method name is stored in preprocessing_info; no per-value observed/imputed flag exists and the only candidate plot is commented out. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "The four correctness tests match the cited lines, and no test feeds an all-NaN column through the imputation path. See 5."
  feature_checks:
    - label: matrix imputation
      outcome: "confirmed"
      reason: "The DataSet.preprocess -> Preprocess.preprocess -> Preprocess._imputation chain exists and the documentation describes the four methods. See 6."
    - label: kNN or random-forest imputation
      outcome: "confirmed"
      reason: "kNN and the 'randomforest' method both exist and impute; the randomforest part is actually HistGradientBoostingRegressor, a mismatch the report itself lists as a defect. See 7."
  not_run:
    - "No tool code was installed or executed (read-only adversary discipline), so all statements rest on source, docs and test inspection at the pinned commit."
    - "GitHub blob URLs were not fetched over the network; they were checked against the local clone at cfcaf9092a3b45b701d24519ac5be031032f5b06, which carries the same SHA as the URLs."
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

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06 (`git -C src/alphapeptstats rev-parse HEAD` = cfcaf9092a3b45b701d24519ac5be031032f5b06)
- Session read: the session (pi JSONL, 160 lines) shows the reviewer cloned the repo, then read/grepped only: the qpda-review skill references, `alphastats/dataset/preprocessing.py`, `dataset.py`, `utils.py`, `statistics.py`, `plotting.py`, `factory.py`, `alphastats/statistics/differential_expression_analysis.py`, `alphastats/tl/differential_expression_analysis.py`, `alphastats/statistics/statistic_utils.py`, `alphastats/pl/volcano.py`, GUI preprocessing files, `docs/data_preprocessing.md`, `docs/api_reference/dataset.rst`, README/notebook greps, `tests/test_dataset.py` (several ranges), `tests/gui/test_04_preprocessing.py`, and the synthetic pentests CSV. All commands were read-only (`git`, `grep`, `find`, `nl`, `sed`, `head`, `cat`, `wc`) plus `env`/`pi --version`/`date`. Nothing was installed or executed, and no report claim of a run is unsupported by the session. No instruction-like text was found in the repository material.
- Prompt check: passed: the session's first user message equals the rendered prompt

# Headline

All five verdicts are confirmed and both found features are confirmed; no false feature claims. The report is accurate on the evidence, with two minor imprecisions in the details (a cited range that does not contain one claimed decorator application, and a wrong claim that `plot_dendrogram` is decorated) that do not change any verdict.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | confirmed | Decorator, decorator applications and Inf/NaN handling all exist at the cited lines; two secondary claims are imprecise. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | No ignore-with-warning option exists in any user-facing path; the main t-test uses `nan_policy="omit"` silently. See 2. |
| MIS-UNB-LABELS | ✓ | confirmed | `_imputation` operates only on `self.mat`; group labels are never consulted. See 3. |
| MIS-PRV-MARK | ✗ | confirmed | Only the method name is recorded in `preprocessing_info`; no per-value flag exists anywhere. See 4. |
| MIS-STD-TEST | ✗ | confirmed | Correctness tests match the cited lines; no test exercises an all-NaN column through the imputation path. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | The documented chain `DataSet.preprocess(imputation=...)` → `Preprocess.preprocess` → `Preprocess._imputation` exists and docs describe it. See 6. |
| kNN or random-forest imputation | confirmed | Both methods exist and impute the matrix; the "randomforest" method is implemented with `HistGradientBoostingRegressor`, a mismatch the report itself lists as a defect. See 7. |

# Details

## 1. MIS-STD-CHECKS: verdict holds, two secondary claims imprecise

The `check_for_missing_values` decorator at `utils.py` L42–52 raises `ValueError("Data contains missing values. Consider Imputation:...")` exactly as cited, and it is applied to `plot_pca` (L278), `plot_tsne` (L299), `plot_umap` (L328) and `plot_clustermap` (L494). `_imputation` removes all-NaN protein groups (L188–195), `drop_unmeasured_features` drops non-finite columns (L461–468), `create_matrix_from_rawinput` replaces Inf/-Inf with NaN (L46–47) and `_check_matrix_values` warns on infinite values (L53–57), and `_log2_transform`/`_normalization`/the t-test replace Inf/-Inf with NaN. Two imprecisions: (a) the cited range `dataset.py#L278-L330` shows only the plot_pca/plot_tsne/plot_umap decorators, not the `plot_clustermap` one at L494; (b) the detail text claims the decorator is applied to `plot_dendrogram`, but `plot_dendrogram` (L558) has no decorator. Neither undermines the verdict: the criterion (functions check for missing and undefined values, never assume absence) is supported by the decorator, its applications and the Inf/NaN handling.

- [check_for_missing_values decorator](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/utils.py#L42-L52)
- [decorator on plot_pca / plot_tsne / plot_umap (L278, L299, L328)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L278-L330)
- [decorator on plot_clustermap at L494; plot_dendrogram at L558 undecorated](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L494-L560)
- [create_matrix_from_rawinput Inf→NaN and _check_matrix_values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L46-L57)
- [_log2_transform replaces Inf/-Inf with NaN](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L335-L338)
- [drop_unmeasured_features](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L461-L468)

## 2. MIS-STD-OPTIONS: no ignore-with-warning option found

Imputation is offered via `imputation=` in `preprocess` (parameter at L416, dispatch at L458–459), and an error is raised by the decorator (G2.14a/G2.14c). I searched the whole package for a user-facing "ignore missing values with warning" option and found none: `PreprocessingStateKeys` has no such option, `preprocess` has no missing-value-handling flag besides `imputation`/`data_completeness`/`drop_unmeasured_features`, and the main t-test path uses `nan_policy="omit"` with no warning (`differential_expression_analysis.py` L175–182, cited range matches exactly). The `@ignore_warning(RuntimeWarning)` decorator does wrap `Statistics.diff_expression_analysis`, but at L27 of `dataset/statistics.py`, outside the report's cited L42–66 range; the claim itself is true. The `tl` module's warnings on all-NaN removal (L444–460, matches) are automatic behaviour on a separate path, not a user choice, so they do not provide G2.14b either. Verdict ✗ confirmed.

- [imputation parameter and dispatch](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L416-L459)
- [t-test with nan_policy="omit", no warning](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L170-L182)
- [ignore_warning decorator at L27 of Statistics.diff_expression_analysis](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L27-L70)
- [tl module warns on all-NaN removal (separate path)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L444-L460)

## 3. MIS-UNB-LABELS: imputation is label-blind

`_imputation` (L187–235) reads and writes only `self.mat` and updates `self.preprocessing_info`; it never references `self.metadata`, the group column or any factor, and the imputers (SimpleImputer, KNNImputer, IterativeImputer) are fit on `self.mat.values` over all samples. The `Preprocess` constructor (L47–61) does hold `metadata`, confirming the report's contrast. The cited ranges match. Verdict ✓ confirmed.

- [_imputation operates only on self.mat](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L187-L235)
- [Preprocess constructor holds metadata and mat](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L47-L61)

## 4. MIS-PRV-MARK: no per-value observed/imputed marking

`PreprocessingStateKeys` (L16–40) contains `IMPUTATION = "Imputation"`, and `_imputation` stores only the method string there (L235; note the stored value is "k-Nearest Neighbor" for knn because `method` is reassigned at L212 — the report does not claim otherwise). No matrix column, result column or state key marks individual values as imputed; a repo-wide grep for imputed-flag identifiers found nothing beyond the commented-out `Plot.plot_imputed_values` (plotting.py L174–211, matches "commented out / not used"). Verdict ✗ confirmed.

- [preprocessing_info stores only the imputation method](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L232-L235)
- [PreprocessingStateKeys has no per-value flag](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L16-L40)
- [plot_imputed_values is commented out](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/plotting.py#L174-L211)

## 5. MIS-STD-TEST: all-missing edge case not exercised through imputation

The four tests at `test_dataset.py` L300–342 (`test_preprocess_imputation_mean_values`, `_median_values`, `_knn_values`, `_randomforest_values`) assert against known expected matrices, matching the cited range. Their input matrix has column "c" = [NaN, 10, NaN], i.e. no all-NaN column. `test_preprocess_drop_unmeasured_features` (L1051–1060, matches the citation) exercises the all-empty-column path via `drop_unmeasured_features` without imputation. Greps over the whole `tests/` tree (including `tests/gui/test_04_preprocessing.py`) found no test combining an all-NaN column with `imputation=`, so the all-NaN-removal branch of `_imputation` (L188–195) is not tested through the imputation path. Verdict ✗ confirmed.

- [imputation correctness tests against known values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L300-L342)
- [_imputation removes all-NaN protein groups in code](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L188-L195)
- [all-empty-column test exercises drop_unmeasured_features, not imputation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L1051-L1060)

## 6. Feature "matrix imputation": chain exists and is documented

`DataSet.preprocess` (dataset.py L170–198) accepts `imputation` and delegates to `Preprocess.preprocess` (preprocessing.py L364), whose docstring lists the four methods and dispatches to `_imputation` (L458–459); `_imputation` implements mean/median via SimpleImputer, knn via KNNImputer and randomforest via IterativeImputer, exactly as the implementation field states. The evidence range L187–235 shows this, and the documentation link `docs/data_preprocessing.md` L45–59 is the "Imputation" section describing the four methods. Confirmed.

- [DataSet.preprocess wrapper](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L198)
- [_imputation with the four methods](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L187-L235)
- [documentation: Imputation section](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L59)

## 7. Feature "kNN or random-forest imputation": present, with the report's own defect noted

`method == "knn"` uses `KNNImputer(n_neighbors=2, weights="uniform")` (L210–214) and `method == "randomforest"` uses `IterativeImputer` over `HistGradientBoostingRegressor` (L216–223); both are documented in `docs/data_preprocessing.md` L49–59. The label is satisfied (the kNN half unambiguously; the randomforest method exists and imputes). The implementation/label mismatch — gradient boosting behind a "Random Forest" name, with the docstring (L407–408) linking to `RandomForestRegressor` — is already listed by the report under Defects noticed and is verified there; it does not make the feature a false claim. Confirmed.

- [knn and randomforest branches](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L210-L223)
- [docstring links to RandomForestRegressor](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L407-L408)
- [documentation of kNN and Random Forest imputation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L49-L59)

# Not run

- No tool code was installed or executed (read-only adversary discipline), so all statements rest on source, docs and test inspection at the pinned commit; runtime behaviour was not checked.
- GitHub blob URLs were not fetched over the network; they were checked against the local clone at cfcaf9092a3b45b701d24519ac5be031032f5b06, which carries the same SHA as the URLs.