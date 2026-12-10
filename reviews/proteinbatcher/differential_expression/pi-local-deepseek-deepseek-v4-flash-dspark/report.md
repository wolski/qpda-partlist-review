---
title: "proteinbatcher — Differential expression: AI-assisted part review"
author: "qpda-review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: differential_expression
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "The model is specified via a formula interface (RE1.0), but the model specification is not returned with the results and the model's assumptions are not documented (RE4.4, RE1.4). See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "Results include coefficients (log2FC) and confidence intervals (CI.L, CI.R), but not the number of observations per feature (RE4.5/nobs). See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✓"
      reason: "BH-FDR is controlled and documented, and the influence of LDV/LDV imputed values on the FDR is documented and accounted for. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "Each result links to the contrast (column names) and the input values (SE assay), but not to the model (design formula is not recorded in the output). See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "Tests exercise the function and check structural properties, but none test exact/noiseless relationships or parameter recovery (RE7.0, RE7.1, G5.6). See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Confidence intervals are reported, but standard errors and degrees of freedom are not, and the calibration of the reported uncertainty is not documented. See 6."
  features:
    - label: differential-expression testing
      status: "found"
      implementation: "test_limma_customized() (main entry point; also invoked by run_proteomics_pipeline())"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L181"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L62-L69"
    - label: moderated t-test (limma or equivalent)
      status: "found"
      implementation: "test_limma_customized() -> .tl_run_contrasts() (limma::eBayes on a contrasts.fit of lmFit)"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L144"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L58-L60"
    - label: linear or mixed-effects models
      status: "found"
      implementation: "test_limma_customized() -> .tl_fit_limma() (limma::lmFit linear model; duplicateCorrelation for correlated repeats, not a full mixed-effects model)"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L95"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L56-L60"
    - label: peptide-level models
      status: "not found"
    - label: Bayesian models
      status: "not found"
  new_features:
    - label: imputation-aware multiple-testing correction
      implementation: ".tl_run_contrasts() (recomputes BH-FDR after excluding features imputed as LDV in both groups of a contrast)"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L124"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L36"
  defects:
    - summary: "README documents block_effect as using colData(se)$block, but the code uses the block_var parameter (default 'donor_id')."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L43"
  not_run:
    - "The R package was not installed and no R code was executed; all evidence is source-traced from read-only inspection of the repository."
    - "limma's topTable(confint=TRUE) return columns (standard errors, degrees of freedom) were inferred from the helper that builds the output block, not by running the code."
    - "Whether the exported volcano tables contain any per-feature observation count was checked by reading the export helpers; no such column was found."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: differential_expression
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at `<repository>/skills/qpda-review`.

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher` (exit 0)
  - `git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35` (exit 0)
  - `git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/ProteinBatcher rev-parse HEAD` (exit 0) -> `ffbf19397bf870f036fd6920889c236a320c6e35`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher offers differential-abundance testing through `test_limma_customized()`, which delegates to limma (linear model + empirical-Bayes moderation) and writes per-contrast statistics (`log2FC`, `CI.L`, `CI.R`, `p.val`, `p.adj`) into `rowData()` of a `SummarizedExperiment`, with an imputation-aware BH-FDR recomputation. The part is claimed and the core features are present, but the criteria on model-specification provenance, observation counts, parameter-recovery tests and documented uncertainty are not met, so the overall picture is partial: ✓ for multiple-testing control and documentation, ✗ for the rest.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | Formula interface present (RE1.0), but the model specification is not returned with the results and assumptions are not documented (RE4.4, RE1.4). See 1. |
| DEA-STD-OUTPUT | ✗ | Coefficients (log2FC) and confidence intervals (CI.L, CI.R) are returned, but no number of observations per feature (RE4.5/nobs). See 2. |
| DEA-UNB-MULTIPLE | ✓ | BH-FDR is controlled and documented, and the influence of LDV/LDV imputed values on the FDR is documented and accounted for. See 3. |
| DEA-PRV-INPUT | ✗ | Results link to the contrast and the input assay, but not to the model (design formula is not recorded). See 4. |
| DEA-STD-TEST | ✗ | Tests check structure and error handling; none test exact/noiseless relationships or parameter recovery (RE7.0, RE7.1, G5.6). See 5. |
| DEA-UNC-REPORT | ✗ | Confidence intervals are reported but standard errors and degrees of freedom are not, and calibration is not documented. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [test_limma_customized()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L181), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L62-L69) |
| moderated t-test (limma or equivalent) | found | [.tl_run_contrasts() / limma::eBayes](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L144), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L58-L60) |
| linear or mixed-effects models | found | [.tl_fit_limma() / limma::lmFit](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L95), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L56-L60) |
| peptide-level models | not found | |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| imputation-aware multiple-testing correction | [.tl_run_contrasts()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L124) |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions

The model is specified through a formula interface: `test_limma_customized()` takes `design_formula` (default `~ 0 + condition`) and documents it in the man page, which satisfies RE1.0. However, the criterion also requires that the model specification and its assumptions be *returned with the results* and that input-data assumptions be documented.

- [formula interface parameter](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L34-L38) (RE1.0)
- [design_formula default and use](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L140-L162)
- [documented design_formula argument](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L35-L39)

The function returns the input `SummarizedExperiment` with `rowData()` augmented; it never writes the `design_formula` (or the fitted model) into `metadata(se)`. Only the `imputation_map` is read from metadata, and no model record is stored, so RE4.4 (the model specification returned with the results) is not met. The contrast is recoverable from the column names, but the design formula is not.

- [return value: rowData only, no model stored](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L165-L181)
- [statistics written as contrast-named columns](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L128-L133)

For RE1.4, the vignette mentions "empirical-Bayes moderation" but no distributional assumptions of the linear model (e.g. residual normality, variance moderation) are documented anywhere in the repository; a search for assumption terms across the R source, man pages, vignette and README found only this single mention.

- [only mention of empirical-Bayes moderation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L58-L60)

Verdict: ✗ (RE1.0 met; RE1.4 and RE4.4 not met).

## 2. DEA-STD-OUTPUT: coefficients, uncertainty, observations per feature

The output block per contrast carries the log2 fold-change (coefficient, RE4.2) and the confidence-interval bounds from `limma::topTable(..., confint = TRUE)` (RE4.3). There is no column reporting the number of observations submitted per feature (RE4.5 / `nobs()`).

- [output block: log2FC, CI.L, CI.R, p.val, p.adj](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L128-L134)
- [documented stored statistics: diff, CI.L, CI.R, p.val, p.adj (no nobs)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)

Verdict: ✗ (RE4.2 and RE4.3 met; RE4.5 not met).

## 3. DEA-UNB-MULTIPLE: multiple-testing control and imputation influence

Multiple testing is controlled with a BH adjustment that is recomputed after excluding features imputed as LDV in both groups of a contrast. The mechanism is documented in the README, the roxygen docs and the man page, and the code implements it in `.tl_run_contrasts()`.

- [recomputed BH-FDR after LDV/LDV exclusion](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L124)
- [documented imputation-aware FDR in README](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L36)
- [documented in man page details](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L71-L75)

Verdict: ✓ (the documented design controls multiple testing and accounts for the influence of the LDV/LDV imputed class on the FDR).

## 4. DEA-PRV-INPUT: link from result to model, contrast and input values

Each result links to the contrast through the `<stat>_<contrast>` column naming and is carried on the same `SummarizedExperiment` whose assay holds the (imputed) input values. There is no record of the model (design formula) in the output, so the result does not link back to the model that produced it.

- [contrast encoded in column names](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L133)
- [results written into the same SE rowData](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L165-L181)

Verdict: ✗ (contrast and input values linked; model not linked).

## 5. DEA-STD-TEST: exact/simulated relationships and parameter recovery

The tests for the limma path run on the shipped extdata and check structure (new numeric columns present, contrast names, adjusted p-values in [0,1]), error conditions (missing block column, single-level block variable), and the LDV/LDV FDR behaviour. None of them simulate data with known relationships and check that the model recovers the known coefficients, which is what RE7.0, RE7.1 and G5.6 require.

- [structural tests on extdata](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L1-L117)
- [LDV/LDV FDR test (not parameter recovery)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L158-L216)
- [block_effect error tests](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L100-L145)

Verdict: ✗ (RE7.0, RE7.1, G5.6 not met).

## 6. DEA-UNC-REPORT: calibration and documentation of uncertainty

Confidence-interval bounds (`CI.L`, `CI.R`) are reported per contrast, so the output is not limited to p-values. However, standard errors and degrees of freedom are not reported, and the man page only lists the stored statistics without documenting the calibration (e.g. that the intervals are based on limma's moderated t-statistic and the associated degrees of freedom).

- [CI.L, CI.R reported](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L128-L134)
- [documented stored statistics, no SE/df and no calibration note](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)

Verdict: ✗ (uncertainty is reported as CIs, but standard errors and degrees of freedom are absent and the calibration is not documented).

# Defects noticed

- The README states that `block_effect = TRUE` "uses `limma::duplicateCorrelation()` with `colData(se)$block`", but the code uses the `block_var` parameter (default `"donor_id"`) and never reads a `block` column; the NEWS entry confirms the hardcoded `block` column was replaced by `block_var`.
  - [README claim](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L43)
  - [code using block_var](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L84-L92)

# Not run

- The R package was not installed and no R code was executed; all evidence is source-traced from read-only inspection of the repository.
- The exact set of columns returned by `limma::topTable(..., confint = TRUE)` (including any standard-error or degrees-of-freedom columns) was inferred from the helper that builds the output block, not from running the code.
- Whether any per-feature observation count is reported in the exported CSV/PDF volcano tables was checked by reading the export helpers (`.pv_export_df()`); no such column was found.
