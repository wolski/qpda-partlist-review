---
title: "normalyzerde — Normalisation: AI-assisted part review"
author: "qpda unattended review run (no individual reviewer named in the prompt)"
date: "2026-12-09"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "Method pages describe the transformations (quantile states its assumption) but no method carries a primary reference; the README reference list is generic and not tied to methods. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "Normalisation consumes only the raw data matrix; group labels enter only the downstream differential-expression step. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "The raw data is kept in the results object and written to submitted_rawdata.txt alongside every normalised matrix. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✓"
      reason: "Every method has a test asserting fixed expected values on a fixed data set; no method has a random component, so no seed is needed. See 4."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: "normalyzer() runs the full method set via normMethods() and performNormalizations(); the user then passes one chosen normalised matrix to normalyzerDE() via dataPath"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L208"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L23-L25"
    - label: median or mean centring
      status: "found"
      implementation: "medianNormalization() and meanNormalization() (ratio scaling to a common median/mean, returned as log2 values, i.e. centring in log space)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L76-L141"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/medianNormalization.Rd#L1-L29"
    - label: quantile normalisation
      status: "found"
      implementation: "performQuantileNormalization(), delegating to preprocessCore::normalize.quantiles"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L163-L189"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performQuantileNormalization.Rd#L1-L26"
    - label: variance-stabilising normalisation
      status: "found"
      implementation: "performVSNNormalization(), delegating to vsn::justvsn"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L143-L161"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performVSNNormalization.Rd#L1-L24"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "found"
      implementation: "performSMADNormalization(): per-sample robust z-score (subtract column median, divide by column MAD); exported, documented and tested, but excluded from the default performNormalizations pipeline (commented out)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L191-L219"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performSMADNormalization.Rd#L1-L27"
  new_features:
    - label: "retention-time-segmented normalisation"
      implementation: "getRTNormalizedMatrix() and getSmoothedRTNormalizedMatrix(); run in the pipeline as RT-median, RT-mean, RT-Loess and RT-VSN"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L224"
    - label: "global intensity (total-sum) normalisation"
      implementation: "globalIntensityNormalization()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L44-L74"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/globalIntensityNormalization.Rd#L1-L29"
    - label: "cyclic loess normalisation"
      implementation: "performCyclicLoessNormalization(), delegating to limma::normalizeCyclicLoess"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L221-L251"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performCyclicLoessNormalization.Rd#L1-L25"
    - label: "global robust-linear-regression normalisation"
      implementation: "performGlobalRLRNormalization(), using MASS::rlm against the row medians"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L253-L297"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performGlobalRLRNormalization.Rd#L1-L24"
  defects:
    - summary: "The class documentation describes the normalizations slot as a SummarizedExperiment object, but the class defines it as a list of matrices"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L8-L19"
    - summary: "The roxygen docs for normalyzer() describe dataPath as an output directory, while the code uses it as the input data file path"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L24-L25"
  not_run:
    - "The tool and its tests were not installed or executed (read-only review rule), so the hardcoded expected values in the test files were not verified against current code output."
    - "Only the R package was reviewed; the online server at quantitativeproteomics.org mentioned in the README was not inspected and no component for it was provided."
    - "Parts other than normalisation (input parsing, normalisation-evaluation measures, differential-expression statistics) were not audited beyond what the normalisation criteria require."
    - "Bioconductor web documentation outside the repository was not checked; only in-repository documentation counts as evidence."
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

