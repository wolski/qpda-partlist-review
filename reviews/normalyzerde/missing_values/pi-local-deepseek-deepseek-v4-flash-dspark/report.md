---
title: "normalyzerde — Missing values: AI-assisted part review"
author: "AI review agent (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: missing_values
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "Input pre-processing checks for missing data and rejects invalid (including undefined) values rather than assuming their absence. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Users cannot choose error, ignore-with-warning or impute; the tool always recodes 0/empty/null to NA and propagates them. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "not claimed"
      reason: "The tool never imputes, so the group-label/imputation unbiasedness concern does not arise. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "not claimed"
      reason: "No imputation is performed, so no value is marked as observed or imputed in the output. See 4."
    - criterion: MIS-STD-TEST
      verdict: "not claimed"
      reason: "No imputation method exists to be tested against known values or all-missing edge cases. See 5."
  features:
    - label: matrix imputation
      status: "not found"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "not found"
    - label: kNN or random-forest imputation
      status: "not found"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "not found"
    - label: hierarchical or within-batch imputation
      status: "not found"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "unclear"
      implementation: "calculateContrasts / calculateLimmaContrast (limma::lmFit, contrasts.fit, eBayes) operate on a matrix that keeps NA values"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L234-L260"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L44-L47"
      note: "The statistical model (limma) handles missing values in the model without producing an imputed matrix, but the tool does not document this as a missing-value handling method and does not implement a hurdle or probabilistic-dropout model; only the NA-drop behaviour of limma is used."
  new_features:
    - label: "missing-value recoding and minimum-observation filtering"
      implementation: "preprocessData, filterOnlyNARows, getLowCountSampleFiltered, filterLowRep, getRowNAFilterContrast"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L477"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/preprocessData.Rd#L5-L18"
  defects:
    - summary: "The zeroToNA option is declared and documented but never honoured; getVerifiedNormalyzerObject calls preprocessData unconditionally, so 0/empty/null are always recoded to NA regardless of the option."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L108"
    - summary: "sampleAbundThres is documented as defaulting to 15 but the function signature defaults it to 5."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L55-L56"
  not_run:
    - "Nothing was run: the tool and its dependencies were not installed, and no tests, examples, vignette code or build were executed. All evidence is source-traced by reading files."
    - "External documentation referenced by the README (the Bioconductor page and the online help at quantitativeproteomics.org) was not fetched; only in-repository documentation at the checked-out commit was used."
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

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (git rev-parse HEAD: 172959e0bd190b656dd78f94e7cf3799df61f06d).
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` — exit 0 (printed the SHA).
  - Read-only inspection: `ls`, `cat`, `nl -ba`, `grep`, `rg`, `wc` — exit 0.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE does not impute missing values. It recodes 0, empty and "null" fields to NA, removes all-NA rows, filters samples and rows by their non-NA counts, and then lets the statistical model (limma) handle the remaining NA values. Accordingly the missing_values part is offered only as recoding/filtering/within-model handling: all six imputation feature rows are either "not found" or (for model-based handling) "unclear", and the three imputation-specific criteria are "not claimed". The one criterion the tool does engage, user choice over how missing values are handled (MIS-STD-OPTIONS), is not met because the recoding is unconditional and no error/ignore/impute choice is exposed.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Input pre-processing checks for missing data and rejects invalid (including undefined) values rather than assuming their absence. See 1. |
| MIS-STD-OPTIONS | ✗ | Users cannot choose error, ignore-with-warning or impute; the tool always recodes 0/empty/null to NA and propagates them. See 2. |
| MIS-UNB-LABELS | not claimed | The tool never imputes, so the group-label/imputation unbiasedness concern does not arise. See 3. |
| MIS-PRV-MARK | not claimed | No imputation is performed, so no value is marked as observed or imputed in the output. See 4. |
| MIS-STD-TEST | not claimed | No imputation method exists to be tested against known values or all-missing edge cases. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | not found | |
| left-censored imputation (e.g. down-shifted normal, minimum) | not found | |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | unclear | [calculateContrasts / calculateLimmaContrast](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L234-L260), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L44-L47) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| missing-value recoding and minimum-observation filtering | [preprocessData](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L477), [filterOnlyNARows](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267), [getLowCountSampleFiltered](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533), [filterLowRep](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203), [getRowNAFilterContrast](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L107-L126), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/preprocessData.Rd#L5-L18) |

# Details

## 1. MIS-STD-CHECKS: Functions check for missing and undefined values and never assume their absence

The design checks for missing values early and thoroughly, and rejects values that are not valid numeric/NA/null rather than assuming they are absent.

- `preprocessData` counts and recodes `0`, empty and `"null"` fields to `NA`, with a diagnostic message for each: [inputVerification.R#L449-L477](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L449-L477). It is invoked unconditionally at the start of `getVerifiedNormalyzerObject` ([inputVerification.R#L190](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L190)), so missingness is never assumed absent.
- `verifyValidNumbers` accepts only decimal/scientific numbers, `NA`, `"NA"`, `null` or empty, and stops with an informative error listing the offending rows otherwise ([inputVerification.R#L307-L358](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L307-L358)). Values that are not valid numeric/NA (including `NaN`/`Inf` strings) are rejected, not silently passed on.
- `filterOnlyNARows` removes rows that are entirely `NA` and reports how many were removed ([inputVerification.R#L256-L267](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)).
- The normalisation methods use `na.rm=TRUE` on the aggregations (for example `colSums(rawMatrix, na.rm=TRUE)` in `globalIntensityNormalization` [normMethods.R#L62](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L62), `matrixStats::colMedians(rawMatrix, na.rm=TRUE)` [normMethods.R#L94](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L94)), and `stats::cor` uses `use="pairwise.complete.obs"` ([analyzeResults.R#L271-L274](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L271-L274)).

One qualification: the tool provides no option to ignore or remove `NaN`/`Inf`; it only rejects non-numeric values in `verifyValidNumbers`, so the "options to handle undefined values" part of G2.16 is not offered. This is a limitation but does not contradict the criterion's checking/not-assuming-absence requirement.

## 2. MIS-STD-OPTIONS: Users can choose how missing values are handled (error, ignore with a warning, or impute)

The tool exposes no three-way choice over missing values. `preprocessData` always recodes `0`/empty/`"null"` to `NA` (called unconditionally in `getVerifiedNormalyzerObject`, [inputVerification.R#L190](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L190)), and there is no imputation at all. The only related user-facing options are `omitLowAbundSamples`/`sampleAbundThres` (whether to stop or drop samples with too few non-NA values, [NormalyzerDE.R#L31-L35](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L31-L35), [inputVerification.R#L488-L533](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533)) and `requireReplicates`. A `zeroToNA` parameter is declared and documented ([normalyzer.Rd#L70](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L70), [setupRawDataObject.Rd#L25](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/setupRawDataObject.Rd#L25)) but is not used in `setupRawDataObject`'s body ([inputVerification.R#L86-L108](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L108)), so it does not provide a meaningful "do not recode" option. This does not meet the error/ignore-with-warning/impute choice required by G2.14a–G2.14c.

## 3. MIS-UNB-LABELS: Imputation does not use group labels, or the tool accounts for it in the test

NormalyzerDE never imputes: a search of `R/`, `man/` and `vignettes/` found no imputation function or option (no hits for imput, kNN, missForest, down-shift, left-censor, hurdle or dropout). Group labels are used for filtering (e.g. `filterLowRep` requires a minimum non-NA count per condition, [utils.R#L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)), but that is a filter on observed values, not an imputation using group labels. Because the tool does not impute, the group-aware imputation concern is not applicable.

## 4. MIS-PRV-MARK: Each value in the output is marked as observed or imputed

The normalized and annotated matrices are written out unchanged in shape with the same `NA` positions as the input (no imputed values are introduced); see `writeNormalizedDatasets`, which simply binds annotation columns to the normalisation matrices and writes them ([outputUtils.R#L36-L90](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L36-L90)). Since no imputation is performed, no value is marked as observed versus imputed, so this criterion is not claimed.

## 5. MIS-STD-TEST: Imputation is tested against known values and edge cases

There is no imputation method, so there is nothing to test against known values or all-missing rows/groups. The tests that do exist cover NA handling around filtering rather than imputation: `filterLowRep` is tested with `NA` values and `leastRep=0` ([test_calculateStatistics.R#L6-L44](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L6-L44)), `getRowNAFilterContrast` is tested for a non-NA contrast ([test_utils.R#L12-L23](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_utils.R#L12-L23)), and the normalisation tests remove all-NA rows before running ([test_normMethods.R#L10-L11](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L10-L11)). These do not test imputation, so the criterion is not claimed.

# Defects noticed

- `zeroToNA` is declared and documented ([setupRawDataObject.Rd#L25](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/setupRawDataObject.Rd#L25), [normalyzer.Rd#L70](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L70)) but never used in the body of `setupRawDataObject` ([inputVerification.R#L86-L108](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L86-L108)), and `getVerifiedNormalyzerObject` calls `preprocessData` unconditionally ([inputVerification.R#L190](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L190)); so `0`/empty/`"null"` are always recoded to `NA` regardless of the option, contradicting the documented optional behaviour.
- `sampleAbundThres` is documented as defaulting to 15 ([normalyzer.Rd#L55-L56](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L55-L56)) but the function signature defaults it to 5 ([NormalyzerDE.R#L94](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L94)).

# Not run

- Nothing was run: the tool and its dependencies were not installed, and no tests, examples, vignette code or build were executed. All evidence is source-traced by reading files.
- External documentation referenced by the README (the Bioconductor page and the online help at quantitativeproteomics.org) was not fetched; only in-repository documentation at the checked-out commit was used.
