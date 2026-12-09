---
title: "normalyzerde — Summarisation: AI-assisted part review"
author: "OpenAI Codex (AI-assisted, Codex version unavailable / GPT-6)"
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
  harness: "Codex (version unavailable)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "No documented precursor- or peptide-to-protein summarisation method is offered. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "There is no protein summarisation step in which group-label use can be judged. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "There are no protein values produced by a roll-up to trace to constituent peptides or precursors. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "No protein summarisation method is offered for correctness and edge-case testing. See 4."
  features:
    - label: "sum or top-N"
      status: "not found"
    - label: "median polish or Tukey's median polish"
      status: "not found"
    - label: "MaxLFQ"
      status: "not found"
    - label: "robust linear model per protein"
      status: "not found"
    - label: "peptide-level model without summarisation"
      status: "not found"
  new_features: []
  defects:
    - summary: "The loadData() help describes dataPath as a design-matrix path, but the function passes it to the raw quantitative input parsers."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L14-L23"
  not_run:
    - "Package installation, builds, examples, and tests were not run under the skill’s source-only review rules."
    - "The externally hosted web application and help pages were not checked because the review was limited to the pinned component."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: summarisation
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d`.
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/NormalyzerDE` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 55 'id: summarisation' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `ls -a .agents/skills/qpda-review` (exit 0)
  - `rg -n -A 4 'G1\.0|G1\.3|G5\.4|G5\.8a|G5\.8c' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d` (exit 0)
  - `git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/NormalyzerDE rev-parse HEAD` (exit 0)
  - `rg --files --hidden -g '!.git' src/NormalyzerDE` (exit 0)
  - `rg -ni --hidden -g '!.git' 'summari[sz]|roll.?up|peptid|precursor|maxlfq|medpolish|median polish|top.?n|aggregat|rlm\(' src/NormalyzerDE` (exit 0)
  - `cat harness.log` (exit 0)
  - `rg --files src/NormalyzerDE/R src/NormalyzerDE/tests src/NormalyzerDE/vignettes` (exit 0)
  - `rg -ni 'peptid|precursor|maxlfq|medpolish|median polish|top.?n|aggregat|rlm\(|^export' src/NormalyzerDE/R src/NormalyzerDE/tests src/NormalyzerDE/vignettes src/NormalyzerDE/README.md src/NormalyzerDE/NAMESPACE` (exit 0)
  - `rg -n 'reduceTechnicalReplicates|calculateContrasts|generateAnnotatedMatrix|loadData|writeNormalizedDatasets|dataMat|lmFit' src/NormalyzerDE/R/NormalyzerDE.R src/NormalyzerDE/R/calculateStatistics.R src/NormalyzerDE/R/outputUtils.R src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `rg -ni -A 11 'peptide-level model|summarisation' .agents/skills/qpda-review/references/features.md` (exit 0)
  - `rg -n '^' src/NormalyzerDE/R/preparsers.R` (exit 0)
  - `rg -n '^(.*)' src/NormalyzerDE/README.md` (exit 0)
  - `rg -n 'lmFit|lm\(|eBayes|rowttests|function\(|featureAvg' src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 0)
  - `rg -n 'test_that|technical|peptide|protein' src/NormalyzerDE/tests/testthat` (exit 0)
  - `rg -n 'protein|technical replic|tabular|MaxQuant|matrix' src/NormalyzerDE/vignettes/vignette.Rmd` (exit 0)
  - `rg -n -A 32 '^reduceTechnicalReplicates <-' src/NormalyzerDE/R/calculateStatistics.R` (exit 0)
  - `rg -n -A 60 '^          function\(nst, comparisons' src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 0)
  - `rg -n -A 66 '^test_that\("reduceTechnicalReplicates"' src/NormalyzerDE/tests/testthat/test_calculateStatistics.R` (exit 0)
  - `rg -n -A 30 '^performGlobalRLRNormalization <-' src/NormalyzerDE/R/normMethods.R` (exit 0)
  - `rg -n -A 34 '^generateAnnotatedMatrix <-' src/NormalyzerDE/R/calculateStatistics.R` (exit 0)
  - `rg -ni 'peptid|precursor|maxlfq|medpolish|median polish|top.?n|aggregat|robust linear' src/NormalyzerDE/man` (exit 0)
  - `rg --files --hidden -g '!.git' src/NormalyzerDE` (exit 0)
  - `rg -n -A 39 'experimentObj <- reduceTechnicalReplicates' src/NormalyzerDE/R/NormalyzerDE.R` (exit 0)
  - `rg -n -A 35 '^writeNormalizedDatasets <-' src/NormalyzerDE/R/outputUtils.R` (exit 0)
  - `rg -n '^' src/NormalyzerDE/man/loadData.Rd src/NormalyzerDE/man/reduceTechnicalReplicates.Rd` (exit 0)
  - `rg -n '^' src/NormalyzerDE/NAMESPACE` (exit 0)
  - `rg -n -A 32 '^loadData <-' src/NormalyzerDE/R/inputVerification.R` (exit 0)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE normalizes and tests the supplied feature rows, which may be peptides or already quantified protein groups. No precursor- or peptide-to-protein roll-up was found in the pinned component. All four summarisation criteria are therefore marked “not claimed”.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | No documented precursor- or peptide-to-protein summarisation method is offered. See 1. |
| SUM-UNB-LABELS | not claimed | There is no protein summarisation step in which group-label use can be judged. See 2. |
| SUM-PRV-LINK | not claimed | There are no protein values produced by a roll-up to trace to constituent peptides or precursors. See 3. |
| SUM-STD-TEST | not claimed | No protein summarisation method is offered for correctness and edge-case testing. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | not found | |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | not found | |

New features (no row yet):

none

# Details

## 1. SUM-STD-DOC: Method documentation

The README describes normalization and differential expression as the two workflows. MaxQuant peptide and protein outputs are documented as separate inputs. The parser selects annotation and intensity columns from each input table and returns the same feature rows. The robust linear regression routine normalizes each sample column against per-row medians across samples. It does not fit a model per protein using its peptides.

- [Documented workflows](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L92-L115)
- [MaxQuant input formats](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L12-L21)
- [MaxQuant parser](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L48)
- [Robust linear regression normalization](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L265-L294)

## 2. SUM-UNB-LABELS: Group-label use

The differential-expression entry point optionally collapses technical replicates and then passes the condition column to contrast testing. `reduceTechnicalReplicates()` groups sample columns by the supplied technical-replicate IDs and averages across those columns for each input row. `calculateContrasts()` uses condition labels for row filtering and for its model on the input features. That modelling can test peptide rows individually and does not combine a protein’s peptides for protein-level inference.

- [Differential-expression entry point](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L298-L310)
- [Technical-replicate reduction](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L32-L60)
- [Condition filtering and model fit](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L215-L260)

## 3. SUM-PRV-LINK: Protein-value provenance

MaxQuant protein values enter as protein-group rows. The parser selects their existing annotations and intensities. The normalization writer attaches input annotations to the normalized matrix, and differential-expression output attaches statistics to the input feature rows. These paths preserve input feature annotations without constructing a per-protein-value contribution map.

- [Protein-group import](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/preparsers.R#L14-L48)
- [Normalization output assembly](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L26-L40)
- [Differential-expression output assembly](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L109)

## 4. SUM-STD-TEST: Correctness and edge cases

The technical-replicate test uses peptide annotations and checks expected assay values, sample metadata and unchanged row annotations after column reduction. It exercises averaging across samples rather than aggregation of peptide rows. The exported functions and test sources reviewed did not reveal a protein roll-up with known-result, single-peptide, empty-input or all-missing checks.

- [Exported entry points](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NAMESPACE#L3-L30)
- [Technical-replicate fixture and assertions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L102-L168)

# Defects noticed

- The loadData() help describes dataPath as a design-matrix path, but the function passes it to the raw quantitative input parsers. [Parameter documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/loadData.Rd#L9-L21), [loader implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L14-L23).

# Not run

- Package installation, builds, examples, and tests were not run under the skill’s source-only review rules.
- The externally hosted web application and help pages were not checked because the review was limited to the pinned component.
