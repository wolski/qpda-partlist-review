---
title: "proteinbatcher — Technical-effect correction: AI-assisted part review"
author: "QPDA automated review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "The batch/blocking mechanisms are documented and linked to limma, but no primary literature reference and no statement of the batch-model assumptions appear anywhere in the package. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "Batch and blocking enter only as terms of the limma design/fit, jointly with condition; no corrected matrix is produced, so biological differences are not removed and degrees of freedom are handled inside the linear model. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "Because correction happens only in the model, the intensity matrix is never overwritten; the pipeline returns se_raw, se_filt and se_imp with the assay untouched. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "Tests run the batch design and blocking on data with batch columns, but assert only structure; no test checks recovery of a known injected technical effect (G5.4, G5.6). See 4."
  features:
    - label: "technical effects handled as a corrected matrix"
      status: "not found"
    - label: "technical effects handled as a model term"
      status: "found"
      implementation: "test_limma_customized() (design_formula with batch covariate; paired adds replicate; block_effect/block_var fit limma::duplicateCorrelation()); run_proteomics_pipeline() forwards formula, paired, block_effect, block_var"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L163; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L66-L95; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L305-L311"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L169; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L77-L82; https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L88-L115"
    - label: "run-order drift correction"
      status: "not found"
  new_features: []
  defects:
    - summary: "run_proteomics_pipeline() roxygen says batch, replicate and block annotation columns are 'required', but the code accepts only file/sample/sample_name/condition as required and NEWS.md and tests confirm batch/donor_id/replicate are optional"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L19-L28"
    - summary: "The vignette states seven annotation columns are 'required' (including replicate, batch, donor_id), contradicting the validator, which requires only four, and the NEWS.md entry for v0.99.7"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L162"
  not_run:
    - "No code of the tool was installed or executed (skill rule): test outcomes, limma's handling of the design matrix at runtime, and vignette output were read, not run."
    - "The feature search for a corrected-matrix method (ComBat, limma::removeBatchEffect(), or any equivalent) covered R/, man/, vignettes/, README.md, NEWS.md and DESCRIPTION by text search; no generated artefacts outside these were inspected."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review at 6aea1008b820ad496bed458029f7cac4f8bb2316.

# Method

