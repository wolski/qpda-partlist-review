---
title: "normalyzerde — Differential expression: AI-assisted part review"
author: "qpda harness operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "Model formula exists only in undocumented internal code and is not returned with results; assumptions are not documented. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "Results carry coefficients (log2 fold change) but no standard errors, confidence intervals, or per-feature observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✓"
      reason: "Per-contrast Benjamini-Hochberg control (limma adj.P.Val, welch p.adjust) documented via sigThresType; imputed-value clause is inapplicable since the tool never imputes. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "Written results link contrast and input values but record no model (no design matrix, formula, or condition/batch column names). See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "Welch is tested against fixed known values, but limma P/FDR assertions are commented out and no simulated parameter-recovery tests exist for the models. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Only p-values, FDR, fold change and average expression are reported; no standard errors, confidence intervals or degrees of freedom. See 6."
  features:
    - label: differential-expression testing
      status: "found"
      implementation: "normalyzerDE() pipeline entry point and calculateContrasts() on a NormalyzerStatistics object"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L320, https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L213-L334"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L87-L107, https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L280-L315"
    - label: moderated t-test (limma or equivalent)
      status: "found"
      implementation: "calculateLimmaContrast() via limma lmFit / contrasts.fit / eBayes, selected by type=\"limma\" or \"limma_intensity\" in normalyzerDE() and calculateContrasts()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L418-L434"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25, https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L232-L234"
    - label: linear or mixed-effects models
      status: "found"
      implementation: "setupModel() builds a fixed-effects linear design ~0+Variable (plus ~0+Variable+Batch when batchCol is given), fitted with limma::lmFit; no mixed/random-effects option exists"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L385, https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L256-L261"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L52-L56, https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L238-L239"
    - label: peptide-level models
      status: "not found"
    - label: Bayesian models
      status: "found"
      implementation: "limma::eBayes empirical-Bayes moderation inside calculateLimmaContrast(), with the intensity-trend prior exposed as type=\"limma_intensity\"; this is the only Bayesian element and it is shared with the moderated t-test row"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L424-L426"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25, https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L232-L234"
  new_features:
    - label: "Welch's t-test (two-sample, unequal variance)"
      implementation: "calculateWelch() on a NormalyzerStatistics object, selected by type=\"welch\" in normalyzerDE() and calculateContrasts()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L416"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L44"
    - label: "one-way ANOVA across condition groups (for normalization evaluation, not user contrasts)"
      implementation: "calculateANOVAPValues() called from analyzeNormalizations(); per-feature aov p-values feeding p-histograms and lowly-variable-feature selection"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L287-L338"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L287-L297, https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L7"
  defects:
    - summary: "limma P-value and FDR assertions are commented out in the tests, so the limma path is asserted only for fold change and average expression although expected p-values are written in the test"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L266-L271"
    - summary: "the batchCol slot is declared numeric but calculateContrasts assigns a factor to it, while the documented batch example passes a batch column; the runtime consequence was not verified (nothing executed)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L36, https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L223-L227"
    - summary: "the contrast-level validation length(x %in% level) == 0 can never be true for a non-empty design column, so the documented 'No samples matching condition' errors are unreachable when samples exist"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L281-L292"
  not_run:
    - "No code, tests, examples or builds were installed or executed; all evidence is source-traced (per skill rules)."
    - "Whether limma's topTable $adj.P.Val is Benjamini-Hochberg adjusted was not verified from this repository; limma is an external package. The repository itself documents BH only for the sigThresType parameter and for the welch path's p.adjust call."
    - "Whether the documented batchCol example runs, given the numeric slot / factor assignment inconsistency, was not checked (nothing executed)."
    - "The online web server at quantitativeproteomics.org and the pkgdown site were not reviewed; only the repository contents at the pinned commit were read."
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

