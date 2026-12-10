---
title: "PrePAIReD — Transparency: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: transparency
  components:
    - name: PrePAIReD
      repository: https://github.com/Ralser-lab/PrePAIReD
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✓"
      reason: "The per-value mask files record each value as observed, filtered or imputed. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "Each processing step and its parameters are recorded with the output, in the per-step report and run history. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "The repository does not include the code or data needed to reproduce the results claimed in the associated bioRxiv preprint. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: found
      implementation: "Per-step mask files (data_XX_mask.tsv + data_XX_mask_description.tsv): created by module_filtering_long (create_mask, mask_description_df), updated by module_filtering_wide.update_mask and module_imputation.update_mask, saved by module_helper.save_mask/save_mask_description"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1114-L1187"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L665-L668"
    - label: automated per-step visual QC
      status: found
      implementation: "module_quality_assessment.py run for every step by the nextflow.nf QA phase, producing F01-F11 figures into report_folder/ with Figure_log.txt captions"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_quality_assessment.py#L3193-L3206"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L667-L687"
    - label: analysis report (HTML or PDF)
      status: found
      implementation: "report.py build_module_pdf/merge_pdfs run for every step by the nextflow.nf report phase, producing a cumulative report.pdf"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L529-L560"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L667-L676"
  new_features:
    - label: run record with code version, container image, settings and input checksums
      implementation: "workflow.onComplete -> writeRunHistory (run_history/) and env_log.txt / env_log.pdf (ENV_LOG)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L282-L334"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L703"
  defects:
    - summary: "filter_precursors_by_metadata uses data_df.columns instead of data_df.index in the filter_operator == '==' branch for missing values, so the precursors to drop are computed against the sample columns."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L596-L603"
  not_run:
    - "docs/Manual_PrePAIReD.pdf is a binary PDF and was not read as text; repository documentation evidence is taken from README.md and docs/Method_description.tsv."
    - "There are no automated tests in the repository, so behaviour was assessed by reading source and documentation only; nothing was installed or executed."
    - "The publication's input datasets and benchmark scripts are not present in the repository, so reproduction of the preprint's claimed results could not be checked beyond what the repository contains."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: transparency
