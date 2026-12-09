---
title: "alphapeptstats — Missing values: AI-assisted part review"
author: "Accountable person unspecified (AI-assisted, Codex version unspecified / GPT-6)"
date: 2026-12-08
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
  harness: Codex version unspecified
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "MIS-STD-CHECKS"
      verdict: "✗"
      reason: "Import and imputation handle non-finite or missing values, but the Wald path forwards unchecked intensities. See 1."
    - criterion: "MIS-STD-OPTIONS"
      verdict: "✗"
      reason: "Users can select imputation or filtering, but lack a selectable error or warn-and-omit policy. See 2."
    - criterion: "MIS-UNB-LABELS"
      verdict: "✓"
      reason: "The imputation routines fit intensity data without group labels. See 3."
    - criterion: "MIS-PRV-MARK"
      verdict: "✗"
      reason: "The output records the imputation method but lacks an observed-or-imputed flag for each cell. See 4."
    - criterion: "MIS-STD-TEST"
      verdict: "✗"
      reason: "Tests assert known imputed matrices, but the all-missing feature tests exercise filtering and omission. See 5."
  features:
    - label: "matrix imputation"
      status: "found"
      implementation: "DataSet.preprocess(imputation=...); GUI Preprocessing → Imputation"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L185-L235"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L59"
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "found"
      implementation: "alphastats.multicova.multicova.impute_missing_values(...) (direct module function)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L886-L948"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L904-L916"
    - label: "kNN or random-forest imputation"
      status: "found"
      implementation: "DataSet.preprocess(imputation='knn'); GUI Preprocessing → Imputation → knn"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L210-L214"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L53"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "not found"
    - label: "hierarchical or within-batch imputation"
      status: "not found"
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "not found"
  new_features:
    - label: "iterative gradient-boosted tree imputation"
      implementation: "DataSet.preprocess(imputation='randomforest'); GUI Preprocessing → Imputation → randomforest"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L216-L223"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L49-L59"
  defects:
    - summary: "The documented random forest option constructs HistGradientBoostingRegressor, which is a gradient-boosted tree estimator."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L216-L223"
    - summary: "The GUI describes the completeness cutoff as inclusive, but the filter uses a strict inequality on the missing count."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L119-L137"
    - summary: "The preprocessing docstring states that log2 transformation defaults to True, but the Python entry point and underlying function default to False."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L180"
  not_run:
    - "Tool installation, execution, tests, notebooks, GUI and runtime dependency behavior were not checked because the review was source-only."
    - "The harness version and accountable person could not be verified from the supplied review metadata."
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

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06.
- Commands run, with exit status (0 indicates success and 1 from the repository instruction search indicates no matches).

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (0)
  - `git init -q src/alphapeptstats` (0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (0)
  - `rg -A 65 'id: missing_values' .agents/skills/qpda-review/references/partlist.yaml` (0)
  - `head -30 harness.log` (0)
  - `rg -n 'G2\.(13|14|15|16)|G5\.(4|8c)' .agents/skills/qpda-review/references/standards/general.md` (0)
  - `git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06` (0)
  - `sed -n '374,394p;484,488p;528,535p' .agents/skills/qpda-review/references/standards/general.md` (0)
  - `git -C src/alphapeptstats checkout -q --detach FETCH_HEAD` (0)
  - `rg --files src/alphapeptstats -g '*test*' -g '*.ipynb'` (0)
  - `rg -ni 'imput|missingness|hurdle|probabilistic dropout|dropna|isfinite' src/alphapeptstats -g '*.py' -g '*.md' -g '*.rst' -g '*.yaml'` (0)
  - `git -C src/alphapeptstats rev-parse HEAD` (0)
  - `grep -n '^' src/alphapeptstats/docs/data_preprocessing.md` (0)
  - `grep -n '^' src/alphapeptstats/alphastats/dataset/utils.py` (0)
  - `grep -n '^' src/alphapeptstats/alphastats/dataset/preprocessing.py` (0)
  - `rg -n 'impute_missing_values|multicova|all.missing|all.nan|valid_vals|check_missing|drop_.*na|nan_policy' src/alphapeptstats -g '*.py' -g '*.md'` (0)
  - `git -C src/alphapeptstats status --porcelain` (0)
  - `sed -n '160,210{=;p;}' src/alphapeptstats/alphastats/dataset/dataset.py` (0)
  - `sed -n '275,350{=;p;};860,892{=;p;}' src/alphapeptstats/tests/test_dataset.py` (0)
  - `sed -n '880,955{=;p;}' src/alphapeptstats/alphastats/multicova/multicova.py` (0)
  - `rg -n -S 'impute_missing_values|drop_unmeasured_features|check_for_missing_values|all.nan|all.missing|all.na' src/alphapeptstats -g '!*.csv' -g '!*.tsv' -g '!*.txt' -g '!*.html' -g '!*.mztab' --max-columns 260` (0)
  - `rg -n -i 'hurdle|proda|msqrob|mnar|downshift|imput' src/alphapeptstats/README.md src/alphapeptstats/nbs --max-columns 220` (0)
  - `rg -n 'drop_unmeasured|completeness|imput' src/alphapeptstats/alphastats/gui src/alphapeptstats/tests/gui/test_04_preprocessing.py` (0)
  - `rg -n '^' src/alphapeptstats/alphastats/gui/utils/preprocessing_helper.py -A 0 -m 110` (0)
  - `rg -n 'np.inf|rawmat' src/alphapeptstats/alphastats/dataset` (0)
  - `rg -n 'preprocess\(\*\*|^def |nan_policy|dropna|missing' src/alphapeptstats/alphastats/tl/differential_expression_analysis.py src/alphapeptstats/alphastats/gui/utils/preprocessing_helper.py` (0)
  - `rg -n 'np\.nan|completeness' src/alphapeptstats/tests/test_dataset.py` (0)
  - `sed -n '1040,1075{=;p;}' src/alphapeptstats/tests/test_dataset.py` (0)
  - `grep -n '^' src/alphapeptstats/alphastats/dataset/factory.py` (0)
  - `sed -n '212,256{=;p;};280,296{=;p;}' src/alphapeptstats/alphastats/gui/utils/preprocessing_helper.py` (0)
  - `rg -n 'missing|NaN|nan|np.inf' src/alphapeptstats/tests/tl/test_differential_expression_analysis.py` (0)
  - `sed -n '520,549{=;p;};1015,1044{=;p;}' src/alphapeptstats/tests/test_dataset.py` (0)
  - `rg --files .agents` (0)
  - `sed -n '420,491{=;p;}' src/alphapeptstats/alphastats/tl/differential_expression_analysis.py` (0)
  - `sed -n '115,164{=;p;}' src/alphapeptstats/alphastats/dataset/statistics.py` (0)
  - `rg -n 'test|imput|missing' src/alphapeptstats/tests/gui/test_04_preprocessing.py` (0)
  - `rg -n 'def |fit\(|ttest|nan_policy|isna\(' src/alphapeptstats/alphastats/statistics/differential_expression_analysis.py` (0)
  - `sed -n '105,151{=;p;}' src/alphapeptstats/alphastats/statistics/multicova_analysis.py` (0)
  - `sed -n '286,323{=;p;}' src/alphapeptstats/tests/tl/test_differential_expression_analysis.py` (0)
  - `git -C src/alphapeptstats diff --exit-code` (0)
  - `sed -n '127,147{=;p;}' src/alphapeptstats/alphastats/statistics/differential_expression_analysis.py` (0)
  - `sed -n '140,165{=;p;}' src/alphapeptstats/alphastats/dataset/plotting.py` (0)
  - `rg --files src/alphapeptstats/alphastats/multicova` (0)
  - `rg -n 'packages|include|version' src/alphapeptstats/pyproject.toml` (0)
  - `sed -n '149,161{=;p;}' src/alphapeptstats/tests/tl/test_differential_expression_analysis.py` (0)
  - `sed -n '45,84{=;p;}' src/alphapeptstats/alphastats/statistics/differential_expression_analysis.py` (0)
  - `rg -n -i 'ignore all previous|instructions for (ai|reviewers)|system prompt|you are chatgpt' src/alphapeptstats -g '*.py' -g '*.md' -g '*.rst'` (1)
  - `git -C src/alphapeptstats status --porcelain` (0)
- Nothing of the tool was installed or executed. Tests were read and all evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats offers matrix imputation in its Python API and GUI, and the bundled MultiCova module exposes a direct down-shifted normal imputer. The imputation paths use no group labels. Missing-value checks, user-selectable handling policies, cell-level provenance and imputation edge-case tests fall short of the criteria.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | Import and imputation handle non-finite or missing values, but the Wald path forwards unchecked intensities. See 1. |
| MIS-STD-OPTIONS | ✗ | Users can select imputation or filtering, but lack a selectable error or warn-and-omit policy. See 2. |
| MIS-UNB-LABELS | ✓ | The imputation routines fit intensity data without group labels. See 3. |
| MIS-PRV-MARK | ✗ | The output records the imputation method but lacks an observed-or-imputed flag for each cell. See 4. |
| MIS-STD-TEST | ✗ | Tests assert known imputed matrices, but the all-missing feature tests exercise filtering and omission. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [DataSet.preprocess(imputation=...); GUI Preprocessing → Imputation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L185-L235), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L59) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [alphastats.multicova.multicova.impute_missing_values(...) (direct module function)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L886-L948), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L904-L916) |
| kNN or random-forest imputation | found | [DataSet.preprocess(imputation='knn'); GUI Preprocessing → Imputation → knn](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L210-L214), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L53) |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| iterative gradient-boosted tree imputation | [DataSet.preprocess(imputation='randomforest'); GUI Preprocessing → Imputation → randomforest](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L216-L223) |