qpda-review, local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/NormalyzerDE rev-parse HEAD` → 172959e0bd190b656dd78f94e7cf3799df61f06d (exit 0)
  - `ls src/NormalyzerDE`, `cat src/NormalyzerDE/DESCRIPTION` (exit 0)
  - read tool on R/NormalyzerStatistics.R, R/NormalyzerDE.R, R/calculateStatistics.R, R/analyzeResults.R (offset 270), R/utils.R (offset 90), README.md, vignettes/vignette.Rmd (offsets 85, 275), tests/testthat/test_calculateStatistics.R (exit 0)
  - `grep -n` / `sed -n ... | nl -ba` line-numbered reads of R/NormalyzerStatistics.R, R/NormalyzerDE.R, R/calculateStatistics.R, R/analyzeResults.R, R/utils.R, README.md, vignettes/vignette.Rmd, man/calculateContrasts.Rd, man/normalyzerDE.Rd, tests/testthat/test_calculateStatistics.R (all exit 0)
  - `grep -n` over the skill's references/standards/regression.md and references/standards/general.md (exit 0)
  - `pi --version` → 1.8.0 (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE offers differential expression as a second workflow (`normalyzerDE()` / `calculateContrasts()`) on a user-chosen normalized matrix, testing pairwise condition contrasts with limma's moderated t-test (optionally with a batch term and an intensity-trend prior) or a Welch t-test, and writing a per-contrast table of P, FDR, log2 fold change and average expression plus a diagnostic PDF report. The testing itself is a sound, documented delegation to limma with per-contrast BH control, but the reporting around it is thin: no model specification or provenance is returned with results, no standard errors, confidence intervals or per-feature observation counts are reported, and the limma path's p-value assertions are disabled in the tests, so several STD/PRV/UNC criteria fail.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | Model formula lives only in undocumented internal code and is not returned with results; assumptions undocumented. See 1. |
| DEA-STD-OUTPUT | ✗ | Coefficients (log2 fold change) present, but no SEs/CIs and no per-feature observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✓ | BH control per contrast, documented; imputed-value clause inapplicable (tool never imputes). See 3. |
| DEA-PRV-INPUT | ✗ | Written results link contrast and input values but not the model. See 4. |
| DEA-STD-TEST | ✗ | Fixed-value Welch tests exist; limma P/FDR assertions commented out; no simulated parameter recovery. See 5. |
| DEA-UNC-REPORT | ✗ | Only p-values and effect sizes reported; no SEs, CIs or degrees of freedom. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [`normalyzerDE()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L320), [`calculateContrasts()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L213-L334), [vignette](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L87-L107) |
| moderated t-test (limma or equivalent) | found | [`calculateLimmaContrast()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L418-L434), [README](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25) |
| linear or mixed-effects models | found | [`setupModel()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L385) fixed-effects linear design with optional batch term ([man](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L52-L56)); no mixed/random-effects option |
| peptide-level models | not found | |
| Bayesian models | found | [limma `eBayes` empirical-Bayes moderation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L424-L426), [README](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25); shared with the moderated t-test row, no other Bayesian model |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| Welch's t-test (two-sample, unequal variance) | [`calculateWelch()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L416), selected by `type="welch"` |
| one-way ANOVA across condition groups (for normalization evaluation, not user contrasts) | [`calculateANOVAPValues()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L287-L338) |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions are not documented with or returned by results

The user-facing entry points are `normalyzerDE()` and `calculateContrasts()`. Their documentation describes the test family ("limma", "limma_intensity", "welch") and an optional batch column, but never the model itself: the design formula `~0+Variable` (or `~0+Variable+Batch`) exists only in `setupModel()`, an internal function with no documentation, and the users specify design columns (`condCol`, `batchCol`), not a formula interface (RE1.0), with no documented reason for that choice. No distributional or other assumptions of the limma or Welch tests are documented anywhere in README, vignette or man pages (RE1.4); the only assumption-adjacent text is about ANOVA p-histograms in the normalization-evaluation report.

The model specification is also not returned with the results. The `NormalyzerStatistics` object stores `designDf`, `condCol`, `batchCol` and `comparisons` slots, but not the model formula, and no formula or design matrix is exposed by any accessor (RE4.4). The written `<jobName>_stats.tsv` contains no model information at all. What is met: the test type and the batch-compensation option are documented in the man page and docstrings.

- [normalyzerDE docstring and signature](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L232-L242)
- [setupModel, undocumented internal formula](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L385)
- [NormalyzerStatistics class slots](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L38)
- [calculateContrasts man page](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L33-L56)

## 2. DEA-STD-OUTPUT: no standard errors, confidence intervals, or observation counts

`calculateLimmaContrast()` keeps only four quantities from `limma::topTable()`: `P.Value`, `adj.P.Val`, `AveExpr` and `logFC`; the Welch path computes P, BH-adjusted FDR, mean difference and row means. `calculateContrasts()` stores exactly these four measures (`statMeasures <- c("P", "FDR", "Ave", "Fold")`), and `generateAnnotatedMatrix()` writes them per contrast into the output table alongside the annotation and input matrices. So coefficients (log2 fold change) are included (RE4.2 met), but no standard errors or confidence intervals on coefficients are returned anywhere (RE4.3 not met — limma's fit object carries them but is discarded), and the number of observations per feature is never reported (RE4.5 not met); rows that fail the replicate filter simply receive `NA` statistics without a count being recorded.

- [calculateLimmaContrast result extraction](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L418-L434)
- [statMeasures in calculateContrasts](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L252)
- [generateAnnotatedMatrix output construction](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L79-L108)

## 3. DEA-UNB-MULTIPLE: multiple testing is controlled per contrast with BH; imputation clause inapplicable

Multiple testing is controlled within each contrast by the Benjamini-Hochberg method: the limma path keeps `limmaTable$adj.P.Val` (limma's topTable adjusted P-values) and the Welch path applies `stats::p.adjust(welchPValCol, method="BH")` explicitly. This is documented for users through the `sigThresType` parameter of `normalyzerDE()`, whose docstring states that "fdr" (Benjamini-Hochberg corrected p-values) is strongly recommended, and the default significance reporting in the stats report uses FDR. Group labels enter the step by design — this is the contrast-testing step — through `condCol`/`batchCol` design columns, which is exactly what the test is for; `verifyContrasts()` and `setupModel()` check the contrast strings against the design column levels.

The imputed-value clause does not apply: NormalyzerDE never imputes. Input matrices with missing values are handled by dropping rows that lack the required minimum number of non-NA values per condition combination (`filterLowRep` with `leastRepCount`) before fitting, which is documented in the `leastRepCount` parameter docs and the `filterLowRep` docstring. There is no documentation of imputed-value influence because no imputation exists in this part.

- [BH adjustment in the Welch path](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L416)
- [adj.P.Val kept from limma topTable](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L426-L432)
- [sigThresType documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L245-L248)
- [Row filtering before fitting](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L234-L249)
- [filterLowRep](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L178-L203)

## 4. DEA-PRV-INPUT: results record contrast and input values, but no model

The persistent result of the differential-expression workflow is `<jobName>_stats.tsv`, written by `normalyzerDE()` from `generateAnnotatedMatrix()`. That table carries the contrast identity in its column names (`<contrast>_PValue`, `<contrast>_AdjPVal`, `<contrast>_log2FoldChange`) and appends the input expression matrix columns after the statistics, so each result row links to the contrast and the input values that produced it. What is missing is the model: the written table records no design matrix, no model formula, no `condCol`/`batchCol` names, and no `leastRepCount` or `logTrans` settings. In memory the `NormalyzerStatistics` object does retain `designDf`, `condCol`, `batchCol` and `comparisons` alongside the result lists, but `normalyzerDE()` never serializes that object, so the model linkage exists only for the lifetime of the R session. Since the written result does not link to the model, the criterion is not met.

- [Result table written by normalyzerDE](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L307-L316)
- [generateAnnotatedMatrix output columns](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L79-L108)
- [In-memory slots holding design and contrast info](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L38)

## 5. DEA-STD-TEST: fixed-value tests for Welch, disabled p-value assertions for limma, no parameter recovery

The test suite exercises the statistics helpers against fixed known values: `calculateWelch` is asserted against hard-coded expected P, FDR, fold and average values on a slice of the example data and on a small hand-built matrix (including the NA edge case where a row yields `NA`), which are correctness tests in the G5.4 sense. For the limma path, `calculateLimmaContrast` tests assert expected fold changes and averages, but the expected P and FDR assertions are commented out ("These P-values vary slightly with versions / Commented out not to break tests with version updates"), and a second batch-design test does the same. There are no tests with simulated data and known effects for the differential-expression models — parameter recovery in the G5.6 sense is absent — and no noiseless exact-relationship tests in the RE7.0/RE7.1 sense; the random-data helper `setupTestData()` is used for the normalization-evaluation part, not the DE models.

- [Welch tests with fixed expected values](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L175-L229)
- [limma test with commented-out P/FDR assertions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L231-L272)
- [batch-design limma test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L274-L316)

## 6. DEA-UNC-REPORT: uncertainty is p-values only

The reported outputs per contrast are P-value, BH-adjusted P-value, log2 fold change and average expression (columns `<contrast>_PValue`, `<contrast>_AdjPVal`, `<contrast>_log2FoldChange`, plus `featureAvg`). No standard errors, confidence intervals, t-statistics, B-statistics or degrees of freedom reach any output or accessor: `calculateLimmaContrast()` discards everything from the fitted limma object except the four measures above, and the Welch path computes only the p-value from `t.test`. The diagnostic report adds p-value histograms, MA/volcano scatter and PCA, which help visually but report no calibrated per-feature uncertainty. The criterion — reported uncertainty beyond p-values — is not met.

- [Four retained measures from topTable](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L426-L433)
- [Welch path returns P/FDR/Ave/Fold only](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L416)
- [Annotated matrix columns](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L91-L108)
- [Stats report contents](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L135-L213)

# Defects noticed

- The limma tests write expected P and FDR vectors but the assertions are commented out, so the test asserts less than the documented expected values; the comment attributes this to version drift in limma ([test_calculateStatistics.R L266-L271](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L266-L271)).
- The `batchCol` slot is declared `"numeric"` ([NormalyzerStatistics.R L36](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L36)) while `calculateContrasts` assigns `as.factor(designDf[, batchCol])` to it ([L223-L227](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L223-L227)); the docstring example passes a batch column. Whether this raises at runtime was not checked (nothing executed).
- The contrast-level guard `if (length(sampleReplicateGroupsStrings %in% level1) == 0)` ([NormalyzerStatistics.R L281-L292](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L281-L292)) tests the length of a vector that has one element per sample, so the documented "No samples matching condition" errors cannot fire when the design column is non-empty.
- In `calculateWelch`, the inner `doTTest` accepts a `default=NA` argument that is never used ([NormalyzerStatistics.R L393-L401](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L393-L401)).

# Not run

- No code, tests, examples or builds were installed or executed; all evidence is source-traced (per skill rules).
- Whether limma's `topTable $adj.P.Val` is Benjamini-Hochberg adjusted was not verified from this repository; limma is an external package. The repository itself documents BH only for the `sigThresType` parameter and the welch path's `p.adjust` call.
- Whether the documented `batchCol` example runs, given the numeric-slot/factor-assignment inconsistency, was not checked (nothing executed).
- The online web server (quantitativeproteomics.org/normalyzerde) and the pkgdown site were not reviewed; only the repository contents at the pinned commit were read.