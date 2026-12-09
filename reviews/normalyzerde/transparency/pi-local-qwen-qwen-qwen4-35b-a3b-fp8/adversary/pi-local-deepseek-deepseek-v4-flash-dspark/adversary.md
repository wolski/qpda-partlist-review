---
title: "normalyzerde — Transparency: adversary review"
author: "QPDA adversary operator (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "The tool filters rows and samples but no written output records each value's history; the documented filteredDataMat/filteringContrast slots are not implemented. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "Steps are announced only in console messages; the report front page records only project name, version and date, and no code writes run parameters to disk. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "The README makes a sensitivity performance claim citing the 2018 publication, but the repository ships no code or data to reproduce it. See 3."
  feature_checks:
    - label: automated per-step visual QC
      outcome: "confirmed"
      reason: "generatePlots() (called by normalyzer()) and generateStatsReport() (called by normalyzerDE()) generate the multi-page QC report at the pinned commit. See 4."
    - label: analysis report (HTML or PDF)
      outcome: "confirmed"
      reason: "Both entry points write a PDF report (setupPlotting opens a PDF device), with writeReportAsPngs emitting the pages as PNGs instead; man/normalyzer.Rd documents it. See 5."
  not_run:
    - "The tool, its dependencies and its tests were not executed (ground rule); all evidence is source-traced reads."
    - "The rendered PDF report's visual content was not inspected; report content was assessed from the plotting code that builds it."
    - "The online server documentation at quantitativeproteomics.org and normalyzerde.serve.scilifelab.se was not consulted."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: normalyzerde
> Part: transparency
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (`git rev-parse HEAD` returned that SHA)
- Session read: the reviewer opened with the read tool `references/partlist.yaml`, the report template, `features.md` and `criteria.md`; it cloned the component, then read with `nl -ba` R/NormalyzerDE.R, R/outputUtils.R, R/printPlots.R, R/printMeta.R, R/generatePlots.R (1-310), R/calculateStatistics.R (90-230), R/NormalyzerStatistics.R (1-120, 117-140, 225-260), R/NormalyzerDataset.R (1-120), R/inputVerification.R (190-260, 256-300, 470-540), R/analyzeResults.R (280-340), R/utils.R (1-100, 100-206), vignettes/vignette.Rmd (60-130, 255-350), README.md (20-35) and man/normalyzer.Rd (110-120); it grepped for imputation/interpolation, sessionInfo/parameters/params/writeLines/config, filteredDataMat/filteringContrast, getLowCountSampleFiltered/filterLowRep/getRowNAFilterContrast, generateStatsReport, testdata, report/PDF terms, and reproduced/benchmark/publication terms; it ran `find` for R/Python/shell/Rmd files outside R/, tests/ and vignettes/ and `find` on inst/testdata; it `cat`ed inst/CITATION. No installation or execution of the tool is shown.
- Prompt check: passed (from `input/prompt_check.txt`: "passed: the session's first user message equals the rendered prompt")

# Headline

All three verdicts (TRN-PRV-VALUE, TRN-PRV-STEP, TRN-STD-REPRO) are confirmed against the code at the pinned commit, and both found features (automated per-step visual QC, analysis report) are confirmed — no false feature claims and no disputed verdicts. The report's filter-history reasoning is sound and independently corroborated: the tool filters in several places but records no per-value history, and the documented `filteredDataMat`/`filteringContrast` slots are never implemented.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | Filtering exists but no written output records each value's history; the documented filteredDataMat/filteringContrast slots are not implemented. See 1. |
| TRN-PRV-STEP | ✗ | confirmed | Steps are announced only in console messages; the report front page records only project name, version and date, and no code writes run parameters to disk. See 2. |
| TRN-STD-REPRO | ✗ | confirmed | The README makes a sensitivity performance claim citing the 2018 publication, but the repository ships no code or data to reproduce it. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| automated per-step visual QC | confirmed | generatePlots() (called by normalyzer()) and generateStatsReport() (called by normalyzerDE()) generate the multi-page QC report at the pinned commit. See 4. |
| analysis report (HTML or PDF) | confirmed | Both entry points write a PDF report (setupPlotting opens a PDF device), with writeReportAsPngs emitting the pages as PNGs instead; man/normalyzer.Rd documents it. See 5. |

# Details

## 1. TRN-PRV-VALUE: confirmed — no per-value history in the output

I re-read each filter at the pinned commit and confirmed the report's account. `filterOnlyNARows` drops all-NA rows with only a console message counting them ([R/inputVerification.R#L256-L267](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)); `getLowCountSampleFiltered` omits samples with too few non-NA values with a warning when `stopIfTooFew` is FALSE ([R/inputVerification.R#L488-L533](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533)); `calculateANOVAPValues` filters rows via `getRowNAFilterContrast` and re-inserts an NA placeholder for the p-value vector ([R/analyzeResults.R#L298-L339](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L298-L339)); `calculateContrasts` applies `filterLowRep` ([R/NormalyzerStatistics.R#L233-L250](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L233-L250), [R/utils.R#L186-L203](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)).

