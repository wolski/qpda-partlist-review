---
title: "proteinbatcher — Technical-effect correction: AI-assisted part review"
author: "Reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: technical_effects
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "Batch/block handling is documented as a limma model term, but no primary reference from published academic literature is listed for the method (G1.0 not met); terminology (G1.3) is clarified. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "Technical effects enter as model terms (batch covariate, condition:batch interaction, and a block/duplicateCorrelation term), so condition is modeled separately and biological differences are protected; no corrected matrix is produced. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "not claimed"
      reason: "The tool never produces a corrected intensity matrix; it keeps se_raw/se_filt/se_imp and models batch as a covariate, so there are no corrected values to keep alongside uncorrected ones. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "The tests for the batch/block handling assert only that the model runs, returns the expected structure, and errors cleanly on bad input; no test injects a known technical effect and verifies a correct/recovered condition effect (G5.4/G5.6). See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "not found"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "test_limma_customized() (design_formula), run_proteomics_pipeline() (formula), block_effect/block_var via limma::duplicateCorrelation()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L163"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L212-L217"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects:
    - summary: "README states block_effect uses colData(se)$block, but the code uses block_var (default 'donor_id'); there is no 'block' column in the annotation schema."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L43"
  not_run:
    - "The tool's code was never installed or executed, and its tests were read but not run (per the skill ground rules); no R session, vignette build, or R CMD check was performed."
    - "The large shipped example pg_matrix TSV was not parsed or processed; only its role as input was read from the documentation."
    - "Whether a batch-corrected matrix can be produced was determined only by source search (no ComBat/RemoveBatchEffect/batch-correction code exists), not by running the pipeline."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: technical_effects
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from the local plugin at `<repository>/skills/qpda-review` (no repository URL / commit recorded for the skill itself).

# Method

