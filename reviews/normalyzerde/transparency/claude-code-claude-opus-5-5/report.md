---
title: "normalyzerde — Transparency: AI-assisted part review"
author: "not stated in the prompt (AI-assisted, claude-code unknown version / claude-opus-5-5)"
date: 2026-12-08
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
  harness: claude-code (version not available to the session)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "The tool filters (all-NA rows, low-value samples, per-contrast replicate filter) and converts zeros to NA, but no output records per value or per feature which values were filtered or converted; filtered features only show NA statistics. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✗"
      reason: "Reports record job name, package version, date and DE significance thresholds, but processing parameters (sampleAbundThres, zeroToNA, noLogTransform, RT window settings, test type, batchCol, leastRepCount, logTrans) are not written with any output. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "The README cites the 2018 J. Proteome Res. paper and its sensitivity claim, but the repository holds no code or data to reproduce the paper's benchmark results. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: "not found"
    - label: automated per-step visual QC
      status: "found"
      implementation: "normalyzer() calls generatePlots() for the normalization step (also exported); normalyzerDE() calls generateStatsReport() for the differential expression step (also exported)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L107-L173"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L1-L92"
    - label: analysis report (HTML or PDF)
      status: "found"
      implementation: "normalyzer() writes Norm-report-<job>.pdf; normalyzerDE() writes Norm-stats-report-<job>.pdf (writeReportAsPngs=TRUE for PNG pages instead)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L194-L217"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L15-L20"
  new_features: []
  defects:
    - summary: "normalyzer() documents sampleAbundThres as 'by default set to 15', but the signature default is 5."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L34-L35"
    - summary: "normalyzer() documents dataPath as 'an output directory for generated files', while the code uses it as the input data file path."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L23-L25"
    - summary: "In PNG mode the p-value histogram page of the normalization report is written under the name 'sample_setup.png', the same suffix as the sample setup page."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L168-L170"
    - summary: "The vignette's citation section still reads 'Submitted article', while the README cites the published 2018 paper."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L37-L39"
  not_run:
    - "No report or output file was generated; the report and table contents were traced from source only, since running the tool is outside the review rules."
    - "The paper (J. Proteome Res. 2018, 10.1021/acs.jproteome.8b00523) and its supplementary material were not downloaded; whether code is deposited elsewhere (outside this repository) was not checked."
    - "The web server (quantitativeproteomics.org/normalyzerde) was not inspected; only the R package repository was in scope."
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

