---
title: "normalyzerde — Technical-effect correction: AI-assisted part review"
author: "anonymous (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: technical_effects
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "Neither the batch-as-model-term nor the retention-time segmented normalization is documented with an explicit primary reference and assumptions. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "Batch is included as a model term (not a pre-corrected matrix), and the RT-segmented normalization rescales within RT windows across samples, so biological differences are protected. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "The NormalyzerResults object keeps the raw NormalyzerDataset alongside the (RT-)normalized matrices. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "Tests for the batch model and the RT-segmented normalization are correctness tests against fixed example data; no test simulates a known technical effect and verifies its recovery. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "found"
      implementation: "getRTNormalizedMatrix / getSmoothedRTNormalizedMatrix, driven by normalyzer(normalizeRetentionTime=TRUE) / normMethods(normalizeRetentionTime=TRUE)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L118"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L224"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "calculateContrasts(..., batchCol=...) / normalyzerDE(..., batchCol=...), building the model ~0+Variable+Batch in setupModel"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L40-L56"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "Nothing of the tool was installed or executed; no tests, scripts, examples or builds were run. All behaviour is source-traced from documentation and code."
    - "Behaviour of the batch-as-model-term and retention-time normalisation was not verified by execution; only the documented design and its tests were read."
    - "The online NormalyzerDE server and the linked external documentation (quantitativeproteomics.org/normalyzerde) were not fetched; only in-repository documentation was used."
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

# Skill

