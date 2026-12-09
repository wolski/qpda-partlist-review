---
title: "proteinbatcher — Summarisation: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "The documented workflow starts with protein-level abundances. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "The pipeline imports protein abundances before condition-dependent processing. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "The imported assay contains existing protein abundances. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "Reader tests cover protein-level import. See 4."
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
  defects: []
  not_run:
    - "Package execution, examples, and tests were not run because the skill specifies a source-only review."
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

qpda-review, from local plugin.

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -in -A 65 '^#{1,5} .*summarisation' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git init -q src/ProteinBatcher` (exit 0)
  - `git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.8[ac]' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '60,69p;110,119p;484,488p;521,537p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/ProteinBatcher rev-parse HEAD` (exit 0)
  - `rg --files src/ProteinBatcher` (exit 0)
  - `rg -in 'summari[sz]|maxlfq|median.polish|top.?n|precursor|peptide|aggregate|rlm\(' src/ProteinBatcher -g '!*.csv' -g '!*.svg'` (exit 0)
  - `grep -n '^' src/ProteinBatcher/R/Wrapper_Imputation_helpers.R` (exit 0)
  - `rg -in 'precursor|peptide|maxlfq|median.polish|top.?n|fun.aggregate|dcast|roll.?up|readQuantTable' src/ProteinBatcher/R src/ProteinBatcher/man src/ProteinBatcher/tests src/ProteinBatcher/README.md src/ProteinBatcher/vignettes` (exit 0)
  - `nl -ba src/ProteinBatcher/NAMESPACE` (exit 0)
  - `grep -n '^' src/ProteinBatcher/README.md` (exit 0)
  - `grep -n '^' src/ProteinBatcher/R/MzTab_reader.R` (exit 0)
  - `grep -n '^' src/ProteinBatcher/tests/testthat/test-readQuantTable.R src/ProteinBatcher/tests/testthat/test-readQuantTable-mzTab.R` (exit 0)
  - `grep -n -A 24 -B 5 'reshapes a DIA' src/ProteinBatcher/tests/testthat/test-wrapper_imputation_helpers.R` (exit 0)
  - `grep -n -A 12 -B 3 'pg_matrix\|.pp_import_se' src/ProteinBatcher/R/Step6_Wrapper_Workflow.R src/ProteinBatcher/man/run_proteomics_pipeline.Rd src/ProteinBatcher/vignettes/Vignette.Rmd` (exit 0)
  - `git -C src/ProteinBatcher status --short` (exit 0)
  - `ls -a .agents/skills/qpda-review` (exit 0)
  - `grep -n -A 10 'item{path_pgmatrix}' src/ProteinBatcher/man/run_proteomics_pipeline.Rd` (exit 0)
  - `grep -n -A 8 -B 3 'lmFit' src/ProteinBatcher/R/Step2_DE_limma.R` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher starts with protein-level abundance matrices and performs downstream filtering, imputation, and differential abundance testing. All four summarisation criteria are marked “not claimed” because the supported workflow has no peptide or precursor roll-up.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | The documented workflow starts with protein-level abundances. See 1. |
| SUM-UNB-LABELS | not claimed | The pipeline imports protein abundances before condition-dependent processing. See 2. |
| SUM-PRV-LINK | not claimed | The imported assay contains existing protein abundances. See 3. |
| SUM-STD-TEST | not claimed | Reader tests cover protein-level import. See 4. |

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

The vignette defines the input as a protein-by-sample matrix. The TSV importer groups rows by protein identifiers and file and takes the maximum nonmissing value in each cell. The documented input contract describes protein-level import, so this operation does not establish a peptide or precursor roll-up method to assess against G1.0 and G1.3.

- [Vignette scope and workflow](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L21-L27)
- [Vignette input matrix](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L103-L110)
- [DIA TSV import and maximum](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L273-L304)

## 2. SUM-UNB-LABELS: Use of group labels

The TSV aggregation keys are `Protein.Group`, `Protein.Names`, `Genes`, and `File.Name`. The import reads the quantitative table before reading the experimental design. The wrapper then passes the imported object to missingness filtering and imputation. The documented workflow has no precursor- or peptide-level summarisation stage whose use of condition labels can be assessed.

- [TSV aggregation keys](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L302)
- [Quantitation and design read order](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L495-L518)
- [Wrapper import and subsequent processing](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L287-L299)

## 3. SUM-PRV-LINK: Links to contributing measurements

The TSV path removes `Precursor.Id` and `Modified.Sequence` before casting and builds an intensity assay with protein row metadata. The mzTab path reads protein rows and assay-level protein abundances directly. The supported inputs and output do not define a peptide-to-protein roll-up for which contributor provenance could be preserved.

- [Fields dropped and keys retained during TSV casting](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L304)
- [Assay and metadata construction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L474-L490)
- [mzTab protein rows and abundance output](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L116-L169)

## 4. SUM-STD-TEST: Known results and edge cases

The TSV fixture uses two distinct protein groups and checks the result class, column names, and row count. The mzTab test checks a missing token and a known abundance from a protein row. These assertions cover parsing and reshaping. No supported roll-up method was identified to assess for known-result, single-peptide, or all-missing tests under G5.4, G5.8a, and G5.8c.

- [DIA TSV fixture and assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L189-L208)
- [mzTab missing token and abundance assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-readQuantTable-mzTab.R#L43-L50)

# Defects noticed

- none

# Not run

- Package execution, examples, and tests were not run because the skill specifies a source-only review.
