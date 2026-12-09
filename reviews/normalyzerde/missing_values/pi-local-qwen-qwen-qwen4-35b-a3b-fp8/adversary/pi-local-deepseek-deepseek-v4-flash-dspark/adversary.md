---
title: "normalyzerde — Missing values: adversary review"
author: "qpda adversary harness (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "The cited checks (preprocessData, filterOnlyNARows, verifyValidNumbers, getLowCountSampleFiltered, filterLowRep, calculateWelch, getRowNAFilterContrast, reduceTechnicalReplicates) are all present at the pinned commit and shown by the cited lines. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "No imputation option exists (G2.14c unmet), the per-value missing handling is automatic, and zeroToNA is documented but never used in setupRawDataObject; the ✗ verdict is supported. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "Repository-wide search finds no imputation code under any name, so the criterion's subject does not arise. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "No imputed values are produced, so no observed/imputed marking applies; the NA-padding of filtered rows is filtering provenance, not imputation marking. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "No imputation exists to test against known values; only the NA-filter and NA-statistics logic is tested, as the report states. See 5."
  feature_checks:
    - label: zero/empty/null-to-missing conversion at input
      outcome: "confirmed"
      reason: "preprocessData at R/inputVerification.R#L449-L477 converts 0, empty and 'null' fields to NA at input and is called unconditionally by getVerifiedNormalyzerObject; no existing row of the part covers it. See 6."
  not_run:
    - "No tool code was installed or executed (forbidden by the ground rules); all checks are static inspection of the pinned commit."
    - "The online NormalyzerDE server is a separate codebase not provided as a component, so its missing-value handling was not checked."
    - "The test suite was read but not executed; test pass/fail status was not verified."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: missing_values
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (HEAD confirmed via `git rev-parse HEAD`).
- Session read: the reviewer opened `qpda-review` SKILL.md, `partlist.yaml`, `report-template.md`; cloned the repository; ran `grep`/`nl -ba`/`sed -n`/`cat` reads over `R/`, `man/`, `tests/testthat/`, `vignettes/`, `NEWS`, `README.md`, `NAMESPACE`. It never installed or executed the tool. The final `report.md` was written then edited (12 line-range corrections), and validated with `ruby -ryaml`.
- Prompt check: passed (quoted from `input/prompt_check.txt`: "passed: the session's first user message equals the rendered prompt").
- The reviewer opened every evidence link it cites (each cited line range was produced by an `nl -ba`/`sed`/`grep` command in the session); no cited evidence was cited-but-never-read.

# Headline

All five verdicts are confirmed against the code at the pinned commit, and the single proposed new feature is confirmed. I found no false feature claim and no verdict that rests on evidence the reviewer never opened. The report's central finding — that NormalyzerDE performs no missing-value imputation of any kind and only checks/filters missing values — is accurate, and the reported `zeroToNA` defect is real.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | confirmed | Missing-value checks exist at the documented entry points and the cited lines show them. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | No imputation option and no per-value error/ignore choice; the one documented missing-value option `zeroToNA` is inert. See 2. |
| MIS-UNB-LABELS | not claimed | confirmed | No imputation code exists, so group labels cannot enter an imputation step. See 3. |
| MIS-PRV-MARK | not claimed | confirmed | No imputed values are produced to mark. See 4. |
| MIS-STD-TEST | not claimed | confirmed | No imputation exists to test. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| zero/empty/null-to-missing conversion at input | confirmed | preprocessData converts 0/empty/'null' to NA at input; not covered by an existing row. See 6. |

