---
title: "normalyzerde — Technical-effect correction: adversary review"
author: "anonymous (AI-assisted, pi / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi / Qwen/Qwen4-35B-A3B-FP8
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "No in-repository documentation ties either technical-effect method to a primary reference or states its assumptions; the README reference list has no batch or RT citation. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "setupModel builds ~0+Variable+Batch (batch as a model term) and getRTNormalizedMatrix normalises within RT windows across sample columns only. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "NormalyzerResults holds the nds slot (NormalyzerDataset with rawData) alongside the normalizations list including the RT matrices. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "The batch test asserts fold/Ave against fixed example data and the RT tests assert dims and column sums; no test injects a known technical effect. See 4."
  feature_checks:
    - label: technical effects handled as a corrected matrix
      outcome: "confirmed"
      reason: "getRTNormalizedMatrix / getSmoothedRTNormalizedMatrix exist at the cited lines, are driven by normalizeRetentionTime through normalyzer/normMethods into the normalizations list, and the vignette documents them. See 5."
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "calculateContrasts/normalyzerDE accept batchCol and setupModel builds ~0+Variable+Batch at the cited lines; the man page documents batchCol. See 6."
  not_run:
    - "Runtime behaviour was not verified; nothing of the tool was installed or executed, per the skill's read-only ground rule."
    - "Whether the cited external NormalyzerDE paper (Willforss et al. 2019) or Lyutvinskiy et al. 2013 in the README list is intended as a primary reference for the two methods could not be checked without fetching external sources; only in-repository text was inspected."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: technical_effects
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (verified with `git rev-parse HEAD`)
- Session read: the session (pi JSONL, 117 lines) shows the reviewer read the qpda-review skill files, cloned the repo, and then read/grepped: README.md, DESCRIPTION, NAMESPACE, NEWS, vignettes/vignette.Rmd, R/NormalyzerStatistics.R (L180–270, L360–390), R/NormalyzerDE.R, R/NormalyzerResults.R, R/NormalyzerDataset.R, R/higherOrderNormMethods.R, R/generatePlots.R, R/normMethods.R (indirectly via grep), man/calculateContrasts.Rd, man/normalyzerDE.Rd, man/normalyzer.Rd, man/getRTNormalizedMatrix.Rd, tests/testthat/test_calculateStatistics.R, tests/testthat/test_higherOrderNormMethods.R, plus absence greps for drift/run-order and batch terms. It ran no tool code, installed nothing, and modified nothing (`git status --porcelain` clean). Every file cited in the report was opened in the session.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and both found features are confirmed; there are no false feature claims and no new features. Every cited line range in the report shows the claimed code at the pinned commit, and the session shows the reviewer opened every cited file. No prompt-injection text was found in the repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | No documentation ties either method to a primary reference or states assumptions; the README reference list contains no batch or RT citation. See 1. |
| TEC-UNB-BIOLOGY | ✓ | confirmed | Batch enters as a model term (`~0+Variable+Batch`) and RT normalisation rescales within windows across samples; no group labels used. See 2. |
| TEC-PRV-RAW | ✓ | confirmed | NormalyzerResults keeps the raw NormalyzerDataset (`nds`/`rawData`) alongside the normalizations list. See 3. |
| TEC-STD-TEST | ✗ | confirmed | Batch and RT tests are fixed-data correctness tests; no test simulates and recovers a known technical effect. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | Implementation, evidence lines and vignette documentation all check out at the pinned commit. See 5. |
| technical effects handled as a model term | confirmed | batchCol plumbing and `~0+Variable+Batch` exist at the cited lines; man page documents batchCol. See 6. |

# Details

## 1. TEC-STD-DOC: no primary reference or assumptions for either method

I re-checked every citation. The roxygen and man page for `calculateContrasts` (R/NormalyzerStatistics.R L188–190, man/calculateContrasts.Rd L40–56) document `batchCol` only as "allowing compensation for covariate variation in the statistical model … only compatible with a Limma-based statistical analysis" — no reference, no assumptions. man/normalyzerDE.Rd L55–56 likewise only names the argument. The README reference list (L72–90) lists eight papers (Bolstad, Gentleman, Huber, Kammers, Lyutvinskiy, Ritchie, van Ooijen, Wolfgang); none is tied to batch handling. For RT segmentation, README L25 says "inspired by previously outlined approaches" without naming them, the vignette abstract (L5–7) calls it "a general and openly available approach" without a citation, and man/getRTNormalizedMatrix.Rd L36–42 describes only the windowing mechanics. A repo-wide grep found no reference section in any man page or vignette for either method. One nuance worth noting: the README list does include Lyutvinskiy et al. 2013 ("In Silico Instrumental Response Correction…"), plausibly the "previously outlined approach", but nothing in the repository links it to the RT method, and the criterion requires the method itself to be documented with a primary reference. The ✗ verdict stands.

