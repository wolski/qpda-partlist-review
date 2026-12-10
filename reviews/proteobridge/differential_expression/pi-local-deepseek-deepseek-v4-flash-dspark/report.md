---
title: "proteobridge — Differential expression: AI-assisted part review"
author: "qpda part review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: differential_expression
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
    - criterion: DEA-STD-SPEC
      verdict: "not claimed"
      reason: "No differential-expression model is specified, documented or returned; the tool converts, annotates and catalogues only. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "not claimed"
      reason: "No differential-expression results (coefficients, standard errors/confidence intervals, observation counts) are produced. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "not claimed"
      reason: "No differential-expression testing occurs, so no multiple-testing control or influence of imputed values is documented. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "not claimed"
      reason: "No result links to a model, contrast or input values because no such differential-expression result is produced. See 4."
    - criterion: DEA-STD-TEST
      verdict: "not claimed"
      reason: "No differential-expression model is tested for parameter recovery; tests cover parsing, conversion and annotation. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "not claimed"
      reason: "No uncertainty (standard errors, degrees of freedom, confidence intervals) is reported for differential-expression estimates. See 6."
  features:
    - label: differential-expression testing
      status: "not found"
    - label: moderated t-test (limma or equivalent)
      status: "not found"
    - label: linear or mixed-effects models
      status: "not found"
    - label: peptide-level models
      status: "not found"
    - label: Bayesian models
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "I could not inspect the separate packages referenced in the apb2 documentation — apb-export, apb-proteobench and apb-studio — because they were not among the components to clone and the ground rules forbid additional downloads. The apb2 documentation delegates statistics to external downstream packages (msmu, ProteoPy, alphapepttools, prolfqua, MSstats, Perseus, QFeatures), none of which is among the cloned components."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: differential_expression
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (referenced at `<repository>/skills/qpda-review/SKILL.md`).

# Method

- Components cloned:
  - apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
  - apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
  - apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
- Commands run, verbatim, with their exit status:
  - `git init -q src/apb2` (0); `git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17` (0); `git -C src/apb2 checkout -q --detach FETCH_HEAD` (0); `git -C src/apb2 rev-parse HEAD` → 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
  - `git init -q src/apb-fasta` (0); `git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca` (0); `git -C src/apb-fasta checkout -q --detach FETCH_HEAD` (0); `git -C src/apb-fasta rev-parse HEAD` → 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
  - `git init -q src/apb-catalog` (0); `git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (0); `git -C src/apb-catalog checkout -q --detach FETCH_HEAD` (0); `git -C src/apb-catalog rev-parse HEAD` → 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The three components of proteobridge convert vendor quantification tables into AnnData/MuData (apb2), annotate and verify peptide/protein matches against a FASTA (apb-fasta), and find APB result fields by reviewed meaning (apb-catalog). None of them performs differential-expression analysis. The apb2 README states explicitly that the tool "only converts, so normalization, aggregation and statistics stay with the packages above", so every criterion of the differential-expression part is "not claimed" and every feature row is "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | not claimed | No differential-expression model is specified, documented or returned; the tool converts, annotates and catalogues only. See 1. |
| DEA-STD-OUTPUT | not claimed | No differential-expression results (coefficients, standard errors/confidence intervals, observation counts) are produced. See 2. |
| DEA-UNB-MULTIPLE | not claimed | No differential-expression testing occurs, so no multiple-testing control or influence of imputed values is documented. See 3. |
| DEA-PRV-INPUT | not claimed | No result links to a model, contrast or input values because no such differential-expression result is produced. See 4. |
| DEA-STD-TEST | not claimed | No differential-expression model is tested for parameter recovery; tests cover parsing, conversion and annotation. See 5. |
| DEA-UNC-REPORT | not claimed | No uncertainty (standard errors, degrees of freedom, confidence intervals) is reported for differential-expression estimates. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | not found | |
| moderated t-test (limma or equivalent) | not found | |
| linear or mixed-effects models | not found | |
| peptide-level models | not found | |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |

# Details

## 1. DEA-STD-SPEC: no model specification or assumptions are documented

The part concerns a differential-expression model and its specification. None of the components specifies, fits or documents such a model. The apb2 README states the scope directly: "It only converts, so normalization, aggregation and statistics stay with the packages above." The apb2 CLI exposes exactly three commands — `convert`, `reformat`, `annotate` — and no statistical model. apb-fasta and apb-catalog similarly expose annotation, FASTA verification and catalogue-lookup operations only.

- [apb2 README: "It only converts, so normalization, aggregation and statistics stay with the packages above"](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb2 CLI reference: the three commands](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)

## 2. DEA-STD-OUTPUT: no differential-expression results are produced

No coefficients, standard errors, confidence intervals or per-feature observation counts are emitted, because no model is fitted. The apb2 result model and Python API expose conversion containers, layer roles and read/write operations, not model fits; the CLI commands produce converted, reformatted or annotated results only.

- [apb2 Python API section list (convert, annotate, read/write, result model)](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/api.md#L32-L142)
- [apb2 CLI reference: the three commands](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)

## 3. DEA-UNB-MULTIPLE: no testing, so no multiple-testing control

Because no differential-expression test is performed, there is no multiple-testing correction to document and no influence of imputed values on a test statistic to account for. A search of the source for statistical libraries (`scipy`, `statsmodels`, `limma`) returned nothing; the only "FDR" references in the source are the *identification* FDR values parsed from vendor search-parameter files (for example `ident_fdr_psm`), which are not differential-expression multiple-testing control. The vendor parameter fixtures in the test data mention "Differential Abundance Testing: Unpaired t-test" (Spectronaut) and "Fold Change" thresholds (PEAKS), but these are strings read from vendor files, not a differential-expression capability of the tool.

- [apb2 README: "It only converts" scope statement](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb2 search-parameter model: identification FDR fields (not DE multiple testing)](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L134-L138)

## 4. DEA-PRV-INPUT: no result links to a model, contrast or input values

There is no differential-expression result object, so there is nothing that could link back to a model, a contrast or the input values. The apb2 output links each parsed level to the vendor tables and search parameters that produced it (provenance of conversion), but not to a differential-expression model.

- [apb2 README: conversion-only scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb2 CLI reference: no differential-expression command](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L3-L9)

## 5. DEA-STD-TEST: no model is tested for parameter recovery

The test suites cover vendor parsing, conversion, result formats, annotation and catalogue coverage — not a fitted model's parameter recovery. The apb-fasta and apb-catalog READMEs list only verification, annotation and catalogue-check operations, and their CLI reference sections are `verify-peptides`, `merge-annotations`, `run` and `check`, `meaning`, `table`, none of which fits a statistical model.

- [apb-fasta README: the three operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L12-L14)
- [apb-catalog README: the CLI commands](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L46-L53)

## 6. DEA-UNC-REPORT: no uncertainty is reported for differential-expression estimates

The result representation carries descriptive summaries of layer values (counts, moments, extrema) for inspection, not model uncertainty (standard errors, degrees of freedom, confidence intervals). Since no differential-expression estimate is produced, there is no uncertainty to report.

- [apb2 README: conversion-only scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb2 result_io docs: descriptive layer statistics only](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L50)

# Defects noticed

none

# Not run

- I could not inspect the separate packages referenced in the apb2 documentation — apb-export, apb-proteobench and apb-studio — because they were not among the components to clone and the ground rules forbid additional downloads. The apb2 documentation delegates statistics to external downstream packages (msmu, ProteoPy, alphapepttools, prolfqua, MSstats, Perseus, QFeatures), none of which is among the cloned components.
