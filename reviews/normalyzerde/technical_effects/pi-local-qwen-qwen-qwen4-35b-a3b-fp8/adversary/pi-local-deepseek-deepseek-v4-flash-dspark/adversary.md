---
title: "normalyzerde — Technical-effect correction: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "Neither method documents a primary reference or assumptions; the RT approach is only called 'inspired by previously outlined approaches'. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "Batch is a model term, but the vignette documents feeding the RT-corrected matrix into calculateContrasts with no df accounting. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "writeNormalizedDatasets writes submitted_rawdata.txt alongside every corrected matrix. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "Only fixed-value tests exist; no test injects a known technical effect or recovers parameters. See 4."
  feature_checks:
    - label: technical effects handled as a corrected matrix
      outcome: "confirmed"
      reason: "getRTNormalizedMatrix / getSmoothedRTNormalizedMatrix and the RT-* pipeline matrices exist and are documented. See 5."
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "batchCol enters the limma design as ~0+Variable+Batch via setupModel and is documented. See 6."
    - label: technical replicate aggregation
      outcome: "confirmed"
      reason: "reduceTechnicalReplicates exists, is used via techRepCol, and no existing row of the part covers it. See 7."
  not_run:
    - "Whether the tests pass at the pinned commit was not verified; nothing was installed or executed."
    - "The online server (https://normalyzerde.serve.scilifelab.se) referenced in the README was not inspected."
    - "The runtime behaviour of limma's eBayes with the ~0+Variable+Batch design was not executed or verified; only the model construction in the source was read."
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

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (`git init` + `fetch --depth 1` + `checkout --detach FETCH_HEAD`; `git rev-parse HEAD` returned 172959e0bd190b656dd78f94e7cf3799df61f06d).
- Session read: the reviewer's session (input/session.jsonl) shows read-only inspection only: `git init`/`fetch`/`checkout`, `git rev-parse HEAD`, `ls` of the repo and its R/ and inst/ directories, `grep -rn -i` for batch/run-order/drift/sva/combat/empiR/injection across R, tests, man, README, vignettes and inst, and `nl -ba` reads of R/NormalyzerDE.R, R/NormalyzerStatistics.R, R/higherOrderNormMethods.R, R/NormalyzerResults.R, R/outputUtils.R, R/calculateStatistics.R, R/analyzeResults.R, README.md, vignettes/vignette.Rmd, man/calculateContrasts.Rd, man/normalyzerDE.Rd, man/getRTNormalizedMatrix.Rd, man/reduceTechnicalReplicates.Rd, tests/testthat/test_calculateStatistics.R, tests/testthat/test_higherOrderNormMethods.R, DESCRIPTION, and inst/CITATION, plus ruby/python YAML checks of the generated report and `git status --porcelain`. Nothing of the tool was installed or executed; the clone was not modified (`git status --porcelain` clean).
- Prompt check: passed (input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt").

# Headline

All four verdicts and all three feature entries were confirmed. No false feature claims were found. The report's central technical-effect reading is accurate: NormalyzerDE handles batch as a model term (`~0+Variable+Batch`) and produces retention-time-segmented corrected matrices (RT-median/RT-mean/RT-Loess/RT-VSN); the vignette explicitly documents feeding an RT-corrected matrix into `calculateContrasts`, and neither code nor documentation accounts for the correction's degrees of freedom there. The reviewer looked at every cited evidence link in the session, so no verdict is disputed for an unopened citation.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | No primary reference or assumptions documented for either method. See 1. |
| TEC-UNB-BIOLOGY | ✗ | confirmed | Batch is a model term, but the RT-corrected matrix feeds a test without df accounting. See 2. |
| TEC-PRV-RAW | ✓ | confirmed | Uncorrected matrix (submitted_rawdata.txt) is written alongside every corrected one. See 3. |
| TEC-STD-TEST | ✗ | confirmed | Fixed-value tests exist; no known-technical-effect or parameter-recovery test. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | RT-segmented functions and pipeline matrices exist and are documented. See 5. |
| technical effects handled as a model term | confirmed | batchCol builds ~0+Variable+Batch and is documented. See 6. |
| technical replicate aggregation (new) | confirmed | reduceTechnicalReplicates exists, is used, and no existing row covers it. See 7. |

# Details

## 1. TEC-STD-DOC: methods lack primary references and assumptions

The criterion requires each method to be documented with a primary reference (G1.0) and clarified terminology/assumptions (G1.3).

The batch path is documented only functionally. `man/calculateContrasts.Rd` L52-L56 says "Optionally, a batch column can be specified allowing compensation for covariate variation in the statistical model. This is only compatible with a Limma-based statistical analysis" — no reference to the batch-in-limma literature and no statement of assumptions. `README.md` L25 describes the retention-time approach as "inspired by previously outlined approaches" without naming which; the References list (`README.md` L72-L90) cites limma generally (Ritchie 2015, item 6) but nothing ties a reference to batch handling, and none of the eight items is a primary reference for the RT-segmented method. The vignette's "Retention time normalization" section (`vignette.Rmd` L132-L224) and `man/getRTNormalizedMatrix.Rd` L36-L42 describe the mechanics (windows, widening, offsets) but name no primary reference and state no assumptions about the technical effect being corrected. A repository-wide search for assumptions/references specific to these two methods found none.

- [man/calculateContrasts.Rd — batchCol documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L52-L61)
- [README.md — "inspired by previously outlined approaches"](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25)
- [README.md — References list](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L72-L90)
- [vignette.Rmd — Retention time normalization](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L224)

## 2. TEC-UNB-BIOLOGY: model-term batch is fine; the RT-corrected matrix is not

The batch path satisfies the criterion's alternative: `setupModel` (R/NormalyzerStatistics.R L368-L386) builds `~0+Variable+Batch` when `batchCol` is given and refuses non-limma types; `calculateContrasts` (L256-L260) fits `limma::lmFit` on that design and `calculateLimmaContrast` (L418-L426) contrasts only `Variable` levels, so the Batch term's degrees of freedom are consumed inside the limma fit. A repository-wide grep confirms `batchCol` is used only in the statistics/DE and plotting code — no batch-corrected matrix is produced.

The RT path is label-blind: `getRTNormalizedMatrix` (R/higherOrderNormMethods.R L33-L122) windows the matrix by retention time alone and applies the supplied normalization per window, so biological differences are not consumed by the correction. However, the vignette documents the downstream test: at `vignette.Rmd` L289-L291 the RT-corrected matrix (`RT-Loess-normalized.txt`) is loaded via `setupRawContrastObject` into `NormalyzerStatistics`, and at L304 `calculateContrasts` is run on it. Neither the code nor the documentation accounts for the degrees of freedom or variance consumed by the windowed correction in that test. The criterion is met only for the model-term path; the ✗ verdict holds.

- [setupModel — batch as a model term](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386)
- [calculateContrasts — limma fit on ~0+Variable+Batch](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L256-L260)
- [calculateLimmaContrast — contrasts only Variable levels](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L418-L426)
- [getRTNormalizedMatrix — label-blind RT windows](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122)
- [normMethods — RT-corrected matrices produced](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L134-L194)
- [vignette.Rmd — RT-corrected matrix fed into calculateContrasts](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L284-L304)

## 3. TEC-PRV-RAW: uncorrected values are kept alongside corrected ones

`writeNormalizedDatasets` (R/outputUtils.R L21-L91), called at step 4 of the `normalyzer` pipeline (R/NormalyzerDE.R L179-L181), writes each normalization — including the RT-corrected matrices, which are members of the same `normalizations` list — to its own file (L36-L79) and additionally writes the uncorrected data as `submitted_rawdata.txt` (L81-L90) from `filterrawdata(nds)`. The `NormalyzerResults` object carries an `nds` slot linked to the `NormalyzerDataset` (R/NormalyzerResults.R L1-L20), whose `filterrawdata` slot holds the raw, uncorrected matrix (R/NormalyzerDataset.R L32). For the batch path no matrix is corrected at all, so uncorrected values are trivially retained. The ✓ verdict is confirmed.

- [writeNormalizedDatasets — raw file written next to normalized matrices](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L91)
- [NormalyzerResults — link to the raw-data NormalyzerDataset](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L1-L20)

## 4. TEC-STD-TEST: no tests against data with a known technical effect

Standards G5.4 (correctness) and G5.6 (parameter recovery) apply. Correctness tests exist: `test_calculateStatistics.R` L274-L316 fits `~0+Variable+Batch` on real example data (`example_data_only_values`) and asserts expected Fold and Ave values, while `test_higherOrderNormMethods.R` L18-L154 asserts fixed dimensions and column sums for `getRTNormalizedMatrix`/`getSmoothedRTNormalizedMatrix` on real example data with global-intensity and cyclic-loess normalizations. But no test constructs data with a known technical effect (a simulated batch shift or injected RT drift) and checks recovery/removal — the G5.6 case. The batch test assigns a batch vector (`batch <- c(rep(c(1,2), 3))`) to unmodified example data without injecting any batch shift, and its p-value/FDR assertions are commented out (L310-L313) as version-dependent, so only Fold and Ave are asserted. The ✗ verdict is confirmed.

- [test_calculateStatistics.R — batch-model test, p/FDR commented out](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L274-L316)
- [test_higherOrderNormMethods.R — fixed-value RT normalization tests](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L18-L154)

## 5. Feature "technical effects handled as a corrected matrix"

`getRTNormalizedMatrix` (R/higherOrderNormMethods.R L33-L122) and `getSmoothedRTNormalizedMatrix` (R/higherOrderNormMethods.R L245-L277) exist and window the matrix by retention time, applying the supplied normalization per window. The `normalyzer` pipeline produces `RT-median`, `RT-mean`, `RT-Loess` and `RT-VSN` corrected matrices via `getSmoothedRTNormalizedMatrix` (R/NormalyzerResults.R L144-L193). The vignette documents the approach (vignette.Rmd L132-L224) and frames it as countering retention-time-based technical biases (vignette.Rmd abstract L6). The method exists at the pinned commit and does what the label says. Confirmed.

- [getRTNormalizedMatrix](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122)
- [normMethods — RT-* pipeline matrices](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L134-L194)
- [vignette.Rmd — Retention time normalization](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L224)

## 6. Feature "technical effects handled as a model term"

`batchCol` is accepted by `calculateContrasts` (R/NormalyzerStatistics.R L208-L260) and `normalyzerDE` (R/NormalyzerDE.R L270, L307) and enters the limma design as `~0+Variable+Batch` via `setupModel` (R/NormalyzerStatistics.R L368-L386), which also refuses non-limma types. `man/calculateContrasts.Rd` L52-L61 documents the argument. The method exists at the pinned commit and does what the label says. Confirmed.

- [setupModel — batch as a model term](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L386)
- [man/calculateContrasts.Rd — batchCol documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L52-L61)

## 7. New feature "technical replicate aggregation"

`reduceTechnicalReplicates` (R/calculateStatistics.R L32-L61) collapses technical replicate values into their average (using the single remaining value where NAs reduce a group to one) and reduces the design accordingly; it is used by `normalyzerDE` via the `techRepCol` argument (R/NormalyzerDE.R L296-L299) and documented in `man/reduceTechnicalReplicates.Rd` L20-L29. The label is neutral, and no existing row of the technical_effects part (corrected matrix, model term, run-order drift correction) covers technical-replicate aggregation. Confirmed as a new feature.

- [reduceTechnicalReplicates](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L32-L61)
- [man/reduceTechnicalReplicates.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/reduceTechnicalReplicates.Rd#L20-L29)

# Not run

- Whether the tests pass at the pinned commit was not verified; nothing of the tool was installed or executed.
- The online server referenced in the README (https://normalyzerde.serve.scilifelab.se) was not inspected; network access was limited to cloning the given repository.
- The runtime behaviour of limma's `eBayes` with the `~0+Variable+Batch` design (degrees-of-freedom consumption) was not executed or verified; only the model construction in the source was read.
