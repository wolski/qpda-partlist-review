---
title: "ProteinBatcher — Summarisation: AI-assisted part review"
author: "QPDA automated review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: summarisation
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "The tool does not offer summarisation (peptide/precursor-to-protein rolling); it operates on a protein-level matrix. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "No summarisation step exists that could use group labels. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "No peptide/precursor-to-protein link is produced because no roll-up is performed. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "There is no summarisation method to test against known results or edge cases. See 4."
  features:
    - label: sum or top-N
      status: "not found"
    - label: median polish or Tukey's median polish
      status: "not found"
    - label: MaxLFQ
      status: "not found"
    - label: robust linear model per protein
      status: "not found"
    - label: peptide-level model without summarisation
      status: "not found"
  new_features: []
  defects:
    - summary: "README documents block_effect as using colData(se)$block, but the code and NEWS.md use block_var (default 'donor_id') and state that the hardcoded 'block' column was removed."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L43"
  not_run:
    - "The package was not installed or executed; nothing was run. Only read-only inspection (git clone, ls, grep, nl, sed) was performed."
    - "No summarisation code or tests exist to run, so no summarisation behaviour could be executed or checked."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: summarisation
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at `<repository>/skills/qpda-review/SKILL.md`.

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher` — exit 0
  - `git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35` — exit 0
  - `git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/ProteinBatcher rev-parse HEAD` — `ffbf19397bf870f036fd6920889c236a320c6e35`, exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher is a downstream analysis package that operates exclusively on a protein-level abundance matrix (DIA-NN `pg_matrix` outputs) and explicitly does **not** perform upstream quantification. It therefore offers no peptide- or precursor-to-protein summarisation: all five summarisation feature rows are "not found", and all four summarisation criteria are "not claimed".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | No summarisation method is documented because none is offered. See 1. |
| SUM-UNB-LABELS | not claimed | No summarisation step exists that could consume group labels. See 2. |
| SUM-PRV-LINK | not claimed | No peptide/precursor-to-protein link is produced. See 3. |
| SUM-STD-TEST | not claimed | No summarisation method exists to test against known results or edge cases. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | not found | |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | not found | |

New features (no row yet):

(none)

# Details

## 1. SUM-STD-DOC: no summarisation method is documented

ProteinBatcher is described as a downstream analysis package that "does **not** perform upstream quantification: it operates on a protein-level abundance matrix (it specifically targets DIA-NN `pg_matrix` outputs)" ([Vignette.Rmd](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L21-L27)). The main entry point `run_proteomics_pipeline()` performs import → missingness filtering → imputation → limma testing → output organization ([README.md](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L26-L31), [Step6_Wrapper_Workflow.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L300)), with no summarisation step. The vignette explicitly contrasts ProteinBatcher with `msqrob2`, noting that `msqrob2` "can start either from raw peptide intensities or from summarised protein values", whereas ProteinBatcher "operates on a plain protein-level `SummarizedExperiment`" ([Vignette.Rmd](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L74-L76), [Vignette.Rmd](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L79-L88)). Because no summarisation method is offered, the criterion is not claimed.

## 2. SUM-UNB-LABELS: no summarisation step exists that could use group labels

The only aggregation in the import path is the reshape of an already protein-level matrix in `readQuantTable()`, which melts and dcasts the DIA `pg_matrix` with `fun.aggregate = max` to collapse duplicate protein-group rows ([Wrapper_Imputation_helpers.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L303)). This is a duplicate-row collapse within an already protein-level matrix, not a peptide/precursor-to-protein roll-up, and it is not documented as a summarisation method. There is no summarisation step that could consume group labels, so the criterion is not claimed.

## 3. SUM-PRV-LINK: no peptide/precursor-to-protein link is produced

The tool only accepts `level = "protein"`; for any other level `make_se_from_files()` stops with "Current level is not supported." ([Wrapper_Imputation_helpers.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L517-L549)). The DIA reader explicitly drops precursor-level columns (`Precursor.Charge`, `Precursor.Id`, `Modified.Sequence`, `First.Protein.Description`, etc.) and keeps only protein-group rows ([Wrapper_Imputation_helpers.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L303)). No protein value is linked to the precursors or peptides that produced it because no such roll-up happens. The criterion is not claimed.

## 4. SUM-STD-TEST: no summarisation method exists to test

The tests for the import path only verify reshaping of a DIA `pg_matrix` to wide format ([test-wrapper_imputation_helpers.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L189-L208)), not any summarisation result or edge case. No test covers peptide-to-protein aggregation, and no summarisation method exists to test. The criterion is not claimed.

# Defects noticed

- The README states that `block_effect = TRUE` uses `limma::duplicateCorrelation()` with `colData(se)$block` ([README.md](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L41-L43)), but the code uses a `block_var` parameter (default `"donor_id"`) ([Step2_DE_limma.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L141-L163)) and NEWS.md 0.99.7 states that the previously hardcoded `block` column "did not exist in the annotation schema" and was replaced by `block_var` ([NEWS.md](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NEWS.md#L11-L16)). This is a documentation/code contradiction unrelated to summarisation; it is noted here but does not affect the summarisation verdicts.

# Not run

- The package was not installed and nothing was executed; all inspection was read-only (clone, `ls`, `grep`, `nl`, `sed`).
- No summarisation code or tests exist to run, so no summarisation behaviour could be executed or checked.
