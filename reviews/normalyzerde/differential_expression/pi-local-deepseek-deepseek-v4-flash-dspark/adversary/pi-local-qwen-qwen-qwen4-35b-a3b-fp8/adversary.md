---
title: "normalyzerde — Differential expression: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "The model formula is built internally in setupModel(), never returned or exposed via a formula interface, and the DE-model assumptions are not documented. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "The output carries only PValue/AdjPVal/log2FoldChange/featureAvg; no standard errors, confidence intervals, observation counts or coef/confint/nobs accessors exist. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "BH adjustment is applied on both statistical paths and documented as Benjamini-Hochberg; the DE step imputes nothing (grep finds no imputation code). See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "Output columns link results to contrast names and reproduce input values, but no model formula or model variables are recorded and the entry point returns nothing. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "The eight tests in test_calculateStatistics.R compare against fixed values on real/hand-written data, limma p-value assertions are commented out, and no test references the entry points. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "No standard errors, degrees of freedom or confidence intervals are computed or reported anywhere in R/, man/ or the vignette; the report plots p-value histograms. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "normalyzerDE() runs the DE pipeline at the cited lines and the vignette documents the step. See 7."
    - label: moderated t-test (limma or equivalent)
      outcome: "confirmed"
      reason: "calculateLimmaContrast() uses lmFit/contrasts.fit/eBayes/topTable, i.e. a moderated t-test; type documented in the man page. See 8."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: "setupModel() builds ~0+Variable(+Batch) fitted by limma::lmFit; linear models only, as the report states. See 9."
  not_run:
    - "The web/server interface referenced in the README (normalyzerde.serve.scilifelab.se / quantitativeproteomics.org) is not in the cloned repository, so its differential-expression behaviour could not be inspected."
    - "No code was executed (per the adversary ground rules), so test outcomes and runtime behaviour were not observed; all checks are source-traced."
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

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (`git rev-parse HEAD` = 172959e0bd190b656dd78f94e7cf3799df61f06d)
- Session read: the session (pi JSONL, 129 lines) shows the reviewer cloned the component at the pinned SHA and then only read source files (R/NormalyzerDE.R, R/calculateStatistics.R, R/NormalyzerStatistics.R, R/utils.R, R/inputVerification.R, R/data.R), man pages (normalyzerDE.Rd, calculateContrasts.Rd, generateAnnotatedMatrix.Rd, generateStatsReport.Rd), tests/testthat/test_calculateStatistics.R, the vignette, README.md, DESCRIPTION, NAMESPACE, and ran `nl`/`sed`/`grep` inspections of the same. Nothing of the tool was installed or executed; the only non-inspection commands were the clone, `pi --version`, `date`, and YAML validation of the report itself. Every file cited in the report was opened by the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All six verdicts are confirmed and all three found features are confirmed; there are no false feature claims and no disputed verdicts. Every cited line range in the report shows the claimed code at the pinned commit, and the reviewer's session was strictly read-only. The two defects listed (ANOVA vs Welch t-test in the documentation, and stale class documentation) were also spot-checked and hold.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | Formula built internally, never returned; no formula interface; DE assumptions not documented. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | Only PValue/AdjPVal/log2FoldChange/featureAvg emitted; no SE/CI/nobs accessors. See 2. |
| DEA-UNB-MULTIPLE | ✓ | confirmed | BH applied on both paths and documented; no imputation in the DE step. See 3. |
| DEA-PRV-INPUT | ✗ | confirmed | Contrast and input values traceable, model not recorded; entry point returns nothing. See 4. |
| DEA-STD-TEST | ✗ | confirmed | Fixed-value correctness checks only; limma p-value assertions commented out; entry points untested. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | No SE/df/CI anywhere; report is p-value histograms. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | normalyzerDE() runs the full DE pipeline; documented in the vignette. See 7. |
| moderated t-test (limma or equivalent) | confirmed | calculateLimmaContrast() performs a limma moderated t-test; type documented. See 8. |
| linear or mixed-effects models | confirmed | setupModel() builds a linear formula fitted by lmFit; report correctly notes no mixed models. See 9. |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions not returned or documented

Verified: `setupModel()` (R/NormalyzerStatistics.R lines 368-386) builds `~0+Variable` or `~0+Variable+Batch` internally and is a plain internal function, not exported or attached to the result. `calculateContrasts()` uses it at lines 256-261 (`stats::model.matrix(model)` → `limma::lmFit`). `generateAnnotatedMatrix()` (R/calculateStatistics.R lines 94-108) builds the output from annotation, P, FDR, Fold, Ave and data columns only. `normalyzerDE()` (R/NormalyzerDE.R lines 268-321) has no return value. The class slots (lines 22-37) hold `comparisons`, `condCol`, `batchCol` but no model or formula, and there is no `formula()` accessor anywhere (`grep setMethod/setGeneric` for coef/confint/nobs/formula/vcov finds nothing). Contrasts are strings split on "-" (`verifyContrasts`), so no user-facing formula interface exists (RE1.0). On assumptions (RE1.4): the only assumption-like text I found is in R/generatePlots.R lines 85-91, but that belongs to the normalization-evaluation report (and itself mislabels the DE test as ANOVA), not documentation of the DE model's assumptions; the verdict stands. The session opened all cited files.

- [setupModel()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386)
- [generateAnnotatedMatrix()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L108)
- [normalyzerDE()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L321)

## 2. DEA-STD-OUTPUT: no standard errors, confidence intervals or observation counts

