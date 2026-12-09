---
title: "normalyzerde — Normalisation: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "NRM-STD-DOC"
      verdict: "✗"
      reason: "Some methods have references or stated assumptions, but coverage varies by method. See 1."
    - criterion: "NRM-UNB-LABELS"
      verdict: "✗"
      reason: "The fits pool samples, but the recommended selection workflow uses condition-based diagnostics without explaining the implications for subsequent tests. See 2."
    - criterion: "NRM-PRV-RAW"
      verdict: "✓"
      reason: "The results retain preprocessed unnormalised intensities and the file workflow exports them alongside normalised matrices. See 3."
    - criterion: "NRM-STD-TEST"
      verdict: "✗"
      reason: "Fixed expected results cover the standalone methods and selected windowed methods, with gaps for the packaged windowed median, mean and VSN variants. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "found"
      implementation: "normalyzer(), normMethods(), and exported method functions"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L132"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L329-L339"
    - label: "median or mean centring"
      status: "found"
      implementation: "medianNormalization(), meanNormalization(), normMethods()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L88-L141"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L76-L87"
    - label: "quantile normalisation"
      status: "found"
      implementation: "performQuantileNormalization(), normMethods()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L177-L189"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L163-L176"
    - label: "variance-stabilising normalisation"
      status: "found"
      implementation: "performVSNNormalization(), normMethods()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L156-L161"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L143-L155"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "found"
      implementation: "performSMADNormalization() (standalone)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L202-L219"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L191-L201"
  new_features:
    - label: "total-intensity scaling"
      implementation: "globalIntensityNormalization(), normMethods()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L56-L74"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L44-L55"
    - label: "cyclic LOESS normalisation"
      implementation: "performCyclicLoessNormalization(), normMethods()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L234-L251"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L221-L233"
    - label: "robust linear regression normalisation"
      implementation: "performGlobalRLRNormalization(), normMethods()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L265-L297"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L253-L264"
    - label: "retention-time window normalisation with optional overlapping-window averaging"
      implementation: "getRTNormalizedMatrix(), getSmoothedRTNormalizedMatrix(), normalyzer(normalizeRetentionTime = TRUE)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L245-L276"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L138"
  defects:
    - summary: "The VSN help describes log2-transformed input, while the batch workflow supplies unlogged input and skips VSN when input is already logged."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L102-L123"
    - summary: "The SMAD description ends after division by MAD, but the implementation then adds the mean of the sample log2 medians."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L202-L219"
    - summary: "The mean and median method descriptions refer to intensity sums, but their implementations use column means or medians directly."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L88-L141"
    - summary: "The documented forceAll option is passed into the dispatcher, whose VSN and retention-time checks never consult it."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L144"
    - summary: "The normalizations slot is documented as a SummarizedExperiment, but the class and dispatcher store a list."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L8-L20"
  not_run:
    - "Package installation, builds, examples, and tests were not run under the skill’s source-only protocol. Numerical agreement with the stored expectations and runtime output were therefore not verified."
    - "External dependency internals, cited publications, and the hosted service were outside the pinned-repository review. Randomness internal to delegated methods was not checked."
    - "The exact Codex harness version, model variant, and an accountable human name were not supplied. The report uses the available harness and model family labels."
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

