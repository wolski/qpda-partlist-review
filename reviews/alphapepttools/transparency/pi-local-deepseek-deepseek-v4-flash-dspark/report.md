---
title: "alphapepttools — Transparency: AI-assisted part review"
author: "AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: transparency
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "not claimed"
      reason: "The output does not record per-value history (observed/filtered/imputed). See 1."
    - criterion: TRN-PRV-STEP
      verdict: "not claimed"
      reason: "Processing steps and their parameters are not recorded with the output. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✓"
      reason: "Study and supplementary notebooks, with downloadable data, reproduce the publication analyses. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: "not found"
    - label: automated per-step visual QC
      status: "not found"
    - label: analysis report (HTML or PDF)
      status: "not found"
  new_features:
    - label: "quality-control metrics recorded with the data"
      implementation: "at.metrics.calculate_qc_metrics"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/sample_and_feature_level.py#L212-L241"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L56-L66"
  defects: []
  not_run:
    - "Could not verify that the external data URLs in src/alphapepttools/data/datasets.yaml are live/accessible; that would require downloading, which was not done."
    - "Could not run the study/supplementary notebooks to confirm they reproduce the preprint results; the tool's code is never executed."
    - "Could not access the associated preprint to confirm exactly which results/performance claims it makes and whether the repository notebooks cover all of them."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: transparency
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (path `<repository>/skills/qpda-review`); commit unknown.

# Method

- Components cloned: `alphapepttools` at `a72c02b051954b2bc63b8b3abf89d58c2fad7445`.
- Commands run, verbatim, with exit status:
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` → exit 0
  - `git -C src/alphapepttools rev-parse HEAD` → exit 0, printed `a72c02b051954b2bc63b8b3abf89d58c2fad7445`
  - Read-only inspection: `find`, `grep -rniE`, `nl -ba`, `sed -n`, `python3 -c` (to print markdown/code cells of notebooks), `wc -l` → all exit 0.
- Nothing of the tool was installed or executed; tests, scripts, examples and notebooks were read, not run. All evidence is source-traced from files opened in this review.
- No files in the cloned repository were modified.

# Headline

The `transparency` part in alphapepttools is largely absent: the AnnData output does not record per-value provenance (observed/filtered/imputed) and does not record processing steps or their parameters, and there is no automated per-step visual QC nor an HTML/PDF analysis report. The one transparency-relevant capability that the tool does provide is a set of end-to-end study and supplementary notebooks (with data downloadable through `at.data.get_data`) that can reproduce the analyses and the scalability demonstration of its publication, so `TRN-STD-REPRO` is met while the two provenance criteria are not claimed.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | not claimed | The output does not record each value's history (observed/filtered/imputed). See 1. |
| TRN-PRV-STEP | not claimed | Processing steps and their parameters are not recorded with the output. See 2. |
| TRN-STD-REPRO | ✓ | Study/supplementary notebooks, with downloadable data, reproduce the publication analyses. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | not found | |
| automated per-step visual QC | not found | |
| analysis report (HTML or PDF) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| quality-control metrics recorded with the data | [at.metrics.calculate_qc_metrics](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/sample_and_feature_level.py#L212-L241), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L56-L66) |

# Details

## 1. TRN-PRV-VALUE: per-value history is not recorded

I looked for any mechanism that records, in the output, which individual values were observed, filtered or imputed. The AnnData object that the tool produces stores intensities in `.X` (or in layers); it does not carry a per-value mask or history.

- `pp.filter_data_completeness` writes, when `action="flag"`, a single boolean column `passed_threshold_missing_values` into `adata.var` — a per-feature flag, not a per-value record. When `action="drop"` it subsets the matrix and returns a filtered copy without recording which values were dropped.
  - [filter_data_completeness](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1048-L1228)
  - [flag writes a var column, not per-value provenance](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1215-L1223)
- The imputation functions replace missing entries in place and never record which entries were imputed. `_impute_gaussian` writes sampled values directly into `data[na_row_idxs, i]` and returns the array; the public wrappers assign it to `adata.X` or a layer without adding a mask or provenance column.
  - [_impute_gaussian](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L20-L71)
  - [impute_gaussian assigns to X/layer without provenance](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L75-L184)
- `pp.detect_special_values` returns a boolean mask of nonstandard positions but does not store it in the output object; it is a utility for the caller, not a recorded history.
  - [detect_special_values](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/transform.py#L17-L88)

Because the tool's design does not record a per-value history, this criterion is not claimed.

## 2. TRN-PRV-STEP: processing steps and parameters are not recorded

I searched for any provenance log, step record, or parameter store attached to the output. The preprocessing functions modify `adata.X`/layers and log to the console, but they do not append steps or parameters to the AnnData object.

- `adata.uns` is used for analysis results — metrics and PCA — not for a processing history. For example the metrics are stored under `adata.uns["metrics"]` and PCA variance under `adata.uns["variance_pca_*"]`.
  - [metrics stored in adata.uns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/feature_level.py#L380-L388)
  - [PCA variance stored in adata.uns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L174-L184)
- The study notebook for batch correction manually copies intermediate results into `adata.layers` to be able to reconstruct steps — a manual notebook practice, not a tool-provided step/parameter record.
  - [study_03: "we store the intermediate results in the `anndata.AnnData.layers` attribute"](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_03_biomarker_skin.ipynb#L342)
  - [study_03: manual layer copies](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_03_biomarker_skin.ipynb#L373-L374)

Because the tool's design does not record processing steps or their parameters with the output, this criterion is not claimed.

## 3. TRN-STD-REPRO: code to reproduce the publication results is available

The repository ships the analysis notebooks that back the tool's publication: five end-to-end study notebooks (`study_01`–`study_05`) and two supplementary notebooks, listed in the documentation.

- [docs/tutorials.md lists the end-to-end study notebooks](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/tutorials.md#L5-L35)
- [study_01 (Alzheimer CSF) downloads and analyses data via `apt.data.get_data`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L222-L226)
- [supplementary_02 (scalability demo) downloads the 9 GB PCA-N report via `apt.data.get_data`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_02_scalability-demo_PCAn.ipynb#L56-L56)

The data files that these notebooks consume are declared as downloadable entries in the data module, with URLs and citations.

- [albrecht_pcan (scalability dataset) in datasets.yaml](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/data/datasets.yaml#L140-L147)
- [bader2020_full_diann (study_01 dataset) in datasets.yaml](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/data/datasets.yaml#L48-L55)
- [pelsa_report_diann (study_02 dataset) in datasets.yaml](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/data/datasets.yaml#L94-L99)

This satisfies G1.5's requirement that the code needed to reproduce the results be included: the notebooks contain the analysis code and the data is fetched through a documented entry point. I could not run the notebooks (the tool is never executed) nor verify the external data URLs are reachable, and I could not inspect the preprint to confirm every claimed result is covered.

# Defects noticed

none

# Not run

- Could not verify that the external data URLs in `src/alphapepttools/data/datasets.yaml` are live/accessible; that would require downloading data, which was not done (network is restricted to cloning the tool).
- Could not run the study/supplementary notebooks to confirm they reproduce the preprint results; the tool's code and its notebooks are never executed.
- Could not access the associated preprint to confirm exactly which results/performance claims it makes and whether the repository notebooks cover all of them.