- Components cloned: ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher` → 0
  - `git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35` → 0
  - `git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD` → 0
  - `git -C src/ProteinBatcher rev-parse HEAD` → `ffbf19397bf870f036fd6920889c236a320c6e35`
  - Read-only inspection only: `ls`, `find`, `nl -ba`, `sed -n`, `grep -rni` across `R/`, `tests/`, `man/`, `vignettes/`, `README.md`, `DESCRIPTION`, `NEWS.md`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher handles technical effects entirely inside the limma model: `batch` is a covariate (and `condition:batch` an interaction) in the design formula, and an optional blocking term via `limma::duplicateCorrelation()`. There is no batch-correction code path that produces a corrected intensity matrix, and no run-order drift correction. The documentation describes the model-term approach well and it protects the biological factor, but the method carries no primary reference (G1.0) and the tests check only that the model runs and errors cleanly rather than recovering a known technical effect.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | No primary reference from published academic literature is listed for the batch/block method (G1.0); terminology (G1.3) is clarified. See 1. |
| TEC-UNB-BIOLOGY | ✓ | Batch and block enter as model terms, condition is modeled separately, and no corrected matrix is produced. See 2. |
| TEC-PRV-RAW | not claimed | No corrected matrix is produced, so there are no corrected values to keep alongside uncorrected ones. See 3. |
| TEC-STD-TEST | ✗ | Tests assert the model runs and errors cleanly but do not test correction against data with a known technical effect (G5.4/G5.6). See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | not found | |
| technical effects handled as a model term | found | [test_limma_customized()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L163), [run_proteomics_pipeline()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L64-L67), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L212-L217) |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. TEC-STD-DOC: Documentation of the technical-effect method and its reference

I read the documentation of the batch/block handling and searched the whole repository for any primary academic reference. The method is documented: the vignette states that the design is `~ 0 + condition + batch + condition:batch` and that `batch` is "a batch or sample-preparation factor (e.g. acquisition day), used as a covariate"; the man pages describe `block_effect`/`block_var` and the `formula` argument. However, a repository-wide search for `Ritchie`, `Smyth`, `Phipson`, `citation`, `doi`, `DOI`, `references`, `publication`, `J. Stat` and `Bioconductor` returned no primary reference to limma or to any batch/blocking method. G1.0 ("list at least one primary reference from published academic literature") is therefore not met. The statistical terminology is clarified (batch, block, condition, interaction are each described), so G1.3 is met, but the criterion requires both.

- [Vignette: batch as covariate and interaction factor](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L159-L162)
- [Vignette: design formula ~ 0 + condition + batch + condition:batch](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L212-L217)
- [run_proteomics_pipeline.Rd: formula argument](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L64-L67)
- [test_limma_customized.Rd: block_effect / block_var](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L48-L56)
- [Search found no primary reference anywhere in the repo](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L23-L34) (DESCRIPTION lists limma in Imports but cites no reference)

## 2. TEC-UNB-BIOLOGY: Biological differences protected, batch as a model term

The technical factor is added to the limma design as a covariate (`design_formula`/`formula`, e.g. `~ 0 + condition + batch + condition:batch`) and, when `block_effect = TRUE`, as a blocking term via `limma::duplicateCorrelation()`. `condition` (the biological factor) is modeled separately and releveled to the reference level before fitting, so its effect is estimated while adjusting for batch rather than being removed by a matrix correction. Because batch is a model term (the alternative the criterion explicitly allows), the degrees-of-freedom concern that arises from a pre-corrected matrix feeding a test does not apply, and limma accounts for the batch coefficients. No code path removes batch from the intensity matrix.

- [test_limma_customized: design_formula and .tl_fit_limma call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L161-L163)
- [test_limma_helpers.R: .tl_make_design builds the model matrix; .tl_fit_limma with duplicateCorrelation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L69-L94)
- [run_proteomics_pipeline: block_effect/block_var forwarded](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L303-L310)

## 3. TEC-PRV-RAW: No corrected matrix to keep alongside uncorrected values

The pipeline returns `se_raw`, `se_filt` and `se_imp` (raw, filtered and imputed SummarizedExperiments), and no batch-corrected matrix. The only "before/after" pair written to disk is the imputation before/after table (`.pp_write_before_after`), which concerns missing-value imputation, not technical-effect correction. A repository-wide search for `ComBat`, `RemoveBatchEffect`, `sva`, `batchcorrect`, `batch correct`, `drift`, `run-order`, `run order` and `acquisition order` found no such code path. Since no corrected values are produced, this criterion is not claimed.

- [run_proteomics_pipeline: returns se_raw, se_filt, se_imp, effects](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L370)
- [Vignette: before/after tables are imputation QC, not batch correction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L300-L304)

## 4. TEC-STD-TEST: No correctness or parameter-recovery test against a known technical effect

The tests that exercise the batch/block handling (test-block_var.R and test-test_limma_customized.R) only assert that the model runs, that the returned object is a SummarizedExperiment with the expected columns, and that bad inputs (missing block column, single-level block) error cleanly. The block test injects a condition effect (`X[, 5:8] <- X[, 5:8] + 3`) but does not check that the estimated condition effect is recovered, and no test injects a known batch/technical effect and verifies it is accounted for. There is therefore no G5.4 correctness test or G5.6 parameter-recovery test against data with a known technical effect.

- [test-block_var.R: block_effect runs successfully, asserts structure only](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L48-L71)
- [test-block_var.R: condition effect injected but not verified](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L15-L16)
- [test-test_limma_customized.R: batch in design, asserts structure only](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L56-L84)

# Defects noticed

- README states that `block_effect = TRUE` uses `limma::duplicateCorrelation()` with `colData(se)$block`, but the code uses `block_var` (default `"donor_id"`) and the annotation schema has no `block` column (NEWS.md confirms a `block` column was previously hardcoded and removed). This is a stale-documentation contradiction.
  - [README.md#L43](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L43)
  - [Step2_DE_limma.R#L141-L142](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L141-L142)

# Not run

- The tool's code was never installed or executed; its tests were read but not run (per the skill ground rules). No R session, vignette build, or `R CMD check` was performed.
- The large shipped example `pg_matrix` TSV was not parsed or processed; only its role as an input was read from the documentation.
- Whether a batch-corrected matrix can be produced was determined only by source search (no ComBat/RemoveBatchEffect/batch-correction code exists), not by running the pipeline.
