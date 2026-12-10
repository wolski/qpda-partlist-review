---
title: "prepaired — transparency: AI-assisted part review"
author: "qpda partlist review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✓"
      reason: "Every value carries a per-cell mask entry: kept (1), the filter that removed it, or an imputed marker (0.99 or missingness type), written and published per step. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "Each step records its parameters as a JSON file, logs them into the step log, renders them into the cumulative PDF report, and archives them in the run history. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✓"
      reason: "The full tool source, example data, a demonstration notebook and documented reproducibility procedures are in the repository; the preprint itself could not be read to verify claim-by-claim coverage. See 3."
  features:
    - label: "per-value filtering and imputation provenance"
      status: "found"
      implementation: "Per-step mask files `data_<NN>_mask.tsv` and `data_<NN>_mask_description.tsv`, written by the filtering and imputation modules (`close_module`, `update_mask`) and carried forward and published by the Nextflow workflow for every step."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L501-L513, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1503-L1507, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L686-L688, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1322-L1328, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L75-L89"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L663-L668, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L14-L21"
    - label: "automated per-step visual QC"
      status: "found"
      implementation: "`modules_python/module_quality_assessment.py`, run automatically by the Nextflow task after every module; it reads `Config_evaluation.txt` and generates figures F01–F11 (boxplots, filter-mask barplot, CV violin, PCA, distributions, completeness, normalisation factors) into the step's `report_folder/`."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1088-L1096, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_quality_assessment.py#L3208-L3258"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/Figures_Captions.tsv#L1-L14, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L687-L687"
    - label: "analysis report (HTML or PDF)"
      status: "found"
      implementation: "`modules_python/report.py` builds a per-step PDF section (parameter table, matched methods with references, warnings/errors from the log, QC figures with captions) and merges it into a cumulative `report.pdf` that the workflow updates after every module and publishes in the working directory and every step folder."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L529-L568, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L759-L879, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1159-L1180, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1235-L1245"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L667-L676"
  new_features:
    - label: "run record with environment and input checksums"
      implementation: "`run_history/<timestamp>_newrun|rerun_from_<seed>/` bundle written by the Nextflow workflow on successful completion: settings files, `run_info.txt` with code version, image and SHA-256 of inputs, environment log, parameter files, logs and final report; the environment log additionally captures the git commit, uncommitted diff and Docker image identity."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L210-L232, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1745-L1775"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701"
  defects:
    - summary: "README links the manual as docs/Manual_alpha_version.pdf in three places, but the repository at this commit contains docs/Manual_PrePAIReD.pdf (the path used by the docs badge), so the linked manual is missing."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17-L17, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L6-L6"
  not_run:
    - "The PrePAIReD preprint (doi 10.64898/2026.11.27.769732) could not be read: network access was limited to cloning the tool's repositories, so TRN-STD-REPRO is judged from the repository contents and the documented reproducibility procedures, not from a claim-by-claim check against the publication."
    - "docs/Manual_PrePAIReD.pdf was inspected only via text extraction (pdftotext) to orient the review; it is not cited with line anchors because a PDF has no line numbers. Its statements about masks, QA and reports were cross-checked against the cited code and README."
    - "The pipeline was not installed or executed; example outputs (example/log.txt, example/F01.png, example/F05.png) were read as text but not regenerated, and no test suite exists in the repository to run or read."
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

