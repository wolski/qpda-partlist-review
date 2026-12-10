---
title: "proteinbatcher — Summarisation: AI-assisted part review"
author: "qpda review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "not claimed"
      reason: "The tool documents that it does not perform upstream quantification or summarisation; it operates on an already protein-level matrix. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "not claimed"
      reason: "There is no summarisation step in which group labels could enter. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "not claimed"
      reason: "No precursor/peptide-to-protein roll-up is performed, so no such link is created or kept. See 3."
    - criterion: SUM-STD-TEST
      verdict: "not claimed"
      reason: "No summarisation method exists to test; the one test file named after the import function contains only a placeholder assertion. See 4."
  features:
    - label: "sum or top-N"
      status: "unclear"
      note: "The internal readQuantTable() collapses duplicate rows per (Protein.Group, file) to their maximum via a data.table dcast (not sum, not top-N); this aggregation is undocumented, unreachable on the documented one-row-per-protein-group pg_matrix input, and the documentation states summarisation is out of scope, so it is unclear whether the tool 'offers' any roll-up."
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
    - summary: "tests/testthat/test-readQuantTable.R is named after readQuantTable() but only contains a placeholder test asserting 2*2 == 4, leaving the import branch (including its max aggregation) untested."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-readQuantTable.R#L1-L3"
  not_run:
    - "readQuantTable() was not executed to see whether its max-aggregation branch triggers for a real DIA-NN pg_matrix file; running the tool is prohibited by the review, so this was judged from source and documentation only."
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

qpda-review, from local plugin (path: <repository>/skills/qpda-review).

# Method

