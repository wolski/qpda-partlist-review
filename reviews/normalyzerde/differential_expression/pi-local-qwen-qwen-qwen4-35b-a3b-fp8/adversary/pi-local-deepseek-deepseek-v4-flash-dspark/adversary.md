---
title: "normalyzerde — Differential expression: adversary review"
author: "qpda harness operator (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "setupModel() builds ~0+Variable(+Batch) with no roxygen docs; no formula/design-matrix accessor; no distributional assumptions documented; written table carries no model info. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "calculateLimmaContrast() keeps only P/adj.P.Val/AveExpr/logFC, statMeasures is c('P','FDR','Ave','Fold'), and generateAnnotatedMatrix writes only those plus featureAvg and the input matrix; no SE, CI or per-feature count. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "Welch path calls p.adjust(...,'BH') and limma path keeps adj.P.Val; sigThresType docstring documents BH; grep finds no imputation anywhere, so the imputed-value clause is vacuous. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "Output table links contrast (column names) and input values (dataMat appended) but records no design matrix, formula, condCol/batchCol names, leastRepCount or logTrans; normalyzerDE() never serialises the object. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "Welch is asserted against fixed values but limma P/FDR assertions are commented out (L267-269, L311-313), and no simulated parameter-recovery or noiseless-relationship tests exist for the DE models. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "Only P, FDR, log2FoldChange and featureAvg reach any output or accessor; no SE, CI, df, t- or B-statistic; the PDF report adds only histograms/MA/volcano/PCA. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "normalyzerDE() L268-L320 and calculateContrasts() L213-L334 implement the workflow; vignette L87-L107 and L280-L315 document it. See 7."
    - label: moderated t-test (limma or equivalent)
      outcome: "confirmed"
      reason: "calculateLimmaContrast() L418-L434 uses limma lmFit/contrasts.fit/eBayes; README L25 and the type docstring L232-L234 document it. See 8."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: "setupModel() L368-L385 builds ~0+Variable(+Batch), fitted with lmFit L258-260; man page L52-L56 documents the batch term; report honestly notes no mixed/random-effects option. See 9."
    - label: Bayesian models
      outcome: "confirmed"
      reason: "limma::eBayes at L425 provides empirical-Bayes moderation; README L25 documents it as 'empirical Bayes-based'; the report is transparent that it is shared with the moderated t-test row. See 10."
    - label: "Welch's t-test (two-sample, unequal variance)"
      outcome: "confirmed"
      reason: "calculateWelch() L388-L416 selected by type='welch'; man/calculateContrasts.Rd L44 documents 'Limma or welch'; Welch is not moderated so not covered by the moderated t-test row. See 11."
    - label: "one-way ANOVA across condition groups (for normalization evaluation, not user contrasts)"
      outcome: "confirmed"
      reason: "calculateANOVAPValues() L298-L338 (docstring L287-L296) computes per-feature aov p-values, called from analyzeNormalizations(); vignette L7 mentions ANOVA; no existing row names this method. See 12."
  not_run:
    - "No tool code, tests, examples or builds were installed or executed; all evidence is source-traced (per skill rules)."
    - "Whether limma's topTable $adj.P.Val is Benjamini-Hochberg adjusted was not verified from this repository (limma is external); the repository documents BH via sigThresType and the welch p.adjust call."
    - "Whether the documented batchCol example runs, given the numeric-slot / factor-assignment inconsistency, was not checked (nothing executed)."
    - "The online web server and pkgdown site were not reviewed; only repository contents at the pinned commit were read."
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

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (verified by `git rev-parse HEAD`)
- Session read: the checked report's session shows the reviewer opened `R/NormalyzerStatistics.R`, `R/NormalyzerDE.R`, `R/calculateStatistics.R`, `R/analyzeResults.R`, `R/utils.R`, `README.md`, `vignettes/vignette.Rmd`, `man/normalyzerDE.Rd`, `man/calculateContrasts.Rd`, `tests/testthat/test_calculateStatistics.R`, and the skill references (`partlist.yaml`, `report-template.md`, `standards/regression.md`, `standards/general.md`). It ran only `git` (clone/checkout/rev-parse), `ls`, `cat`, `grep`, `sed -n | nl -ba`, `pi --version`, and YAML-parse checks (`python3`, `ruby`). No tool code was installed or executed.
- Prompt check: passed (from `input/prompt_check.txt`: "passed: the session's first user message equals the rendered prompt").