qpda-review, from local plugin.

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/NormalyzerDE` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 80 'id: normalisation' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.5' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '60,69p;110,120p;484,507p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/NormalyzerDE rev-parse HEAD` (exit 0)
  - `rg --files src/NormalyzerDE` (exit 0)
  - `nl -ba src/NormalyzerDE/R/normMethods.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/higherOrderNormMethods.R` (exit 0)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_normMethods.R` (exit 0)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_higherOrderNormMethods.R` (exit 0)
  - `rg -n -i 'normaliz|set.seed|\brunif\b|\brnorm\b' src/NormalyzerDE/vignettes/vignette.Rmd src/NormalyzerDE/README.md src/NormalyzerDE/tests src/NormalyzerDE/R/NormalyzerDE.R src/NormalyzerDE/NAMESPACE` (exit 0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerResults.R` (exit 0)
  - `rg -n -i 'group|raw|writeNormalizedDatasets' src/NormalyzerDE/R/NormalyzerDataset.R src/NormalyzerDE/R/outputUtils.R src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `rg -n -A 34 'getReplicateSortedData <-|getLowCountSampleFiltered <-' src/NormalyzerDE/R` (exit 0)
  - `sed -n '190,265p' src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `sed -n '145,201p' src/NormalyzerDE/R/NormalyzerDE.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/outputUtils.R` (exit 0)
  - `rg -n -i 'reference|assum|valikangas|bolstad|huber|callister|set.seed' src/NormalyzerDE/R src/NormalyzerDE/man src/NormalyzerDE/vignettes src/NormalyzerDE/README.md` (exit 0)
  - `sed -n '85,144p' src/NormalyzerDE/R/NormalyzerResults.R` (exit 0)
  - `nl -ba src/NormalyzerDE/README.md` (exit 0)
  - `rg -n 'replicate|group|ANOVA' src/NormalyzerDE/R/analyzeResults.R src/NormalyzerDE/vignettes/vignette.Rmd` (exit 0)
  - `nl -ba src/NormalyzerDE/R/inputVerification.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerDE.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerDataset.R` (exit 0)
  - `nl -ba src/NormalyzerDE/vignettes/vignette.Rmd` (exit 0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerEvaluationResults.R` (exit 0)
  - `git -C src/NormalyzerDE status --short` (exit 0)
  - `rg -n -A 14 'Normalisation' .agents/skills/qpda-review/references/features.md` (exit 0)
  - `rg -n 'sampleName|forceAll|SMAD|filterrawdata' src/NormalyzerDE/man/normalyzer.Rd src/NormalyzerDE/man/normMethods.Rd src/NormalyzerDE/man/NormalyzerDataset.Rd src/NormalyzerDE/NEWS` (exit 0)
  - `cat report.md` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE generates multiple normalised matrices, can fit normalisation within retention-time windows, and supplies diagnostics to help users choose a matrix for differential expression. The workflow preserves preprocessed unnormalised values. Method documentation and correctness-test coverage are incomplete, and the selection guidance omits the implications of using group-based diagnostics before inference.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Some methods have references or stated assumptions, but coverage varies by method. See 1. |
| NRM-UNB-LABELS | ✗ | The fits pool samples, but the recommended selection workflow uses condition-based diagnostics without explaining the implications for subsequent tests. See 2. |
| NRM-PRV-RAW | ✓ | The results retain preprocessed unnormalised intensities and the file workflow exports them alongside normalised matrices. See 3. |
| NRM-STD-TEST | ✗ | Fixed expected results cover the standalone methods and selected windowed methods, with gaps for the packaged windowed median, mean and VSN variants. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [normalyzer(), normMethods(), and exported method functions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L132), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L329-L339) |
| median or mean centring | found | [medianNormalization(), meanNormalization(), normMethods()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L88-L141), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L76-L87), [mean documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L110-L121) and [RT variants](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L144-L164). Dividing by each sample’s raw-scale median or mean becomes a sample-specific additive shift after log2 transformation. |
| quantile normalisation | found | [performQuantileNormalization(), normMethods()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L177-L189), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L163-L176) |
| variance-stabilising normalisation | found | [performVSNNormalization(), normMethods()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L156-L161), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L143-L155) |
| robust scaling (e.g. z-score with robust estimators) | found | [performSMADNormalization() (standalone)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L202-L219), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L191-L201) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| total-intensity scaling | [globalIntensityNormalization(), normMethods()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L56-L74), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L44-L55) |
| cyclic LOESS normalisation | [performCyclicLoessNormalization(), normMethods()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L234-L251), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L221-L233) |
| robust linear regression normalisation | [performGlobalRLRNormalization(), normMethods()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L265-L297), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L253-L264) |
| retention-time window normalisation with optional overlapping-window averaging | [getRTNormalizedMatrix(), getSmoothedRTNormalizedMatrix(), normalyzer(normalizeRetentionTime = TRUE)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L245-L276), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L132-L138), [single-window-pass implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L65-L121) |

# Details

## 1. NRM-STD-DOC: Primary references and assumptions

The README cites the NormalyzerDE paper, the original VSN paper by Huber et al., and literature relevant to retention-time correction. Quantile help states that samples should originate from an identical distribution and points to the preprocessCore implementation. Other methods have thinner guidance. For example, the total-intensity help describes the computation without stating when comparable total signal is a reasonable assumption or giving a primary method reference. The cyclic LOESS and robust regression help identify dependency functions while leaving their applicability assumptions unstated. The documentation therefore covers some methods under G1.0 and G1.3, with gaps across the available methods.

