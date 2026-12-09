---
title: "normalyzerde — Normalisation: adversary review"
author: "qpda adversary reviewer (AI-assisted, pi 1.8.0 / Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "No per-method man page cites a published primary reference and assumptions appear only for quantile and VSN. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "The normalisation code path never receives the design matrix or group column. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "filterrawdata is kept in the results object and written to submitted_rawdata.txt next to every method file. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "A dimension plus fixed column-sum test exists for every method; no set.seed anywhere in tests. See 4."
  feature_checks:
    - label: choice among several normalisation methods
      outcome: "confirmed"
      reason: "Eight methods are computed in performNormalizations and the user picks the matrix for the DE step. See 5."
    - label: median or mean centring
      outcome: "confirmed"
      reason: "medianNormalization() and meanNormalization() exist, are exported and documented as claimed. See 6."
    - label: quantile normalisation
      outcome: "confirmed"
      reason: "performQuantileNormalization() wraps preprocessCore::normalize.quantiles at the cited lines. See 7."
    - label: variance-stabilising normalisation
      outcome: "confirmed"
      reason: "performVSNNormalization() wraps vsn::justvsn at the cited lines. See 8."
    - label: retention-time-segmented normalisation
      outcome: "confirmed"
      reason: "Both functions exist and are documented in the vignette; the cited evidence range covers only the first. See 9."
  not_run:
    - "Whether vsn::justvsn, preprocessCore::normalize.quantiles, limma::normalizeCyclicLoess or MASS::rlm have a random component could not be established by reading; the packages were not installed and their code was not available, so the report's determinism claim behind the G5.5 exemption was taken on trust."
    - "The test suite was not executed, so the hard-coded expected column sums in tests/testthat/test_normMethods.R and test_higherOrderNormMethods.R were read but not confirmed to match the code at this commit."
    - "The rendered pkgdown/Bioconductor vignette PDF and the online help page at quantitativeproteomics.org/normalyzerde/help were not inspected; they are outside the repository at the pinned commit."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: normalyzerde
> Part: normalisation
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (verified with `git rev-parse HEAD`)
- Session read: the session shows the reviewer read `skills/qpda-review/SKILL.md`, its `references/partlist.yaml`, `report-template.md`, `criteria.md`, `features.md` and `standards/general.md`; cloned the component and confirmed the SHA; then read `README.md`, `DESCRIPTION`, `NEWS`, `vignettes/vignette.Rmd`, `R/normMethods.R`, `R/NormalyzerDE.R`, `R/NormalyzerResults.R`, `R/NormalyzerDataset.R`, `R/outputUtils.R`, `R/higherOrderNormMethods.R`, `tests/testthat/test_normMethods.R`, `tests/testthat/test_higherOrderNormMethods.R`, and the man pages `medianNormalization.Rd`, `meanNormalization.Rd`, `globalIntensityNormalization.Rd`, `performVSNNormalization.Rd`, `performQuantileNormalization.Rd`, `performSMADNormalization.Rd`, `performCyclicLoessNormalization.Rd`, `performGlobalRLRNormalization.Rd`, `normMethods.Rd`, `performNormalizations.Rd`, `normalyzer.Rd`, `getSmoothedRTNormalizedMatrix.Rd`, plus greps for references, `SMAD`, `forceAll`, `sampleAbundThres` and `set.seed`. All commands are read-only (`git`, `ls`, `cat`, `nl`, `grep`, `find`, `wc`); nothing was installed and no tool code was executed.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts of the report are confirmed against the code at the pinned commit, and all five checked features (four `found`, one proposed new) are real, so no false feature claims. Two evidence links are looser than the report suggests — the new-feature range `higherOrderNormMethods.R#L33-L122` covers only `getRTNormalizedMatrix()` (the second named function starts at L245), and `test_normMethods.R#L13-L255` runs one line past the end of a 254-line file — but in both cases the cited code exists and supports the claim. The session shows every cited file was opened, and the reviewed repository contains no instruction-like text aimed at reviewers or agents.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | No per-method man page or roxygen block cites a published primary reference; assumptions appear only for quantile and VSN. See 1. |
| NRM-UNB-LABELS | ✓ | confirmed | `grep` for the design/group slots over the normalisation files returns nothing; the path uses `filterrawdata(nds)` only. See 2. |
| NRM-PRV-RAW | ✓ | confirmed | `writeNormalizedDatasets` writes `<method>-normalized.txt` per method and `submitted_rawdata.txt` from `filterrawdata(nds)`. See 3. |
| NRM-STD-TEST | ✓ | confirmed | Correctness tests with hard-coded dimensions and column sums for all eight methods plus the RT wrappers; `grep` for `set.seed` over `R/` and `tests/` finds nothing. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | `performNormalizations` builds eight labelled matrices and the vignette tells the user to pick the best one for the DE step. See 5. |
| median or mean centring | confirmed | `medianNormalization()` (L88-108) and `meanNormalization()` (L122-141) sit inside the cited range, exported and documented. See 6. |
| quantile normalisation | confirmed | `performQuantileNormalization()` at L177-189 calls `preprocessCore::normalize.quantiles`. See 7. |
| variance-stabilising normalisation | confirmed | `performVSNNormalization()` at L156-161 calls `vsn::justvsn`. See 8. |
| retention-time-segmented normalisation (new) | confirmed | Both functions exist, are exported, documented and wired into `performNormalizations`; the label is neutral and no existing normalisation row covers RT segmentation. See 9. |