# Headline

The review is accurate and well-evidenced. All six verdicts are supported by the code at the pinned commit, and the reviewer opened every cited evidence link, so all six are confirmed. Every "found" feature and both proposed new features are real, correctly documented and do what their labels say; the two features most at risk of being double-counted (Bayesian models shared with the moderated t-test row, and the one-way ANOVA used for normalization evaluation) are both handled honestly and are not false claims. No false feature claims and no disputed verdicts.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | Model formula only in undocumented `setupModel()`, no formula/design accessor, assumptions undocumented, no model in output. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | Only coefficients reported; no SE/CI and no per-feature observation count. See 2. |
| DEA-UNB-MULTIPLE | ✓ | confirmed | BH per contrast, documented; no imputation exists so the imputed-value clause is vacuous. See 3. |
| DEA-PRV-INPUT | ✗ | confirmed | Output links contrast and input values but records no model. See 4. |
| DEA-STD-TEST | ✗ | confirmed | Welch fixed-value tests; limma P/FDR assertions commented out; no parameter recovery. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | Only p-values and effect sizes reported; no SE/CI/df. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | Entry points and vignette docs present. See 7. |
| moderated t-test (limma or equivalent) | confirmed | limma lmFit/contrasts.fit/eBayes; documented. See 8. |
| linear or mixed-effects models | confirmed | Fixed-effect linear model with batch term; no mixed effects, honestly noted. See 9. |
| Bayesian models | confirmed | limma empirical-Bayes moderation; shared with moderated t-test row. See 10. |
| Welch's t-test (two-sample, unequal variance) | confirmed | `calculateWelch()` by `type="welch"`; documented; not covered by moderated t-test row. See 11. |
| one-way ANOVA across condition groups | confirmed | `calculateANOVAPValues()`; used for normalization evaluation; not covered by existing rows. See 12. |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions are not documented or returned

`setupModel()` builds `~0+Variable` or `~0+Variable+Batch` and carries no roxygen documentation (`R/NormalyzerStatistics.R#L368-L385`). There is no `formula()` or design-matrix accessor for `NormalyzerStatistics`; the accessors are only for `condCol`, `batchCol`, `comparisons`, `designDf`, `annotMat`, `dataMat` and the `pairwiseComps*` lists (`R/NormalyzerStatistics.R#L68-L172`). The user entry point exposes `condCol`/`batchCol`/`type`, not a formula interface, and no reason is given for that (`R/NormalyzerDE.R#L232-L248`, `man/normalyzerDE.Rd#L46-L56`). No distributional or other assumptions of limma/Welch are documented anywhere; the only assumption-adjacent text in the repo concerns ANOVA p-histograms in the normalisation-evaluation report (`R/generatePlots.R#L87-L90`). `normalyzerDE()` writes `<jobName>_stats.tsv` from `generateAnnotatedMatrix()` with no model information. The verdict is consistent with RE1.0/RE1.4/RE4.4.

- [setupModel](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L385)
- [class slots and accessors](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L38)
- [normalyzerDE docstring](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L232-L248)
- [normalyzerDE man page](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L46-L56)

## 2. DEA-STD-OUTPUT: no standard errors, confidence intervals, or observation counts

`calculateLimmaContrast()` extracts only `P.Value`, `adj.P.Val`, `AveExpr` and `logFC` from `topTable` (`R/NormalyzerStatistics.R#L418-L434`); the Welch path computes P, BH-FDR, row means and a mean difference (`R/NormalyzerStatistics.R#L388-L416`). `calculateContrasts()` stores exactly `statMeasures <- c("P", "FDR", "Ave", "Fold")` (`R/NormalyzerStatistics.R#L252`). `generateAnnotatedMatrix()` writes annotation + `<contrast>_PValue` + `<contrast>_AdjPVal` + `<contrast>_log2FoldChange` + `featureAvg` + the input matrix (`R/calculateStatistics.R#L79-L108`). Coefficients are therefore present (RE4.2), but no standard error, confidence interval or per-feature observation count appears anywhere; rows that fail the replicate filter get `NA` statistics without a count. Verdict is consistent with RE4.2/RE4.3/RE4.5.

- [calculateLimmaContrast result extraction](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L418-L434)
- [statMeasures](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L252)
- [generateAnnotatedMatrix output](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L79-L108)