- [Package paper](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L27-L32)
- [README bibliography](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L72-L90)
- [Quantile and VSN documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L143-L176)
- [Total-intensity documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L44-L55)
- [Cyclic LOESS and robust regression documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L221-L264)
- [Retention-time window documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/higherOrderNormMethods.R#L1-L16)

## 2. NRM-UNB-LABELS: Group labels and method selection

Input verification reads condition labels, uses them to sort samples and check replication, then constructs a dataset whose intensity columns follow the selected sample names. The normalisation dispatcher passes intensities and, for the windowed methods, feature retention times. Its transformation calls do not take condition labels or estimate separate factors within conditions.

The evaluation stage uses condition labels for metrics including within-group variability and ANOVA. The vignette describes those labels as inputs to group-based evaluation and asks users to choose the best-performing matrix before testing with the same design. The reviewed guidance does not explain how choosing on those diagnostics can affect interpretation of the subsequent differential-expression tests.

- [Input verification and group handling](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L194-L249)
- [Group-based column sorting](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L30-L45)
- [Input matrix construction](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L61-L72)
- [Global and retention-time dispatch](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L187)
- [Condition-based evaluation calculations](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerEvaluationResults.R#L53-L89)
- [Design labels in the vignette](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L53-L56)
- [Recommended method selection before testing](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L282-L289)

## 3. NRM-PRV-RAW: Retention of unnormalised values

The stepwise workflow stores the input dataset in `NormalyzerResults` and then attaches the list of normalised matrices. The file workflow writes each method’s matrix and also writes `submitted_rawdata.txt` in the same job directory. The unnormalised export contains the preprocessed matrix used for fitting, after input cleanup and any row or sample exclusion.

- [Documented result contents](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L245-L251)
- [Results constructor](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L15-L34)
- [Results list assignment](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L198-L205)
- [Preprocessing and verification](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L179-L249)
- [Main workflow writes outputs](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L179-L181)
- [File names and normalised output](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L40)
- [Unnormalised export](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L77-L90)

## 4. NRM-STD-TEST: Known results and reproducibility

The standalone tests use bundled data and assert dimensions and fixed rounded column sums for each global method, including SMAD. The higher-order tests use fixed reference sums for both retention-time wrappers with total-intensity scaling and cyclic LOESS. They also assert exact expected results for window widening and for combining matrices. The packaged RT-median, RT-mean, and RT-VSN outputs lack their own known-result assertions, leaving part of G5.4 unmet.

The reviewed normalisation tests use fixed inputs and show no explicit random test-data generation or seed setting. Randomness inside the delegated implementations was outside the pinned-repository review, so applicability of G5.5 to their internals was unverified.

- [Bundled fixture and standalone assertions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L3-L227)
- [Windowed reference outputs](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L18-L154)
- [Window widening and merge tests](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_higherOrderNormMethods.R#L156-L335)
- [Packaged retention-time methods](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L142-L187)
- [Delegation to vsn](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L156-L161)

# Defects noticed

- The VSN help describes log2-transformed input, while the batch workflow supplies unlogged input and skips VSN when input is already logged. [Implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L102-L123), [Documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L143-L161).
- The SMAD description ends after division by MAD, but the implementation then adds the mean of the sample log2 medians. [Implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L202-L219), [Documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L191-L201).
- The mean and median method descriptions refer to intensity sums, but their implementations use column means or medians directly. [Implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L88-L141), [Documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L76-L87), [Documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L110-L121).
- The documented forceAll option is passed into the dispatcher, whose VSN and retention-time checks never consult it. [Implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L93-L144), [Documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L1-L5), [Documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/normMethods.R#L23-L39).
- The normalizations slot is documented as a SummarizedExperiment, but the class and dispatcher store a list. [Implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L8-L20), [Documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerResults.R#L198-L205).

# Not run

- Package installation, builds, examples, and tests were not run under the skill’s source-only protocol. Numerical agreement with the stored expectations and runtime output were therefore not verified.
- External dependency internals, cited publications, and the hosted service were outside the pinned-repository review. Randomness internal to delegated methods was not checked.
- The exact Codex harness version, model variant, and an accountable human name were not supplied. The report uses the available harness and model family labels.
