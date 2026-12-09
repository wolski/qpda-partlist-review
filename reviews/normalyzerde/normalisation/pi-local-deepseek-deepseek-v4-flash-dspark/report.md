---
title: "normalyzerde — Normalisation: AI-assisted part review"
author: "qpda reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: normalisation
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "The normalization functions are documented with their algorithm but no per-method primary reference; assumptions are stated only for quantile and VSN. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "Normalization operates only on the raw data matrix; group labels do not enter this step. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "The raw data is retained in the NormalyzerResults object and written to submitted_rawdata.txt alongside every normalized matrix. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✓"
      reason: "Each method has a correctness test against fixed data with known column sums; methods are deterministic so no seed is required. See 4."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: "normalyzer() -> normMethods() -> performNormalizations()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L132"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L100-L106"
    - label: median or mean centring
      status: "found"
      implementation: "medianNormalization(), meanNormalization()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L88-L141"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/medianNormalization.Rd#L5-L25"
    - label: quantile normalisation
      status: "found"
      implementation: "performQuantileNormalization()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L177-L189"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performQuantileNormalization.Rd#L5-L22"
    - label: variance-stabilising normalisation
      status: "found"
      implementation: "performVSNNormalization()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L156-L161"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performVSNNormalization.Rd#L5-L20"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "unclear"
      implementation: "performSMADNormalization()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L202-L219"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performSMADNormalization.Rd#L5-L23"
      note: "performSMADNormalization implements median/MAD robust scaling and is exported, documented and tested, but it is commented out of the automatic normalisation pipeline (performNormalizations) so it is not produced by a normal normalyzer() run; it is only reachable by a direct function call."
  new_features:
    - label: retention-time-segmented normalisation
      implementation: "getRTNormalizedMatrix(), getSmoothedRTNormalizedMatrix() (applied for RT-median, RT-mean, RT-Loess, RT-VSN)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L224"
  defects:
    - summary: "normalyzer() documents sampleAbundThres as defaulting to 15, but the function signature sets it to 5."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L34-L35"
    - summary: "forceAll/forceAllMethods is documented to force all normalizations to run despite thresholds, but the parameter is never used in performNormalizations (VSN skipping is gated on isTinyRun only)."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L132"
  not_run:
    - "Nothing was installed, built or executed; tests were read, not run."
    - "Whether vsn::justvsn or any normalization method has a random component could not be confirmed by reading alone; no set.seed appears in the test files, and no method was executed (G5.5 is therefore judged not applicable rather than verified)."
    - "The online help page (quantitativeproteomics.org/normalyzerde/help) and the rendered pkgdown/Bioconductor vignette PDF were not inspected because they are outside the repository at the pinned commit and only the given repositories may be cloned."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: normalisation
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at <repository> at 848bab45d78a13a3666b37d430f29e22aad0cfcf.

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d.
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/NormalyzerDE rev-parse HEAD` (exit 0) -> `172959e0bd190b656dd78f94e7cf3799df61f06d`
  - Read-only inspection via `ls`, `cat`, `nl -ba`, `grep -n`, `find`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE performs and evaluates a range of global and retention-time-segmented normalizations (log2, VSN, global intensity, median, mean, quantile, cyclic loess, robust linear regression) and lets the user select one of the resulting matrices for downstream differential expression. The normalisation step is unbiased with respect to group labels and keeps the unnormalised data alongside the normalised matrices, and every method has a correctness test; the main documentation gap is that the individual methods are not each given a primary literature reference and their assumptions are only stated for quantile and VSN.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Methods are documented with their algorithm but not each with a primary reference; assumptions are stated only for quantile and VSN. See 1. |
| NRM-UNB-LABELS | ✓ | Normalization operates only on the raw data matrix; group labels do not enter this step. See 2. |
| NRM-PRV-RAW | ✓ | Raw data is retained in the results object and written to submitted_rawdata.txt alongside every normalized matrix. See 3. |
| NRM-STD-TEST | ✓ | Each method has a correctness test against fixed data with known column sums; methods are deterministic, so G5.5 does not apply. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [normalyzer() -> normMethods() -> performNormalizations()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L132), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L100-L106) |
| median or mean centring | found | [medianNormalization(), meanNormalization()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L88-L141), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/medianNormalization.Rd#L5-L25) |
| quantile normalisation | found | [performQuantileNormalization()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L177-L189), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performQuantileNormalization.Rd#L5-L22) |
| variance-stabilising normalisation | found | [performVSNNormalization()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L156-L161), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performVSNNormalization.Rd#L5-L20) |
| robust scaling (e.g. z-score with robust estimators) | unclear | [performSMADNormalization()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L202-L219), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performSMADNormalization.Rd#L5-L23) — exists but is disabled in the automatic pipeline |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| retention-time-segmented normalisation | [getRTNormalizedMatrix(), getSmoothedRTNormalizedMatrix()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122) |

# Details

## 1. NRM-STD-DOC: Methods are not each documented with a primary reference and assumptions

The normalisation methods are described in the package's man pages and in the source roxygen comments, but none of the per-method man pages cites a primary published reference. They instead name the underlying R package function: VSN is described as using `vsn::justvsn`, quantile as using `preprocessCore::normalize.quantiles`, cyclic loess as using `limma::normalizeCyclicLoess`, and global linear regression as using `MASS::rlm`. Assumptions are stated for quantile ("data in different samples should originate from an identical distribution") and for VSN ("the variance remains nearly constant over the intensity spectrum"), but not for median, mean, global intensity, cyclic loess or robust linear regression.

- [normMethods.R: median/mean/global-intensity/VSN/quantile/SMAD/CycLoess/RLR definitions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L56-L297)
- [performVSNNormalization.Rd: description only, no reference](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performVSNNormalization.Rd#L5-L20)
- [performQuantileNormalization.Rd: assumption stated, no reference](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performQuantileNormalization.Rd#L5-L22)
- [medianNormalization.Rd: algorithm only, no assumption or reference](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/medianNormalization.Rd#L5-L25)
- [README.md References: list present but not mapped to individual methods](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L72-L90)

The package does list primary references in the README (Huber for VSN, Bolstad for preprocessCore/quantile, Ritchie for limma/cyclic loess), so G1.0 is met at the package level, but the criterion "each method is documented with a primary reference and its assumptions" is not met: the per-method documentation carries no primary reference, and assumptions are absent for most methods. This is the specific gap.

## 2. NRM-UNB-LABELS: Group labels do not enter normalisation

The normalisation functions take only the data matrix (`rawMatrix`) and, for most, a `noLogTransform` flag; none of them receives condition or group labels. `performNormalizations` applies them to `filterrawdata(nds)`, which is built in the `NormalyzerDataset` constructor from the sample columns only (`rawData[, sampleNames]`), and the `normalyzer()` entry point passes the verified data object straight through. No within-group scaling or group-aware step is present in this part.

- [performNormalizations: operates on filterrawdata(nds), no group argument](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L132)
- [NormalyzerDataset constructor: filterrawdata is rawData[, sampleNames]](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L61-L72)
- [normMethods.R function signatures: only rawMatrix and noLogTransform](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L56-L297)

## 3. NRM-PRV-RAW: Unnormalised values are kept alongside normalised ones

The `NormalyzerResults` object holds the raw `NormalyzerDataset` (`nds` slot, containing `rawData` and `filterrawdata`) together with the list of normalised matrices in the `normalizations` slot. On output, `writeNormalizedDatasets` writes each normalised matrix to a `<method>-normalized.txt` file and, in the same directory, writes the raw (unnormalised, filtered) values to `submitted_rawdata.txt`.

- [NormalyzerResults slots: nds and normalizations](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L15-L20)
- [writeNormalizedDatasets: writes each normalised matrix and the raw data file](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L91)

## 4. NRM-STD-TEST: Methods are tested for correctness against known results

`test_normMethods.R` runs a correctness test for each normalisation method on a fixed subset of `example_data_only_values` (98 features x 9 samples), comparing the output dimensions and the rounded column sums to hard-coded expected values (G5.4). The higher-order retention-time normalisations are likewise tested in `test_higherOrderNormMethods.R`. The methods are deterministic; no `set.seed` appears anywhere in the test suite, so G5.5 (fixed random seed) is not applicable rather than violated.

- [test_normMethods.R: correctness tests for every normalisation method](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L13-L255)
- [test_higherOrderNormMethods.R: RT-segmented normalisation correctness tests](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L18-L154)

# Defects noticed

- `normalyzer()` documents `sampleAbundThres` as "by default set to 15", but the function signature sets `sampleAbundThres=5`. [R/NormalyzerDE.R#L34-L35](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L34-L35) vs [R/NormalyzerDE.R#L94](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L94)
- `forceAll` / `forceAllMethods` is documented as "force all methods to run despite not qualifying for thresholds", but the parameter is never referenced in the `performNormalizations` body; VSN skipping is gated only on `isTinyRun(nds)`, so the flag has no effect. [R/NormalyzerResults.R#L93-L132](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L132)

# Not run

- Nothing was installed, built or executed; tests were read, not run.
- Whether `vsn::justvsn` or any other normalisation method has a random component could not be confirmed by reading alone; no `set.seed` appears in the test files and no method was executed, so G5.5 is treated as not applicable rather than verified.
- The online help page (quantitativeproteomics.org/normalyzerde/help) and the rendered pkgdown / Bioconductor vignette PDF were not inspected, as they are outside the repository at the pinned commit and only the given repositories may be cloned.
