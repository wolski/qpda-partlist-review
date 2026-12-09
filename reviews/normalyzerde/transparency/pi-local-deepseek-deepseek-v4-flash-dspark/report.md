---
title: "normalyzerde — Transparency: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: transparency
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "The output records neither per-value filtering history nor any imputed marking; no imputation exists at all. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✗"
      reason: "The report records project name, package version and date, but not the parameters of each processing step. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "No code in the repository reproduces the results claimed in the tool's publication. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: "not found"
    - label: automated per-step visual QC
      status: "found"
      implementation: "generatePlots (normalization evaluation) and generateStatsReport (differential expression)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L107-L173, https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L135-L150"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L270-L276, https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L307-L317"
    - label: analysis report (HTML or PDF)
      status: "found"
      implementation: "generatePlots -> setupPlotting opens a PDF device; generateStatsReport -> setupPlotting opens a PDF device; writeReportAsPngs switches to PNG output"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L194-L217, https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L183-L186, https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L313-L316"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L18-L20"
  new_features: []
  defects:
    - summary: "NormalyzerStatistics documents and defines accessors for 'filteredDataMat' and 'filteringContrast' slots that are absent from the actual class definition, so filtering provenance is not available."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L8-L37"
    - summary: "The NormalyzerDataset 'filterrawdata' slot is documented as a reduced matrix with low-abundance rows removed, but the constructor only selects the sample columns."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L13-L14"
  not_run:
    - "Nothing of NormalyzerDE was installed or executed; all evidence is source-traced from read files. Tests were read, not run."
    - "The online server (quantitativeproteomics.org / normalyzerde.serve.scilifelab.se) was not inspected, because the network is restricted to cloning the given repository; any transparency features it adds could not be checked."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: transparency
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (referenced at `<repository>/skills/qpda-review/SKILL.md`).

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d.
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` — exit 0; printed `172959e0bd190b656dd78f94e7cf3799df61f06d`.
  - Read-only inspection only (`ls`, `nl -ba`, `grep`, `find`, `cat`); nothing of the tool was installed or executed.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE offers a rich, automated QC and reporting layer for its two workflows: `generatePlots` produces a PDF report of performance-measure visualisations for the normalisation evaluation, and `generateStatsReport` produces a PDF report of p-value histograms and significance plots for the differential-expression step. What it does not offer is provenance: the output does not record per-value filtering or imputation history, and it does not record the parameters of each processing step. The repository also contains no code that reproduces the results claimed in the tool's 2018 publication.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | The output records neither per-value filtering history nor any imputed marking; no imputation exists at all. See 1. |
| TRN-PRV-STEP | ✗ | The report records project name, package version and date, but not the parameters of each processing step. See 2. |
| TRN-STD-REPRO | ✗ | No code in the repository reproduces the results claimed in the tool's publication. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | not found | |
| automated per-step visual QC | found | [generatePlots](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L107-L173), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L270-L276) |
| analysis report (HTML or PDF) | found | [generatePlots -> setupPlotting](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L194-L217), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L18-L20) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. TRN-PRV-VALUE: per-value history not recorded

NormalyzerDE never imputes values (a search for "imput" across the repository returns no matches), and the values it does filter are removed as whole rows or whole samples rather than per value, but none of these removals is recorded in any output object or file.

The value-level transformations happen in the input verification and statistics steps:

- `filterOnlyNARows` removes entire rows that contain only NA values, printing only a console message ([R/inputVerification.R#L256-L268](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L268)).
- `getLowCountSampleFiltered` removes low-abundance samples (whole columns) and only warns about which samples were dropped ([R/inputVerification.R#L488-L535](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L535)).
- `filterLowRep` removes rows with too few non-NA replicates per condition ([R/utils.R#L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)).
- In the DE step, `calculateContrasts` computes a `naFilterContrast` to decide which rows were retained, but it is used only to place NA results and is never stored in the object or written to the output ([R/NormalyzerStatistics.R#L233-L250](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L233-L250)).

The output writers emit plain matrices with no provenance flags:

- `writeNormalizedDatasets` writes each normalized matrix plus a `submitted_rawdata.txt` of the `filterrawdata` slot, with no observed/filtered/imputed marking ([R/outputUtils.R#L77-L90](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L77-L90)).
- `generateAnnotatedMatrix` outputs annotation columns, p-values, FDR, log2 fold-change, average expression and the original data matrix, again with no per-value history ([R/calculateStatistics.R#L79-L110](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L79-L110)).

The design does not record each value's history (observed, filtered, imputed), so the criterion is not met.

## 2. TRN-PRV-STEP: processing steps and parameters not recorded

The report front page records the project name, the NormalyzerDE package version, the report creation date and the citation ([R/generatePlots.R#L250-L292](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L250-L292)), and the normalisation method names appear as output file names and plot titles. But the run parameters are not written to any file: `normalyzer` accepts parameters such as `sampleAbundThres`, `normalizeRetentionTime`, `forceAllMethods`, `zeroToNA` and `noLogTransform` ([R/NormalyzerDE.R#L92-L108](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L92-L108)) and `normalyzerDE` accepts `leastRepCount`, `type`, `sigThres`, `sigThresType`, `log2FoldThres` and `batchCol` ([R/NormalyzerDE.R#L270-L272](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L270-L272)), but these are only echoed in console messages; no parameter file or metadata is written with the results. The processing steps are therefore only partially recorded, so the criterion is not met.

## 3. TRN-STD-REPRO: publication reproduction code absent

NormalyzerDE is published (Journal of Proteome Research 2018) and makes a performance claim in its README — "The emprical-based based statistics has been shown to increase sensitivity over ANOVA when detecting differentially expressed features" ([README.md#L25](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25)). Under G1.5 the software should include all code necessary to reproduce the results that form the basis of such performance claims. A full search of the repository found no such reproduction code: the only scripts outside `R/` are the test files under `tests/testthat/`, and the vignette is a usage walkthrough rather than a reproduction of the publication's results. The example output files under `inst/extdata/stat_runs/` are pre-generated artifacts, not reproduction code. The criterion is therefore not met.

# Defects noticed

- `NormalyzerStatistics` documents `filteredDataMat` and `filteringContrast` slots ([R/NormalyzerStatistics.R#L8-L13](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L8-L13)) and defines accessors for them ([R/NormalyzerStatistics.R#L117-L119](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L117-L119), [R/NormalyzerStatistics.R#L132-L134](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L132-L134)), but the class definition does not include those slots ([R/NormalyzerStatistics.R#L22-L37](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L37)). This means the filtering provenance the documentation promises is not available.
- The `NormalyzerDataset` `filterrawdata` slot is documented as a "Reduced raw data matrix where low abundance rows are removed" ([R/NormalyzerDataset.R#L13-L14](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L13-L14)), but the constructor merely selects the sample columns from the raw data ([R/NormalyzerDataset.R#L71](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L71)); the low-abundance filtering happens earlier in `getVerifiedNormalyzerObject`.

# Not run

- Nothing of NormalyzerDE was installed or executed; all evidence is source-traced from read files. Tests were read, not run.
- The online server (quantitativeproteomics.org / normalyzerde.serve.scilifelab.se) was not inspected, because the network is restricted to cloning the given repository; any transparency features it adds could not be checked.