## 3. DEA-UNB-MULTIPLE: BH control per contrast; imputed-value clause inapplicable

The Welch path explicitly calls `stats::p.adjust(welchPValCol, method="BH")` (`R/NormalyzerStatistics.R#L406`), and the limma path keeps `limmaTable$adj.P.Val` (`R/NormalyzerStatistics.R#L426-L432`). The `sigThresType` docstring states that "fdr" is "strongly recommended (Benjamini-Hochberg corrected p-values)" (`R/NormalyzerDE.R#L247-L248`). `grep -i imput` over `R/`, the vignette and README returns nothing, so NormalyzerDE performs no imputation; missing values are handled by `filterLowRep()` dropping rows below `leastRepCount` (`R/utils.R#L186-L203`). Since no imputed values exist, the "influence of imputed values" clause is vacuous and the report's ✓ is justified.

- [Welch BH adjustment](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L406)
- [adj.P.Val kept from topTable](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L426-L432)
- [sigThresType docstring](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L247-L248)
- [filterLowRep](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)

## 4. DEA-PRV-INPUT: result records contrast and input values, but no model

`normalyzerDE()` writes the annotated matrix via `generateAnnotatedMatrix()` to `<jobName>_stats.tsv` (`R/NormalyzerDE.R#L307-L316`). The output columns carry the contrast in their names (`<contrast>_PValue`/`_AdjPVal`/`_log2FoldChange`) and append the input `dataMat(nst)` columns (`R/calculateStatistics.R#L79-L108`), so each row links to the contrast and the input values. But no design matrix, model formula, `condCol`/`batchCol` names, `leastRepCount` or `logTrans` setting is written; `normalyzerDE()` returns `NULL` and never serialises the `NormalyzerStatistics` object, so the model linkage exists only in-session. Verdict is consistent.

- [Result table written by normalyzerDE](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L307-L316)
- [generateAnnotatedMatrix output columns](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L79-L108)
- [In-memory design slots](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L38)

## 5. DEA-STD-TEST: fixed-value Welch tests; disabled limma p-value assertions; no parameter recovery

`test_calculateStatistics.R` asserts Welch P/FDR/fold/ave against hard-coded expected values on a slice of example data (`#L175-L229`) and on a small hand-built matrix including an NA edge case (`#L207-L229`). For the limma path, the expected P and FDR vectors are present but the `expect_true(all.equal(...))` assertions are commented out ("These P-values vary slightly with versions / Commented out not to break tests with version updates"), leaving only fold and ave asserted (`#L266-L271` for the plain test, `#L311-L313` for the batch test). `grep` over the test suite shows no simulated-data parameter-recovery test (G5.6) and no noiseless exact-relationship test (RE7.0/RE7.1) for the DE models; `setupTestData()` is used only in the normalisation-evaluation tests. Verdict is consistent.

- [Welch tests with fixed expected values](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L175-L229)
- [limma test with commented-out P/FDR assertions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L231-L272)
- [batch-design limma test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L274-L316)

## 6. DEA-UNC-REPORT: uncertainty is p-values only

Per-contrast output is P-value, BH-adjusted P-value, log2 fold change and average expression; `calculateLimmaContrast()` discards everything from the fitted limma object except the four measures (`R/NormalyzerStatistics.R#L426-L433`), and the Welch path returns only P/FDR/Ave/Fold (`R/NormalyzerStatistics.R#L388-L416`). `generateAnnotatedMatrix()` writes these plus `featureAvg` (`R/calculateStatistics.R#L91-L108`). `generateStatsReport()` adds p-value histograms, MA and volcano scatter and PCA (`R/calculateStatistics.R#L135-L213`), which are visual but report no calibrated per-feature uncertainty. Verdict is consistent.

- [Four retained measures from topTable](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L426-L433)
- [Welch path returns P/FDR/Ave/Fold only](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L416)
- [Annotated matrix columns](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L91-L108)
- [Stats report contents](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L135-L213)

## 7. differential-expression testing

`normalyzerDE()` is the pipeline entry point (`R/NormalyzerDE.R#L268-L320`) and `calculateContrasts()` operates on a `NormalyzerStatistics` object (`R/NormalyzerStatistics.R#L213-L334`). The vignette documents the workflow in the "Running NormalyzerDE statistical comparisons" section (`vignettes/vignette.Rmd#L87-L107`) and in the stepwise DE part (`vignettes/vignette.Rmd#L280-L315`). The method exists, is documented and does what the label says.

