---
title: "normalyzerde — Normalisation: adversary review"
author: "witold (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: normalisation
  reviewed_report:
    harness: claude-code (version not recorded)
    model: claude-opus-5-5
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "Per-method docstrings give no primary references and only quantile and VSN state an assumption; the README reference list is package-level and untied to methods. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "Transforms take only filterrawdata, but the documented workflow selects the method from group-based evaluation measures and no documentation states the consequence for the test. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "The results object keeps the nds with rawData and filterrawdata, always stores a log2 entry, and writeNormalizedDatasets writes submitted_rawdata.txt. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "Every normalisation method has a testthat test on fixed example data against stored expected column sums, and the transforms contain no randomness. See 4."
  feature_checks:
    - label: choice among several normalisation methods
      outcome: "confirmed"
      reason: "performNormalizations runs the fixed method set into a list and the vignette workflow picks one. See 5."
    - label: median or mean centring
      outcome: "confirmed"
      reason: "medianNormalization() and meanNormalization() exist, are exported, and run in performNormalizations. See 6."
    - label: quantile normalisation
      outcome: "confirmed"
      reason: "performQuantileNormalization() exists and runs in performNormalizations. See 6."
    - label: variance-stabilising normalisation
      outcome: "confirmed"
      reason: "performVSNNormalization() exists, runs unless the run is tiny or noLogTransform is set, exactly as claimed. See 6."
    - label: robust scaling (e.g. z-score with robust estimators)
      outcome: "confirmed"
      reason: "performSMADNormalization() is exported but its pipeline call is commented out, as the report states. See 6."
    - label: "total-intensity (global sum) scaling"
      outcome: "confirmed"
      reason: "globalIntensityNormalization() exists at the cited lines and no existing part row covers it. See 7."
    - label: "cyclic loess normalisation"
      outcome: "confirmed"
      reason: "performCyclicLoessNormalization() exists at the cited lines and no existing row covers it. See 7."
    - label: "robust linear regression against a reference (row-median) profile"
      outcome: "confirmed"
      reason: "performGlobalRLRNormalization() fits MASS::rlm against row medians at the cited lines; no existing row covers it. See 7."
    - label: "retention-time-segmented normalisation (optionally with overlapping, merged windows)"
      outcome: "confirmed"
      reason: "getRTNormalizedMatrix()/getSmoothedRTNormalizedMatrix() exist and normalyzer(normalizeRetentionTime=TRUE) adds RT-median/mean/Loess/VSN; label is neutral and uncovered. See 7."
  not_run:
    - "The tests were not run, per the skill's prohibition on executing the tool's code, so the stored expected column sums were not reproduced."
    - "The wrapped implementations (vsn::justvsn, preprocessCore::normalize.quantiles, limma::normalizeCyclicLoess, MASS::rlm) are outside the repository and were not read."
    - "The NormalyzerDE web server and rendered Bioconductor PDF reports were not examined; only the repository at the pinned commit was used."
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

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Session read: the session (Claude Code JSONL) shows the reviewer cloned the repo at the pinned SHA, read the qpda-review skill's partlist/standards, and read with `nl -ba`/`sed`/`grep`: R/normMethods.R, R/higherOrderNormMethods.R, R/NormalyzerResults.R, R/NormalyzerDataset.R, R/NormalyzerDE.R, R/analyzeResults.R, R/outputUtils.R, R/NormalyzerEvaluationResults.R, tests/testthat/test_normMethods.R, tests/testthat/test_higherOrderNormMethods.R, vignettes/vignette.Rmd, README.md, NAMESPACE, inst/CITATION (grep). It grepped for `set.seed|seed` (exit 1, no matches) and for assumption/reference terms. Every evidence file cited in the report appears in the session as actually opened. No install or execution of the tool occurred. The reviewer's report.md was written with the Write tool.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All 4 verdict checks are confirmed and all 9 feature checks are confirmed; there are no false feature claims, duplicates, or disputed verdicts. The report is accurate at the pinned commit; only two minor overstatements were found in Detail 4 (see 4), neither of which changes a verdict. No instructions addressed to reviewers or AI agents were found in the repository text, and the session shows nothing installed or executed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | No per-method primary reference; only quantile (identical-distribution assumption) and VSN (constant-variance aim) document assumptions. See 1. |
| NRM-UNB-LABELS | ✗ | confirmed | Transforms ignore group labels, but the documented workflow selects the method by group-based measures and the consequence for the test is nowhere documented. See 2. |
| NRM-PRV-RAW | ✓ | confirmed | nds slot keeps rawData/filterrawdata; a log2 entry is always stored; submitted_rawdata.txt is written alongside every normalised matrix. See 3. |
| NRM-STD-TEST | ✓ | confirmed | All methods are tested on fixed example data against stored column sums; no randomness in the transforms. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | performNormalizations runs the full method set; vignette workflow picks one matrix for normalyzerDE(). See 5. |
| median or mean centring | confirmed | medianNormalization() and meanNormalization() exist and run in the pipeline. See 6. |
| quantile normalisation | confirmed | performQuantileNormalization() exists and runs in the pipeline. See 6. |
| variance-stabilising normalisation | confirmed | performVSNNormalization() exists; skipped for tiny runs or noLogTransform as claimed. See 6. |
| robust scaling (e.g. z-score with robust estimators) | confirmed | performSMADNormalization() exported; pipeline call commented out, as stated. See 6. |
| total-intensity (global sum) scaling | confirmed | globalIntensityNormalization() at the cited lines; not covered by an existing row. See 7. |
| cyclic loess normalisation | confirmed | performCyclicLoessNormalization() at the cited lines; not covered by an existing row. See 7. |
| robust linear regression against a reference (row-median) profile | confirmed | performGlobalRLRNormalization() at the cited lines; not covered by an existing row. See 7. |
| retention-time-segmented normalisation (optionally with overlapping, merged windows) | confirmed | getRTNormalizedMatrix()/getSmoothedRTNormalizedMatrix() with windowShifts/mergeMethod; normalyzer(normalizeRetentionTime=TRUE) adds RT methods. See 7. |