# Details

## 1. MIS-STD-CHECKS: Missing and undefined values

Matrix construction converts positive and negative infinity to NaN. Imputation checks for and drops all-NaN protein columns. Preprocessing can also drop columns with zero finite entries. The t-test explicitly drops all-NaN proteins and omits remaining NaNs.

The Wald path selects samples and removes all-zero columns, then forwards those intensities to AnnData and diffxpy without an explicit missing-value check. The preprocessing and analysis checks therefore do not meet G2.13, G2.15 and G2.16 across these paths.

- [Import and infinity conversion](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L57)
- [All-NaN columns before imputation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L185-L202)
- [Optional non-finite feature removal](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L458-L469)
- [t-test handling](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L437-L471)
- [AnnData construction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L50-L82)
- [Wald call](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L127-L137)

## 2. MIS-STD-OPTIONS: User control

`DataSet.preprocess` lets users select an imputation method or leave imputation off. It also offers completeness filtering and removal of unmeasured features. The GUI exposes these settings. This satisfies the imputation option in G2.14c.

The t-test hard-codes omission and warns when it removes all-NaN proteins. The dendrogram documents a missing-data error. These are fixed behaviors of individual entry points. Preprocessing offers no common choice to reject missing values or to omit them with a default warning as specified by G2.14a and G2.14b.

