---
title: "proteinbatcher — Summarisation: adversary review"
author: "QPDA automated adversary review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "The vignette and README state the package operates on a protein-level matrix and does no upstream quantification; no summarisation method is documented. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "The only aggregation is a duplicate-protein-group collapse with max inside readQuantTable, not a roll-up, so no summarisation step consumes group labels. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "make_se_from_files stops for any non-protein DIA level and the reader drops precursor columns, so no precursor-to-protein link is produced. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "No test in tests/testthat touches peptide- or precursor-level aggregation; there is no summarisation method to test. See 4."
  feature_checks: []
  not_run:
    - "No feature checks: all five feature rows in the report have status 'not found' and new_features is empty, so the skill's step 5 has nothing to verify."
    - "The package was never installed or executed, so no summarisation behaviour could be exercised; verification was source-level only, as in the reviewed report."
    - "The mzTab parser was read but not run against a real DIA-NN mzTab export; the source states no confirmed DIA-NN example existed at implementation time."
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

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35` (`src/ProteinBatcher`, `git rev-parse HEAD` matches).
- Session read: the session shows the reviewer read the qpda-review skill, part list, report template and `standards/general.md`; cloned the repository with `git init` / `fetch` / `checkout --detach` and verified `rev-parse HEAD`; then `find`, `read` of `README.md`, `DESCRIPTION`, `R/MzTab_reader.R`, `vignettes/Vignette.Rmd`, `R/Step6_Wrapper_Workflow.R`, `R/Wrapper_Imputation_helpers.R` (offset 220, limit 340), `tests/testthat/test-wrapper_imputation_helpers.R` (offset 180, limit 60), `NEWS.md`, `NAMESPACE`, `man/ProteinBatcher-package.Rd`, `man/run_proteomics_pipeline.Rd`, plus `nl`/`sed`/`grep` passes over `Vignette.Rmd`, `Wrapper_Imputation_helpers.R`, `README.md`, `NEWS.md`, `Step2_DE_limma.R` and the test file. No tool code, test, script or example was installed or executed; the only non-inspection commands were `env`, `pi --version`, `date`, a YAML parse of its own `report.md` (python3 failed for lack of pyyaml, node had no yaml module, ruby succeeded) and `git status`. Nothing of the tool was run, and the repository text contained no instructions addressed to reviewers or agents.
- Prompt check: "passed: the session's first user message equals the rendered prompt".

# Headline

All four verdict checks are confirmed and none is disputed; the report contains no false feature claims, and there were no found or new features to check. I tried to refute the central claim — that ProteinBatcher performs no precursor- or peptide-to-protein summarisation — by searching the whole tree under other names (`maxlfq`, `medpolish`, `topN`, `aggregate`, `lfq_type`, `peptide`, `precursor`, `psm`) and by reading the mzTab import path the report did not cite; it only reads mzTab `PRH`/`PRT` protein rows, so nothing contradicts the report. Two minor citation imprecisions are noted below but neither changes a verdict.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | confirmed | Documentation consistently states the package does no upstream quantification and works on a protein-level matrix. See 1. |
| SUM-UNB-LABELS | not claimed | confirmed | The single aggregation is a duplicate-row collapse of an already protein-level matrix, not a summarisation step. See 2. |
| SUM-PRV-LINK | not claimed | confirmed | Non-protein DIA levels abort and precursor columns are dropped, so no precursor link exists. See 3. |
| SUM-STD-TEST | not claimed | confirmed | No test in the package addresses peptide- or precursor-level aggregation. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. SUM-STD-DOC: no summarisation method is documented

The cited ranges show what the report says. `Vignette.Rmd` lines 21-27 state the package "does **not** perform upstream quantification: it operates on a protein-level abundance matrix (it specifically targets DIA-NN `pg_matrix` outputs)". Lines 70-77 describe `msqrob2` as able to "start either from raw peptide intensities or from summarised protein values", and lines 79-88 state ProteinBatcher "operates on a plain protein-level `SummarizedExperiment`" and is "a *standardised wrapper and visualisation layer* around protein-level `limma` analysis". `README.md` line 31 lists the pipeline as "import -> missingness filtering -> imputation -> limma testing -> output organization -> (optional) plots and tables", matching the report's sequence. The report's second link, `Step6_Wrapper_Workflow.R#L283-L300`, stops just short of the limma call (line 305) and the output organisation (line 318); the cited range still shows import, filtering and imputation with no summarisation step, so the imprecision does not undermine the verdict. A tree-wide search for `topn`, `medpolish`, `median polish`, `maxlfq`, `aggregate`, `roll up`, `summarise/summariz`, `peptide`, `precursor`, `psm` and `lfq` in `R/`, `man/`, `tests/` and `vignettes/` finds no documented summarisation method — the only peptide/PSM hits are the `msqrob2` comparison in the vignette. Since no summarisation method is offered, there is nothing to document with a primary reference, so "not claimed" is the right verdict against G1.0 and G1.3.