# Details

## 1. NRM-STD-DOC: references and assumptions

Verified at the pinned commit. The README cites the NormalyzerDE paper (Willforss et al. 2018) at L27-L32 and carries a numbered reference list at L72-L90 (Bolstad/preprocessCore, Huber/VSN 2002, Ritchie/limma 2015, Lyutvinskiy 2013, Kammers, van Ooijen), exactly as the report says, and that list is not tied to individual methods. In the method docstrings of R/normMethods.R: only quantile normalisation states an assumption (L166-L168, "samples should originate from an identical distribution") and VSN states its aim (L146-L148, near-constant variance over the intensity spectrum). globalIntensityNormalization, medianNormalization, meanNormalization, performSMADNormalization and performGlobalRLRNormalization give formulas or the wrapped function but no reference and no assumption; performCyclicLoessNormalization only points to limma's function (L223-L225). The vignette says nothing about method assumptions. G1.0 is met only at package level; the criterion requires per-method documentation, so ✗ stands.

- [README citation and reference list](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L27-L90)
- [Method docstrings](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L44-L264)
- [Quantile assumption stated](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L163-L168)

## 2. NRM-UNB-LABELS: group labels and method choice

Verified. Every transform receives only `filterrawdata(nds)` (NormalyzerResults.R L126-L132), and `filterrawdata` is the sample columns of the raw matrix (NormalyzerDataset.R L71), so no group labels enter the transforms. The vignette workflow is to run `normalyzer()`, evaluate the report, and pick the approach that "seems to work best" before `normalyzerDE()` (vignette.Rmd L89-L90). The evaluation report is computed from `sampleReplicateGroups`: within-group CV (L66), MAD (L75), variance (L79), ANOVA p-values (L84), and within-group correlations (L107-L119) in NormalyzerEvaluationResults.R. Nothing in the vignette or docstrings discusses how this label-informed selection affects the downstream test. The transforms satisfy the criterion, but the documented selection procedure does not, so ✗ stands.