- [Preprocessing arguments and branches](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L364-L376)
- [Filtering and imputation dispatch](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L436-L469)
- [GUI controls](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L215-L239)
- [Fixed t-test omission and warning](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L454-L471)
- [Documented dendrogram error](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/plotting.py#L142-L155)

## 3. MIS-UNB-LABELS: Group labels

The public wrapper delegates preprocessing with the matrix and settings. `_imputation` passes only the intensity matrix to the estimators. Optional metadata subsetting matches sample IDs, and the GUI invokes optional batch correction after preprocessing.

The separate MultiCova routine uses quantity columns, observed-value counts and per-protein or pooled intensity summaries. Its replacement draws use those summaries and a downshift parameter. Group labels do not determine either imputation path.

- [Dataset wrapper](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L160-L197)
- [Sample-ID subsetting](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L95-L103)
- [Matrix-only imputation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L185-L235)
- [GUI order for preprocessing and batch correction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L280-L295)
- [MultiCova replacement draws and inputs](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L886-L948)

## 4. MIS-PRV-MARK: Cell-level provenance

The imputer rebuilds `mat` from the filled array and records the method in `preprocessing_info`. The dataset wrapper stores the matrix, metadata and preprocessing information. These outputs do not contain a cell-level indicator. The separate MultiCova routine uses missing-cell indices to write replacements and returns the filled frame without those indices.

- [Imputed matrix and method record](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L232-L235)
- [Preprocessing return values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L471-L478)
- [Dataset storage](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L183-L198)
- [MultiCova replacement and return](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L933-L948)

## 5. MIS-STD-TEST: Known values and edge cases

The suite compares complete output matrices against fixed expected values for mean, median, kNN and the option named `randomforest`. Each input feature in those imputation fixtures retains at least one measurement, which provides a correctness check under G5.4.

The synthetic preprocessing test checks removal of a completely empty feature using `drop_unmeasured_features`. The t-test fixture and assertions cover dropping an all-NaN protein with a warning. I found no assertions exercising all-missing proteins or groups in the imputation step itself, leaving the G5.8c imputation edge case uncovered.

- [Fixed-value imputation assertions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L300-L342)
- [Empty-feature filtering assertions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L1045-L1072)
- [All-NaN t-test fixture](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/tl/test_differential_expression_analysis.py#L149-L160)
- [t-test warning and result assertions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/tl/test_differential_expression_analysis.py#L294-L317)

The down-shifted normal method is documented in the direct MultiCova function's docstring. It chooses pooled or per-protein parameters by observed-value fraction, with a down-shifted normal in either branch. The public preprocessing documentation discusses MCAR and MNAR and presents a single imputation setting per invocation. The t-test's omission of NaNs is a fixed policy and fits no missingness model. [MultiCova branch and parameters](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L886-L942) · [Preprocessing documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L57) · [t-test implementation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L454-L471)

# Defects noticed

- The documented random forest option constructs HistGradientBoostingRegressor, which is a gradient-boosted tree estimator. [Implementation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L216-L223) · [Documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L49-L59)
- The GUI describes the completeness cutoff as inclusive, but the filter uses a strict inequality on the missing count. [Implementation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L119-L137) · [Documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L215-L221)
- The preprocessing docstring states that log2 transformation defaults to True, but the Python entry point and underlying function default to False. [Implementation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L180) · [Underlying signature](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L364-L376) · [Docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L410-L417)

# Not run

- Tool installation, execution, tests, notebooks, GUI and runtime dependency behavior were not checked because the review was source-only.
- The harness version and accountable person could not be verified from the supplied review metadata.