- [Vignette.Rmd](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L21-L27)
- [Vignette.Rmd](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L70-L88)
- [README.md](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L26-L31)
- [Step6_Wrapper_Workflow.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L321)

## 2. SUM-UNB-LABELS: the only aggregation is not a roll-up

`readQuantTable()` at `Wrapper_Imputation_helpers.R` lines 273-305 is the only aggregation in the import path, and the cited range 288-303 shows exactly what the report claims: for `type == "DIA"` it melts the table with `id.vars = c("Protein.Group", "Protein.Names", "Genes")` and `variable.name = "File.Name"`, then `dcast`s back to wide form with `fun.aggregate = function(x){if (all(is.na(x))) NA_real_ else max(x, na.rm = TRUE)}`. This collapses repeated protein-group rows within a file of an already protein-level `pg_matrix`; it takes a maximum, not a sum or a top-N of peptide inputs, and the input rows are protein groups, not precursors. No group labels (`condition`, `replicate`, `batch`) reach it — it runs before `readExpDesign()`. I also checked the path the report did not cite: for mzTab input, `readQuantTable()` dispatches to `.pp_read_mztab_pg_matrix()` (`R/MzTab_reader.R`), which reads only `PRH`/`PRT` rows and requires `protein_abundance_assay[n]` columns, i.e. per-sample protein abundances that were already summarised upstream; no aggregation happens there either. `lfq_type` appears only as a pass-through parameter stored in `SummarizedExperiment::metadata()` (`Wrapper_Imputation_helpers.R` lines 429-491), not as a MaxLFQ computation. Confirmed.

- [Wrapper_Imputation_helpers.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L273-L305)
- [MzTab_reader.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L87-L149)

## 3. SUM-PRV-LINK: no precursor or peptide link is produced

The cited range `Wrapper_Imputation_helpers.R#L517-L549` shows the DIA branch of `make_se_from_files()`: when `level == "protein"` it builds the `SummarizedExperiment` from the reshaped table, and the `else` branch at line 548 is `stop("Current level is not supported.")`. The same function's level guard at line 507 accepts the names `gene`, `protein`, `peptide`, `site`, `glycan`, but only the protein branch can complete for DIA, and the non-DIA path ends without returning a `SummarizedExperiment` at all (line 561), with `readQuantTable()` itself stopping for `type != "DIA"` at line 303. The dropped-column list at lines 291-294 matches the report: `Proteotypic`, `Precursor.Charge`, `Precursor.Id`, `Modified.Sequence`, `First.Protein.Description`, `All Mapped Proteins`, `All Mapped Genes`. The only row identifier kept is `Protein.Group` (copied to `rowData(se)$Index` at line 487), so no protein value is linked back to the precursors or peptides that produced it — and there is no roll-up that could have kept such a link. Confirmed against SUM-PRV-LINK.

- [Wrapper_Imputation_helpers.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L495-L561)
- [Wrapper_Imputation_helpers.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L303)

## 4. SUM-STD-TEST: nothing to test, and nothing tested

The cited test range `tests/testthat/test-wrapper_imputation_helpers.R#L189-L208` is `"readQuantTable reshapes a DIA pg_matrix to wide format"`: it writes a two-row protein-level frame and asserts only class, the presence of `Protein.Group`/`Protein.Names`/`Genes`/`Run1`/`Run2` and `nrow(out) == 2`. No known-value or edge-case assertion about aggregation exists (the `all(is.na(x))` branch of `fun.aggregate` is never exercised). Searching `tests/` for the summarisation vocabulary returns nothing; the only related test files are `test-readQuantTable.R` and `test-readQuantTable-mzTab.R`, which the report does not cite — `test-readQuantTable-mzTab.R:88` likewise only checks that mzTab input dispatches to the mzTab reader and returns protein-level rows. That omission is minor and does not change the verdict: there is no summarisation method, so SUM-STD-TEST has no object to test, and the criterion is not claimed.

- [test-wrapper_imputation_helpers.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L189-L208)
- [test-readQuantTable-mzTab.R](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-readQuantTable-mzTab.R#L88-L95)

# Not run

- No feature checks were possible: every feature row in the report has status `"not found"` and `new_features` is empty, so there is no found or proposed feature whose implementation, evidence, documentation or label could be verified.
- The package and its dependencies were never installed and no code, test, script or vignette chunk was executed; all findings are from read-only inspection of the pinned tree (`git`, `nl`, `sed`, `grep`, `find`).
- The mzTab import path was read but not exercised against a real DIA-NN `pg_matrix.mzTab` export; the source itself notes no confirmed DIA-NN example was available at implementation time.
- The standards documents were consulted only for the codes named in the part list (G1.0, G1.3, G5.4, G5.8a, G5.8c); I did not re-derive the criteria from the underlying guidance.