Verified: `calculateLimmaContrast()` extracts only `P.Value`, `adj.P.Val`, `AveExpr`, `logFC` from `topTable()` (lines 428-433); `calculateWelch()` returns only P, FDR, Ave, Fold (lines 408-415). `generateAnnotatedMatrix()` emits `<contrast>_PValue`, `<contrast>_AdjPVal`, `<contrast>_log2FoldChange`, `featureAvg` plus annotation and data columns (lines 94-108). No `coef()`, `confint()` or `nobs()` accessor exists on `NormalyzerStatistics`. The log2 fold-change is the model coefficient, so RE4.2 is partially addressed as the report says; RE4.3 and RE4.5 are not met, and the ✗ verdict is supported.

- [calculateLimmaContrast()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L418-L434)
- [calculateWelch()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L416)

## 3. DEA-UNB-MULTIPLE: multiple testing controlled and documented; no imputation in this step

Verified: the Welch path applies `stats::p.adjust(..., method="BH")` (line 406); the limma path returns `topTable()`'s `adj.P.Val` (line 430), which is BH by default. The man page documents `sigThresType` as `"fdr" or "p"` with `"fdr"` defined as "Benjamini-Hochberg corrected p-values" (man/normalyzerDE.Rd lines 68-69). `filterLowRep()` (R/utils.R lines 186-203) filters rows, it does not impute; a repository-wide grep for "impute" finds no imputation code in the DE step, so the imputed-values clause is vacuously satisfied. The ✓ verdict is supported.

- [BH adjustment](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L403-L406)
- [sigThresType documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L68-L69)

## 4. DEA-PRV-INPUT: results link to contrast and inputs but not to the model

Verified: `generateAnnotatedMatrix()` names result columns after the contrasts (`paste(contrastBase, "PValue", ...)` etc., lines 94-104) and reproduces the input expression data in the same rows (lines 107-108). `normalyzerDE()` writes the annotated matrix and the report and returns nothing (lines 310-321). `calculateContrasts()` stores `comparisons`, `condCol` and `batchCol` in the object (lines 221-231) but no model, and that object is not returned by the pipeline entry point, so neither the formula nor the model variables travel with the results. The ✗ verdict is supported.

- [generateAnnotatedMatrix()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L108)
- [calculateContrasts() slot storage](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L221-L231)

## 5. DEA-STD-TEST: fixed-value correctness checks only, entry points untested

Verified: test_calculateStatistics.R contains 8 `test_that` blocks; the DE-relevant ones (lines 175-205, 207-229, 231-272, 274-316) compare p-values, adjusted p-values, fold changes and averages against hard-coded expected vectors on `log2(head(example_data_only_values))` slices or a small hand-written frame — correctness checks (G5.4), not simulated-data parameter-recovery tests (RE7.0/RE7.1, G5.6). In both limma tests the P-value and FDR assertions are commented out ("These P-values vary slightly with versions", lines 266-269 and 310-313). A repository-wide grep confirms no test references `normalyzerDE`, `calculateContrasts`, `generateAnnotatedMatrix` or `generateStatsReport`. The ✗ verdict is supported.

- [calculateWelch tests](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L175-L229)
- [limma tests with commented-out p-value assertions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L260-L272)

## 6. DEA-UNC-REPORT: reported uncertainty limited to p-values

Verified: the quantities carried through the pipeline are only P, FDR, Ave and Fold (see detail 2); a case-insensitive grep for "standard error", "confidence interval" and "degrees of freedom" across R/, man/ and the vignette finds no reporting of these for the DE coefficients (the only "standard errors" hits concern input verification of replicate measurements in the README/vignette). `generateStatsReport()` documentation describes plotting p-value histograms per contrast (man/generateStatsReport.Rd lines 44-47). The ✗ verdict is supported.

- [generateStatsReport() documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/generateStatsReport.Rd#L44-L47)

## 7. Feature: differential-expression testing

Verified: `normalyzerDE()` (R/NormalyzerDE.R lines 268-321) runs the documented pipeline — verify inputs, build `NormalyzerStatistics`, `calculateContrasts()`, `generateAnnotatedMatrix()`, write the stats matrix, `generateStatsReport()`. The vignette (lines 92-108) documents the statistical step with a worked `normalyzerDE()` call. The implementation exists and does what the label says.

- [normalyzerDE()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L321)
- [vignette statistics step](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L92-L108)

## 8. Feature: moderated t-test (limma or equivalent)

Verified: `calculateLimmaContrast()` (lines 418-434) performs `limma::makeContrasts` → `contrasts.fit` → `eBayes` → `topTable`, the standard limma moderated t-test. The man page documents `type` as "limma", "limma_intensity" or "welch" (man/normalyzerDE.Rd lines 46-48). The label and evidence match.

- [calculateLimmaContrast()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L418-L434)
- [type documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L46-L48)

## 9. Feature: linear or mixed-effects models

Verified: `setupModel()` builds `~0+Variable` (or `~0+Variable+Batch`) and `calculateContrasts()` fits it with `limma::lmFit()`/`stats::model.matrix()` (lines 256-261, 368-386) — a fixed-effects linear model; there is no mixed-effects machinery (no lme4/lmer or random-effects code in the package). The report explicitly says "linear models only, no mixed-effects models", so the finding is accurate for the "linear" alternative of the label.

- [setupModel()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386)
- [lmFit use](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L256-L261)

# Not run

- The web/server interface referenced in the README (normalyzerde.serve.scilifelab.se / quantitativeproteomics.org) is not in the cloned repository, so its differential-expression behaviour could not be inspected.
- No code was executed (per the adversary ground rules), so test outcomes and runtime behaviour were not observed; all checks are source-traced.