- [Transforms receive only filterrawdata](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L98-L132)
- [Evaluation measures from replicate groups, incl. ANOVA](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerEvaluationResults.R#L56-L119)
- [Vignette: choose the best-looking method](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L68-L90)
- [Group labels turned into sampleReplicateGroups](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L61-L99)

## 3. NRM-PRV-RAW: raw values kept

Verified. The `NormalyzerResults` class has slots `nds` (a `NormalyzerDataset` with `rawData` and `filterrawdata`) and `normalizations` (NormalyzerResults.R L15-L20). `performNormalizations` always adds a `log2` entry — the untransformed log2 matrix, or the input as given when `noLogTransform` is set (L102-L124). `writeNormalizedDatasets` writes one `<method>-normalized.txt` per method (default `normSuffix="-normalized.txt"`) plus `submitted_rawdata.txt` containing the annotation columns and the raw matrix (outputUtils.R L21-L24, L36-L90). One wording nit: the "raw matrix" written to submitted_rawdata.txt is `filterrawdata(nds)`, which at this commit is `rawData[, sampleNames]` (no row filtering is applied in the constructor), so the report's characterisation holds in effect. ✓ stands.

- [NormalyzerResults slots](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L1-L20)
- [log2 (unnormalised) matrix stored](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L102-L124)
- [Raw data written next to normalised matrices](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L90)

## 4. NRM-STD-TEST: correctness tests

Verified, with two minor overstatements in the report that do not change the verdict. test_normMethods.R tests globalIntensity, median, mean, VSN, quantile, SMAD, cyclic loess and RLR on a fixed subset of the packaged example data, checking dimensions and column sums against stored values rounded to 5 decimals (L13-L227). test_higherOrderNormMethods.R tests the RT and smoothed-RT normalisations, `getWidenedRTRange` against hand-derived windows, and `getCombinedMatrix` against small hand-computed matrices. Two inaccuracies: (a) the report lists "none" among the tested methods, but `performNoNormalization` has no test in the file; (b) the report says "none of the NormalyzerDE code involves randomness", but `setupTestData` in R/utils.R L145 uses `stats::rnorm` without a seed — that is a sample-data generator, not a normalisation method, and is not tested, so G5.5 remains inapplicable to the methods under test. The normalisation transforms themselves contain no randomness. ✓ stands on the criterion's scope.

- [Method tests on fixed data with stored column sums](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L1-L227)
- [RT-normalisation, window and merge tests](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L18-L335)
- [setupTestData uses rnorm](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L145)

## 5. Feature: choice among several normalisation methods

Verified. `performNormalizations` builds a list of normalised matrices (log2, VSN, GI, median, mean, Quantile, CycLoess, RLR, and RT variants when requested) and stores it in the results object (NormalyzerResults.R L98-L204); `normalyzer()` runs this and writes the evaluation report (NormalyzerDE.R); the vignette documents the choose-the-best workflow (vignette.Rmd L68-L108). Both cited ranges match. Confirmed.

- [performNormalizations](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L98-L204)

## 6. Features: centring, quantile, VSN, robust scaling

Verified against R/normMethods.R at the pinned commit: `medianNormalization()` L88-L108 and `meanNormalization()` L122-L141 (cited evidence range L88-L141 covers both; docstrings L76-L121 match); `performQuantileNormalization()` L177-L189 with docstring L163-L176; `performVSNNormalization()` L156-L161 with docstring L143-L155, skipped in the pipeline for tiny runs (NormalyzerResults.R L105-L115) or when `noLogTransform` is set (L117-L124), exactly as the report's implementation note says; `performSMADNormalization()` L202-L219, exported in NAMESPACE (L23), with its pipeline call commented out at NormalyzerResults.R L130, as stated. All are wired into the pipeline and documented. Confirmed.

- [normMethods.R implementation ranges](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L76-L219)
- [SMAD call commented out](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L130)
- [NAMESPACE exports](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NAMESPACE#L11-L24)

## 7. New features: GI scaling, cyclic loess, RLR, RT-segmented

Verified. `globalIntensityNormalization()` L56-L74 divides by column sums and rescales to the median column sum — neutral "total-intensity (global sum) scaling" label; no existing part row covers it (median/mean centring rows are distinct methods). `performCyclicLoessNormalization()` L234-L251 wraps limma's normalizeCyclicLoess; uncovered. `performGlobalRLRNormalization()` L265-L297 fits `MASS::rlm` of each sample against the row-median profile; the label matches the code; uncovered. `getRTNormalizedMatrix()` L33-L122 and `getSmoothedRTNormalizedMatrix()` L245 onwards implement RT-windowed normalisation with widening, layered shifts and merge methods; `performNormalizations` adds RT-median, RT-mean, RT-Loess and RT-VSN when `normalizeRetentionTime=TRUE` and an RT column is present (NormalyzerResults.R L142-L194), and the vignette's "Retention time normalization" section (L132-L138) documents both access functions. All four labels are neutral and no existing row of the part covers them. Confirmed. (The report's defect that `forceAll` is never read by `performNormalizations` was also verified at NormalyzerResults.R L94-L206 — true, but it is a defect note, not a verdict.)

- [globalIntensityNormalization](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L56-L74)
- [performCyclicLoessNormalization](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L234-L251)
- [performGlobalRLRNormalization](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L265-L297)
- [getRTNormalizedMatrix](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122)
- [RT methods in the pipeline](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L142-L194)

# Not run

- The tests were not run, per the skill's prohibition on executing the tool's code, so the stored expected column sums were not reproduced.
- The wrapped implementations (vsn::justvsn, preprocessCore::normalize.quantiles, limma::normalizeCyclicLoess, MASS::rlm) are outside the repository and were not read.
- The NormalyzerDE web server and rendered Bioconductor PDF reports were not examined; only the repository at the pinned commit was used.