---
title: "normalyzerde — Missing values: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "All cited checks exist at the pinned commit and the reviewer opened every cited range. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "zeroToNA is declared and passed through but never used in setupRawDataObject's body, preprocessData runs unconditionally, and no imputation exists anywhere in the package. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "Independent searches of R/, man/, vignettes/, inst/ and NEWS find no imputation capability, so the criterion genuinely does not apply. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "writeNormalizedDatasets binds annotation columns to the normalisation matrices and writes them unchanged; no observed/imputed marking exists. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "The cited tests exist at the cited lines and cover NA filtering, not imputation; no imputation method exists to be tested. See 5."
  feature_checks:
    - label: "missing-value recoding and minimum-observation filtering"
      outcome: "confirmed"
      reason: "All five cited functions exist at the cited lines and do what the label says; the cited documentation link covers only the recoding half (the filtering functions have their own Rd files not cited). See 6."
  not_run:
    - "Nothing of the tool was run; no tests, examples or builds were executed, matching the review's own Not run list."
    - "External documentation (Bioconductor page, quantitativeproteomics.org) was not fetched; only the in-repository documentation at the pinned commit was inspected."
    - "The 'unclear' feature (model-based handling via limma) was not checked: the skill checks only found and new features, and limma's internal NA behaviour is dependency code outside the reviewed tool."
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

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (git rev-parse HEAD matches)
- Session read: the reviewer read the qpda-review skill files, criteria and standards (including general.md sections for G2.13–G2.16, G5.4, G5.8), cloned the repository, then ran only read-only inspection: `grep`/`rg`-style searches for imputation terms across R/, man/, vignettes/, tests/, `nl -ba`/`cat`/`sed -n` over R/inputVerification.R, R/normMethods.R, R/calculateStatistics.R, R/NormalyzerStatistics.R, R/utils.R, R/analyzeResults.R, R/NormalyzerDE.R, R/generatePlots.R, R/outputUtils.R, man/preprocessData.Rd, man/filterLowRep.Rd, man/getRowNAFilterContrast.Rd, man/setupRawDataObject.Rd, man/normalyzer.Rd, man/normalyzerDE.Rd, man/calculateContrasts.Rd, the test files, the vignette, DESCRIPTION and NEWS, and wrote report.md. No tool code, tests or builds were executed. Every evidence link cited in the report corresponds to a file the session opened.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt)

# Headline

All five verdict checks are confirmed and the single proposed new feature is confirmed: the report's evidence holds up at the pinned commit and the session shows the reviewer actually opened every cited file and range. No false feature claims were found. One minor observation: the new feature's documentation link (preprocessData.Rd) describes only the recoding half of the composite label, though the cited code for all five functions exists and the filtering functions have their own Rd files.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | confirmed | Cited checks (preprocessData, verifyValidNumbers, filterOnlyNARows, na.rm aggregations, pairwise-complete correlation) all exist at the cited lines; session shows all were opened. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | zeroToNA is declared and forwarded but unused in setupRawDataObject's body; preprocessData is called unconditionally; no imputation or error/ignore/impute choice exists. See 2. |
| MIS-UNB-LABELS | not claimed | confirmed | Independent search finds no imputation capability; the criterion does not apply. See 3. |
| MIS-PRV-MARK | not claimed | confirmed | Output writers emit the matrices unchanged with no observed/imputed marking; no imputation exists to mark. See 4. |
| MIS-STD-TEST | not claimed | confirmed | Cited tests exist and cover NA filtering only; there is no imputation method to test. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| missing-value recoding and minimum-observation filtering | confirmed | All five implementation functions exist at the cited lines; label is neutral and no existing missing_values row (all imputation rows) covers recoding/filtering; cited doc link covers the recoding half only. See 6. |

# Details

## 1. MIS-STD-CHECKS: cited checks exist at the cited lines

