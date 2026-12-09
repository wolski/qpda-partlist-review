---
title: "alphapeptstats — Transparency: AI-assisted part review"
author: "QPDA part-review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: transparency
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "Imputation overwrites the matrix without keeping any per-value mask, and filtering is recorded only as aggregate counts; the one function that could show imputed values is commented out. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✗"
      reason: "A preprocessing_info dict records most steps and their method names and is displayed and downloadable in the GUI, but batch correction — a step the GUI offers — is never recorded, and imputation hyperparameters are hard-coded and unrecorded. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "Reproduction notebooks for two external datasets exist, but none is linked to the tool's publication, the Ramus notebook calls a plot_volcano parameter that is commented out at this commit, and its input files are not shipped. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: "not found"
    - label: automated per-step visual QC
      status: "unclear"
      note: "The GUI's Data Overview page automatically renders intensity distributions (raw and post-preprocessing) and per-sample histograms, and the API docs call that page 'Data exploration and quality control', but the QC views are not attached to individual preprocessing steps; a TODO in the Preprocessing page asks for a before/after comparison plot. The row is only partly matched."
    - label: analysis report (HTML or PDF)
      status: "not found"
  new_features:
    - label: processing-step and parameter provenance record
      implementation: "DataSet.preprocessing_info dict, populated by Preprocess.preprocess(); displayed by display_preprocessing_info() and offered for download as 'analysis_info__<name>.csv' by _show_button_download_analysis_and_preprocessing_info()"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L63-L88"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L298-L310"
  defects:
    - summary: "nbs/ramus_2016.ipynb calls DataSet.plot_volcano(compare_preprocessing_modes=True), but that parameter and the helper it would invoke are commented out in dataset.py at this commit, so the notebook cannot run as shipped."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L5640 and https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L383"
  not_run:
    - "The tool, its notebooks and its tests were not installed or executed (review rule); the Ramus notebook failure is established from source inspection, not from a run."
    - "The associated publication (doi:10.1093/bioinformatics/btad461) was not fetched (network limited to cloning the tool's repositories), so which results form the paper's performance claims and whether the shipped notebooks correspond to them could not be verified."
    - "The hosted Streamlit GUI (linked from the README) was not inspected."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: transparency
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Commands run, verbatim, with their exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD && git -C src/alphapeptstats rev-parse HEAD` (exit 0)
  - `ls`, `rg`, `grep -n`, `nl -ba ... | sed -n`, `find`, `wc` over the clone for mapping and line-numbered reads (all exit 0)
  - `python3 -c` reading the `nbs/*.ipynb` JSON files to read notebook cells as text (exit 0); no tool code was imported or executed
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats is a Python package with a Streamlit GUI whose transparency story rests on a `preprocessing_info` dictionary: it records which preprocessing steps ran, with which method, and how many protein groups were removed, and the GUI displays it and offers it as a downloadable "analysis info" CSV. What is missing is per-value provenance (imputed values are indistinguishable after imputation, and the only plotting code for them is commented out), complete step recording (batch correction leaves no trace), automated per-step QC, an analysis report, and reproduction code that is both linked to the publication and runnable at this commit.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | No per-value history: imputation replaces the matrix with no mask; filtering recorded only as counts. See 1. |
| TRN-PRV-STEP | ✗ | Most steps and parameters are recorded in `preprocessing_info` and downloadable, but batch correction is unrecorded and imputation hyperparameters are hard-coded. See 2. |
| TRN-STD-REPRO | ✗ | Notebooks for two external datasets exist but are unlinked to the paper, one is broken at this commit, and its data files are absent. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | not found | |
| automated per-step visual QC | unclear | The Data Overview GUI page auto-renders raw and post-preprocessing intensity distributions and sample histograms ([03_Data Overview.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/03_Data%20Overview.py#L27-L51), [docs](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/gui.rst#L23)), but not per preprocessing step; a TODO at [04_Preprocessing.py#L69](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/04_Preprocessing.py#L68-L69) asks for a before/after comparison plot. Partial match only. |
| analysis report (HTML or PDF) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| processing-step and parameter provenance record | [`preprocessing_info` dict + "Download analysis info as .csv"](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L234) |

# Details

## 1. TRN-PRV-VALUE: per-value history (observed, filtered, imputed)

The tool performs filtering (contaminant removal, data-completeness cut-off, sample subsetting) and imputation (mean, median, kNN, random forest), so the criterion applies. I read the whole of `alphastats/dataset/preprocessing.py`. Filtering removes rows/columns from the matrix and records only aggregate information in `preprocessing_info` (e.g. `NUM_REMOVED_PG_DUE_TO_CONTAMINATION`, `NUM_PG_REMOVED_DUE_TO_DATA_COMPLETENESS_CUTOFF`); no list or mask of removed entities is kept. Imputation (`_imputation`, lines 187–235) fits a scikit-learn imputer, replaces `self.mat` wholesale with the imputed array, and records only the method name under `IMPUTATION`. Nothing downstream can tell an imputed value from an observed one: a repository-wide search for imputation masks found no such structure, and the only code that distinguished imputed from original values — `Plot.plot_imputed_values` in `alphastats/dataset/plotting.py` — is entirely commented out with the marker "TODO not used" (lines 174–198). The Python API's result objects (`diff_expression_analysis`, `tukey_test`, etc.) return plain DataFrames that carry no provenance columns either. Per-value provenance is therefore not offered.

- [PreprocessingStateKeys and init_preprocessing_info](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L16-L88)
- [_imputation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L187-L235)
- [_filter (aggregate counts only)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L148-L183)
- [commented-out plot_imputed_values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/plotting.py#L174-L198)

## 2. TRN-PRV-STEP: each processing step and its parameters recorded with the output

`Preprocess.init_preprocessing_info` initialises a dictionary keyed by `PreprocessingStateKeys` (lines 63–88), and each preprocessing substep updates it: contaminant removal (columns, count), zero replacement, log2 transformation, normalization method, imputation method, completeness cut-off and removed count, dropped unmeasured features, and final matrix dimensions. `DataSet` holds this dict as the `preprocessing_info` attribute (dataset.py line 106), the GUI's Preprocessing page displays it as a table (04_Preprocessing.py lines 62–66 via `display_preprocessing_info`), and every analysis display offers a "Download analysis info as .csv" button that bundles the preprocessing info with the analysis parameters for plotting analyses (analysis_helper.py lines 139–142 and 210–234); the new differential-expression result object also carries the dict as its `preprocessing` attribute (analysis.py lines 595–601, result.py lines 37–66). Tests assert the dict is updated by filtering (tests/test_dataset.py lines 111–124).

Two gaps keep this from "each processing step and its parameters". First, batch correction — offered as a preprocessing step in the GUI (`PREPROCESSING_STEPS.BATCH`, executed in `run_preprocessing`, preprocessing_helper.py lines 293–295) — never touches `preprocessing_info`: `Preprocess.batch_correction` returns the corrected matrix and `DataSet.batch_correction` assigns it without recording the batch column or the method (dataset.py lines 211–213, preprocessing.py lines 337–361). Second, imputation and normalization parameters are largely hard-coded rather than recorded: kNN uses a fixed `n_neighbors=2` and the random-forest imputer fixed `max_depth=10, max_iter=100` (preprocessing.py lines 210–223), none of which appear in the record; only the method label is stored. Additionally, for the new (non-plotting) analyses the downloadable analysis-info CSV contains only analysis parameters, not the preprocessing info (analysis_helper.py lines 227–228), even though the result object holds it. The design records a good deal, but not every step and not every parameter.

- [init_preprocessing_info](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L63-L88)
- [DataSet keeps preprocessing_info](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L102-L106)
- [batch_correction records nothing](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L211-L213)
- [GUI displays preprocessing status](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/04_Preprocessing.py#L62-L66)
- [Download analysis info as .csv](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L210-L234)
- [DEA result carries preprocessing info](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L595-L601)
- [test asserting preprocessing_info update](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L111-L124)

## 3. TRN-STD-REPRO: code to reproduce the publication's results (G1.5)

The tool's publication is Krismer et al. 2023, Bioinformatics (README lines 178–182; CITATION.cff preferred citation). The repository ships three notebooks under `nbs/`: `getting_started.ipynb` (an API tutorial), `liu_2019.ipynb` and `ramus_2016.ipynb`. The latter two reproduce analyses of external datasets: Liu et al. 2019 (NAFLD plasma proteome, using the bundled `testfiles/maxquant/proteinGroups.txt` and `metadata.xlsx`) and Ramus et al. 2016 (UPS spike-in, including a ROC-curve comparison of imputation/normalization settings — plausibly the kind of benchmark behind a tool paper's claims). Three observations weigh against the criterion. First, nothing in the repository links either notebook to the paper or to specific figures/claims; the README mentions only the tutorial notebook. Second, the Ramus notebook calls `ds.plot_volcano(..., compare_preprocessing_modes=True)` (nbs/ramus_2016.ipynb line 5640), but that parameter and the `_compare_preprocessing_modes` helper it needs are commented out in `dataset.py` at this commit ("TODO reimplement", dataset.py lines 383 and 408–413), so the notebook as shipped cannot run. Third, the Ramus notebook reads `ProteinGroups.txt`, `metadata.csv` and `Supplementary Table 1.xlsx` from its working directory; none of these files is present in the repository (verified by `find`), so even a fixed notebook would lack its inputs. G1.5 asks for *all* code necessary to reproduce the results behind the performance claims; the repository provides partially runnable example analyses of external data, not a verifiable reproduction path for the paper.

- [README citation of the publication](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L178-L182)
- [Ramus notebook calling the removed parameter](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L5640)
- [parameter commented out in dataset.py](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L383)
- [commented-out _compare_preprocessing_modes](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L407-L415)

# Defects noticed

- `nbs/ramus_2016.ipynb` calls `DataSet.plot_volcano(compare_preprocessing_modes=True)` ([notebook L5640](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L5640)), but the parameter and the helper it would dispatch to are commented out in [dataset.py L383 and L407-L415](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L383); the shipped notebook therefore contradicts the shipped code and cannot run as-is.

# Not run

- The tool, its notebooks and its tests were not installed or executed (review rule); the Ramus notebook failure is established from source inspection, not from a run.
- The associated publication (doi:10.1093/bioinformatics/btad461) was not fetched (network limited to cloning the tool's repositories), so which results form the paper's performance claims and whether the shipped notebooks correspond to them could not be verified.
- The hosted Streamlit GUI (linked from the README) was not inspected.