The written outputs carry no per-value history: `writeNormalizedDatasets` writes one tab-separated matrix per normalization plus `submitted_rawdata.txt`, with no filtered/imputed marker column ([R/outputUtils.R#L21-L91](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L91)); `generateAnnotatedMatrix` adds only annotation, p-values, FDR, fold-change and average columns ([R/calculateStatistics.R#L107-L109](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L107-L109)). I confirmed there is no imputation (a grep for "imput"/"interpolat" across R/ and the vignette returns nothing). I also confirmed the documented-but-unimplemented slots: the class documentation describes `filteredDataMat` and `filteringContrast` ([R/NormalyzerStatistics.R#L10-L13](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L13)), but the `setClass` call declares neither and nothing populates them ([R/NormalyzerStatistics.R#L22-L37](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L37)), and the accessors at [L117-L134](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L117-L134) reference the undeclared slots. The verdict rests on the design (no per-value record in the output), not on the defect alone.

## 2. TRN-PRV-STEP: confirmed — steps and parameters are not recorded with the output

The pipeline prints "[Step n/5]" messages to the console only ([R/NormalyzerDE.R#L123-L198](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L123-L198)); nothing is persisted. The report front page records only the project name, the NormalyzerDE version and the report date ([R/generatePlots.R#L250-L271](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L250-L271)), not the run's parameters. I confirmed that the parameters named in the report (`rtStepSizeMinutes`, `rtWindowMinCount`, `sampleAbundThres`, `zeroToNA`, `inputFormat`, `sigThres`) are real arguments of `normalyzer()`/`normalyzerDE()` and that no code writes them to disk: a grep for `sessionInfo`, `parameters`, `params`, `writeLines`, `config` and `Sys.getenv` across R/ returns nothing. The only `sessionInfo()` call is in the vignette at build time ([vignettes/vignette.Rmd#L346-L350](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L346-L350)). The criterion asks that each step and its parameters be recorded with the output; they are not, so ✗ is confirmed.

## 3. TRN-STD-REPRO: confirmed — no reproduction code for the publication's claims (G1.5)

The README presents the 2018 Journal of Proteome Research paper and makes a sensitivity performance claim in the repository: "The emprical-based based statistics has been shown to increase sensitivity over ANOVA when detecting differentially expressed features" ([README.md#L25-L32](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25-L32); citation also in [inst/CITATION#L1-L11](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/inst/CITATION#L1-L11)). G1.5 requires all code necessary to reproduce results underlying such performance claims. I listed every file in the repository (excluding `.git`) and confirmed there is no `data-raw`, no analysis/benchmark scripts, and no publication-specific datasets: the only data are package examples (`data/*.rda`), sample inputs (`inst/extdata/`), pre-generated DE report fixtures (`inst/extdata/stat_runs/`) and three unit-test fixtures in `inst/testdata/`. The `find` for R/Python/shell/Rmd files outside R/, tests/ and vignettes/ returns nothing. The report cites `tests/testthat/test_analyzeResults.R#L83-L102`; the session surfaced lines 83, 102 and 174 of that file via `grep -n` (an accepted read method), which read the three fixture CSVs — none of which reproduces the paper's normalization comparison or sensitivity claims. So ✗ is confirmed.

## 4. automated per-step visual QC: confirmed

`generatePlots` produces the normalization QC report (boxplots, RLE, MDS, correlation, dendrograms, CV-vs-intensity, p-value histograms, MA, etc.) and is called by `normalyzer()` at [R/NormalyzerDE.R#L185-L186](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L185-L186); the function body is at [R/generatePlots.R#L107-L173](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L107-L173). `generateStatsReport` produces the DE report (p-value histograms, MA/volcano scatter, contrast PCA, venns) and is called by `normalyzerDE()` at [R/NormalyzerDE.R#L316](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L316), body at [R/calculateStatistics.R#L135-L213](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L135-L213). The documentation link describes the step ([vignettes/vignette.Rmd#L270-L278](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L270-L278)). Both entry points exist at the pinned commit and generate automated QC plots, matching the label.

## 5. analysis report (HTML or PDF): confirmed

Both entry points generate a PDF report: `normalyzer()` calls `generatePlots`, which calls `setupPlotting`, which opens a `grDevices::pdf()` device named `<jobDir>/Norm-report-<job>.pdf` ([R/generatePlots.R#L194-L217](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L194-L217)); `normalyzerDE()` calls `generateStatsReport`, which calls the same `setupPlotting` for a `Norm-stats-report-<job>.pdf`. When `writeReportAsPngs=TRUE`, both entry points emit the pages as PNG files instead (`pngs/` and `de_pngs/` directories). The report's evidence link [R/NormalyzerDE.R#L183-L192](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L183-L192) shows the "Generating plots" step, and the documentation link [man/normalyzer.Rd#L114-L118](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L114-L118) states "write them to a PDF report". The feature exists and does what the label says; confirmed.

# Not run

- The tool, its dependencies and its tests were not executed (ground rule); all evidence is source-traced reads of documentation, source and test files.
- The rendered PDF report's visual content was not inspected; report content was assessed from the plotting code that builds it.
- The online server documentation at quantitativeproteomics.org and normalyzerde.serve.scilifelab.se was not consulted.
- The three `inst/testdata/` fixtures and `inst/extdata/stat_runs/` PDFs were inspected only as file listings and via the test source, not executed.
