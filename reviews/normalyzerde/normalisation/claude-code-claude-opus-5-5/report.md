---
title: "normalyzerde — Normalisation: AI-assisted part review"
author: "witold (AI-assisted, claude-code (version not recorded) / claude-opus-5-5)"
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
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "The package cites its own paper and the README lists some references, but most methods have no linked primary reference and only quantile and VSN state an assumption. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✗"
      reason: "No normalisation transform uses group labels, but the documented workflow has the user choose the method from group-based measures (within-group CV/MAD/variance, ANOVA p-values), and the consequence for the later test is not documented. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "The results object keeps the raw dataset and an unnormalised log2 matrix, and submitted_rawdata.txt is written next to every normalised matrix. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✓"
      reason: "Each method has a test on fixed example data against stored expected column sums. The methods are deterministic, so no seed is needed. See 4."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: "normalyzer() (runs all methods via normMethods()/performNormalizations() and writes an evaluation report; the user then picks a matrix for normalyzerDE())"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L98-L204"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L68-L90"
    - label: median or mean centring
      status: "found"
      implementation: "medianNormalization(), meanNormalization() (both run by normalyzer()/normMethods())"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L88-L141"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L76-L121"
    - label: quantile normalisation
      status: "found"
      implementation: "performQuantileNormalization() (run by normalyzer()/normMethods())"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L177-L189"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L163-L176"
    - label: variance-stabilising normalisation
      status: "found"
      implementation: "performVSNNormalization() (run by normalyzer()/normMethods() unless the run is tiny or noLogTransform is set)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L156-L161"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L143-L155"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "found"
      implementation: "performSMADNormalization() (exported function; its call in the normMethods()/normalyzer() pipeline is commented out)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L202-L219"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L191-L201"
  new_features:
    - label: "total-intensity (global sum) scaling"
      implementation: "globalIntensityNormalization() (run by normalyzer()/normMethods())"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L56-L74"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L44-L55"
    - label: "cyclic loess normalisation"
      implementation: "performCyclicLoessNormalization() (run by normalyzer()/normMethods())"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L234-L251"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L221-L233"
    - label: "robust linear regression against a reference (row-median) profile"
      implementation: "performGlobalRLRNormalization() (run by normalyzer()/normMethods())"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L265-L297"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L253-L264"
    - label: "retention-time-segmented normalisation (optionally with overlapping, merged windows)"
      implementation: "getRTNormalizedMatrix(), getSmoothedRTNormalizedMatrix(); normalyzer(normalizeRetentionTime=TRUE) produces RT-median, RT-mean, RT-Loess and RT-VSN"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L138"
  defects:
    - summary: "The forceAll/forceAllMethods option is documented to run all normalisations regardless of size limits, but performNormalizations never reads forceAll (VSN is still skipped for tiny runs)."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L94-L116"
    - summary: "performSMADNormalization is documented as 'subtracts the median and divides by MAD', but the code also adds the mean of the sample log2 medians."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L211-L218"
    - summary: "medianNormalization is documented as multiplying by the 'mean of median of sum of intensities', but the code multiplies by the mean of the column medians."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L76-L99"
  not_run:
    - "The package's tests were read but not run, as the skill requires, so the stored expected values were not reproduced."
    - "The wrapped implementations (vsn::justvsn, preprocessCore::normalize.quantiles, limma::normalizeCyclicLoess, MASS::rlm) are not in this repository and were not read. Their determinism and correctness are taken from the wrapper code only."
    - "The NormalyzerDE web server (quantitativeproteomics.org) and the rendered Bioconductor vignette/PDF reports were not examined. Only documentation in the repository at the pinned commit was used."
    - "The Claude Code harness version could not be read without running a command outside the allowed set."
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