- Components cloned: ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher` (0)
  - `git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35` (0)
  - `git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/ProteinBatcher rev-parse HEAD` (0)
  - `ls`, `find`, `wc -l`, `grep -rn`, `nl -ba` inspections of the cloned tree (all 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher handles technical effects exclusively as model terms: a `batch` (or any user-named) covariate in a limma design formula, a `paired` option that adds `replicate`, and a correlation-aware blocking fit via `limma::duplicateCorrelation()` exposed through `test_limma_customized()` and the `run_proteomics_pipeline()` wrapper. It never produces a batch-corrected intensity matrix and offers no run-order drift correction. The design is sound with respect to protecting biological differences and preserving raw values, but the method documentation carries no primary reference or assumption statement, and no test verifies that a known technical effect is actually accounted for.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | Mechanisms documented and linked to limma, but no primary reference and no assumptions stated anywhere in the package. See 1. |
| TEC-UNB-BIOLOGY | ✓ | Batch/blocking enter only as design terms fitted jointly with condition; no corrected matrix is produced. See 2. |
| TEC-PRV-RAW | ✓ | The intensity matrix is never corrected in place; se_raw, se_filt and se_imp are returned with the assay untouched. See 3. |
| TEC-STD-TEST | ✗ | Tests exercise batch designs but assert only structure; no correctness or parameter-recovery test for a known technical effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | not found | |
| technical effects handled as a model term | found | [test_limma_customized()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L163) and [run_proteomics_pipeline()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L305-L311), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L169) |
| run-order drift correction | not found | |

New features (no row yet):

none.

# Details

## 1. TEC-STD-DOC: methods documented without primary references or assumptions

The technical-effect handling this tool offers is: (a) a technical factor (e.g. `batch`) as a covariate in the limma design `formula` / `design_formula`, (b) `paired = TRUE`, which appends `replicate` to the design, and (c) `block_effect = TRUE` with `block_var`, which fits `limma::duplicateCorrelation()` and a blocked `lmFit()`. All three are documented in the roxygen docstrings ([R/Step2_DE_limma.R L16-L21](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L16-L21), [R/Step6_Wrapper_Workflow.R L88-L115](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L88-L115)), in the man page ([man/test_limma_customized.Rd L77-L82](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L77-L82)) and in the vignette ([vignettes/Vignette.Rmd L144-L169](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L169), [L212-L218](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L212-L218)), and the package description advertises "explicit support for multivariable experimental designs including batch effects ... and correlation-aware designs via duplicateCorrelation" ([DESCRIPTION L14-L17](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L14-L17)).

However, TEC-STD-DOC requires each method to be documented with a primary reference and its assumptions (G1.0, G1.3). A search of `R/`, `man/`, `vignettes/`, `README.md` and `NEWS.md` found no citation to any published literature — no reference to the limma publications behind `lmFit`/`duplicateCorrelation`, nor to any batch-effect methodology. The only literature-adjacent pointers are `\link`/`\seealso` references to limma functions ([R/Step2_DE_limma.R L73-L76](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L73-L76)), which are cross-references to function documentation, not primary references. Nor are the assumptions of the batch-model treatment stated anywhere: the vignette notes that a balanced design makes the `condition:batch` interaction estimable ([L200-L206](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L200-L206)), but nothing documents that the batch effect is modelled additively on the log2 scale, that batch must not be confounded with condition (no check exists in `.tl_make_design()` or `.tl_check_inputs()`), or what `duplicateCorrelation` assumes about the blocking structure. What is met: a clear description of the mechanisms and their parameters. What is not: primary references and assumption statements.

- [test_limma_customized roxygen: paired/block documentation and seealso](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L16-L76)
- [Vignette: annotation schema and design parameters](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L188)
- [DESCRIPTION: batch-effect support claim](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L14-L17)

## 2. TEC-UNB-BIOLOGY: technical factors enter only as model terms

In `test_limma_customized()`, the assay is taken unchanged from the SummarizedExperiment (`raw <- SummarizedExperiment::assay(se)`), the design matrix is built from the user's `design_formula` over `colData` (so a `batch` term is a column of the design, not a preprocessing step), and the fit is `limma::lmFit()` (with `block`/`correlation` when `block_effect = TRUE`): [R/Step2_DE_limma.R L159-L163](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L159-L163), [R/test_limma_helpers.R L66-L95](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L66-L95). `paired = TRUE` only appends `replicate` to the right-hand side of the formula, preserving other covariates ([R/Step2_DE_limma.R L147-L155](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L147-L155)). Because condition and batch coefficients are estimated jointly by the linear model, the degrees of freedom consumed by the batch/blocking terms are accounted for by construction, and no intensity is ever modified by a batch correction — the "batch is a model term instead" branch of the criterion applies. Group labels enter the step (the formula is user-supplied and typically contains `condition`), which is expected for a model term and is accounted for by the joint fit. `run_proteomics_pipeline()` forwards `formula`, `paired`, `block_effect` and `block_var` to this function unchanged ([R/Step6_Wrapper_Workflow.R L305-L311](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L305-L311)).

- [test_limma_customized: assay, design and fit](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L163)
- [.tl_make_design and .tl_fit_limma](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L66-L95)

## 3. TEC-PRV-RAW: uncorrected values are the retained values

Since technical effects are handled only in the model, no corrected matrix exists and the input intensities are never overwritten. `test_limma_customized()` returns the input SummarizedExperiment with result columns appended to `rowData(se)` only ([R/Step2_DE_limma.R L165-L180](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L165-L180), documented return value at [L70-L71](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L70-L71)). The wrapper returns `se_raw` (imported, unfiltered, unimputed, uncorrected), `se_filt` and `se_imp` alongside the effects ([R/Step6_Wrapper_Workflow.R L364-L370](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370)), and the vignette confirms these are the objects after import, filtering and imputation respectively ([vignettes/Vignette.Rmd L259-L269](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L259-L269)). Uncorrected values are therefore kept; there are no corrected values that could displace them.

- [run_proteomics_pipeline return value](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370)
- [test_limma_customized merges results into rowData only](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L165-L180)

## 4. TEC-STD-TEST: batch designs are exercised but not verified against a known effect

The tests run the batch machinery: `test-test_limma_customized.R` fits `~ 0 + condition + batch + condition:batch` on the shipped extdata and checks that result columns appear, that interaction-named columns exist, and that finite adjusted p-values lie in [0, 1] ([tests/testthat/test-test_limma_customized.R L51-L116](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L51-L116)). `test-block_var.R` builds simulated SummarizedExperiment objects with a blocking column (default `donor_id` or a custom `batch`), injects a *condition* effect (`X[, 5:8] <- X[, 5:8] + 3`) so the contrast is estimable, and asserts only that the output is a SummarizedExperiment with p-adj columns present ([tests/testthat/test-block_var.R L7-L95](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L7-L95)), plus clean-error tests for missing/single-level block variables ([L100-L145](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L100-L145)).

What is missing for TEC-STD-TEST (G5.4 correctness, G5.6 parameter recovery): no test injects a known batch/technical effect into the data and asserts that the model recovers or removes it — no simulated dataset carries a batch offset, no assertion checks a batch coefficient, a logFC unchanged by a batch term, or a consensus correlation close to a known value. The only simulated signal is the condition effect, and even that is not asserted to be recovered (only structural expectations are checked). What is met: the code paths are executed on data with batch/blocking columns and error cases are tested. What is not: testing against data with a known technical effect.

- [Batch-design test with structural assertions only](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L51-L116)
- [block_var tests: injected condition effect, structural assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L7-L95)

# Defects noticed

- `run_proteomics_pipeline()`'s roxygen states the annotation file needs "Additional columns ... (`batch`, `replicate`, `block`)" ([R/Step6_Wrapper_Workflow.R L19-L28](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L19-L28)), but the code requires only `file`, `sample`, `sample_name`, `condition`; `batch`, `donor_id` and `replicate` are optional since v0.99.7 ([NEWS.md L5-L16](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NEWS.md#L5-L16), [tests/testthat/test-optional_columns.R L8-L39](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-optional_columns.R#L8-L39)). It also names a `block` column that no longer exists in the schema (`block_var` replaced it).
- The vignette likewise says seven columns "are *required* (not merely suggested)", including `replicate`, `batch` and `donor_id` ([vignettes/Vignette.Rmd L144-L162](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L162)), contradicting the validator and the v0.99.7 NEWS entry above.

# Not run

- No code of the tool was installed or executed (skill rule), so test pass/fail outcomes, limma's runtime behaviour on the design matrices (e.g. identifiability under confounded batch/condition), and the vignette's rendered outputs were read, not verified by execution.
- The feature search for a corrected-matrix method (ComBat, `limma::removeBatchEffect()`, or any equivalent) covered `R/`, `man/`, `vignettes/`, `README.md`, `NEWS.md` and `DESCRIPTION` by text search; no binary or generated artefacts outside these were inspected.