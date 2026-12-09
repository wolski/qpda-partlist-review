---
title: "NormalyzerDE — Summarisation: AI-assisted part review"
author: "qpda-review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: summarisation
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "The tool offers no precursor/peptide-to-protein summarisation, so there is no method to document with a primary reference. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "There is no summarisation step that could use group labels. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "No protein value is produced from precursors/peptides, so no precursor link can be kept. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "There are no summarisation methods to test against known results or edge cases. See 4."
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
  defects: []
  not_run:
    - "Nothing of the tool was installed or executed; tests and code were read only. All evidence is source-traced."
    - "The online help page describing required input formats (https://quantitativeproteomics.org/normalyzerde/help, linked from the README) is outside the repository and was not inspected."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.

Tool: normalyzerde
Part: summarisation
Components, each to be cloned at the given version:
- NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d

Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at d02636b0b7b00db67c79a1b4c5b60541ba7e6c7b.

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d.
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/NormalyzerDE rev-parse HEAD` — exit 0, printed `172959e0bd190b656dd78f94e7cf3799df61f06d`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE is a normalisation and differential-expression tool. It operates on an arbitrary feature matrix in which each row is one input feature (a precursor, peptide or protein, depending on the input format the user supplies), and it never rolls precursors or peptides up to proteins. The two pipelines — `normalyzer` for normalisation and `normalyzerDE` for differential expression — load, verify, normalise, evaluate and test each input row independently; annotation columns are carried along per row and used only for retention-time handling and output labelling, never for grouping features into proteins. The closest aggregation-like code, `reduceTechnicalReplicates`, collapses technical replicates across samples (columns), not features into proteins. Because the summarisation part is not offered, all four criteria are "not claimed" and all five feature rows are "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | The tool offers no precursor/peptide-to-protein summarisation, so there is no method to document with a primary reference. See 1. |
| SUM-UNB-LABELS | not claimed | There is no summarisation step that could use group labels. See 2. |
| SUM-PRV-LINK | not claimed | No protein value is produced from precursors/peptides, so no precursor link can be kept. See 3. |
| SUM-STD-TEST | not claimed | There are no summarisation methods to test against known results or edge cases. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | not found | |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |

# Details

## 1. SUM-STD-DOC: no summarisation method exists to document

I searched the documentation (README, vignette, man pages, roxygen comments) and the code for any precursor/peptide-to-protein summarisation. The documented `normalyzer` pipeline lists six steps — load data, verify input, calculate normalisations, analyse normalisations, output matrices, generate visualisations — and none is a summarisation step. The differential-expression pipeline (`normalyzerDE`) likewise has no summarisation step.

- [normalyzer pipeline steps](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L3-L20)
- [normalyzerDE pipeline steps](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L208-L220)
- [Exported API (no summarisation entry point)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NAMESPACE#L3-L30)
- [Input format: rows are features (e.g. peptide sequences), no roll-up described](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L41-L50)

## 2. SUM-UNB-LABELS: no summarisation step uses group labels

Since there is no summarisation step at all, group labels never enter any such step. Group labels (the design matrix `group` column) are consumed later, in the differential-expression contrast calculation (`calculateContrasts`), which is outside the summarisation part. There is no feature-aggregation code that could read group labels.

- [Design/group handling in the normalisation pipeline](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L190-L206)
- [normalyzerDE documented steps (contrasts computed after data preparation)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L208-L220)

## 3. SUM-PRV-LINK: no protein value is produced from precursors/peptides

No function aggregates rows into a protein value, so no link from a protein value back to its precursors or peptides can exist. The only aggregation-like code, `reduceTechnicalReplicates`, collapses technical replicate *samples* (columns) by `rowMeans`, leaving the per-row annotation untouched; it does not group features into proteins. The normalisation output writer also emits each row as-is with its annotation columns.

- [reduceTechnicalReplicates collapses columns (samples), not features](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L32-L60)
- [Test confirming annotation stays per-row and only samples are collapsed](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L121-L169)
- [Normalised output: annotation columns cbind'ed per feature row](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L31-L40)

## 4. SUM-STD-TEST: no summarisation methods to test

The test suite covers normalisation correctness, correlation measures, data loading and technical-replicate reduction, but there is no test of a peptide-to-protein summarisation method (no known-result test, no single-peptide or all-missing edge case) because no such method exists. A repository-wide search for "MaxLFQ", "median polish", "top-N", "Tukey", "roll-up", "aggregate" and similar terms returned no matches.

- [Test suite: normalisation correctness tests](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L11-L24)
- [Test suite: technical-replicate reduction (the only aggregation-like test)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L121-L169)

# Defects noticed

none

# Not run

- Nothing of the tool was installed or executed; tests and code were read only. All evidence is source-traced.
- The online help page describing required input formats (https://quantitativeproteomics.org/normalyzerde/help, linked from the README) is outside the repository and was not inspected.