- [R/NormalyzerStatistics.R#L188-L190](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L188-L190)
- [man/calculateContrasts.Rd#L40-L56](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L40-L56)
- [README.md#L25](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25)
- [README.md#L72-L90](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L72-L90)
- [vignettes/vignette.Rmd#L5-L7](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L5-L7)
- [man/getRTNormalizedMatrix.Rd#L36-L42](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getRTNormalizedMatrix.Rd#L36-L42)

## 2. TEC-UNB-BIOLOGY: batch as model term, RT correction within windows

`setupModel` (R/NormalyzerStatistics.R L368–386) builds `model <- ~0+Variable+Batch` when `batchCol` is supplied (and errors for non-limma types at L375–380), so the condition factor stays in the model and batch is a covariate term — exactly the criterion's "batch is a model term instead" branch. `calculateContrasts` (L208+) passes `batchCol` through to `setupModel`. `getRTNormalizedMatrix` (R/higherOrderNormMethods.R L33–118) selects rows by RT window and applies the user `normMethod` to the window's rows across all sample columns; `getSmoothedRTNormalizedMatrix` (L245–277) repeats this with shifted offsets and merges. Neither path uses group labels, and the RT correction consumes no degrees of freedom downstream. The ✓ verdict stands.

- [R/NormalyzerStatistics.R#L368-L386](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386)
- [R/higherOrderNormMethods.R#L33-L118](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L118)
- [R/higherOrderNormMethods.R#L245-L277](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L245-L277)

## 3. TEC-PRV-RAW: raw data kept alongside normalised

The `NormalyzerResults` class (R/NormalyzerResults.R L15–20) has slots `nds = "NormalyzerDataset"`, `ner`, and `normalizations = "list"`. `NormalyzerDataset` (R/NormalyzerDataset.R L20–41) has a `rawData = "matrix"` slot. The RT-normalised matrices (RT-median, RT-mean, RT-Loess, RT-VSN) are added to the `normalizations` list in R/NormalyzerResults.R L142–188 when `rtNorm && rtColPresent`, i.e. alongside the raw data, and README L105 states the object "links to the original `NormalyzerDataset` instance and also contains all the resulting normalized datasets". The ✓ verdict stands.

- [R/NormalyzerResults.R#L15-L20](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L15-L20)
- [R/NormalyzerDataset.R#L20-L41](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L20-L41)
- [R/NormalyzerResults.R#L142-L188](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L142-L188)
- [README.md#L105](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L105)

## 4. TEC-STD-TEST: fixed-data correctness tests only

`calculateLimmaContrast_data_batch_test` (tests/testthat/test_calculateStatistics.R L274–316) fits `~0+Variable+Batch` on a fixed subset of `example_data_only_values` and asserts `Fold` and `Ave` against hard-coded vectors (p/FDR assertions are commented out, L310–313); it never introduces a known batch shift and checks its removal. `test_higherOrderNormMethods.R` (L18–100+) asserts dimensions and column sums of RT-normalised and smoothed outputs against fixed expected values on the example data. A repo-wide grep for batch/simulate/spike in tests/ found only these tests. The ✗ verdict stands.

- [tests/testthat/test_calculateStatistics.R#L274-L316](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L274-L316)
- [tests/testthat/test_higherOrderNormMethods.R#L18-L82](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L18-L82)

## 5. Feature: technical effects handled as a corrected matrix

The cited implementation lines R/higherOrderNormMethods.R#L33–L118 show `getRTNormalizedMatrix` exactly as labelled; `getSmoothedRTNormalizedMatrix` follows at L245–277. The driving path exists: `normalyzer(..., normalizeRetentionTime=TRUE, ...)` (R/NormalyzerDE.R L97, L156–163) passes the flag to `normMethods` (R/normMethods.R L23–32), which stores it as `rtNorm`, and R/NormalyzerResults.R L142–188 builds the RT matrices into the `normalizations` list when RT data is present. The documentation link vignettes/vignette.Rmd#L132–L224 is the "Retention time normalization" section showing both entry points. The feature does what the label says.

- [R/higherOrderNormMethods.R#L33-L118](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L118)
- [R/NormalyzerDE.R#L97](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L97)
- [R/NormalyzerResults.R#L142-L188](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L142-L188)
- [vignettes/vignette.Rmd#L132-L224](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L224)

## 6. Feature: technical effects handled as a model term

`calculateContrasts` accepts `batchCol` (R/NormalyzerStatistics.R L208–210) and `setupModel` builds `~0+Variable+Batch` (L383), as cited. The top-level `normalyzerDE` exposes `batchCol` (man/normalyzerDE.Rd L18, L55–56). The documentation link man/calculateContrasts.Rd#L40–L56 shows the `batchCol` argument and the description the report quotes. The feature does what the label says.

- [R/NormalyzerStatistics.R#L208-L210](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L208-L210)
- [R/NormalyzerStatistics.R#L368-L386](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386)
- [man/calculateContrasts.Rd#L40-L56](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L40-L56)

# Not run

- Runtime behaviour was not verified; nothing of the tool was installed or executed, per the skill's read-only ground rule.
- Whether the cited external NormalyzerDE paper (Willforss et al. 2019) or Lyutvinskiy et al. 2013 in the README list is intended as a primary reference for the two methods could not be checked without fetching external sources; only in-repository text was inspected.