(The report's six feature rows are all `not found`, so they are not checked per the skill.)

# Details

## 1. MIS-STD-CHECKS: the checking path is real and shown by the cited lines

I re-opened every cited range at the pinned commit. `preprocessData` ([R/inputVerification.R#L449-L477](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L477)) counts and converts `0`, empty-string and `"null"` fields to `NA` and emits status messages; it is called unconditionally by `getVerifiedNormalyzerObject` at [#L190](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L190-L191). `filterOnlyNARows` ([#L256-L267](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)) drops rows that are entirely `NA` and reports the count. `verifyValidNumbers` ([#L307-L345](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L307-L345)) rejects non-numeric / below-one fields with a diagnostic, and `naIndices <- which(is.na(rawDataOnly))` at [#L314](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L314-L315) means `NaN` is treated as missing rather than rejected — matching the report. `getLowCountSampleFiltered` ([#L488-L525](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L525)) counts non-`NA` values per sample and stops or warns via `stopIfTooFew`. In the statistics path, `calculateContrasts` filters rows with `filterLowRep` and stops with a diagnostic if no rows remain ([R/NormalyzerStatistics.R#L234-L248](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L234-L248)); `calculateWelch` returns `NA` when fewer than two non-`NA` values per group and uses `na.rm=TRUE` for averages ([#L388-L416](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L416)); `getRowNAFilterContrast` does the per-replicate-group filter ([R/utils.R#L107-L126](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L107-L126)); `reduceTechnicalReplicates` collapses with `rowMeans(..., na.rm=TRUE)` ([R/calculateStatistics.R#L50-L53](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L50-L53)); and missing counts are plotted ("Total missing", [R/generatePlots.R#L380-L387](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L380-L387)). The verdict is confirmed. I note that the normalisation functions `performVSNNormalization` and `performQuantileNormalization` call `vsn::justvsn` / `preprocessCore::normalize.quantiles` without explicit `NA` handling, but that is a downstream defect, not evidence that the tool "assumes absence" in the checked preprocessing path, and per the discipline I do not treat it as a new defect.

- [preprocessData](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L477)
- [filterOnlyNARows](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)
- [verifyValidNumbers](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L307-L345)
- [getLowCountSampleFiltered](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L525)
- [calculateWelch](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L416)
- [getRowNAFilterContrast](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L107-L126)

## 2. MIS-STD-OPTIONS: the ✗ verdict is supported

The report's reasoning holds. `omitLowAbundSamples` toggles low-count samples between error and omission-with-warning ([R/inputVerification.R#L507-L525](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L507-L525), documented at [R/NormalyzerDE.R#L31-L34](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L34)); `leastRepCount` controls the per-condition NA filter, and `filterLowRep` passes all rows when `minCount == 0` ([R/utils.R#L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)); `requireReplicates` toggles error vs warning ([R/inputVerification.R#L559-L565](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L559-L565)). These are sample/row-level choices. There is no imputation option (G2.14c) and no error/ignore choice for individual missing values — all-`NA` rows are always dropped and partial-`NA` rows always filtered per condition. The `zeroToNA` option is declared in `normalyzer()` ([R/NormalyzerDE.R#L43](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L43), default at [#L100](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L100), forwarded at [#L127](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L127)) and documented in [man/normalyzer.Rd#L70](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L70) and [man/setupRawDataObject.Rd#L25-L26](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/setupRawDataObject.Rd#L25-L26), but `setupRawDataObject` never references it in its body ([R/inputVerification.R#L86-L108](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L108)); the conversion instead runs unconditionally in `preprocessData`. The ✗ verdict is confirmed.

- [normalyzer() options](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L43)
- [setupRawDataObject (zeroToNA unused)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L108)
- [getLowCountSampleFiltered error/warning](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L507-L525)

## 3. MIS-UNB-LABELS: confirmed not claimed

A repository-wide search for `imput`, `minprob`, `knn`, `random.?forest`, `hurdle`, `dropout`, `down.?shift`, `MNAR`, `probabilistic`, `left.?cens` (excluding plotting `xpd=NA`) finds no imputation code; the only imputation-related text is a NEWS robustness note (v1.3.4, [NEWS#L52-L58](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NEWS#L52-L58)) and the "Total missing" plot title. `NAMESPACE` exports no imputation function. Group labels enter missing-value handling only as row filters (`filterLowRep`, `getRowNAFilterContrast`), not as imputation. The `not claimed` verdict is confirmed.

- [filterLowRep](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)
- [NAMESPACE](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NAMESPACE#L1-L35)

## 4. MIS-PRV-MARK: confirmed not claimed

Because no values are imputed, the requirement to mark output values as observed/imputed does not arise. The closest behaviour — rows filtered out before testing keeping their position with `NA` statistics — is provenance of filtering, not imputation marking: `compLists[[statMeasure]][[comp]][naFilterContrast] <- statResults[[statMeasure]]` ([R/NormalyzerStatistics.R#L322-L324](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L322-L324)) and `anovaPValsWithNACol[naFilterContrast] <- anovaPValCol` ([R/analyzeResults.R#L326-L328](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L326-L328)). The `not claimed` verdict is confirmed.

- [calculateContrasts result padding](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L322-L324)
- [calculateANOVAPValues NA padding](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L326-L328)

## 5. MIS-STD-TEST: confirmed not claimed

With no imputation implemented, there is nothing to test against known values or all-missing edge cases. The tests that exist cover the NA-filter logic that replaces imputation: `filterLowRep` against a hand-computed expected matrix and a `leastRep=0` case ([tests/testthat/test_calculateStatistics.R#L6-L41](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L41)), `getRowNAFilterContrast` on example data ([tests/testthat/test_utils.R#L12-L23](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23)), and `calculateWelch_limited` asserting `NA` p-values for a low-count row ([tests/testthat/test_calculateStatistics.R#L207-L229](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L207-L229)). A grep of `tests/testthat/` confirms no test exercises `filterOnlyNARows` or `preprocessData` on all-`NA` rows. The `not claimed` verdict is confirmed.

- [filterLowRep test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L41)
- [getRowNAFilterContrast test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23)

## 6. New feature: zero/empty/null-to-missing conversion at input

`preprocessData` ([R/inputVerification.R#L449-L477](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L477)) counts and converts `0`, empty-string and `"null"` fields to `NA` at input, and `getVerifiedNormalyzerObject` applies it unconditionally to every input ([#L190](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L190-L191)). The evidence lines show the conversion, and the label is neutral and descriptive. None of the part's existing rows (matrix imputation, left-censored imputation, kNN/RF, missingness-mechanism-specific imputation, hierarchical/within-batch imputation, model-based handling without an imputed matrix) covers input zero/empty/null-to-`NA` conversion, so it is not a duplicate. I note one caveat: the `documentation` link ([man/normalyzer.Rd#L70](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L70)) documents the `zeroToNA` option, which is inert; the working conversion is the unconditional `preprocessData`. The feature still exists and does what the label says, so the outcome is confirmed.

- [preprocessData](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L477)
- [man/normalyzer.Rd (zeroToNA)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L70)

# Not run

- No tool code was installed or executed (forbidden by the ground rules); every check is static inspection of the pinned commit.
- The online NormalyzerDE server is a separate codebase not provided as a component, so its missing-value handling was not checked.
- The test suite was read but not executed; test pass/fail status was not verified.