> Components, each to be cloned at the given version:
> - PrePAIReD: https://github.com/Ralser-lab/PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from a local plugin (no repository URL given).

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4.
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD` (0)
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (0)
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/PrePAIReD rev-parse HEAD` -> `5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD is a Nextflow/Docker preprocessing workflow that makes its processing traceable through a per-value mask (which values were filtered or imputed), an automated per-step visual QC pass and a cumulative PDF report. Per-value provenance and per-step parameter recording are well covered, but the repository does not contain the code or data needed to reproduce the results claimed in its associated bioRxiv preprint.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✓ | The per-value mask files record each value as observed, filtered or imputed. See 1. |
| TRN-PRV-STEP | ✓ | Each step's parameters are rendered in its report.pdf section and recorded in the run history. See 2. |
| TRN-STD-REPRO | ✗ | No code or data to reproduce the preprint's claimed results is present in the repository. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | found | [mask files built by module_filtering_long](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1114-L1187), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L665-L668) |
| automated per-step visual QC | found | [module_quality_assessment.py run per step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_quality_assessment.py#L3193-L3206), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L667-L687) |
| analysis report (HTML or PDF) | found | [report.py build_module_pdf / merge_pdfs](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L529-L560), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L667-L676) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| run record with code version, container image, settings and input checksums | [workflow.onComplete -> writeRunHistory and env_log.txt / env_log.pdf](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L282-L334) |

# Details

## 1. TRN-PRV-VALUE: per-value history is recorded

The workflow carries a mask matrix from the first filtering step onwards. In `module_filtering_long.py` the mask description is initialised with a fixed code list that distinguishes "not measured" (0), "measured and kept" (1), each applied filter (e.g. `Q.Value`, `PEP`, `Proteotypic`) and "Imputed" (0.99); `create_mask` then turns the mask array into a per-precursor-by-sample matrix, and `long_to_wide_format` keeps only values that passed filtering. The mask is subsequently updated in `module_filtering_wide.py` (each wide-format filter adds its own code to the removed precursors/samples) and in `module_imputation.py` (imputed values are flagged, either by the missingness type or the generic "Imputed" code), then written to disk by `save_mask`/`save_mask_description`. The README documents these `data_XX_mask.tsv` / `data_XX_mask_description.tsv` files in each step folder. This records, per value, whether it was observed, filtered, or imputed.

- [mask description includes filter reasons and "Imputed"](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1114-L1148)
- [create_mask builds the per-value mask matrix](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L514-L560)
- [filtering_wide.update_mask assigns a code to removed precursors/samples](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L821-L870)
- [imputation flags imputed values in the mask](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1324-L1328)
- [mask and mask description are saved per step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1279-L1300)
- [README: step folder contains the mask files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L665-L668)

## 2. TRN-PRV-STEP: each step and its parameters are recorded

The pipeline runs a report step after every module. `report.py` finds the step's `*_Parameters.json`, renders a "Parameters" table (`build_params_table`) and a "Methods" section, and appends that chunk to the cumulative `report.pdf` via `merge_pdfs`. The published step folder therefore carries a `report.pdf` that lists that step's parameters. In addition, `nextflow.nf` records each step's `step_log.txt`, `qa_status.tsv` and `step_status.txt` (with run name and time), and on a successful run `workflow.onComplete` copies the settings files, the module parameter folder and `run_info.txt` (code version, image, checksums) into `run_history/`. This records, for each step, the parameters that produced its output.

- [report.pdf renders the step's Parameters and Methods](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L543-L560)
- [per-step report is generated and merged into the cumulative report](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1156-L1245)
- [run history captures settings, parameters and run_info.txt](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L211-L233)
- [README: step folders and run history](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L667-L703)

## 3. TRN-STD-REPRO: publication results cannot be reproduced from the repository

The repository cites an associated publication (bioRxiv preprint, DOI 10.64898/2026.11.27.769732, in `CITATION.cff` and the README). G1.5 asks that the software include all code necessary to reproduce the results that form the basis of performance claims in that publication. The repository provides the pipeline and a small `example/` directory ("A small test data set processed in a Jupyter Notebook to highlight an example module call"), but I found no publication-specific input data, benchmark scripts, or analysis code that would reproduce the preprint's results. The reproducibility machinery present (`env_log.txt` with git commit/image/command line, `run_history/` with SHA-256 checksums, the pinned Docker image, `REPRODUCIBILITY.md`) documents and supports reproducing a *run*, not the results claimed in the publication. Because the publication's performance claims are not backed by reproduction code or data in the repository, the criterion is not met.

- [publication is cited via CITATION.cff](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/CITATION.cff#L65-L78)
- [example is only a single-module demonstration](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1-L1)
- [run history is the closest thing to reproduction, but is run-level](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1803-L1817)
- [README reproducibility section describes rerunning a run, not the publication](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L703)

# Defects noticed

- `filter_precursors_by_metadata` computes the precursors to drop against `data_df.columns` (the samples) instead of `data_df.index` (the precursors) in the `filter_operator == "=="` branch when filtering on a missing value, contradicting its documented behaviour of excluding precursors. [module_filtering_wide.py#L596-L603](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L596-L603)

# Not run

- `docs/Manual_PrePAIReD.pdf` is a binary PDF and was not read as text; repository documentation evidence is taken from `README.md` and `docs/Method_description.tsv`.
- There are no automated tests in the repository, so behaviour was assessed by reading source and documentation only; nothing was installed or executed.
- The publication's input datasets and benchmark scripts are not present in the repository, so reproduction of the preprint's claimed results could not be checked beyond what the repository contains.
