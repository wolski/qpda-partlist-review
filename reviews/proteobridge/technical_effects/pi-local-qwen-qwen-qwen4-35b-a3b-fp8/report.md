---
title: "proteobridge — Technical-effect correction: AI-assisted part review"
author: "qpda-review harness (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: technical_effects
  components:
    - name: apb2
      repository: https://github.com/anndata-omics-bridge/apb2
      version: 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
      commit: 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
    - name: apb-fasta
      repository: https://github.com/anndata-omics-bridge/apb-fasta
      version: 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
      commit: 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
    - name: apb-catalog
      repository: https://github.com/anndata-omics-bridge/apb-catalog
      version: 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
      commit: 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "not claimed"
      reason: "The tool suite does not offer technical-effect correction, so no method exists to document. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "not claimed"
      reason: "No correction of any kind is offered, so no protection of biological differences is claimed or needed. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "not claimed"
      reason: "No corrected matrix exists, so there is nothing to keep an uncorrected counterpart for. See 3."
    - criterion: TEC-STD-TEST
      verdict: "not claimed"
      reason: "No correction implementation exists, so nothing is tested against data with a known technical effect. See 4."
  features:
    - label: "technical effects handled as a corrected matrix"
      status: "not found"
    - label: "technical effects handled as a model term"
      status: "not found"
    - label: "run-order drift correction"
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "Rendered online documentation (mkdocs sites) was not fetched; only documentation committed in the repositories was read."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: technical_effects
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at `<repository>/skills/qpda-review` (commit not recorded).

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc.
- Commands run, verbatim, with their exit status:
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD` (0)
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD && git -C src/apb-fasta rev-parse HEAD` (0)
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD && git -C src/apb-catalog rev-parse HEAD` (0)
  - `rg -il "batch|combat|drift|technical" src/apb2 src/apb-fasta src/apb-catalog` (0)
  - `rg -in "combat|removebatcheffect|batch.?correct|correct.*batch|drift|run.?order|qc.?correct" src/apb2 src/apb-fasta src/apb-catalog -g '!*.lock'` (0)
  - `rg -in "batch" src/apb2/src -g '*.py'` (0)
  - `rg -in "covariat|experimental design|model term|confounder|empirical bayes|limma|combat" src/apb2/src src/apb-fasta/src src/apb-catalog/src -g '*.py'` (0)
  - `rg -in "normali[sz]|covariat|batch|drift|correct" src/apb2/docs src/apb2/documentation src/apb-fasta/docs src/apb-fasta/README.md src/apb-catalog/docs -g '*.md'` (0)
  - `rg -in "correction|corrected" src/apb2/docs src/apb2/README.md src/apb2/CHANGES.md src/apb-fasta/docs src/apb-fasta/README.md src/apb-catalog/docs src/apb-catalog/README.md` (0)
  - `rg -in "sample_covariates|obsm" src/apb2/docs -g '*.md'` (0)
  - plus `ls`, `head`, `nl -ba`, `sed -n`, `grep -n` reads of README.md files, `src/apb2/src/apb2/api.py`, `src/apb2/src/apb2/parserV2/parse_quant/data/parsed.py`, and the API surfaces of all three packages (all exit 0).
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

proteobridge is an input/output and annotation tool suite, not a downstream analysis tool: apb2 converts vendor quantification tables into AnnData/MuData, apb-fasta verifies and annotates peptides against a FASTA database, and apb-catalog looks up result fields by reviewed meaning. It offers no technical-effect correction of any kind — no batch-corrected matrix, no model term for a technical factor, no run-order drift correction — so every criterion of this part is "not claimed" and every feature row is "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | not claimed | No correction method is offered, so there is no method to document. See 1. |
| TEC-UNB-BIOLOGY | not claimed | No correction exists, so no question of protecting biological degrees of freedom arises. See 2. |
| TEC-PRV-RAW | not claimed | No corrected matrix exists, so there are no corrected values to keep an uncorrected counterpart for. See 3. |
| TEC-STD-TEST | not claimed | No correction implementation exists, so nothing is tested against data with a known technical effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | not found | |
| technical effects handled as a model term | not found | |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. TEC-STD-DOC: no method is offered to document

The tool suite describes itself as conversion, verification and field lookup. apb2 is "a rules-driven framework for converting outputs from proteomics software into AnnData or MuData" ([apb2 README](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L8-L10)); its Python API export surface is parsing, annotation and result I/O (`parse_search_parameters`, `read_parsed_levels`, `write_parsed_levels`, annotation classes — [api.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/api.py#L57-L86)). apb-fasta offers FASTA verification and protein annotation only ([apb-fasta README](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L6-L16)), and apb-catalog maps result fields by reviewed meaning ([apb-catalog README](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L6)). A case-insensitive search of all three repositories for `combat`, `removebatcheffect`, `batch correct`, `drift`, `run order`, `qc correct`, `empirical bayes`, `limma`, `covariat`, `confounder` found no correction implementation; the only hits were unrelated (a benchmark harness's `run_order` metadata field, row-batching in DuckDB/Parquet readers, and prose uses of "drift"). With no method claimed, the documentation criterion is "not claimed".

## 2. TEC-UNB-BIOLOGY: no correction, so nothing consumes group labels in this step

The criterion asks whether a correction protects biological differences and whether degrees of freedom spent on a correction are accounted for, or whether batch is a model term instead. proteobridge performs no correction and no inference at all. The closest artifact is that the parsed result carries sample metadata in AnnData `obsm` slots — the docstring example shows a `batch` column stored as a `sample_covariates` frame ([parsed.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/data/parsed.py#L534-L540)) — but this is ingested provenance carried for downstream consumers, not a step that uses labels to alter intensities or spend degrees of freedom. There is no correction whose effect on biology could be judged, so the criterion is "not claimed".

## 3. TEC-PRV-RAW: no corrected values exist to preserve an uncorrected counterpart for

The criterion requires uncorrected values to be kept alongside corrected ones. Since no technical-effect correction is implemented (see 1), no corrected matrix is ever produced, and the question of keeping raw values alongside them does not arise. The tool's outputs are parsed vendor values and annotations, unmodified by any correction. The criterion is "not claimed".

## 4. TEC-STD-TEST: no correction to test

The criterion requires correction to be tested against data with a known technical effect. A search of the test trees of all three components found no test of batch correction, drift correction or any other technical-effect removal, consistent with the absence of an implementation (see 1). With nothing implemented, there is nothing to test, and the criterion is "not claimed".

# Defects noticed

- none

# Not run

- Rendered online documentation (the mkdocs sites referenced from the READMEs) was not fetched; only documentation committed in the repositories at the pinned commits was read, per the skill's network restriction to cloning the tool's repositories.