Verified against the clone at the pinned commit: `preprocessData` at [inputVerification.R#L449-L477](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L477) counts and recodes 0/empty/"null" to NA with messages; it is invoked unconditionally at [inputVerification.R#L190](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L190) inside `getVerifiedNormalyzerObject` (whose signature carries no zeroToNA parameter); `verifyValidNumbers` at [inputVerification.R#L307-L358](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L307-L358) accepts only numeric/NA/null/empty patterns and stops with an informative error otherwise (anchored regex, so "NaN"/"Inf" strings are rejected); `filterOnlyNARows` at [inputVerification.R#L256-L267](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267); `colSums(rawMatrix, na.rm=TRUE)` at [normMethods.R#L62](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L62), `matrixStats::colMedians(rawMatrix, na.rm=TRUE)` at [normMethods.R#L94](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L94), and `stats::cor(..., use="pairwise.complete.obs")` at [analyzeResults.R#L271-L274](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L271-L274). The session shows the reviewer opened every one of these ranges. The report's own qualification about G2.16 (no options for undefined values) is accurate and does not undermine the ✓ on the criterion statement.

## 2. MIS-STD-OPTIONS: no error/ignore/impute choice; recoding unconditional

`setupRawDataObject` declares `zeroToNA=FALSE` ([inputVerification.R#L86-L87](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L87)) and `normalyzerDE` forwards it ([NormalyzerDE.R#L126-L127](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L126-L127)), but the body at [inputVerification.R#L86-L108](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L108) never references it — a repo-wide grep for `zeroToNA` finds only the parameter declaration, the documentation and the forwarding call, no use. The report lists this as a defect, which is the right place for it. `preprocessData` is called unconditionally at [inputVerification.R#L190](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L190), and independent searches found no imputation. The only related user choice is `omitLowAbundSamples`/`sampleAbundThres` (sample-level stop-or-drop, [NormalyzerDE.R#L31-L35](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L35), [inputVerification.R#L488-L533](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533)), which the report acknowledges; it is not the G2.14a–c choice over missing values. The ✗ stands.

## 3. MIS-UNB-LABELS: no imputation to be group-aware

An independent grep for imput, missForest, knn, random.forest, down-shift, left-censor, MinProb, QRILC, hurdle, dropout and permut* across R/, man/, vignettes/, inst/, DESCRIPTION and NEWS found only [NEWS#L55](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NEWS#L55) ("Certain datasets with fixed imputed values caused large difference in CV and MAD"), which describes input data properties, not a tool capability. `filterLowRep` uses group labels but filters observed values ([utils.R#L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)), which the report already distinguishes correctly. "not claimed" stands.

## 4. MIS-PRV-MARK: outputs carry no observed/imputed marking

`writeNormalizedDatasets` at [outputUtils.R#L36-L90](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L36-L90) binds annotation columns to each normalisation matrix (plus optional p/FDR/CV columns) and writes with `utils::write.table`; no imputed value or observed/imputed flag is introduced anywhere in the writers. With no imputation in the tool, "not claimed" stands.

## 5. MIS-STD-TEST: cited tests exist and test filtering, not imputation

`filterLowRep` with NA values and `leastRep=0` at [test_calculateStatistics.R#L6-L44](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L44); `getRowNAFilterContrast` with minCount=3 at [test_utils.R#L12-L23](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23); all-NA-row removal before normalisation tests at [test_normMethods.R#L10-L11](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L10-L11). None tests imputation, and none exists. "not claimed" stands.

## 6. New feature "missing-value recoding and minimum-observation filtering": exists, label neutral

All five implementation functions exist at the cited lines: `preprocessData` ([inputVerification.R#L449-L477](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L477)), `filterOnlyNARows` ([inputVerification.R#L256-L267](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)), `getLowCountSampleFiltered` ([inputVerification.R#L488-L533](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533)), `filterLowRep` ([utils.R#L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)), `getRowNAFilterContrast` ([utils.R#L107-L126](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L107-L126)). The label is neutral. No existing missing_values row covers it: all six rows are imputation rows, and the filtering part's rows belong to a different part. One nuance: the cited documentation link [preprocessData.Rd#L5-L18](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/preprocessData.Rd#L5-L18) describes only the recoding half ("Replace empty values (0 or empty field) with NA"); the filtering functions are documented in their own Rd files (filterLowRep.Rd, getLowCountSampleFiltered.Rd, getRowNAFilterContrast.Rd) that the report does not cite. This is incomplete citation, not a false claim: the code exists and the cited doc does describe the feature's core.

# Not run

- Nothing of the tool was run; no tests, examples or builds were executed, matching the review's own Not run list.
- External documentation (Bioconductor page, quantitativeproteomics.org) was not fetched; only the in-repository documentation at the pinned commit was inspected.
- The 'unclear' feature (model-based handling via limma) was not checked: the skill checks only found and new features, and limma's internal NA behaviour is dependency code outside the reviewed tool.