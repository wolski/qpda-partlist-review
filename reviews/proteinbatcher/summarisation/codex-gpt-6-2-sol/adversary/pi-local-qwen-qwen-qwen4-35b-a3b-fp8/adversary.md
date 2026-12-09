---
title: "proteinbatcher — Summarisation: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: summarisation
  reviewed_report:
    harness: Codex
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "Vignette and importer at the pinned commit document protein-level input with no summarisation method. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "Import reads the quant table before the design and no summarisation stage consumes group labels. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "The TSV path drops precursor fields and the mzTab path requires protein-level abundances; no roll-up provenance exists. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "Reader tests assert class, columns and known values of protein-level import only; no roll-up method to test. See 4."
  feature_checks: []
  not_run:
    - "Feature checks: all five feature rows in the report have status 'not found' and new_features is empty, so there were no found or new features to check."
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

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`
- Session read: the session (Codex JSONL) contains ten tool calls, all read-only: reading the qpda-review skill, report template and part list; cloning and checking out ProteinBatcher; greps/reads of `R/Wrapper_Imputation_helpers.R` (whole file), `R/MzTab_reader.R` (whole file), `README.md` (whole file), `NAMESPACE`, `tests/testthat/test-readQuantTable.R`, `tests/testthat/test-readQuantTable-mzTab.R`, `tests/testthat/test-wrapper_imputation_helpers.R` (the "reshapes a DIA" block), `R/Step6_Wrapper_Workflow.R` and `man/run_proteomics_pipeline.Rd` (grep windows), `vignettes/Vignette.Rmd` (grep window around `pg_matrix`), `R/Step2_DE_limma.R` (grep window around `lmFit`), plus writing and self-checking `report.md`. Nothing of the tool was installed or executed.
- Prompt check: passed, "the session's first user message equals the rendered prompt" (input/prompt_check.txt)

# Headline

All four verdicts of the report are confirmed against the code at the pinned commit; none are disputed. The reviewer opened every file it cited, and independent searches of the clone found no peptide- or precursor-level summarisation capability the review missed. There are no found features and no new features, so there are no false feature claims.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | confirmed | Vignette L21-27 and L103-110 document protein-level `pg_matrix` input; the DIA importer's max-aggregation is internal reshaping, not a documented summarisation method. See 1. |
| SUM-UNB-LABELS | not claimed | confirmed | `make_se_from_files` reads the quant table before the experimental design; no summarisation stage consumes group labels. See 2. |
| SUM-PRV-LINK | not claimed | confirmed | TSV casting drops `Precursor.Id`/`Modified.Sequence`; the mzTab reader demands assay-level protein abundances. See 3. |
| SUM-STD-TEST | not claimed | confirmed | The two cited tests assert class, column names, row count and one known abundance for protein-level import only. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | All five feature rows are status "not found" and `new_features` is empty; nothing to check. |

# Details

## 1. SUM-STD-DOC: Method documentation — confirmed

`vignettes/Vignette.Rmd` L21-27 states ProteinBatcher "does **not** perform upstream quantification" and operates on a protein-level abundance matrix; L103-110 defines the quantitative matrix as protein-by-sample (`pg_matrix`, rows are protein groups). `R/Wrapper_Imputation_helpers.R` L273-304 (`readQuantTable`) melts and `dcast`s the DIA table by `Protein.Group`/`Protein.Names`/`Genes`/`File.Name` taking the maximum non-missing value — import reshaping of an already protein-level table, not a peptide/precursor roll-up method with a primary reference. An independent repo-wide search (`maxlfq|median.?polish|top.?n|precursor|peptide|aggregate|fun.aggregate|summarizeAssay|tapply|group_by`, excluding CSV/SVG) found no other candidate. The "not claimed" verdict stands; the session shows the reviewer read this file and the vignette window in full.

- [Vignette scope](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L21-L27)
- [Vignette input matrix](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L103-L110)
- [readQuantTable](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L273-L304)

## 2. SUM-UNB-LABELS: Use of group labels — confirmed

The aggregation keys in `readQuantTable` are `Protein.Group`, `Protein.Names`, `Genes` (id.vars) and `File.Name` (variable.name), lines L288-L302. `make_se_from_files` (L495-L518) calls `readQuantTable` before `readExpDesign`, so import precedes any condition-dependent processing, and the wrapper (`Step6_Wrapper_Workflow.R` L287-L299) passes the imported `SummarizedExperiment` straight to `filter_se_missing` and `impute_se`. No summarisation stage keyed on group labels exists, so the criterion is not claimed. All cited ranges match the report's description.

- [TSV aggregation keys](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L302)
- [Read order in make_se_from_files](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L495-L518)
- [Wrapper import and downstream processing](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L287-L299)

## 3. SUM-PRV-LINK: Links to contributing measurements — confirmed

The TSV path explicitly removes `Precursor.Id`, `Modified.Sequence` and other precursor-level columns (L291-L294) before casting to a protein-by-file table, so contributor identity is discarded at import. The mzTab path (`.pp_read_mztab_pg_matrix`, L112-L169) reads only `PRT` protein rows and requires `protein_abundance_assay[n]` columns, stopping with an error otherwise — protein abundances are consumed as given. Neither supported input path defines a peptide-to-protein roll-up whose provenance could be preserved, so "not claimed" is right.

- [Precursor fields dropped](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L304)
- [SummarizedExperiment construction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L474-L490)
- [mzTab protein rows and assay abundances](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L116-L169)

## 4. SUM-STD-TEST: Known results and edge cases — confirmed

`test-wrapper_imputation_helpers.R` L189-208 asserts the result class, the presence of `Protein.Group`/`Protein.Names`/`Genes` and `Run1`/`Run2` columns, and `nrow == 2` for a two-protein fixture. `test-readQuantTable-mzTab.R` L43-50 checks the mzTab `null` token maps to `NA` and that protein `P05413` has abundance 9.77 in one sample column. Both are parsing/reshaping assertions on protein-level import; with no roll-up method there is nothing to test against G5.4, G5.8a or G5.8c, so the "not claimed" verdict is supported. The session shows the reviewer read both test files in full.

- [DIA TSV test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L189-L208)
- [mzTab null-token and known-abundance test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-readQuantTable-mzTab.R#L43-L50)

# Not run

- Feature checks: all five feature rows in the report have status "not found" and `new_features` is empty, so there were no found or new features to check.
- Package execution, examples, and tests: not run, per the skill's read-only ground rules; all verification was source inspection at the pinned commit.