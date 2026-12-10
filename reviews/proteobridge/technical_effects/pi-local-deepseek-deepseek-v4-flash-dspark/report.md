---
title: "proteobridge — Technical-effect correction: AI-assisted part review"
author: "Witold Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "not claimed"
      reason: "No technical-effect correction method is offered, so there is nothing to document with a primary reference and assumptions. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "not claimed"
      reason: "The tool performs no correction, so there is no biological-difference protection or degrees-of-freedom accounting to judge. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "not claimed"
      reason: "No corrected matrix is produced, so no uncorrected/corrected value pairing exists. See 3."
    - criterion: TEC-STD-TEST
      verdict: "not claimed"
      reason: "There is no correction to test against data with a known technical effect. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "not found"
    - label: technical effects handled as a model term
      status: "not found"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "No component was executed; tests were read, not run, per the skill's read-only rule. Nothing relevant to this part could not be checked from documentation and source."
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

qpda-review, from local plugin (`<repository>/skills/qpda-review`).

# Method

- Components cloned:
  - apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`
  - apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`
  - apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`
- Commands run, verbatim, with exit status (0 for all):
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD` → `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD && git -C src/apb-fasta rev-parse HEAD` → `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD && git -C src/apb-catalog rev-parse HEAD` → `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`
- Read-only inspection commands used: `ls`, `find`, `grep`, `rg`, `nl -ba`, `sed -n`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The `technical_effects` part (batch, run-order drift and other technical effects, as a corrected matrix or as a model term) is not offered by proteobridge. The three components convert vendor output to AnnData/MuData (apb2), annotate with FASTA verification and peptide properties (apb-fasta), and catalogue field meanings (apb-catalog); they explicitly do not perform normalisation, aggregation or statistics, and no technical-effect correction is documented or implemented. Every criterion is therefore "not claimed" and every feature row "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | not claimed | No correction method is offered, so there is nothing to document with a reference and assumptions. See 1. |
| TEC-UNB-BIOLOGY | not claimed | No correction is performed, so no biology protection or degrees-of-freedom accounting applies. See 2. |
| TEC-PRV-RAW | not claimed | No corrected matrix is produced, so no uncorrected/corrected pairing exists. See 3. |
| TEC-STD-TEST | not claimed | No correction exists to test against data with a known technical effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | not found | |
| technical effects handled as a model term | not found | |
| run-order drift correction | not found | |

New features (no row yet):

None.

# Details

## 1. TEC-STD-DOC: nothing to document

I searched the documentation and source of all three components for any technical-effect correction (batch correction, run-order drift, combat/remove-batch, covariates or blocking terms). APB2 documents itself as a converter: "It only converts, so normalization, aggregation and statistics stay with the packages above", and its CLI exposes exactly three commands (convert, reformat, annotate), none of which correct for technical effects. The conversion guide states "The command performs conversion only; FASTA annotation and protein inference are not part of it." Because no correction method is offered, there is no method for which a primary reference and assumptions could be documented.

- [apb2 README: "It only converts, so normalization, aggregation and statistics stay with the packages above"](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69-L69)
- [apb2 CLI reference: only convert, reformat, annotate](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)
- [apb2 docs index: conversion does not perform sample annotation, FASTA annotation, protein inference or ProteoBench scoring](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)

## 2. TEC-UNB-BIOLOGY: no correction to protect biology

Because APB2, apb-fasta and apb-catalog perform no intensity correction, there is no corrected matrix that could be judged for whether it protects biological differences, and no degrees of freedom used by a correction to account for. The apb-catalog entries that mention a "pairing or blocking factor" (for `subject`/`BioReplicate` columns) describe what a downstream consumer (prolfquapp) reads from annotated sample metadata; apb-catalog only maps field meanings and performs no correction.

- [apb-catalog README: "finds APB result fields by reviewed meaning"](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L6-L6)
- [apb2 docs index: conversion does not perform sample annotation, FASTA annotation, protein inference or ProteoBench scoring](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)

## 3. TEC-PRV-RAW: no uncorrected/corrected pairing

No corrected matrix is produced by any component, so there is no pair of uncorrected and corrected values to keep alongside one another. APB2 stores sample metadata columns (for example a `batch` column from an annotation table) but does not alter measurement values; it "never aggregates ions to experiments or duplicates experiment quantities across fractions", and keeps the values it parses.

- [apb2 README: "It only converts, so normalization, aggregation and statistics stay with the packages above"](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69-L69)
- [apb2 conversion guide: "The command performs conversion only; FASTA annotation and protein inference are not part of it."](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L120-L120)

## 4. TEC-STD-TEST: no correction to test

There is no technical-effect correction in the tool, so there is no algorithm to test against data with a known technical effect. A search of the three components' source and tests found no batch-correction, combat/remove-batch or run-order drift code or test; the only "batch" occurrences are vendor search-engine parameters (MaxQuant `diaBatchProcessing`) and sample-metadata columns in tests, which are not corrections.

- [apb2 CLI reference: only convert, reformat, annotate](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)
- [apb2 README: "It only converts, so normalization, aggregation and statistics stay with the packages above"](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69-L69)

# Defects noticed

none

# Not run

- No component was executed; tests were read, not run, per the skill's read-only rule. Nothing relevant to this part could not be checked from documentation and source.