qpda-review, from local plugin (`.qpda-plugin/skills/qpda-review`) at commit unknown.

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` (0)
  - `ls <skill>/references <skill>/references/standards` (0)
  - `grep -n "id: normalisation" -A 80 <skill>/references/partlist.yaml` (0)
  - `grep -n -E "..." <skill>/references/standards/general.md`; `sed -n 55,120p ...general.md`; `sed -n 480,510p ...general.md` (0)
  - `find src/NormalyzerDE -type f -not -path "*/.git/*"` (0)
  - `nl -ba src/NormalyzerDE/R/normMethods.R` (0)
  - `nl -ba src/NormalyzerDE/R/higherOrderNormMethods.R` (0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerResults.R` (0)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_normMethods.R` (0)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_higherOrderNormMethods.R` (0)
  - `grep -rn -i -E "set.seed|seed" src/NormalyzerDE/R src/NormalyzerDE/tests` (1, no matches)
  - `grep -n -i -E "normali|quantile|vsn|..." src/NormalyzerDE/vignettes/vignette.Rmd` (0)
  - `nl -ba src/NormalyzerDE/README.md` (0)
  - `grep -n -E "filterrawdata|..." src/NormalyzerDE/R/NormalyzerDataset.R` (0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerDE.R` (0)
  - `grep -n -E "sampleReplicateGroups|..." src/NormalyzerDE/R/analyzeResults.R` (0)
  - `nl -ba src/NormalyzerDE/R/outputUtils.R` (0)
  - `sed -n 1,130p src/NormalyzerDE/R/NormalyzerDataset.R | nl -ba` (0)
  - `sed -n 1,30p src/NormalyzerDE/R/analyzeResults.R | nl -ba` (0)
  - `sed -n 64,96p src/NormalyzerDE/vignettes/vignette.Rmd | cat -n`; `sed -n 240,270p ... | cat -n`; `sed -n 130,140p ...` (0)
  - `grep -n -E "export\(..." src/NormalyzerDE/NAMESPACE` (0)
  - `grep -rn -i -E "assum|reference|doi|..." src/NormalyzerDE/R/normMethods.R src/NormalyzerDE/vignettes/vignette.Rmd src/NormalyzerDE/inst/CITATION` (0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerEvaluationResults.R` (0)
- Nothing of the tool was installed or executed. Tests were read, not run. All evidence comes from reading the source.
- No files in the cloned repositories were modified.

# Headline

Normalisation is NormalyzerDE's core purpose. `normalyzer()` runs a fixed set of methods (log2 only, VSN, global intensity, median, mean, quantile, cyclic loess, robust linear regression, and optionally retention-time-segmented variants) and writes each matrix plus an evaluation report. The user reads the report to pick a matrix for the statistics step. Raw data are kept and every method has a regression test on fixed data. Per-method references and assumptions are mostly missing. The method choice is guided by group-based measures, and the tool does not document what that choice means for the later test.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | The package cites its own paper and the README lists some references, but most methods have no linked primary reference and only quantile and VSN state an assumption. See 1. |
| NRM-UNB-LABELS | ✗ | No transform uses group labels, but the method choice is guided by group-based measures and the consequence for the test is not documented. See 2. |
| NRM-PRV-RAW | ✓ | The raw dataset and an unnormalised log2 matrix are kept, and submitted_rawdata.txt is written next to the normalised outputs. See 3. |
| NRM-STD-TEST | ✓ | Each method is tested on fixed data against stored expected values. The methods are deterministic. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [normalyzer() → performNormalizations](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L98-L204), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L68-L90) |
| median or mean centring | found | [medianNormalization(), meanNormalization()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L88-L141), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L76-L121) |
| quantile normalisation | found | [performQuantileNormalization()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L177-L189), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L163-L176) |
| variance-stabilising normalisation | found | [performVSNNormalization()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L156-L161), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L143-L155) |
| robust scaling (e.g. z-score with robust estimators) | found | [performSMADNormalization()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L202-L219) (exported, but commented out of the pipeline at [NormalyzerResults.R#L130](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L130)), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L191-L201) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| total-intensity (global sum) scaling | [globalIntensityNormalization()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L56-L74) |
| cyclic loess normalisation | [performCyclicLoessNormalization()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L234-L251) |
| robust linear regression against a reference (row-median) profile | [performGlobalRLRNormalization()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L265-L297) |
| retention-time-segmented normalisation (optionally with overlapping, merged windows) | [getRTNormalizedMatrix()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L33-L122), [getSmoothedRTNormalizedMatrix()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L245-L277) |

# Details

## 1. NRM-STD-DOC: references and assumptions per method

G1.0 asks for a primary reference and G1.3 for clearly defined terminology. At the package level, the README cites the NormalyzerDE paper and has a numbered reference list that includes preprocessCore (Bolstad), VSN (Huber et al. 2002), limma (Ritchie et al. 2015) and Lyutvinskiy et al. 2013, which is relevant to RT-based correction. That list is not tied to individual methods. The method docstrings in `normMethods.R` describe each computation. Only quantile normalisation states its assumption ("samples should originate from an identical distribution"), and VSN describes its aim (near-constant variance). Global intensity, median, mean and RLR give the formula or the underlying function but no reference and no assumption, such as most features being unchanged between samples. Cyclic loess only points to limma's function. Robust linear regression and global-intensity scaling have no primary reference anywhere in the repository. The vignette says nothing about method assumptions. The package-level reference meets G1.0, but the per-method part of the criterion is not met.

- [README citation and reference list](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L27-L90)
- [Method docstrings (GI, median, mean, VSN, quantile, SMAD, cyclic loess, RLR)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L44-L264)
- [Quantile assumption stated](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L163-L168)

## 2. NRM-UNB-LABELS: group labels and the choice of method

Each normalisation function takes only the intensity matrix and, for RT methods, the retention times. `performNormalizations` passes `filterrawdata(nds)`, which holds the sample columns only, so no group labels enter the transforms. The documented workflow, however, is to run `normalyzer()`, read the evaluation report, and then pick "which normalization approach seems to work best" for `normalyzerDE()`. The report is computed by `NormalyzerEvaluationResults` from `sampleReplicateGroups`: within-group CV, MAD and variance, within-group correlations, and ANOVA p-values between the condition groups for each method. The method choice is therefore informed by group labels before the test. Neither the vignette nor the function documentation says how this data-driven selection affects the later test, for example by favouring methods that shrink within-group variance. The transforms meet the criterion, but the label-informed selection has no documented consequence.

- [Transforms receive only filterrawdata](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L98-L132)
- [Evaluation measures computed from replicate groups, including ANOVA between conditions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerEvaluationResults.R#L56-L119)
- [Vignette: choose the best-looking method from the report, then run statistics](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L68-L90)
- [Group labels turned into sampleReplicateGroups](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L61-L99)

## 3. NRM-PRV-RAW: raw values kept

`NormalyzerResults` holds the `NormalyzerDataset` (`nds`) with `rawData` and `filterrawdata`. The list of normalisations always includes a `log2` entry, the unnormalised log2 matrix, or the input as given when `noLogTransform` is set. `writeNormalizedDatasets` writes one `<method>-normalized.txt` per method, including `log2-normalized.txt`, plus `submitted_rawdata.txt` with the annotation columns and the raw matrix. The vignette says the results object holds "a reference to its original dataset object" alongside the normalised matrices.

- [NormalyzerResults slots (nds, normalizations)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L1-L20)
- [log2 (unnormalised) matrix stored](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L102-L118)
- [Raw data written next to normalised matrices](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L36-L90)
- [Vignette, step 2](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L245-L251)

## 4. NRM-STD-TEST: correctness tests

`test_normMethods.R` runs every method (global intensity, median, mean, VSN, quantile, SMAD, cyclic loess, RLR, none) on a fixed subset of the packaged example data. Each test checks the output dimensions and the column sums against stored values rounded to 5 decimals. `test_higherOrderNormMethods.R` does the same for RT-segmented and smoothed RT normalisation, tests `getWidenedRTRange` against hand-derived windows, and tests `getCombinedMatrix` against small hand-computed matrices. This meets G5.4: expected results on fixed test data. None of the NormalyzerDE code involves randomness, and the search found no `set.seed`, so G5.5 does not apply. Weaknesses that do not change the verdict: the expected values are column sums rather than full matrices; where they came from is not documented, and they look like snapshots of the tool's own output; there is no comparison against an independent implementation (G5.4b).

- [Method tests on fixed data with stored column sums](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L1-L227)
- [RT-normalisation and window tests](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L18-L249)
- [Hand-computed merge tests](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L251-L335)

# Defects noticed

- `forceAll` (`normalyzer(forceAllMethods=)`, `normMethods(forceAll=)`) is documented to run all normalisations even outside the recommended data size, but the `performNormalizations` method body never reads `forceAll`, and VSN is still skipped for tiny runs: [NormalyzerResults.R#L94-L116](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L94-L116), [NormalyzerDE.R#L29-L30](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L29-L30).
- `performSMADNormalization` is documented as subtracting the median and dividing by the MAD, but it also adds `mean(sampleLog2Median)` to the result: [normMethods.R#L211-L218](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L211-L218).
- `medianNormalization` is documented as multiplying by "the mean of median of sum of intensities", but the code multiplies by the mean of the per-sample medians: [normMethods.R#L76-L99](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L76-L99).
- No instructions addressed to reviewers or AI agents were found in the repository text that was read.

# Not run

- The package's tests were read but not run, as the skill requires, so the stored expected values were not reproduced.
- The wrapped implementations (vsn::justvsn, preprocessCore::normalize.quantiles, limma::normalizeCyclicLoess, MASS::rlm) are not in this repository and were not read. Their determinism and correctness are taken from the wrapper code only.
- The NormalyzerDE web server and the rendered Bioconductor vignette/PDF reports were not examined. Only documentation in the repository at the pinned commit was used.
- The Claude Code harness version could not be read without running a command outside the allowed set.