qpda-review, from local plugin (repository URL and commit not known from the environment).

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (verified with `git rev-parse HEAD`).
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/NormalyzerDE rev-parse HEAD` — exit 0, printed `172959e0bd190b656dd78f94e7cf3799df61f06d`
  - `grep -rin ... R vignettes man README.md NEWS` (search for batch/technical/drift/run-order/covariate/retention) — exit 0
  - `grep -rin ... R vignettes man README.md` (search for drift/injection/run-order/temporal) — exit 1 (no matches, confirming absence of run-order drift correction)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE handles technical effects in two ways: it can include a batch column as a term in the limma model (`calculateContrasts(..., batchCol=...)`, `~0+Variable+Batch`), and it offers retention-time segmented normalisation (`getRTNormalizedMatrix` / `getSmoothedRTNormalizedMatrix`, enabled via `normalyzer(normalizeRetentionTime=TRUE)`) that produces a corrected matrix for retention-time based technical bias. It has no run-order drift correction. Documentation of the two technical-effect methods is present but lacks explicit primary references and assumptions, and tests are correctness tests rather than parameter-recovery tests against a known technical effect.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | The batch-as-model-term and RT-segmented normalisation are documented, but neither carries an explicit primary reference and assumptions. See 1. |
| TEC-UNB-BIOLOGY | ✓ | Batch is a model term (not a pre-corrected matrix) and the RT correction rescales within RT windows across samples, so biological differences are protected. See 2. |
| TEC-PRV-RAW | ✓ | The raw NormalyzerDataset is kept alongside the (RT-)normalized matrices in NormalyzerResults. See 3. |
| TEC-STD-TEST | ✗ | Tests are correctness tests against fixed example data; no test recovers a known technical effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [getRTNormalizedMatrix / getSmoothedRTNormalizedMatrix](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L118), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L224) |
| technical effects handled as a model term | found | [calculateContrasts / setupModel](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L40-L56) |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. TEC-STD-DOC: primary references and assumptions

The two technical-effect methods are documented in the repository, but neither is tied to a specific primary reference, and neither states its assumptions.

For the batch-as-model-term method, `calculateContrasts` is documented as "Optionally, a batch column can be specified allowing compensation for covariate variation in the statistical model. This is only compatible with a Limma-based statistical analysis" (roxygen in the source, and the rendered man page). The man page gives the `batchCol` argument and this description but provides no primary reference for batch handling and no assumptions. The package's README does list references, including Ritchie et al. for limma, but nothing links the batch-model approach to a specific reference.

- [R/NormalyzerStatistics.R#L188-L207](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L188-L207) (roxygen for calculateContrasts, batchCol description)
- [man/calculateContrasts.Rd#L40-L56](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L40-L56) (rendered man page, batchCol and description)
- [man/normalyzerDE.Rd#L55-L56](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L55-L56) (batchCol at the top-level entry point)
- [README.md#L72-L90](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L72-L90) (references list; none tied to batch handling)

For the retention-time segmented normalisation, the README calls it "a newly implemented retention-time segmented normalization approach inspired by previously outlined approaches" but does not cite the "previously outlined approaches" for the method. The vignette frames it as "a general and openly available approach to countering retention-time based biases" without a primary reference, and the man page describes the windowing mechanics without stating assumptions (e.g. that the technical effect is retention-time dependent, or how the window size/step should be chosen).

- [README.md#L25](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25) ("inspired by previously outlined approaches", no citation)
- [vignettes/vignette.Rmd#L5-L7](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L5-L7) (abstract framing RT-based bias as a technical bias)
- [man/getRTNormalizedMatrix.Rd#L36-L42](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/getRTNormalizedMatrix.Rd#L36-L42) (method description, no reference or assumptions)

Because neither method is documented with a primary reference and its assumptions, the criterion is not met.

## 2. TEC-UNB-BIOLOGY: protecting biological differences and degrees of freedom

Batch is handled as a model term rather than as a pre-corrected matrix. In `setupModel`, when `batchCol` is supplied, the model is built as `~0+Variable+Batch`, so the condition factor (`Variable`) remains in the model and the batch factor is added as a covariate. This satisfies the "batch is a model term instead" clause of the criterion and keeps biological differences (the condition contrast) estimable while absorbing batch variance.

- [R/NormalyzerStatistics.R#L368-L386](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386) (`setupModel`: `model <- ~0+Variable+Batch`)
- [R/NormalyzerStatistics.R#L208-L260](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L208-L260) (calculateContrasts: batchCol accepted only for limma; model built from setupModel)

The retention-time segmented normalisation produces a corrected matrix, but it normalises within each RT window across samples (it applies a normalisation method such as loess, median or mean to the rows falling in each RT window). This rescales samples within a window and does not remove between-sample (biological) differences, so it protects the biological signal. Because the correction is a within-matrix normalisation rather than a df-consuming batch regression, no extra degrees of freedom are consumed in the downstream test beyond what the test model already uses.

- [R/higherOrderNormMethods.R#L33-L118](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L118) (getRTNormalizedMatrix: applies normMethod per RT window)
- [R/higherOrderNormMethods.R#L245-L277](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L245-L277) (getSmoothedRTNormalizedMatrix: layered merge)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected ones

The `NormalyzerResults` class holds a `nds` slot of class `NormalyzerDataset` together with a `normalizations` list that contains the generated (including RT-normalised) matrices. The `NormalyzerDataset` stores the raw data in its `rawData` slot, so the original, uncorrected values are retained alongside the corrected matrices. The README documents that a `NormalyzerResults` object "links to the original `NormalyzerDataset` instance and also contains all the resulting normalized datasets."

- [R/NormalyzerResults.R#L15-L20](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L15-L20) (slots: nds + normalizations)
- [R/NormalyzerDataset.R#L20-L41](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L20-L41) (rawData slot)
- [README.md#L105](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L105) (NormalyzerResults links to original dataset and holds normalized datasets)

## 4. TEC-STD-TEST: tested against data with a known technical effect

The tests exercise both technical-effect features, but as correctness tests against fixed example data, not as parameter-recovery tests against data with a known technical effect.

For the batch model, `calculateLimmaContrast_data_batch_test` builds a design with a batch factor (`batch <- c(rep(c(1,2), 3))`, `model <- ~0+Variable+Batch`) and asserts the resulting log2 fold changes and average expression against hard-coded expected values. This checks that the limma fit with a batch term reproduces the expected fold changes on example data, but it does not introduce a known batch-induced shift and verify its removal/recovery.

- [tests/testthat/test_calculateStatistics.R#L274-L316](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L274-L316) (batch model correctness test)

For the retention-time normalisation, `test_higherOrderNormMethods.R` asserts the dimensions and column sums of the RT-normalised and smoothed matrices against expected values derived from the example data. These are correctness tests on fixed data; no simulated retention-time-dependent technical bias is introduced and recovered.

- [tests/testthat/test_higherOrderNormMethods.R#L18-L82](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L18-L82) (RT normalisation correctness tests)

Since neither test verifies correction against data with a known technical effect (G5.6 parameter recovery), the criterion is not met.

# Defects noticed

none

# Not run

- Nothing of the tool was installed or executed; no tests, scripts, examples or builds were run. All behaviour is source-traced from documentation and code.
- Behaviour of the batch-as-model-term and retention-time normalisation was not verified by execution; only the documented design and its tests were read.
- The online NormalyzerDE server and the linked external documentation (quantitativeproteomics.org/normalyzerde) were not fetched; only in-repository documentation was used.