qpda-review, from local plugin (`.qpda-plugin/skills/qpda-review`), commit unknown.

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` (0)
  - `grep -n "transparency" -A 80 .../references/partlist.yaml` (0)
  - `cat .../references/report-template.md` (0)
  - `grep -n "G1.5" -A 6 .../references/standards/general.md` (0)
  - `find src/NormalyzerDE -type f -not -path "*/.git/*"` (0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerDE.R` (0)
  - `nl -ba src/NormalyzerDE/R/printMeta.R` (0)
  - `cat src/NormalyzerDE/README.md src/NormalyzerDE/inst/CITATION` (0)
  - `nl -ba src/NormalyzerDE/R/outputUtils.R` (0)
  - `grep -n "function(\|pdf(\|png(\|printPlots\|printMeta\|plotFrontPage\|Sys.time\|packageVersion\|sessionInfo\|grid.text" src/NormalyzerDE/R/generatePlots.R` (0)
  - `sed -n 1,300p src/NormalyzerDE/R/generatePlots.R | nl -ba | sed -n 1,300p` (0)
  - `nl -ba src/NormalyzerDE/R/generatePlots.R | sed -n 300,420p` (0)
  - `grep -n "generateStatsReport\|generateAnnotatedMatrix\|getRowNAFilterContrast\|filterLowRep\|impute\|is.na\|NA" src/NormalyzerDE/R/calculateStatistics.R src/NormalyzerDE/R/utils.R src/NormalyzerDE/R/inputVerification.R src/NormalyzerDE/R/NormalyzerStatistics.R` (0)
  - `nl -ba src/NormalyzerDE/R/calculateStatistics.R` (0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerStatistics.R | sed -n 180,340p` (0)
  - `grep -rn -i "imput\|sessionInfo\|writeLines\|saveRDS\|parameters\|settings" src/NormalyzerDE/R src/NormalyzerDE/vignettes/vignette.Rmd src/NormalyzerDE/NEWS` (0)
  - `nl -ba src/NormalyzerDE/vignettes/vignette.Rmd` (0)
  - `grep -rn -i "benchmark\|publication\|paper\|manuscript\|jproteome\|github.com/.*normalyzer" src/NormalyzerDE --include=* -I` (1, zsh glob error; rerun below)
  - `nl -ba src/NormalyzerDE/R/utils.R | sed -n 170,215p` (0)
  - `grep -rn "generatePlots\|generateStatsReport\|writeNormalizedDatasets\|generateAnnotatedMatrix\|normalyzer(\|normalyzerDE(" src/NormalyzerDE/tests` (1, no matches)
  - `grep -rn -i -I "benchmark\|publication\|paper\|manuscript\|jproteome" src/NormalyzerDE` (0)
  - `grep -n "^test_that\|context(" src/NormalyzerDE/tests/testthat/test_calculateStatistics.R src/NormalyzerDE/tests/testthat/test_utils.R` (0)
  - `grep -n "" src/NormalyzerDE/README.md` (0)
  - `nl -ba src/NormalyzerDE/R/inputVerification.R | sed -n 480,530p` (0)
  - `nl -ba src/NormalyzerDE/R/inputVerification.R | sed -n 440,476p` (0)
  - `nl -ba src/NormalyzerDE/R/inputVerification.R | sed -n 250,268p` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE makes its processing visible mainly through two automatically generated PDF reports: a multi-page normalization evaluation report from `normalyzer()` and a differential expression report from `normalyzerDE()`. The front pages record the job name, package version and date. The output tables do not record per-value or per-feature filtering history, the run parameters are not written with the results, and the repository has no code to reproduce the paper's benchmarks. All three criteria are ✗.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Filtering and zero-to-NA conversion happen, but no output records which values or features were affected; filtered features only carry NA statistics. See 1. |
| TRN-PRV-STEP | ✗ | Reports record job name, version, date and DE thresholds, but the processing parameters are not written with any output. See 2. |
| TRN-STD-REPRO | ✗ | The paper is cited and its sensitivity claim is repeated in the README, but no code reproducing the paper's results is in the repository. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | not found | |
| automated per-step visual QC | found | [`generatePlots()` via `normalyzer()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L107-L173), [`generateStatsReport()` via `normalyzerDE()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L135-L213), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L1-L92) |
| analysis report (HTML or PDF) | found | [PDF device set up in `setupPlotting()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L194-L217), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L15-L20) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

Notes on the features:

- **Automated per-step visual QC.** With default settings, `normalyzer()` calls `generatePlots()` ([NormalyzerDE.R#L183-L188](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L183-L188)). The report has pages for the sample setup, an outlier summary with total intensity, total missing values and an MDS plot, replicate variation, CV vs intensity, MA, scatter, QQ, box, RLE, density, MDS, mean-SD, correlation, dendrogram and p-value histograms, comparing each normalization with log2 data ([generatePlots.R#L141-L170](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L141-L170), [#L358-L410](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L358-L410)).
  - `normalyzerDE()` always calls `generateStatsReport()` ([NormalyzerDE.R#L315-L316](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L315-L316)). That report has p-value histograms, MA and volcano plots, contrast PCA and Venn diagrams ([calculateStatistics.R#L168-L210](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L168-L210)).
  - The input steps (zero-to-NA conversion, removing all-NA rows, the low-value sample check) and the per-contrast replicate filter have no plots of their own.
  - No tests call `generatePlots`, `generateStatsReport`, `normalyzer` or `normalyzerDE` (the grep over `tests/` returned no match).
- **Analysis report.** The reports are PDF only (`grDevices::pdf`). With `writeReportAsPngs=TRUE` they are written as PNG pages instead. No HTML report was found.

# Details

## 1. TRN-PRV-VALUE: no per-value or per-feature record of filtering

NormalyzerDE does not impute. A case-insensitive grep for `imput` over `R/` matched nothing, and NEWS mentions imputation only as a property of user data. It does change or drop values in several places:

- **Zeros, empty and "null" fields become NA.** This only produces a console message with a count ([inputVerification.R#L451-L473](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L451-L473)).
- **Rows that are all NA are removed.** Again only a message reports it ([inputVerification.R#L256-L265](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L265)).
- **Low-value samples are dropped** when `omitLowAbundSamples` is set. This only raises a warning ([inputVerification.R#L507-L529](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L507-L529)).
- **Features are filtered per contrast** in `calculateContrasts`, via `filterLowRep` on `leastRepCount`. Statistics are then written only for the rows that pass; the others stay NA ([NormalyzerStatistics.R#L233-L250](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L233-L250), [#L322-L325](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L322-L325)).

The written outputs carry no marker of any of this:

- The normalized matrices and `submitted_rawdata.txt` contain annotation plus values ([outputUtils.R#L36-L90](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L36-L90)).
- The DE table contains annotation, PValue, AdjPVal, log2FoldChange, featureAvg and data ([calculateStatistics.R#L94-L109](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L109)).

A user therefore cannot tell from the output which values were originally zero, or whether a feature with NA statistics was filtered or failed for another reason. Because the tool claims filtering in this part, the criterion applies, and it is not met.

- [zeroToNA conversion](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L451-L473)
- [filterLowRep](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)
- [DE table columns](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L109)

## 2. TRN-PRV-STEP: version and date recorded, parameters not

What is recorded:

- **Report front page.** It gives the project name, `NormalyzerDE (ver <packageVersion>)` and "Report created on: <date>" ([generatePlots.R#L225-L271](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L225-L271)). Both reports use this page.
- **Page footers.** Each page has the plot name, page number and project ([printMeta.R#L34-L45](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/printMeta.R#L34-L45)).
- **Sample setup page.** It lists the group levels and sample counts ([generatePlots.R#L303-L348](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L303-L348)).
- **DE significance settings.** The significance type, threshold and fold-change cutoff appear in the plot legends and Venn titles ([calculateStatistics.R#L395-L410](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L395-L410), [#L318-L319](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L318-L319)).
- **Console.** Both entry points print the version to the console only ([NormalyzerDE.R#L115](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L115), [#L273](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L273)).

What is not recorded: neither entry point writes its arguments to any output.

- **`normalyzer()` arguments:** sampleAbundThres, omitLowAbundSamples, zeroToNA, noLogTransform, normalizeRetentionTime and the rt* window settings ([NormalyzerDE.R#L86-L113](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L113)).
- **`normalyzerDE()` arguments:** type, logTrans, batchCol, techRepCol, leastRepCount and comparisons ([NormalyzerDE.R#L268-L271](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L271)). The comparisons appear only as column prefixes and plot titles.

The output files are written at [NormalyzerDE.R#L179-L188](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L179-L188) and [#L310-L316](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L310-L316). No parameter or session-info file is written; `sessionInfo` appears only in the vignette ([vignette.Rmd#L346-L350](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L346-L350)).

Verdict: version and date are recorded, the parameters are not, so ✗.

- [front page](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L225-L293)
- [normalyzer() arguments and output steps](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L199)

## 3. TRN-STD-REPRO: no code for the publication's results (G1.5)

Standard G1.5 asks that software include all code needed to reproduce the results behind performance claims made in associated publications.

- The README cites Willforss et al., J. Proteome Res. 2018 ([README.md#L27-L32](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L27-L32)). It also repeats a performance claim: the empirical Bayes statistics "has been shown to increase sensitivity over ANOVA" ([README.md#L25](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25)).
- The repository holds only:
  - package code (`R/`)
  - unit tests (`tests/testthat/`)
  - small example data and reference outputs for tests (`inst/extdata`, `inst/testdata`, `data/`)
  - one vignette on the tiny example data ([vignette.Rmd#L78-L108](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L78-L108))
- No script, data set or document reproduces the paper's benchmarks; grepping for benchmark, publication, paper, manuscript and the DOI found only citations.

Whether code is deposited outside this repository was not checked (see Not run).

- [README performance claim and citation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L23-L32)
- [CITATION](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/inst/CITATION#L1-L12)

# Defects noticed

- **Wrong default in the docs.** `normalyzer()` documents `sampleAbundThres` as "by default set to 15", but the signature default is `5` ([NormalyzerDE.R#L34-L35](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L34-L35) vs [#L94](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L94)).
- **Wrong description of `dataPath`.** `normalyzer()` documents it as "an output directory for generated files", but the code reads it as the input data file ([NormalyzerDE.R#L23-L25](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L23-L25), [#L126](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L126)).
- **Mislabelled PNG page.** In PNG mode, the p-value histogram page of the normalization report gets the suffix `sample_setup.png`, the same suffix as the sample setup page. The page-number prefix keeps the files apart ([generatePlots.R#L168-L170](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L168-L170)).
- **Stale citation.** The vignette's citation section still reads "Submitted article" ([vignette.Rmd#L37-L39](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L37-L39)), while the README cites the published paper.

# Not run

- No report or output file was generated. Report and table contents were traced from source, since running the tool is outside the review rules.
- The paper and its supplementary material were not downloaded. Whether reproduction code is deposited outside this repository (for example a separate repository or Zenodo) was not checked.
- The web server (quantitativeproteomics.org/normalyzerde) was not inspected; only the R package repository was in scope.
