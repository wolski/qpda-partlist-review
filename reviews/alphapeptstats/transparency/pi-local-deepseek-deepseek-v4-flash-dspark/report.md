---
title: "alphapeptstats — Transparency: AI-assisted part review"
author: "W. Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: "2026-12-08"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "The tool filters and imputes, but records only step-level counts; no per-value history (observed, filtered, imputed) is stored. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "Processing steps and their parameters are recorded in preprocessing_info, returned with the DataSet and displayed/downloadable. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✓"
      reason: "Reproduction notebooks and the example data they need are in the repository. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: "not found"
    - label: automated per-step visual QC
      status: "unclear"
      implementation: "Data Overview page auto-renders raw vs processed intensity distributions and a sample histogram; Preprocessing page shows the workflow diagram and the preprocessing status"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/03_Data%20Overview.py#L31-L51"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/04_Preprocessing.py#L62-L69"
      note: "Visual QC exists and is automatic (before/after intensity distribution per sample, sample histogram, workflow/status), but it is a dataset-level before/after, not a QC plot generated at each processing step; a TODO in the preprocessing page still asks for a before/after preprocessing comparison plot."
    - label: analysis report (HTML or PDF)
      status: "not found"
  new_features: []
  defects:
    - summary: "batch_correction changes the data matrix without recording its parameters in preprocessing_info."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L361"
  not_run:
    - "Could not verify which specific figures/claims of the AlphaPeptStats publication (Krismer et al. 2023, Bioinformatics btad461) the reproduction notebooks correspond to, because the paper itself is not in the repository; only that reproduction notebooks and the example data they need are present was checked."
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

qpda-review, from local plugin at <repository>/skills/qpda-review (commit not tracked).

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06.
- Commands run, verbatim, with their exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/alphapeptstats rev-parse HEAD` (exit 0) -> cfcaf9092a3b45b701d24519ac5be031032f5b06
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats records the preprocessing steps and their parameters in a `preprocessing_info` dictionary that is returned with the dataset and displayed in the GUI, and it ships reproduction notebooks with the example data, so step provenance and reproducibility are met. However, the tool keeps only the raw matrix and step-level counts: it does not mark each individual value as observed, filtered or imputed, and it produces no consolidated analysis report; automated visual QC exists as a dataset-level before/after view rather than per step.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | No per-value history (observed, filtered, imputed) is recorded; only step-level counts and the raw matrix are kept. See 1. |
| TRN-PRV-STEP | ✓ | Processing steps and their parameters are recorded in preprocessing_info and returned with the output. See 2. |
| TRN-STD-REPRO | ✓ | Reproduction notebooks and the example data are in the repository. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | not found | |
| automated per-step visual QC | unclear | [Data Overview page](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/03_Data%20Overview.py#L31-L51), [Preprocessing page status/workflow](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/pages_/04_Preprocessing.py#L62-L69) |
| analysis report (HTML or PDF) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. TRN-PRV-VALUE: per-value history is not recorded

The output of AlphaPeptStats is the `DataSet` object, whose processed matrix `mat` is produced by the `Preprocess` class. The `_imputation` method replaces the entire matrix with imputed values (`self.mat = pd.DataFrame(imputation_array, ...)`) and only records the chosen method in `preprocessing_info`; it never stores which individual cells were imputed. Filtering is likewise recorded only as counts (number of protein groups removed) in `preprocessing_info`, not as a per-value flag. The raw matrix `rawmat` is kept alongside `mat`, but it does not distinguish filtered from imputed values. A `plot_imputed_values` helper that would separate imputed from observed values exists only as a commented-out TODO, so per-value provenance is not offered.

- [preprocessing.py `_imputation` (imputes and overwrites the matrix; records only the method)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L185-L235)
- [preprocessing.py `_filter` and `_remove_na_values` (record counts only)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L105-L183)
- [plotting.py commented-out `plot_imputed_values`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/plotting.py#L174-L205)
- [dataset.py keeps `rawmat` and `mat` as separate attributes](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L102-L106)

## 2. TRN-PRV-STEP: steps and parameters are recorded with the output

`Preprocess.init_preprocessing_info` initialises a `preprocessing_info` dictionary that is then updated by each processing step: contaminations removed (and the column list), data-completeness cutoff and number removed, log2-transform flag, normalisation method, imputation method, zero-replacement flag, drop-unmeasured-features count and the number of protein groups/samples. `DataSet.preprocess()` returns this dictionary and stores it as `self.preprocessing_info`, so it travels with the dataset. In the GUI it is displayed on the Preprocessing page and included in the downloadable "analysis info" CSV together with the analysis parameters.

- [preprocessing.py `init_preprocessing_info` and step updates](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L63-L103)
- [preprocessing.py `preprocess` returns `self.mat, self.metadata, self.preprocessing_info`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L364-L480)
- [dataset.py stores `self.preprocessing_info`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L102-L106)
- [analysis_helper.py downloads analysis info including preprocessing info](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis_helper.py#L215-L234)
- [preprocessing_helper.py `display_preprocessing_info`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L298-L310)

## 3. TRN-STD-REPRO: reproduction code is available (G1.5)

G1.5 asks that the software include code to reproduce results forming the basis of performance claims in associated publications. The repository ships three Jupyter notebooks under `nbs/` that reproduce analyses on public benchmark data, and the input data they load is checked into `testfiles/`. The README cites the AlphaPeptStats publication (Krismer et al. 2023). The `ramus_2016.ipynb` notebook reproduces the ROC-curve comparison of imputation/normalisation settings on the Ramus 2016 spiked-in dataset, which is an accuracy/performance comparison; `liu_2019.ipynb` and `getting_started.ipynb` reproduce a workflow on MaxQuant data. The MaxQuant example data (`proteinGroups.txt`, `metadata.xlsx`) is present in `testfiles/maxquant`.

- [README citation of the publication](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/README.md#L178-L182)
- [nbs/ramus_2016.ipynb (ROC curve comparison of preprocessing settings)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L5708-L5712)
- [nbs/liu_2019.ipynb (reproduce the Liu et al. analysis)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/liu_2019.ipynb#L9-L12)
- [nbs/getting_started.ipynb (workflow example)](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/getting_started.ipynb#L26-L30)

# Defects noticed

- `batch_correction` modifies `self.mat` (via pyComBat) but never updates `preprocessing_info`, so a processing step and its parameters are not recorded with the output, contradicting the step-provenance design. See [preprocessing.py `batch_correction`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L341-L361).

# Not run

- Could not verify which specific figures/claims of the AlphaPeptStats publication (Krismer et al. 2023) the reproduction notebooks correspond to, because the paper itself is not in the repository; only that reproduction notebooks and the example data they need are present was checked.