- [normalyzerDE entry point](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L320)
- [calculateContrasts](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L213-L334)
- [vignette DE section](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L87-L107)

## 8. moderated t-test (limma or equivalent)

`calculateLimmaContrast()` fits via `limma::lmFit` (in `calculateContrasts`, `R/NormalyzerStatistics.R#L258-L260`), then `contrasts.fit` and `eBayes` (`R/NormalyzerStatistics.R#L418-L426`), selected by `type="limma"` or `"limma_intensity"`. README describes it as "a empirical Bayes-based statistical approach implemented as part of Limma" (`README.md#L25`), and the `type` docstring lists `"limma"`/`"limma_intensity"`/`"welch"` (`R/NormalyzerDE.R#L232-L234`). Confirmed.

- [calculateLimmaContrast](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L418-L434)
- [README description](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25)
- [type docstring](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L232-L234)

## 9. linear or mixed-effects models

`setupModel()` builds a fixed-effects design `~0+Variable`, or `~0+Variable+Batch` when a batch column is given (`R/NormalyzerStatistics.R#L368-L385`), which is converted by `stats::model.matrix()` and fitted by `limma::lmFit` (`R/NormalyzerStatistics.R#L256-L261`). The man page documents the optional batch term ("compensation for covariate variation in the statistical model... only compatible with a Limma-based statistical analysis", `man/calculateContrasts.Rd#L52-L56`). This satisfies the "linear" half of the row; the report is transparent that no mixed/random-effects option exists. Confirmed.

- [setupModel](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L385)
- [lmFit on the design](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L256-L261)
- [man page batch term](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L52-L56)

## 10. Bayesian models

`calculateLimmaContrast()` calls `limma::eBayes(fitContrasts, trend=useIntensityTrend)` (`R/NormalyzerStatistics.R#L424-L426`), giving empirical-Bayes moderation, with an intensity-trend prior exposed via `type="limma_intensity"`. README describes the tool's statistics as "a empirical Bayes-based statistical approach implemented as part of Limma" (`README.md#L25`). The report states this is the only Bayesian element and that it is shared with the moderated t-test row, which is accurate. The feature exists and is a genuine Bayesian (empirical-Bayes) method, so it is not a false claim.

- [eBayes moderation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L424-L426)
- [README empirical-Bayes description](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25)

## 11. Welch's t-test (two-sample, unequal variance)

`calculateWelch()` (`R/NormalyzerStatistics.R#L388-L416`) is selected by `type="welch"` in `normalyzerDE()` and `calculateContrasts()`, and uses `stats::t.test` (Welch's unequal-variance test) with BH adjustment. The man page documents `type` as "Type of statistical test (Limma or welch)" (`man/calculateContrasts.Rd#L44`). Welch is not a moderated test, so it is not covered by the moderated t-test row; the label is neutral. Confirmed.

- [calculateWelch](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L416)
- [man page type argument](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L44)

## 12. one-way ANOVA across condition groups

`calculateANOVAPValues()` (`R/analyzeResults.R#L298-L338`, docstring `#L287-L296`) computes per-feature `stats::aov` p-values across condition groups, called from `analyzeNormalizations()` for normalisation evaluation, feeding p-histograms and lowly-variable-feature selection. The vignette abstract states that "NormalyzerDE provides means to easily perform differential expression statistics using either the empirical Bayes Limma approach or ANOVA" (`vignettes/vignette.Rmd#L7`). The label is neutral and factual, and no existing row of the part names a one-way ANOVA method; it is distinct from the user-facing DE testing workflow (limma/Welch contrasts), so it is not a duplicate. Confirmed.

- [calculateANOVAPValues](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L287-L338)
- [vignette ANOVA mention](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L7)

# Not run

- No tool code, tests, examples or builds were installed or executed; all evidence is source-traced (per skill rules).
- Whether limma's `topTable $adj.P.Val` is Benjamini-Hochberg adjusted was not verified from this repository (limma is external); the repository documents BH via `sigThresType` and the Welch path's `p.adjust` call.
- Whether the documented `batchCol` example runs, given the numeric-slot / factor-assignment inconsistency, was not checked (nothing executed).
- The online web server and the pkgdown site were not reviewed; only repository contents at the pinned commit were read.
