---
title: "normalyzerde — Differential expression: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: differential_expression
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "The model is built internally and its formula is not returned with the results; limma's assumptions are not documented and no formula interface is exposed. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "The output has log2 fold-change, p-value, adjusted p-value and average expression, but no standard errors or confidence intervals and no per-feature observation count. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✓"
      reason: "Multiple testing is controlled with Benjamini-Hochberg and documented; this step does not impute values, so the imputed-values clause is not applicable. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "Results link to the contrast (column names) and to the input values, but not to the model that produced them. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "Tests are correctness checks against fixed values, not parameter-recovery tests on data with known relationships, and the main calculateContrasts entry point is not tested. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Reported uncertainty is limited to p-values and adjusted p-values; no standard errors, degrees of freedom or confidence intervals are reported. See 6."
  features:
    - label: differential-expression testing
      status: found
      implementation: "normalyzerDE() (main entry point); calculateContrasts() for stepwise use"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L321"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L92-L108"
    - label: moderated t-test (limma or equivalent)
      status: found
      implementation: "calculateLimmaContrast() via type=\"limma\" or type=\"limma_intensity\""
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L418-L434"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L46-L48"
    - label: linear or mixed-effects models
      status: found
      implementation: "setupModel() builds the model (~0+Variable or ~0+Variable+Batch) and limma::lmFit fits it; linear models only, no mixed-effects models"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L55-L56"
    - label: peptide-level models
      status: not found
    - label: Bayesian models
      status: unclear
      note: "The package metadata declares \"Bayesian\" as a biocView (DESCRIPTION#L39) and the README mentions \"a empirical Bayes-based statistical approach implemented as part of Limma\" (README#L25). The code uses limma::eBayes (R/NormalyzerStatistics.R#L425), which is an empirical-Bayes variance moderation within a frequentist linear model rather than a Bayesian model of differential expression, so I could not decisively confirm a Bayesian model feature."
  new_features: []
  defects:
    - summary: "DESCRIPTION and the vignette abstract describe the non-limma option as ANOVA, but the implementation uses a Welch t-test."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/DESCRIPTION#L14-L15"
    - summary: "The NormalyzerStatistics class documentation lists slots filteredDataMat and filteringContrast that are not declared in setClass, and declares pairwiseCompsSig which is never populated."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L13"
  not_run:
    - "Nothing of the tool was installed or executed; all evidence is source-traced from documentation, source and test files."
    - "The web/server interface referenced in the README (quantitativeproteomics.org/normalyzerde) is not part of the cloned repository, so its differential-expression behaviour could not be inspected."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: differential_expression
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from the local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (`git rev-parse HEAD` = 172959e0bd190b656dd78f94e7cf3799df61f06d).
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` → 0
  - `ls`, `find`, `grep`, `nl -ba` (read-only inspection) → 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE performs differential expression through the `normalyzerDE()` pipeline, which builds a linear model (limma with empirical-Bayes moderation, or a Welch t-test) and writes an annotated matrix plus a p-value report. The tool does offer differential-expression testing, limma moderation and linear models, but the reported output lacks standard errors, confidence intervals and per-feature observation counts, the model specification is not returned with the results, and the tests are correctness checks against fixed values rather than parameter-recovery tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | Model built internally, formula not returned; assumptions not documented. See 1. |
| DEA-STD-OUTPUT | ✗ | No standard errors/confidence intervals, no per-feature observation count. See 2. |
| DEA-UNB-MULTIPLE | ✓ | BH multiple testing controlled and documented; no imputation in this step. See 3. |
| DEA-PRV-INPUT | ✗ | Results link to contrast and input values but not to the model. See 4. |
| DEA-STD-TEST | ✗ | No parameter-recovery tests; main calculateContrasts entry point untested. See 5. |
| DEA-UNC-REPORT | ✗ | Only p-values and fold-change reported, no SE/df/CI. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [normalyzerDE()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L321), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L92-L108) |
| moderated t-test (limma or equivalent) | found | [calculateLimmaContrast()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L418-L434), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L46-L48) |
| linear or mixed-effects models | found | [setupModel() + limma::lmFit](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L55-L56) |
| peptide-level models | not found | |
| Bayesian models | unclear | package metadata declares "Bayesian" (DESCRIPTION#L39) and README mentions "empirical Bayes" (README#L25); code uses limma::eBayes (empirical-Bayes variance moderation), not a full Bayesian model. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions are not returned or documented

The model is constructed internally in `setupModel()` as `~0+Variable` (or `~0+Variable+Batch` when a batch column is supplied), and `calculateContrasts()` calls `limma::lmFit()` on it. However, this formula is never returned to the user: `generateAnnotatedMatrix()` builds the output from the annotation matrix, the p-value / adjusted-p-value / log2-fold-change / average-expression lists and the data matrix, and does not include the model formula. `normalyzerDE()` writes the annotated matrix and a report and returns `None`. The `NormalyzerStatistics` object stores `comparisons`, `condCol` and `batchCol`, but not the model or formula, so RE4.4 (model specification via `formula()`) is not met. There is no user-facing formula interface (RE1.0): contrasts are supplied as strings such as `"1-2"` and the model is built automatically. The assumptions of the limma/empirical-Bayes approach are not documented either (RE1.4): the README only states "a empirical Bayes-based statistical approach implemented as part of Limma" without spelling out distributional assumptions or the consequences of their violation.

- [setupModel()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386)
- [calculateContrasts() model use](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L256-L261)
- [generateAnnotatedMatrix() output columns](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L108)
- [NormalyzerStatistics slots](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L37)
- [README description of the statistical approach](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25)

## 2. DEA-STD-OUTPUT: coefficients are returned but no standard errors, confidence intervals or observation counts

`generateAnnotatedMatrix()` emits columns `<contrast>_PValue`, `<contrast>_AdjPVal`, `<contrast>_log2FoldChange`, `featureAvg`, plus the annotation and data columns. The log2 fold-change is the model coefficient, so RE4.2 is partly addressed, but there are no standard errors or confidence intervals (RE4.3) and no per-feature observation count (RE4.5). In `calculateLimmaContrast()` the values extracted from `limma::topTable()` are `P.Value`, `adj.P.Val`, `AveExpr` and `logFC` only; the t-statistic (from which a standard error could be derived) and the confidence limits are not carried into the output. `calculateWelch()` likewise returns only p-value, BH-adjusted p-value, row means and mean difference. No `coef()`, `confint()` or `nobs()` accessor is provided for the `NormalyzerStatistics` object.

- [generateAnnotatedMatrix() output](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L108)
- [calculateLimmaContrast() extracted fields](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L428-L433)
- [calculateWelch() returned fields](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L408-L415)

## 3. DEA-UNB-MULTIPLE: multiple testing is controlled and documented; no imputation in this step

For the Welch path, `calculateWelch()` applies `stats::p.adjust(..., method="BH")` to the per-feature p-values. For the limma path, `calculateLimmaContrast()` returns `limma::topTable()`'s `adj.P.Val`, which by default is the Benjamini-Hochberg adjusted p-value. This is documented in the man page for `normalyzerDE()`: `sigThresType` is described as `"fdr" or "p"`, with `"fdr"` strongly recommended and defined as "(Benjamini-Hochberg corrected p-values)". The differential-expression step does not impute values: it filters low-replicate rows with `filterLowRep()` and lets the t-test/limma handle remaining `NA`s, so there is no influence of imputed values on the test statistics to document. The multiple-testing clause is therefore met and the imputed-values clause is not applicable.

- [calculateWelch() BH adjustment](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L403-L406)
- [calculateLimmaContrast() adjusted p-value](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L426-L430)
- [documentation of sigThresType as BH](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L68-L69)
- [filterLowRep() — no imputation, rows filtered](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)

## 4. DEA-PRV-INPUT: results link to contrast and input values but not to the model

The annotated output links each result to its contrast through the column names (`<contrast>_PValue`, `<contrast>_AdjPVal`, `<contrast>_log2FoldChange`) and reproduces the input expression values as columns of the same row, so the contrast and the input values are traceable. However, the model that produced each result is not recorded: the output table and the file written by `normalyzerDE()` contain neither the model formula nor the model variables (condition column, batch column), and `normalyzerDE()` returns `None`. The `calculateContrasts()` method does store `comparisons`, `condCol` and `batchCol` in the object, but not the model itself, and that object is not returned by the pipeline entry point.

- [generateAnnotatedMatrix() links contrast via column names](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L108)
- [normalyzerDE() writes the annotated matrix and returns None](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L310-L321)
- [calculateContrasts() stores comparisons, condCol, batchCol](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L221-L231)

## 5. DEA-STD-TEST: correctness tests against fixed values, not parameter-recovery tests

The tests in `test_calculateStatistics.R` exercise `calculateWelch()` and `calculateLimmaContrast()` directly, comparing their outputs (p-value, adjusted p-value, fold change, average) against fixed expected values. For the Welch tests the data is `log2(head(example_data_only_values))` (real data) or a small hand-written frame, and for the limma tests it is `log2(head(example_data_only_values))[, seq(10, 15)]`. These are correctness checks against precomputed values (G5.4-style), not parameter-recovery tests on data simulated from a model with known coefficients (RE7.0, RE7.1, G5.6). In addition, the p-value and adjusted-p-value assertions in the two limma tests are commented out ("These P-values vary slightly with versions"), so even the correctness of the limma p-values is not asserted. No test targets `calculateContrasts()`, `generateAnnotatedMatrix()`, `generateStatsReport()` or `normalyzerDE()` — the documented entry points of the part.

- [calculateWelch_data_test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L175-L205)
- [calculateWelch_limited](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L207-L229)
- [calculateLimmaContrast_data_test (p-value assertions commented out)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L231-L272)
- [calculateLimmaContrast_data_batch_test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L274-L316)

## 6. DEA-UNC-REPORT: only p-values and fold-change are reported

The output and report carry p-values, adjusted p-values, log2 fold-change and average expression, and the report is described as plotting "p-value histograms" for each contrast. No standard errors, degrees of freedom or confidence intervals are reported for the model coefficients, so the reported uncertainty is not calibrated beyond the p-value/effect-size level.

- [generateAnnotatedMatrix() reported quantities](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L108)
- [generateStatsReport() documentation — p-value histograms](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/generateStatsReport.Rd#L44-L47)

# Defects noticed

- [DESCRIPTION](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/DESCRIPTION#L14-L15) describes the non-limma option as "Limma- or ANOVA- based differential expression analysis", and the [vignette abstract](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L7) says the statistics are performed "using either the empirical Bayes Limma approach or ANOVA", but the implementation provides a Welch t-test (`type="welch"` calls `stats::t.test` in [calculateWelch()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L416)), not ANOVA.
- The `NormalyzerStatistics` class documentation lists slots `filteredDataMat` and `filteringContrast` ([lines 10-13](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L13)) that are not declared in `setClass`, and declares a `pairwiseCompsSig` slot ([line 32](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L32)) that is never populated anywhere in the package.

# Not run

- Nothing of the tool was installed or executed; all evidence is source-traced from documentation, source and test files.
- The web/server interface referenced in the README (quantitativeproteomics.org/normalyzerde) is not part of the cloned repository, so its differential-expression behaviour could not be inspected.
