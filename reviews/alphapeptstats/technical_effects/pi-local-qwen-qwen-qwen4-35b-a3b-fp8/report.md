---
title: "alphapeptstats — Technical-effect correction: AI-assisted part review"
author: "QPDA review pipeline (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "pyComBat is cited only in a code docstring with an open TODO about transparency; no assumptions are documented and the narrative docs never mention batch correction. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "ComBat is called without biological covariates and downstream tests on the corrected matrix do not account for the correction; a model-term route (ANCOVA/MultiCova) exists but does not repair the correction path. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "The untouched raw matrix is kept as DataSet.rawmat while batch correction replaces only DataSet.mat. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "The only batch-correction test checks one hard-coded matrix value and its own TODO admits it does not check whether correction worked; no known-technical-effect recovery test exists. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: found
      implementation: "DataSet.batch_correction(batch); GUI preprocessing 'Batch' selectbox"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L361"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/dataset.rst#L25-L29"
    - label: technical effects handled as a model term
      status: found
      implementation: "DataSet.ancova; DataSet.multicova_analysis; GUI ANCOVA analysis widget"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L95-L156"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L65-L71"
    - label: run-order drift correction
      status: not found
  new_features: []
  defects:
    - summary: "Preprocess.preprocess whitelists a 'batch' keyword argument but never uses it, so batch passed to preprocess() is silently ignored; correction only happens via the separate batch_correction() call."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L419-L423"
  not_run:
    - "Could not verify that testfiles/maxquant/metadata.xlsx contains the column 'batch_artifical_added' used by test_batch_correction; xlsx is a binary archive and was not unpacked."
    - "Behavior of the external dependency combat==0.3.3 (pycombat) was not inspected; it is not part of the reviewed repository."
    - "Tests and the tool were not executed; all evidence is source-traced."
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

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Commands run, verbatim, with their exit status (all exit 0):
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD && git -C src/alphapeptstats rev-parse HEAD`
  - `ls src/alphapeptstats`
  - `grep -rn -i "batch" src/alphapeptstats/alphastats --include=*.py -l`
  - `grep -rn -i "batch\|combat\|drift" src/alphapeptstats/docs src/alphapeptstats/README.md` (and equivalents over `nbs/`, `tests/`, `requirements.txt`)
  - `nl -ba` reads of: `alphastats/dataset/preprocessing.py`, `alphastats/dataset/dataset.py`, `alphastats/dataset/statistics.py`, `alphastats/statistics/multicova_analysis.py`, `alphastats/multicova/multicova.py`, `alphastats/gui/utils/preprocessing_helper.py`, `alphastats/gui/utils/analysis.py`, `tests/test_dataset.py`, `docs/api_reference/dataset.rst`, `docs/api_reference/statistics.rst`, `docs/api_reference/other.rst`, `docs/functions.rst`, `docs/data_preprocessing.md`
  - `grep -rn -i "drift\|run.order\|run_order" src/alphapeptstats/alphastats --include=*.py` (no matches)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapeptstats offers batch-effect correction as a corrected matrix via a `DataSet.batch_correction()` wrapper around pyComBat (empirical-Bayes ComBat), selectable in the GUI from any metadata column, and it can handle technical effects as model terms through its ANCOVA and MultiCova covariate regression. The raw matrix is preserved untouched alongside the corrected one. However, the correction path is thinly documented (a docstring citation with an open TODO, nothing in the narrative docs), pyComBat is called without biological covariates so protection of group differences is not addressed, and the only test of batch correction checks a hard-coded scalar value while its own TODO admits it does not verify that correction worked.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | pyComBat cited only in a docstring (with a TODO on transparency); assumptions undocumented; narrative docs omit batch correction entirely. See 1. |
| TEC-UNB-BIOLOGY | ✗ | Correction does not receive biological covariates and downstream degrees of freedom are unaccounted; a model-term alternative exists but leaves the correction path unchanged. See 2. |
| TEC-PRV-RAW | ✓ | `DataSet.rawmat` keeps the untouched matrix; `batch_correction` replaces only `DataSet.mat`. See 3. |
| TEC-STD-TEST | ✗ | The single test asserts one hard-coded value and its TODO concedes it does not check correction against a known effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [DataSet.batch_correction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L361), [GUI Batch selectbox](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L241-L244), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/dataset.rst#L25-L29) |
| technical effects handled as a model term | found | [DataSet.ancova / DataSet.multicova_analysis](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L95-L156), [GUI ANCOVA widget](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L510-L540), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L65-L71) |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. TEC-STD-DOC: primary references and assumptions per method

The matrix-level correction is `Preprocess.batch_correction`, which imports `pycombat` from the `combat` package (pinned as `combat==0.3.3` in `requirements.txt`) and calls it with the metadata column named by `batch`. Its docstring carries the primary reference (Behdenna et al. 2020, pyComBat) but sits directly under a `TODO` asking whether the employed methods and citations should be made transparent in the UI, and no assumptions of the method (e.g. location/scale adjustment, empirical-Bayes shrinkage, the requirement of a batch column per sample) are stated anywhere. The narrative documentation of preprocessing (`docs/data_preprocessing.md`) lists contamination removal, normalization, imputation and subsetting, but never mentions batch correction. The only in-repo documentation of the entry point is the autodoc-generated API reference (`docs/api_reference/dataset.rst` pulls in `alphastats.dataset.preprocessing` and `alphastats.dataset.dataset` with `:members:`), which renders that docstring. On the model-term side, `Statistics.ancova` documents itself only as a "Wrapper around pingouin.ancova" with a link, and `MultiCovaAnalysis`/`multicova.full_regression_analysis` carry no primary reference at all (the module header only says "code taken from Isabel Bludau - multicova"). So a primary reference exists for one of the methods (in a docstring, with an open TODO) and assumptions are not documented for any method, and the documented design (narrative docs) does not present the correction at all. G1.0 is met only nominally and G1.3 (clarified statistical terminology) is not met: "batch effect", "technical bias" and the ComBat model are never defined.

- [Preprocess.batch_correction with citation and TODO](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L361)
- [docs/data_preprocessing.md (no mention of batch correction)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L1-L14)
- [docs/api_reference/dataset.rst (autodoc of preprocessing and dataset modules)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/dataset.rst#L6-L29)
- [Statistics.ancova docstring (wrapper reference only)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L95-L104)
- [multicova module header (no citation)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L18-L20)
- [combat pinned in requirements.txt](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/requirements.txt#L2)

## 2. TEC-UNB-BIOLOGY: protection of biology and degrees of freedom

Whether group labels enter the correction step: they do not, and that is the gap. `batch_correction` transposes the matrix, extracts only the batch column from metadata, and calls `pycombat(data=..., batch=...)` with no biological design/covariate argument, so the empirical-Bayes step has no group information and cannot protect biological differences. The corrected matrix then replaces `self.mat` (`DataSet.batch_correction` assigns `self.mat = ...batch_correction(batch)`), and every downstream test (`diff_expression_analysis`, ANOVA, etc.) is computed on this corrected matrix; nothing in `preprocessing_info` or the downstream calls records the correction, so no degrees of freedom consumed by ComBat are propagated to the tests. What is met: the tool does offer the parenthetical alternative of handling a technical factor as a model term instead — `DataSet.ancova` (a metadata column as covariate with pingouin) and `DataSet.multicova_analysis` (per-protein regression on all covariates, with permutation-based FDR), both of which accept any metadata column, batch included, and the GUI exposes ANCOVA. Half-met therefore gets ✗: the model-term route exists, but the documented correction path neither protects biology nor feeds its degrees of freedom into testing.

- [batch_correction calls pycombat with batch only](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L352-L361)
- [DataSet.batch_correction replaces self.mat](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L213)
- [GUI runs batch_correction after preprocess without recording it in preprocessing_info](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L280-L295)
- [Model-term route: Statistics.ancova](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L95-L121)
- [Model-term route: MultiCovaAnalysis.calculate -> multicova.full_regression_analysis](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/multicova_analysis.py#L132-L155)

## 3. TEC-PRV-RAW: uncorrected values kept

`DataSet.__init__` stores two matrices side by side: `self.rawmat` (the initial matrix from the loader, built once in `_get_init_dataset`) and `self.mat` ("Processed data matrix ... All computations are performed on this matrix"). `batch_correction` on the DataSet only rebinds `self.mat`; `rawmat` is never reassigned outside construction and `reset_preprocessing` (which restores both from `_get_init_dataset`) — grep for `rawmat` in `dataset.py` shows writes only at construction (L102-103), inside `_get_init_dataset` (L124, L135), and the reset (L203); the remaining use (L537) is a read passed to the Plot object. So the uncorrected matrix is kept alongside the batch-corrected one for the lifetime of the DataSet. Note the caveat that `rawmat` is the pre-preprocessing matrix, so it also predates normalization, log2 transformation and imputation, not just the batch correction; it is still the uncorrected original, which is what the criterion asks for.

- [DataSet stores rawmat and mat side by side](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L102-L106)
- [batch_correction touches only self.mat](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L213)
- [reset_preprocessing restores both matrices](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L200-L209)

## 4. TEC-STD-TEST: correction tested against data with a known technical effect

The only test that exercises batch correction is `test_batch_correction` in `TestMaxQuantDataSet`: it preprocesses the MaxQuant test dataset and calls `self.obj.batch_correction(batch="batch_artifical_added")`, then asserts that the first matrix value equals the hard-coded scalar `150490495.32554176`. The test's own comment states it does not check whether batch correction worked ("TODO: check if batch correction worked, but not by np.isclose, as this will change whenever something else about preprocessing is changed"), and the column name suggests a batch label added to the test metadata, but no data with a known technical effect is constructed and no recovery or comparison against a reference implementation is asserted (G5.4 correctness against a known effect: not met; G5.6 parameter recovery: absent). The surrounding tests (`test_ancova`, `test_multicova_analysis_invalid_covariates`) likewise pin stored values of the covariate models rather than test recovery of an injected effect, and no test constructs simulated batch-affected data. So the criterion is not met: the documented design tests the correction only as a value-pinned smoke test.

- [test_batch_correction with its TODO](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L781-L788)
- [test_ancova (stored-value assertion)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L553-L562)
- [test_multicova_analysis_invalid_covariates](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L790-L801)

# Defects noticed

- `Preprocess.preprocess` explicitly whitelists `"batch"` as a permitted keyword argument (raising `ValueError` for anything else), but the body never reads `kwargs["batch"]`; a user passing `batch="..."` to `preprocess()` gets no correction and no error. The GUI works around this by calling `batch_correction` as a separate step after `preprocess`. Evidence: [preprocessing.py L419-L423](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L419-L423) vs the body through [L478](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L427-L478).
- The batch column fed to `batch_correction` is not recorded in `preprocessing_info` (no corresponding state key exists in [PreprocessingStateKeys](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L16-L40)), so neither the API's provenance dict nor the GUI's preprocessing-info display shows that or which batch column was corrected.

# Not run

- Could not verify that `testfiles/maxquant/metadata.xlsx` contains the column `batch_artifical_added` used by `test_batch_correction`; the file is a binary xlsx archive and was not unpacked under the read-only inspection rules.
- The behavior of the external dependency `combat==0.3.3` (`pycombat`) was not inspected; it is not part of the reviewed repository and was not installed or run.
- No tests, scripts, examples or builds of the tool were executed; verdicts rest on reading documentation, source and test files only.