- Components cloned: ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher` (0)
  - `git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35` (0)
  - `git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/ProteinBatcher rev-parse HEAD` (0)
  - read-only inspection: `ls`, `nl -ba`, `grep -n`, `rg -in`, `head`, `sed -n`, `wc -l`, `cat`, `env | grep` (all 0; one `rg`/`grep` pipeline exited 1 because a pattern had no match, which is itself the evidence recorded below)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher explicitly places summarisation outside its scope: its vignette states that the package "does **not** perform upstream quantification" and operates on a protein-level abundance matrix (DIA-NN `pg_matrix` output), and the pipeline hard-codes `level = "protein"`, erroring for any other quantification level. The only roll-up-like code is an undocumented defensive maximum-aggregation inside the internal import helper, which is unreachable on the documented input format. All four criteria are therefore "not claimed", and four of the five feature rows are "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | not claimed | No summarisation method is offered or documented; the docs state summarisation happens upstream. See 1. |
| SUM-UNB-LABELS | not claimed | No summarisation step exists in which group labels could enter. See 2. |
| SUM-PRV-LINK | not claimed | No precursor/peptide-to-protein roll-up is performed, so no link is created or kept. See 3. |
| SUM-STD-TEST | not claimed | No summarisation method exists to test; the test file named after the import function is a placeholder. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | unclear | The internal `readQuantTable()` collapses duplicate rows per (Protein.Group, file) with `fun.aggregate = max` ([code](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L303)), but this is a maximum, not sum or top-N, it is undocumented, and the documentation states the input is already a protein-level matrix, so it is undecided whether the tool "offers" any roll-up. |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | not found | |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. SUM-STD-DOC: no summarisation method is documented because none is performed

The part covers rolling precursor or peptide values up to proteins. ProteinBatcher documents that this happens before the tool ever sees the data. The vignette's overview states the package "does **not** perform upstream quantification: it operates on a protein-level abundance matrix (it specifically targets DIA-NN `pg_matrix` outputs)" ([Vignette.Rmd L21-L27](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L21-L27)), and its comparison with msqrob2 draws the boundary explicitly: msqrob2 "can start either from raw peptide intensities or from summarised protein values" and is "a peptide-to-protein modelling framework", whereas "ProteinBatcher ... operates on a plain protein-level `SummarizedExperiment`" ([Vignette.Rmd L70-L88](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L70-L88)). The pipeline man page lists the steps as import → missingness filter → imputation → limma testing → output organisation, with no summarisation step ([run_proteomics_pipeline.Rd L128-L137](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L128-L137)).

In the code, `run_proteomics_pipeline()` hard-codes `level = "protein"` for its import call ([Step6_Wrapper_Workflow.R L274-L290](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L290)), and the import helper rejects every non-protein level for DIA input with `stop("Current level is not supported.")` ([Wrapper_Imputation_helpers.R L507-L511](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L507-L511), [L547-L549](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L547-L549)). The mzTab reader reads only the mzTab protein (PRH/PRT) section — per-assay protein abundances that were already summarised by the exporting tool — and never touches peptide or precursor sections ([MzTab_reader.R L87-L100](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L87-L100), [L116-L125](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L116-L125)). A repository-wide search for "polish", "MaxLFQ", "iBAQ", "top-N" and related terms found no matches in code, documentation or tests (only protein-name false positives in the example data). Consequently there is no summarisation method to document with a reference (SUM-STD-DOC), no step in which condition labels could enter (SUM-UNB-LABELS), no roll-up whose precursor link could be preserved (SUM-PRV-LINK), and no method to test against known results or edge cases (SUM-STD-TEST).

The one piece of roll-up-like code in the repository is discussed under section 5.

## 2. SUM-UNB-LABELS: no summarisation step exists in which group labels could enter

Group labels (`condition`, contrast factors) enter ProteinBatcher only downstream of import, in the missingness filter and the limma design ([Step6_Wrapper_Workflow.R L283-L299](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L299)). Since no summarisation step is performed (section 1), there is nothing in this part for group labels to contaminate, and the criterion is "not claimed".

- [Pipeline body: import → filter → impute, labels used only after import](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L299)

## 3. SUM-PRV-LINK: no roll-up means no precursor/peptide link to preserve

The tool never builds a protein value from precursor or peptide values (section 1), so no protein-to-precursor link is created and none can be lost. The shipped `pg_matrix` example carries only protein-group identifiers (`Protein.Group`, `Protein.Names`, `Genes`) and per-sample values ([example data, header](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/inst/extdata/2024MK017_HaCaT_Stimulation_1to24_Astral_report.pg_matrix.tsv#L1)). The criterion is "not claimed".

- [Example input matrix header: protein-group rows, no precursor columns](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/inst/extdata/2024MK017_HaCaT_Stimulation_1to24_Astral_report.pg_matrix.tsv#L1-L1)

## 4. SUM-STD-TEST: no summarisation method exists to test

With no summarisation method (section 1), there is nothing to test against known results or edge cases. The only test file named after the import path, `tests/testthat/test-readQuantTable.R`, contains a single placeholder assertion (`2 * 2 == 4`) rather than any test of `readQuantTable()` or of an aggregation ([test-readQuantTable.R L1-L3](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-readQuantTable.R#L1-L3)); the companion mzTab test exercises only the already-summarised protein section ([test-readQuantTable-mzTab.R L20-L30](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-readQuantTable-mzTab.R#L20-L30)). The criterion is "not claimed".

- [Placeholder test in test-readQuantTable.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-readQuantTable.R#L1-L3)

## 5. Feature row notes: the undocumented max-aggregation in readQuantTable()

On the single ambiguous feature row: the internal `readQuantTable()` drops precursor-level columns (`Proteotypic`, `Precursor.Charge`, `Precursor.Id`, `Modified.Sequence`, ...) and collapses the remaining rows per (`Protein.Group`, `Protein.Names`, `Genes`, `File.Name`) with `fun.aggregate = function(x){if (all(is.na(x))){NA_real_}else max(x, na.rm = TRUE)}` ([Wrapper_Imputation_helpers.R L288-L303](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L303)). If the input had several rows per protein group per file (e.g. precursor-level intensities), this would roll them up to the maximum. However: the aggregation is a maximum, not a sum or top-N; `readQuantTable()` is internal (not exported in the NAMESPACE) and undocumented (`@noRd`); the documented input format is a one-row-per-protein-group `pg_matrix`, on which the aggregation is a no-op; and no documentation describes any roll-up behaviour. Because code only partially matches the row while no documentation describes it, the row is recorded as "unclear" rather than "found". It is likewise not listed as a new feature because new features must be documented, and this code path is not.

- [readQuantTable(): precursor columns dropped, max-aggregation per protein group and file](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L303)

# Defects noticed

- `tests/testthat/test-readQuantTable.R` is named after the internal `readQuantTable()` import function but contains only a placeholder: `test_that("multiplication works", { expect_equal(2 * 2, 4) })` ([test-readQuantTable.R L1-L3](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-readQuantTable.R#L1-L3)). The test asserts something unrelated to the function its file name points at, so the import branch — including the undocumented max-aggregation above — has no test coverage. (The companion `test-readQuantTable-mzTab.R` does test the mzTab reader, but only of the already-summarised protein section.)

# Not run

- `readQuantTable()` was not executed to determine whether its max-aggregation branch triggers for a real DIA-NN `pg_matrix` file; the review prohibits running the tool, so this was judged from source and documentation only.
- The Bioconductor package build (`R CMD check`, vignette rendering, test suite execution) was not run; tests were read only.