qpda-review, local plugin at <repository>/skills/qpda-review (commit not recorded in the skill directory).

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (`git rev-parse HEAD` returned the same SHA).
- Commands run (all exit status 0): `git init -q src/NormalyzerDE`, `git -C src/NormalyzerDE fetch -q --depth 1 <repository> <sha>`, `git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD`, `git -C src/NormalyzerDE rev-parse HEAD`, `git log --oneline -3`, `ls`, `grep -rn/-n`, `nl -ba`, `sed -n`, `wc -l`, `cat NAMESPACE`, `env | grep PI_`, `grep -m1 '"version"' .../pi-coding-agent/package.json`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE's normalisation part runs a set of normalisation methods over the raw data (`normMethods()` → `performNormalizations()`), lets the user evaluate and pick one, and keeps the raw data alongside every normalised matrix. The methods are group-blind, the raw data is preserved, and every method has a test against fixed expected values; the main gap is documentation: no individual method is documented with a primary reference. Two roxygen documentation/code contradictions were noticed but do not change the verdicts.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Method pages describe the transformations but cite no primary references; the README list is not tied to methods. See 1. |
| NRM-UNB-LABELS | ✓ | Normalisation consumes only the raw data matrix; group labels enter only the downstream DE step. See 2. |
| NRM-PRV-RAW | ✓ | Raw data is kept in the results object and written as `submitted_rawdata.txt` next to each normalised matrix. See 3. |
| NRM-STD-TEST | ✓ | Every method has a test asserting fixed expected values; no method has a random component. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`normalyzer()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L167) runs the full set via [`normMethods()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L23-L42) and the [`performNormalizations` method](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L208); the chosen matrix is passed to [`normalyzerDE()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L23-L25) |
| median or mean centring | found | [`medianNormalization()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L76-L108), [`meanNormalization()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L110-L141), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/medianNormalization.Rd#L1-L29) |
| quantile normalisation | found | [`performQuantileNormalization()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L163-L189), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performQuantileNormalization.Rd#L1-L26) |
| variance-stabilising normalisation | found | [`performVSNNormalization()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L143-L161), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performVSNNormalization.Rd#L1-L24) |
| robust scaling (e.g. z-score with robust estimators) | found | [`performSMADNormalization()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L191-L219) — exported, documented and tested, but commented out of the default pipeline at [NormalyzerResults.R L130](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L130); [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performSMADNormalization.Rd#L1-L27) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| retention-time-segmented normalisation | [`getRTNormalizedMatrix()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122), [`getSmoothedRTNormalizedMatrix()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L245-L277), run as RT-median/RT-mean/RT-Loess/RT-VSN in [NormalyzerResults.R L144-L192](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L144-L192) |
| global intensity (total-sum) normalisation | [`globalIntensityNormalization()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L44-L74) |
| cyclic loess normalisation | [`performCyclicLoessNormalization()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L221-L251) |
| global robust-linear-regression normalisation | [`performGlobalRLRNormalization()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L253-L297) |

# Details

## 1. NRM-STD-DOC: method documentation lacks primary references

Each normalisation method has its own man page (generated from roxygen) that describes the transformation: e.g. quantile normalisation states its assumption that "the data in different samples should originate from an identical distribution" ([man/performQuantileNormalization.Rd L18-L22](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performQuantileNormalization.Rd#L18-L22)), and VSN is described by its goal of keeping variance constant over the intensity spectrum ([man/performVSNNormalization.Rd L16-L20](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/performVSNNormalization.Rd#L16-L20)). The wrapper methods name the underlying functions (preprocessCore, limma, MASS, vsn) in their roxygen comments ([R/normMethods.R L143-L144, L221-L225, L253-L256](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L143-L144)).

However, no method is documented with a primary reference: a `grep` for `references` across all `man/*.Rd` files returns no `\references` section in any man page, and the vignette cites no per-method literature. The README carries a generic reference list ([README.md L72-L90](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L72-L90)) containing plausible primary references (Bolstad for preprocessCore L74, Huber et al. for VSN L78-L80, Ritchie et al. for limma L86, Lyutvinskiy et al. L84), but the list is not linked to individual methods, and assumptions are stated only for quantile normalisation. The retention-time segmented normalisation is described as "newly implemented ... inspired by previously outlined approaches" ([README.md L25](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25)) without a primary reference. Against G1.0 (primary reference per method) and G1.3 (clarified assumptions), this is a ✗: the assumptions half is partially met (mechanics described, one explicit assumption), the reference half is not.

## 2. NRM-UNB-LABELS: group labels do not enter normalisation

The pipeline entry point [`normalyzer()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L167) accepts a design matrix with group labels, but the normalisation step itself never uses them. [`normMethods()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L23-L42) passes the `NormalyzerDataset` object to the [`performNormalizations` method](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L208), whose body only ever calls `filterrawdata(nds)` (the raw value matrix; [L103-L132](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L103-L132), [L144-L192](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L144-L192)) and `retentionTimes(nds)`. Every individual method takes only `rawMatrix` (plus `noLogTransform` or `retentionTimes`), e.g. [R/normMethods.R L56, L88, L122, L156, L177, L202, L234, L265](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L56) and [`getRTNormalizedMatrix()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L38). Group labels enter only the separate differential-expression entry point [`normalyzerDE()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268) via `condCol`/`calculateContrasts`, which is outside this part. Verdict ✓.

## 3. NRM-PRV-RAW: unnormalised values are kept

The [`NormalyzerResults` class](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L15-L19) holds an `nds` slot — the `NormalyzerDataset` instance "representing the raw data which has been processed" ([man/NormalyzerResults.Rd L17-L29](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/NormalyzerResults.Rd#L17-L29)) — alongside the list of normalised matrices. At write-out, [`writeNormalizedDatasets()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L91) writes each normalised matrix as `<Method>-normalized.txt` and additionally writes the unprocessed matrix as `submitted_rawdata.txt` ([outputUtils.R L81-L90](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L81-L90); the default file name is documented in [man/writeNormalizedDatasets.Rd L13-L14](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/writeNormalizedDatasets.Rd#L13-L14)). This is called by `normalyzer()` at [R/NormalyzerDE.R L180](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L180) and demonstrated in the vignette's stepwise section ([vignette.Rmd L261-L268](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L261-L268)). Verdict ✓.

## 4. NRM-STD-TEST: correctness tests exist for every method; no random components

[tests/testthat/test_normMethods.R](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L13-L254) contains a `test_that` block for every exported method (global intensity, median, mean, VSN, quantile, SMAD, cyclic loess, global RLR, no-normalisation), each asserting the output dimensions and a vector of hardcoded expected column sums computed on a fixed subset of the package's example data ([L3-L11](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L3-L11)). [tests/testthat/test_higherOrderNormMethods.R](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L18-L155) tests the retention-time functions the same way, and the window-widening and matrix-merging helpers are tested against hand-computed expected values on synthetic inputs ([L156-L336](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L156-L336)).

No normalisation method has a random component: `grep` for `set.seed`, `runif`, `rnorm` and `sample(` in `R/normMethods.R`, `R/higherOrderNormMethods.R` and `R/NormalyzerResults.R` returns nothing, so the fixed-seed requirement (G5.5) is moot. Two caveats are noted without changing the verdict: the hardcoded expected values are stored outputs of the implementation itself rather than an independent reference implementation (G5.4b is not exercised for the wrapper methods that delegate to preprocessCore/limma/vsn/MASS), and the assertions cover dimensions and column sums rather than full-matrix values.

# Defects noticed

- The roxygen/class documentation of `NormalyzerResults` describes the `normalizations` slot as a "SummarizedExperiment object containing calculated normalization results" ([R/NormalyzerResults.R L8-L9](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L8-L9), rendered in [man/NormalyzerResults.Rd L26-L27](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/NormalyzerResults.Rd#L26-L27)), but the class defines the slot as `"list"` ([L15-L19](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L15-L19)) and `performNormalizations` assigns a named list of matrices ([L103-L202](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L103-L202)).
- The roxygen docs of `normalyzer()` state `@param dataPath Specify an output directory for generated files. Defaults to current working directory.` ([R/NormalyzerDE.R L24-L25](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L24-L25)), while the code uses `dataPath` as the path to the input data file ([L126-L127](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L126-L127)) and `outputDir` as the output directory ([L28, L149](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L149)).
- No text in the repositories was found that attempts to instruct the reviewer or an AI agent.

# Not run

- The tool and its tests were not installed or executed (read-only review rule), so the hardcoded expected values in the test files were not verified against current code output.
- Only the R package was reviewed; the online server at quantitativeproteomics.org mentioned in the README was not inspected and no component for it was provided.
- Parts other than normalisation (input parsing, normalisation-evaluation measures, differential-expression statistics) were not audited beyond what the normalisation criteria require.
- Bioconductor web documentation outside the repository was not checked; only in-repository documentation counts as evidence.