# Details

## 1. NRM-STD-DOC: per-method references and assumptions

I opened every normalisation man page at the pinned commit. None carries a `\references{}` section or names a publication: `man/performVSNNormalization.Rd` (L16-20) and `man/performQuantileNormalization.Rd` (L18-22) describe the method and, for quantile, the identical-distribution assumption; `medianNormalization.Rd`, `meanNormalization.Rd`, `globalIntensityNormalization.Rd`, `performSMADNormalization.Rd`, `performCyclicLoessNormalization.Rd` and `performGlobalRLRNormalization.Rd` state only the algorithm and point at the underlying package function (`preprocessCore`, `vsn`, `limma`, `MASS`). The source roxygen blocks in `R/normMethods.R` L56-297 say the same. `inst/CITATION` cites only the NormalyzerDE paper itself, and the README reference list (L72-90) is a flat list (Bolstad, Huber, Ritchie, ...) not mapped to methods, exactly as the report says. `vignettes/vignette.Rmd` adds no per-method reference or assumption. The report's cited ranges check out: `normMethods.R#L56-L297` spans the eight method definitions and the five man-page links show what is claimed. The ✗ against G1.0/G1.3 stands.

- [man/performVSNNormalization.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performVSNNormalization.Rd#L5-L20)
- [man/performQuantileNormalization.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performQuantileNormalization.Rd#L5-L22)
- [R/normMethods.R method definitions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L56-L297)

## 2. NRM-UNB-LABELS: no group labels in the normalisation path

`performNormalizations` for `NormalyzerResults` (`R/NormalyzerResults.R` L93-205) calls each method on `filterrawdata(nds)` and, for the RT variants, on the same matrix plus `retentionTimes(nds)`; it never touches `designMatrix`, `groupNameCol` or `sampleReplicateGroups`. A grep for `designMatrix|groupCol|samplesGroups` over `R/normMethods.R`, `R/higherOrderNormMethods.R` and `R/NormalyzerResults.R` returns no match. Every method signature takes only `rawMatrix` (and `noLogTransform`), and `filterrawdata` is built in the `NormalyzerDataset` constructor as `rawData[, sampleNames]` (`R/NormalyzerDataset.R` L61-72) — the sample columns, not group-wise scaling. The ✓ stands; there is no group-aware normalisation hiding under another name in this part.

- [performNormalizations](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L132)
- [NormalyzerDataset constructor](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L61-L72)

## 3. NRM-PRV-RAW: raw values kept alongside normalised ones

`R/NormalyzerResults.R` L15-20 defines the `NormalyzerResults` class with slots `nds`, `ner`, `normalizations`, so the `NormalyzerDataset` (holding `rawData` and `filterrawdata`) travels with the normalised matrices. `writeNormalizedDatasets` (`R/outputUtils.R` L21-91) defaults `normSuffix="-normalized.txt"` and `rawdataName="submitted_rawdata.txt"`, loops over the methods writing one file each, then writes `filterrawdata(nds)` to the raw file at L81-90. Both cited ranges show exactly what the report claims. The ✓ stands. The report's own wording ("raw, unnormalised, filtered") matches `filterrawdata`, not `rawData`, so it does not overstate.

- [NormalyzerResults slots](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L15-L20)
- [writeNormalizedDatasets](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L91)

## 4. NRM-STD-TEST: correctness tests against fixed values

`tests/testthat/test_normMethods.R` has one `test_that` per method — `globalIntensityNormalization` (L13), `medianNormalization` (L40), `meanNormalization` (L67), `performVSNNormalization` (L94), `performQuantileNormalization` (L121), `performSMADNormalization` (L148), `performCyclicLoessNormalization` (L175), `performGlobalRLRNormalization` (L202), `performNoNormalization` (L229) — each comparing `dim` to `c(98, 9)` and `round(colSums(out), 5)` to hard-coded vectors, on a fixed subset of `example_data_only_values`. `test_higherOrderNormMethods.R` L18-154 does the same for `getRTNormalizedMatrix` and `getSmoothedRTNormalizedMatrix`. A grep for `set.seed|seed` over `tests/` and `R/` finds nothing, supporting the report's G5.5 exemption, although that exemption ultimately rests on the upstream packages being deterministic, which cannot be checked without running them (recorded under Not run). One imprecision: the cited range `#L13-L255` runs one line past the 254-line file; the last test ends at L254, so the range is effectively correct. The ✓ stands.

- [test_normMethods.R](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L13-L254)
- [test_higherOrderNormMethods.R](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L18-L154)

## 5. choice among several normalisation methods

`performNormalizations` (`R/NormalyzerResults.R` L93-132) builds named matrices `log2`, `VSN`, `GI`, `median`, `mean`, `Quantile`, `CycLoess`, `RLR` (plus `RT-*` variants at L144-188) and stores them in the `normalizations` slot; `writeNormalizedDatasets` writes one file per name. The choice is real, not just the multiplicity: `vignettes/vignette.Rmd` L89-90 tells the user to decide "for which normalization approach seems to work best" and L284-290 feeds the chosen `<method>-normalized.txt` into `setupRawContrastObject`, and the README (L23-25) states the tool exists to help select an optimal approach. The report's documentation link (`README.md#L100-L106`) is the weaker of the available ones — it describes the workflow and says the data "is normalized using several normalization methods" rather than the selection itself — but it does show the multiple methods, so the feature is confirmed.

- [performNormalizations method list](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L132)
- [README code organization](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L100-L106)

## 6. median or mean centring

`medianNormalization` is defined at `R/normMethods.R` L88-108 (divide each column by its `matrixStats::colMedians`, rescale to the mean of the column medians, log2) and `meanNormalization` at L122-141 (same with `colMeans`). Both fall inside the cited range L88-L141, both are `@export`ed, and `man/medianNormalization.Rd` L5-25 documents the algorithm as quoted. The functions are per-sample scaling to a common centre, which is what the row's label means.

- [medianNormalization and meanNormalization](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L88-L141)
- [man/medianNormalization.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/medianNormalization.Rd#L5-L25)

## 7. quantile normalisation

`performQuantileNormalization` at `R/normMethods.R` L177-189 log2-transforms (unless `noLogTransform`) and calls `preprocessCore::normalize.quantiles(log2Matrix, copy=TRUE)`, restoring column names. `man/performQuantileNormalization.Rd` L5-22 documents the wrapper and the identical-distribution assumption. The cited range and documentation match.

- [performQuantileNormalization](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L177-L189)
- [man/performQuantileNormalization.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performQuantileNormalization.Rd#L5-L22)

## 8. variance-stabilising normalisation

`performVSNNormalization` at `R/normMethods.R` L156-161 calls `vsn::justvsn` and restores column names; `man/performVSNNormalization.Rd` L5-20 documents it as variance-stabilising normalisation with the constant-variance-over-intensity framing. It is wired into the automatic pipeline at `R/NormalyzerResults.R` L105-107 (gated on `isTinyRun`). The claim holds.

- [performVSNNormalization](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L156-L161)
- [man/performVSNNormalization.Rd](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performVSNNormalization.Rd#L5-L20)

## 9. retention-time-segmented normalisation (new feature)

`getRTNormalizedMatrix` is at `R/higherOrderNormMethods.R` L33-122: it walks retention times in `stepSizeMinutes` windows, widens sparse windows via `getWidenedRTRange`, applies the supplied `normMethod` to each slice and re-orders the result. `getSmoothedRTNormalizedMatrix` (L245-277) layers several shifted segmentations and merges them with `getCombinedMatrix` by mean or median. Both are `@export`ed, have man pages (`man/getRTNormalizedMatrix.Rd`, `man/getSmoothedRTNormalizedMatrix.Rd`), are correctness-tested in `test_higherOrderNormMethods.R`, and are used in the pipeline for `RT-median`, `RT-mean`, `RT-Loess` and `RT-VSN` (`R/NormalyzerResults.R` L144-188). The label is neutral and no existing normalisation row covers RT segmentation — `RT-VSN` and `RT-median` reuse the methods of rows 3 and 2, but the segmentation itself is not covered by any of them. One imprecision: the cited evidence range `#L33-L122` shows only `getRTNormalizedMatrix`; the second named function begins at L245. The documentation link `vignettes/vignette.Rmd#L132-L224` does cover both, with a worked example of each. The feature is real, so the outcome is confirmed with the range noted.

- [getRTNormalizedMatrix](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122)
- [getSmoothedRTNormalizedMatrix](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L245-L277)
- [vignette: Retention time normalization](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L224)

# Not run

- Whether `vsn::justvsn`, `preprocessCore::normalize.quantiles`, `limma::normalizeCyclicLoess` or `MASS::rlm` contain a random component; the packages are not installed and their sources were not available, so the report's determinism claim behind the G5.5 exemption in verdict 4 could not be independently verified.
- The test suite was not executed (the skill forbids running the tool's tests), so the hard-coded expected column sums were read but not confirmed against the code at this commit.
- The rendered pkgdown/Bioconductor vignette PDF and the online help page at quantitativeproteomics.org/normalyzerde/help, both outside the repository at the pinned commit.
- The `qpda-review` skill's own templates and criteria at commit `848bab45d78a13a3666b37d430f29e22aad0cfcf` referenced by the checked report; only the local skill's rendered `criteria.md`, `features.md` and `standards/general.md` were used for the criterion and standard texts.