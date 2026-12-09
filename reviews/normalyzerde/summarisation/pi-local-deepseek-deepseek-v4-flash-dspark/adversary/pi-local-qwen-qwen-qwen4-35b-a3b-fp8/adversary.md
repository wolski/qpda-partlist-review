---
title: "normalyzerde — Summarisation: adversary review"
author: "qpda-adversary-review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "The documented normalyzer and normalyzerDE pipelines contain no summarisation step and the exported API has no summarisation entry point. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "No summarisation step exists that could consume group labels; group labels are used only in differential-expression contrasts. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "No function rolls features into protein values; the only aggregation-like code collapses samples (columns), not features. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "No summarisation method exists to test, and repository-wide searches for summarisation terms return no matches. See 4."
  feature_checks: []
  not_run:
    - "The online help page describing required input formats (https://quantitativeproteomics.org/normalyzerde/help) is outside the repository and was not inspected."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.

Tool: normalyzerde
Part: summarisation
Components, each to be cloned at the given version:
- NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d

Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Session read: the reviewer read the qpda-review skill files (SKILL.md, partlist.yaml, criteria.md, features.md, report-template.md, standards/general.md, standards/eda.md), cloned NormalyzerDE at the pinned SHA and confirmed the SHA with `git rev-parse HEAD`, then read README.md, vignettes/vignette.Rmd, R/preparsers.R, R/inputVerification.R, R/normMethods.R, R/higherOrderNormMethods.R (lines 240-310), R/calculateStatistics.R, R/outputUtils.R, R/NormalyzerDE.R, R/NormalyzerDataset.R, NAMESPACE, DESCRIPTION, NEWS, man/loadData.Rd, man/example_data.Rd, and inspected the test suite via grep and `nl`/`sed` views of tests/testthat/*.R, test_calculateStatistics.R (lines 110-170), test_normMethods.R (lines 1-30), inputVerification.R (lines 186-208), outputUtils.R (lines 25-55), inst/extdata sample files, and repository-wide grep searches for summarisation/aggregation terms. No tool code was installed or executed; every evidence link cited in the report was opened by the session.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and there are no false feature claims: the report found no summarisation part and marked all four criteria "not claimed" and all five feature rows "not found", and the evidence at the pinned commit supports this. Every cited evidence range shows the claimed code, the session shows the reviewer opened every cited file, and no tool code was installed or executed. The report contains no "found" features and no new features, so there are no feature checks.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | not claimed | confirmed | Documented pipelines (normalyzer steps 1-6, normalyzerDE steps 1-7) contain no summarisation step and the NAMESPACE exports no summarisation entry point. See 1. |
| SUM-UNB-LABELS | not claimed | confirmed | No summarisation step exists that could use group labels; group handling is confined to design-matrix verification and later contrast calculation. See 2. |
| SUM-PRV-LINK | not claimed | confirmed | No feature roll-up exists; `reduceTechnicalReplicates` collapses samples (columns) via `rowMeans` and leaves row annotations untouched. See 3. |
| SUM-STD-TEST | not claimed | confirmed | No summarisation method exists to test; searches for MaxLFQ, median polish, Tukey, top-N, roll-up and aggregation return no matching capability. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | The report has no features with status "found" and no new_features; nothing to check. |

# Details

## 1. SUM-STD-DOC: no summarisation method to document

The report cites the roxygen-documented step lists of both pipeline entry points and the exported API. At the pinned commit, `R/NormalyzerDE.R` lines 3-20 list the six `normalyzer` steps (load, verify, calculate normalisations, analyse, output matrices, visualisations) and lines 208-220 list the seven `normalyzerDE` steps (read, statistics object, optionally reduce technical replicates, contrasts, annotated matrix, write, PDF report); neither list contains a summarisation step. The NAMESPACE (lines 3-30) exports normalisation, DE, plotting and setup functions only, with no summarisation entry point. The vignette's input-format section (lines 41-56) shows rows are features (peptide sequences in the example) with a separate design matrix; no roll-up to proteins is described. The verdict "not claimed" is supported.

- [normalyzer pipeline steps](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L3-L20)
- [normalyzerDE pipeline steps](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L208-L220)
- [Exported API](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NAMESPACE#L3-L30)
- [Vignette input format](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L41-L56)

## 2. SUM-UNB-LABELS: no summarisation step could use group labels

The cited `R/inputVerification.R` lines 190-206 show group/sample columns being read from the SummarizedExperiment metadata and validated against the design matrix; no aggregation occurs there. Since criterion 1 establishes no summarisation step exists, no such step could consume group labels, and group labels are consumed downstream in the DE contrast calculation (`NormalyzerStatistics.R`, contrasts split on "-"), outside the summarisation part. The verdict is supported.

- [Design/group handling in getVerifiedNormalyzerObject](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L190-L206)
- [normalyzerDE documented steps](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L208-L220)

## 3. SUM-PRV-LINK: no protein value is produced from precursors/peptides

`reduceTechnicalReplicates` (R/calculateStatistics.R lines 32-61) groups columns by technical-replicate labels and collapses them with `rowMeans(dataMat[, inds])`, i.e. across samples, while carrying `rowData(se)` through unchanged; it never groups rows into proteins. The test at tests/testthat/test_calculateStatistics.R lines 121-170 confirms this: the expected output has three feature rows ("Pep1".."Pep3" annotation preserved) and four collapsed sample columns. The output writer (R/outputUtils.R lines 31-44) cbinds the per-row annotation columns to each normalised method matrix as-is. My adversarial searches (`rowMeans|rowSums|aggregate|tapply|by\(|split` across R/) found only cross-sample or per-row operations (`rowMeans` over group columns for "Ave"/"Fold" in NormalyzerStatistics.R, `rowMedians` across normalisation methods, NA counting), and `maxQuantToNormalyzer` in preparsers.R merely reads a MaxQuant file at the peptide or protein-group level the user supplies without rolling up. No precursor link machinery exists because no protein value is ever produced. The verdict is supported.

- [reduceTechnicalReplicates collapses columns, not features](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L32-L60)
- [Test: annotation stays per-row, only samples collapsed](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L121-L169)
- [Output writer cbinds annotation per feature row](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L31-L40)

## 4. SUM-STD-TEST: no summarisation methods to test

The test suite covers normalisation correctness against known column sums (`test_normMethods.R` lines 11-30, `globalIntensityNormalization` dimension and colsum checks) and the technical-replicate reduction above, but no test of a peptide-to-protein summarisation method, because none exists. My repository-wide search for "maxlfq", "median polish", "tukey", "top-N", "roll-up", "protein group", "peptide-to-protein", "precursor", "aggregat", "summar" (excluding SummarizedExperiment noise) returned no capability matches — only a format label ("proteinGroups.txt") in preparsers.R and plot/summary prose. The verdict is supported.

- [Normalisation correctness tests](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L11-L24)
- [Technical-replicate reduction test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L121-L169)

# Not run

- The online help page describing required input formats (https://quantitativeproteomics.org/normalyzerde/help) is outside the repository and was not inspected; it is an external URL and could not be fetched under read-only repository inspection.