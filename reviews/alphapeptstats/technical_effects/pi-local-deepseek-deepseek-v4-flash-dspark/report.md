---
title: "alphapeptstats — Technical-effect correction: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: technical_effects
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "Primary reference is present (pyComBat) but the method's assumptions are not documented. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "Batch correction is applied without protecting biological differences and the corrected matrix feeds tests without accounting for the correction's degrees of freedom. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✗"
      reason: "batch_correction overwrites self.mat and no uncorrected (preprocessed) matrix is kept alongside. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "The only test asserts a single hardcoded value and is not a test against data with a known technical effect. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "found"
      implementation: "DataSet.batch_correction(batch) -> Preprocess.batch_correction(batch) (ComBat via pyComBat); GUI \"Batch correction\" step"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L361"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L350"
    - label: technical effects handled as a model term
      status: "unclear"
      note: "Statistics.ancova(covar) and Statistics.multicova_analysis(covariates) can take a metadata column (e.g. a batch column) as a covariate, but the tool's documentation frames them as general covariate analyses (statistics.py docstrings, docs/functions.rst) and never describes them as handling technical/batch effects; so the code only partly matches the row."
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects:
    - summary: "test_batch_correction references a batch column 'batch_artifical_added' that is not present in the metadata used by the test setup."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L781-L788"
    - summary: "batch_correction does not update preprocessing_info, so the correction step is not recorded with the dataset's preprocessing state."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L213"
    - summary: "Preprocess.preprocess whitelists a 'batch' keyword argument but never uses it; batch correction is instead a separate method, which can mislead callers."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L419-L423"
  not_run:
    - "Could not inspect binary .xlsx metadata files (testfiles/alphapept/metadata.xlsx, testfiles/maxquant/metadata.xlsx, etc.) to confirm whether any carries a batch column; only text metadata files were read."
    - "Nothing of the tool was installed or executed; no test or example was run, so the failure of test_batch_correction is inferred from reading the code and the metadata, not confirmed by execution."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: technical_effects
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06.
- Commands run, verbatim, with their exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD && git -C src/alphapeptstats rev-parse HEAD` → exit 0, output `cfcaf9092a3b45b701d24519ac5be031032f5b06`.
  - Read-only inspection with `ls`, `find`, `grep`, `rg`, `nl`, `cat`, `head`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats offers exactly one technical-effect correction mechanism: a ComBat batch correction (via the third-party `pyComBat`) that replaces the analysis matrix, exposed through the `DataSet.batch_correction` method and a GUI "Batch correction" step. Because the method is the only one offered and it overwrites the corrected matrix, the four criteria are all unmet: the method has a primary reference but no documented assumptions, biological differences are not explicitly protected and the correction's degrees of freedom are not accounted for in downstream tests, uncorrected values are not kept, and the test is a single fixed-value assertion rather than a test against a known technical effect. Run-order drift correction is not offered.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | Primary reference (pyComBat) is present, but the method's assumptions are not documented. See 1. |
| TEC-UNB-BIOLOGY | ✗ | Batch correction does not protect biological differences, and the corrected matrix feeds tests without accounting for the correction's degrees of freedom. See 2. |
| TEC-PRV-RAW | ✗ | `batch_correction` overwrites `self.mat`; no uncorrected (preprocessed) matrix is kept alongside. See 3. |
| TEC-STD-TEST | ✗ | The only test asserts one hardcoded value and is not a test against data with a known technical effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [`DataSet.batch_correction` / `Preprocess.batch_correction`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L361) (ComBat via pyComBat), [GUI "Batch correction" step](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L293-L295); [docstring](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L350) |
| technical effects handled as a model term | unclear | `Statistics.ancova(covar)` and `Statistics.multicova_analysis(covariates)` can take a metadata column as a covariate, but are documented only as general covariate analyses, never as technical-effect handling. |
| run-order drift correction | not found | |

New features (no row yet):

None.

# Details

## 1. TEC-STD-DOC: documentation with primary reference and assumptions

The only technical-effect correction method in the tool is `Preprocess.batch_correction`, which calls the third-party `pyComBat` empirical-Bayes batch correction. Its docstring cites a primary reference (Behdenna et al. 2020, pyComBat), and the release notes (HISTORY.md) carry the same citation, so the G1.0 requirement to list a primary reference is met. However, the docstring states only "Correct for technical bias/batch effects" and describes the `batch` argument; it does not state the assumptions of the method (for example the additive batch-effect model, the empirical-Bayes shrinkage, or the need to supply biological covariates so they are preserved). The GUI help text is the bare phrase "Batch correction.", and no prose documentation page in the repository (e.g. `docs/data_preprocessing.md`) describes batch correction at all. The G1.3 requirement to clarify statistical terminology and assumptions is therefore not met for the method.

- [`Preprocess.batch_correction` docstring (primary reference, no assumptions)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L350)
- [Batch correction cited in release notes](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/HISTORY.md#L53)
- [GUI help text is only "Batch correction."](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L106-L108)
- [Preprocessing documentation page makes no mention of batch correction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L1-L9)

## 2. TEC-UNB-BIOLOGY: protection of biological differences and degrees of freedom

`Preprocess.batch_correction` builds the batch vector from the metadata and calls `pycombat(data=data, batch=series_of_batches)` with no covariates, so no biological variables are supplied to protect group structure. `DataSet.batch_correction` then overwrites `self.mat` with the corrected matrix, and that same matrix is used by the downstream differential-expression, ANOVA, Tukey and plotting methods (all read `self.mat`). The tool does not document that it accounts for the degrees of freedom consumed by the correction, and batch is not kept as a model term in those downstream tests — it is removed from the data via the correction.

- [`pycombat` call passes only data and batch (no biological covariates)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L352-L361)
- [`DataSet.batch_correction` overwrites `self.mat`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L213)
- [Downstream statistics are built on `self.mat`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L215-L221)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected ones

`Preprocess.batch_correction` returns only the corrected DataFrame, and `DataSet.batch_correction` assigns it to `self.mat`. No attribute holds the pre-correction, preprocessed-but-uncorrected matrix. `self.rawmat` is the raw input matrix built by `DataSetFactory.create_matrix_from_rawinput` (before any preprocessing), and `reset_preprocessing` returns to that raw matrix; neither preserves the uncorrected-but-preprocessed values that existed immediately before batch correction. Thus uncorrected values are not kept alongside the corrected ones.

- [`batch_correction` returns only the corrected matrix](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L359-L361)
- [`DataSet.batch_correction` replaces `self.mat`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L213)
- [`rawmat` is the raw input matrix, not the uncorrected preprocessed matrix](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L45-L51)

## 4. TEC-STD-TEST: tested against data with a known technical effect

`test_batch_correction` runs preprocessing, applies `batch_correction(batch="batch_artifical_added")`, and asserts that a single matrix element equals a hardcoded value (`np.isclose(150490495.32554176, first_value)`). The accompanying comment explicitly says it does not verify that the correction worked ("TODO: check if batch correction worked, but not by np.isclose, as this will change whenever something else about preprocessing is changed"). It is a fixed-value regression assertion, not a parameter-recovery test against data generated with a known technical effect (G5.6), and it does not demonstrate that the correction recovers a known batch effect (G5.4).

- [`test_batch_correction` asserts one hardcoded value](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L781-L788)

# Defects noticed

- `test_batch_correction` (tests/test_dataset.py:781-788) references a batch column `batch_artifical_added` that is not present in `testfiles/alphapept/metadata.csv` (which contains only `sample` and `disease` columns), the metadata used by `TestAlphaPeptDataSet.setUp`; on reading the code, `batch_correction` would raise a KeyError when looking up that column. This was inferred by reading the code and the metadata, not by running the test.
- `batch_correction` (dataset.py:211-213, preprocessing.py:341-361) does not update `preprocessing_info`, so the batch-correction step is not recorded in the dataset's preprocessing state even though other preprocessing steps are.
- `Preprocess.preprocess` whitelists a `batch` keyword argument (preprocessing.py:419-423) but never uses it; batch correction is instead a separate `batch_correction` method. A caller passing `batch` to `preprocess` would get no correction and no warning.

# Not run

- Could not inspect the binary `.xlsx` metadata files (e.g. `testfiles/alphapept/metadata.xlsx`, `testfiles/maxquant/metadata.xlsx`) to confirm whether any carries a `batch_artifical_added` column; only text metadata files were read with the allowed read-only commands.
- Nothing of the tool was installed or executed, and no test or example was run; the behaviour of `test_batch_correction` (whether it passes or fails) is inferred from reading the code and the metadata, not confirmed by execution.