qpda-review, from local plugin (`<repository>/skills/qpda-review`), commit not recorded.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD` — exit 0
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` — exit 0
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/PrePAIReD rev-parse HEAD` — exit 0, printed `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`
  - read-only inspection only otherwise (`ls`, `find`, `grep -n`, `nl -ba`, `head`, `wc`), all exit 0
  - `pdftotext src/PrePAIReD/docs/Manual_PrePAIReD.pdf /tmp/manual.txt` (text extraction for orientation only; scratch file outside the repositories) — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD is a Nextflow preprocessing workflow whose transparency design is unusually complete: a per-cell mask with a mask description tracks the fate of every value (kept, filtered by a named filter, or imputed with its missingness type), a QC script runs automatically after every module and its figures flow into a cumulative PDF report that also carries each step's parameters, methods, references and warnings. All three criteria are met and all three feature rows are found; the only reservations are a broken manual link in the README and the inability to cross-check the preprint's claims against the repository.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✓ | Per-cell mask plus mask description records observed, filtered and imputed values and is written and published for every step. See 1. |
| TRN-PRV-STEP | ✓ | Each step's parameters are stored as JSON, logged, rendered into the cumulative PDF report, and archived in the run history. See 2. |
| TRN-STD-REPRO | ✓ | Full source, example data, notebook and documented reproducibility procedures are in the repository; preprint claims could not be checked. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | found | [mask files written by `close_module`/`update_mask`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1503-L1507), [documentation in README folder structure](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L663-L668) |
| automated per-step visual QC | found | [`module_quality_assessment.py`, invoked after every module](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1088-L1096), [figure captions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/Figures_Captions.tsv#L1-L14) |
| analysis report (HTML or PDF) | found | [`report.py` builds and merges the cumulative `report.pdf`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L759-L879), [documentation in README](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L667-L676) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| run record with environment and input checksums | [`run_history/` bundle written on successful completion](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L210-L232) |

# Details

## 1. TRN-PRV-VALUE: per-value history of every value

The tool tracks the fate of each individual value in a mask matrix that parallels the data matrix. Filtering creates the mask: `module_helper.py` initialises a mask description whose entries include "not measured", "measured and kept", each filter name, and "Imputed" with mask value 0.99 (L501–L513), and `filtering()` in `module_filtering_long.py` writes the mask value of the filter that removed each value into `mask_arr` (L499–L511), with `create_mask()` returning a per-cell `mask_df` "with values explaining why precursors were filtered" and a cleaned description (L514–L555). The imputation module then marks every imputed cell: after each imputation pass it computes the positions that were missing and are now filled and calls `update_mask` for exactly those positions, with the missingness type's mask value or the generic "Imputed" value (module_imputation.py L1322–L1328 and L1432–L1438; `update_mask` at L954–L974). The R imputation module does the analogous thing, adding 0.99 to the mask for every imputed cell (modules_R/module_imputation.R L75–L89). R normalisation, imputation and summarisation modules carry the mask unchanged to the next step (e.g. modules_R/module_summarisation.R L88–L111).

Every module writes its updated mask and mask description via `close_module` (module_helper.py L1503–L1507, `save_mask`/`save_mask_description` at L1262–L1300), and the Nextflow task publishes `data_<NN>_mask.tsv` and `data_<NN>_mask_description.tsv` into the step folder (nextflow.nf L686–L688); the README's folder-structure example shows these files in each step folder (README.md L663–L668). The README also documents that rerun seeds are only accepted when "the masks the step produced" check out (README.md L549). Observed, filtered and imputed values are therefore all distinguishable per cell, with the filter name or missingness type behind each non-kept value.

- [mask description defaults incl. "Imputed" = 0.99](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L501-L513)
- [close_module writes mask and mask description](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1503-L1507)
- [workflow publishes the mask files per step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L686-L688)
- [filtering assigns the filter's mask value per removed value](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L499-L511)
- [create_mask docstring: values explain why precursors were filtered](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L514-L555)
- [imputation marks each imputed position in the mask](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1322-L1328)
- [R imputation adds 0.99 to the mask per imputed cell](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L75-L89)
- [README folder structure lists the mask files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L663-L668)
- [filtering module docstring documents mask creation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L14-L21)

## 2. TRN-PRV-STEP: steps and their parameters recorded with the output

Each step's parameters are generated as `<counter>_<module>_Parameters.json` in `Parameter_Files/` by `Initialization/Initialize.py` (L55, L122–L125) and kept in the working directory (README.md L675). The Nextflow task copies the step's parameter file next to the data before running the module (nextflow.nf L965–L966), and `report.py` loads exactly that file (`find_single_params_file`, L36–L45, called at L773–L786) and renders its contents as the "Parameters" table of the step's report section (L559–L561), together with the methods matched from `Method_description.tsv`, their references, and the warnings and errors tagged in the step log. The step log itself also records the full parameter dump at module start, as visible in the shipped example (`example/log.txt` L10–L24, including `normalization_method median_scaling` and the fixed seed). On successful completion the run history archives the four settings files, `run_info.txt` with code version, image and SHA-256 of the data, the parameter files, logs and the final report (nextflow.nf L210–L232; README.md L695–L701). Every published step folder additionally holds `step_log.txt`, `log.txt`, `qa_status.tsv`, `step_status.txt` and the cumulative `report.pdf` (nextflow.nf L680–L689, README.md L663–L669), so each step's parameters, execution log and QC status travel with the output.

- [Initialize.py creates Parameter_Files and writes the per-module JSON](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L55-L55)
- [task copies the step parameter file before the module runs](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L965-L966)
- [report.py loads the step parameters and builds the parameter table](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L766-L794)
- [Parameters section of the per-step PDF](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L559-L568)
- [example step log records the parameter dump](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/log.txt#L10-L24)
- [run_history bundle contents documented in nextflow.nf](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L210-L232)
- [README documents Parameter_Files and run history](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L675-L701)

## 3. TRN-STD-REPRO: code for the publication's results

The repository at this commit contains the entire tool: the Nextflow workflow (`nextflow.nf`, `nextflow.config`), all Python and R modules, the initialisation/GUI code, the Dockerfile and environment specification. The paper cited by the repository (Lemke et al., bioRxiv 2026, doi 10.64898/2026.11.27.769732; README.md L780) describes this tool, and the code that produces any result it processes is therefore present. The repository also ships a small example dataset with a Jupyter notebook demonstrating manual module use (`example/README.md`), and documents reproducibility machinery around every run: `REPRODUCIBILITY.md` pins the Docker base image by digest and defines release checks (`image_versions.pdf` 3/3, `env_log.pdf` 5/5; L3–L10, L36), while the workflow itself records the git commit, uncommitted diff and Docker image identity into the environment log (nextflow.nf L1745–L1775) and archives settings, checksums and logs in `run_history/` on success (nextflow.nf L210–L232; README.md L695–L701). I could not read the preprint itself (network limited to cloning the tool's repositories), so I could not verify claim-by-claim that every result in the publication is reproducible from this repository; no specific gap was observed in what the repository provides.

- [README citation of the preprint](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L778-L792)
- [REPRODUCIBILITY.md: pinned base image and release checks](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/REPRODUCIBILITY.md#L3-L10)
- [environment log captures git commit, diff and image identity](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1745-L1775)
- [run_history record with SHA-256 of inputs](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701)
- [example dataset and notebook](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1-L1)

# Details (features continued)

## F1. per-value filtering and imputation provenance

Found. Implementation: the per-step `data_<NN>_mask.tsv` / `data_<NN>_mask_description.tsv` pair, created by filtering (`create_mask`, module_filtering_long.py L514–L555), extended per imputed cell by the imputation modules (module_imputation.py L1322–L1328; modules_R/module_imputation.R L75–L89), saved by `close_module` (module_helper.py L1503–L1507) and published per step (nextflow.nf L686–L688). Documentation: README folder structure (L663–L668) and the filtering module docstring (L14–L21).

## F2. automated per-step visual QC

Found. The Nextflow task invokes `modules_python/module_quality_assessment.py` after every module, passing the working directory, metadata and `Config_evaluation.txt` (nextflow.nf L1088–L1096; the QA script is resolved at L1663). The script iterates over the configured steps and generates figures F01–F11 — per-sample intensity boxplots, the filter-mask barplot (F02, plot_filter_mask at L3248–L3258), CV violins, PCA with metadata vectors and η², intensity distributions, covariate scatter series, decision-boundary fits, correlation distributions, normalisation-factor histograms and completeness plots — writing them into the step's `report_folder/` and logging captions to `Figure_log.txt` (module_quality_assessment.py L3208–L3246; figure list documented in Figures_Captions.tsv L1–L13). QA failures are recorded in `qa_status.tsv` and never abort the run (nextflow.nf L1111–L1134; README.md L687, L722).

## F3. analysis report (HTML or PDF)

Found. `report.py` builds a PDF section per step: title banner, parameter table, method cards matched from `Method_description.tsv` via the step's parameters, references, extracted `###WARNING###`/`###ERROR###` messages, and the QC figures with captions from `Figures_Captions.tsv` and `Figure_log.txt` (report.py L529–L568, L759–L879). The workflow runs it after each module, merging it into the previous `report.pdf` (nextflow.nf L1156–L1180) and keeping the cumulative report at the top of the working directory (nextflow.nf L1243–L1245; README.md L667, L676, L687). Nextflow additionally writes its own `nextflow_report.html`, timeline and trace (README.md L681).

# Defects noticed

- The README links the manual as `docs/Manual_alpha_version.pdf` in three places (e.g. README.md L17, L368, L621), but the repository at this commit contains `docs/Manual_PrePAIReD.pdf` — the path the docs badge at README.md L6 uses. The linked manual is therefore missing from the repository.

# Not run

- The PrePAIReD preprint (doi 10.64898/2026.11.27.769732) could not be read: network access was limited to cloning the tool's repositories, so TRN-STD-REPRO is judged from the repository contents and the documented reproducibility procedures, not from a claim-by-claim check against the publication.
- `docs/Manual_PrePAIReD.pdf` was inspected only via text extraction (`pdftotext`) for orientation; it is not cited with line anchors because a PDF has no line numbers.
- The pipeline was not installed or executed; example outputs (`example/log.txt`, `example/F01.png`, `example/F05.png`) were read as text but not regenerated, and the repository contains no test suite to read or run.