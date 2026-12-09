---
title: "normalyzerde — Transparency: AI-assisted part review"
author: "QPDA review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "The tool filters rows and samples at several steps, but no written output records each value's history; filtering is only signalled by console messages. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✗"
      reason: "Processing steps are announced only as console messages; no output artefact records the run's parameters. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "The repository claims the 2018 publication and its performance claims but ships no code or data to reproduce them. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: "not found"
    - label: automated per-step visual QC
      status: "found"
      implementation: "generatePlots() (normalization QC report, called by normalyzer()) and generateStatsReport() (DE report, called by normalyzerDE())"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L107-L173"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L270-L278"
    - label: analysis report (HTML or PDF)
      status: "found"
      implementation: "PDF report written by normalyzer() and normalyzerDE(); the writeReportAsPngs option of both entry points emits the pages as PNG files instead"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L183-L192"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L114-L118"
  new_features: []
  defects:
    - summary: "NormalyzerStatistics documentation describes slots 'filteredDataMat' and 'filteringContrast' that showing which entries were filtered, but neither slot is declared in the class and they are never populated; accessor methods reference the undeclared slots."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L13"
    - summary: "NormalyzerDataset documentation says the 'filterrawdata' slot is a reduced matrix where low abundance rows are removed, but the constructor only subsets the sample columns and removes nothing."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L13-L14"
    - summary: "The p-value histogram page of the normalization report is written to a PNG file named 'sample_setup.png', colliding with the sample mapping page name and contradicting the documented plot list."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L168-L170"
  not_run:
    - "The tool and its tests were not executed; all evidence is source-traced reads of documentation, source and test files."
    - "The content of the published PDF report could not be inspected visually; report content was assessed from the plotting code that builds it."
    - "The online server documentation at quantitativeproteomics.org was not consulted (network restricted to cloning the given repository)."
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

qpda-review, local plugin at <repository>/skills/qpda-review (commit not recorded).

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` (exit 0)
  - `ls src/NormalyzerDE`, `ls src/NormalyzerDE/R`, `ls src/NormalyzerDE/man`, `ls src/NormalyzerDE/inst/extdata`, `ls src/NormalyzerDE/tests/testthat`, `ls src/NormalyzerDE/data`, `ls src/NormalyzerDE/inst/testdata` (exit 0)
  - `head -80 src/NormalyzerDE/README.md` (exit 0)
  - `wc -l src/NormalyzerDE/R/*.R` (exit 0)
  - `nl -ba` of R/NormalyzerDE.R, R/outputUtils.R, R/printPlots.R, R/printMeta.R, R/printMeta.R, R/generatePlots.R (1–310), R/calculateStatistics.R (90–230), R/NormalyzerStatistics.R (1–120, 117–140, 225–260), R/NormalyzerDataset.R (1–120), R/inputVerification.R (190–260, 256–300, 470–540), R/analyzeResults.R (280–340), R/utils.R (1–100, 100–206), vignettes/vignette.Rmd (60–130, 255–350), README.md (20–35) (exit 0)
  - `grep -rn` for imputation, sessionInfo/parameters/params/writeLines/config, filteredDataMat/filteringContrast, generateStatsReport, testdata, report/PDF terms across R/, man/, tests/, vignettes/, README (exit 0; two greps returned no matches)
  - `find src/NormalyzerDE -name "*.R" -o -name "*.py" -o -name "*.sh" -o -name "*.Rmd"` excluding R/, tests/, vignettes/ (exit 0; no matches, i.e. no scripts outside those directories)
  - `cat src/NormalyzerDE/inst/CITATION` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE's transparency offering is a strong visual one: both pipeline entry points automatically generate a multi-page PDF (or PNG) report of quality-control plots — boxplots, RLE, MDS, correlation, dendrograms, CV-vs-intensity, p-value histograms, MA and volcano plots — comparing every normalization tried. What it lacks is traceability: filtering (all-NA rows, low-count samples, per-contrast row filtering) happens silently in the console, no output records per-value history or the run's parameters, and the repository ships no code or data to reproduce the benchmark results of its 2018 publication. Hence two "not found"/visual-QC-found feature rows and ✗ on all three criteria.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Filtering exists but no output records each value's history. See 1. |
| TRN-PRV-STEP | ✗ | Steps and parameters are not recorded with the output. See 2. |
| TRN-STD-REPRO | ✗ | No code or data to reproduce the publication's results is in the repository. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | not found | |
| automated per-step visual QC | found | [generatePlots()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L107-L173), [generateStatsReport()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L135-L213), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L270-L278) |
| analysis report (HTML or PDF) | found | [normalyzer() step 5 / normalyzerDE() step 7](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L183-L192), [PDF device in setupPlotting()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L194-L217), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L114-L118) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. TRN-PRV-VALUE: no per-value history in the output

NormalyzerDE filters data at several points, but none of them is recorded in a written output. All rows that are entirely NA are dropped with only a console message counting them ([filterOnlyNARows](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L256-L267)); samples with too few non-NA values are omitted with a warning ([getLowCountSampleFiltered](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L488-L533)); rows failing the per-contrast replicate requirement are silently excluded from the ANOVA and the limma fit, with an NA placeholder re-inserted for the p-value vector ([getRowNAFilterContrast usage](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/analyzeResults.R#L298-L339), [filterLowRep usage in calculateContrasts](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L233-L250), [filterLowRep](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)).

The written outputs carry no such history: [writeNormalizedDatasets](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L91) writes one tab-separated matrix per normalization plus `submitted_rawdata.txt`, and the DE annotated matrix ([generateAnnotatedMatrix](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L107-L109)) adds only annotation, p-values, FDR, fold change and average columns. No column marks a value as filtered or imputed (the tool performs no imputation — a grep for "imput" across R/ and the vignette returns nothing), and no file lists which rows or samples were removed by which rule. The class documentation even advertises slots `filteredDataMat` and `filteringContrast` "showing which entries are filtered" ([NormalyzerStatistics.R L10-L13](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L13)), but the class definition ([L22-L37](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L37)) declares neither and nothing populates them; the accessors at [L117-L134](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L117-L134) reference the undeclared slots (listed under Defects noticed).

## 2. TRN-PRV-STEP: steps and parameters are not recorded with the output

The pipeline is transparent while it runs — `normalyzer` prints "[Step 1/5] … [Step 5/5]" progress messages to the console ([NormalyzerDE.R L123-L198](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L123-L198)) — but nothing persists. The job directory receives only the normalized matrices, the raw-data copy, the report PDF/PNGs and (for the DE step) the statistics table. The report front page records the project name, the NormalyzerDE version and the report date ([plotFrontPage](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L250-L271)), but not the run's parameters: choices such as `rtStepSizeMinutes`, `rtWindowMinCount`, `sampleAbundThres`, `zeroToNA`, `inputFormat` or `sigThres` appear in no output artefact. A grep for `sessionInfo`, `parameters`, `params`, `writeLines` and `config` across R/ found no code that writes run parameters or session information to disk (the only `sessionInfo()` call is inside the vignette, printed at build time, [vignette.Rmd L346-L350](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L346-L350)). What is met — console step announcements and a versioned, dated report front page — is not enough: the criterion asks that each processing step and its parameters be recorded *with the output*, and they are not.

## 3. TRN-STD-REPRO: no reproduction code for the publication's claims (G1.5)

The README presents the 2018 Journal of Proteome Research paper and makes a performance claim in the repository: "The emprical-based based statistics has been shown to increase sensitivity over ANOVA when detecting differentially expressed features" ([README.md L25-L32](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L25-L32); citation also in [inst/CITATION](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/inst/CITATION#L1-L11)). Standard G1.5 requires the software to include all code necessary to reproduce the results underlying such performance claims.

The repository contains no such code or data. A `find` for R/Python/shell/Rmd files outside `R/`, `tests/` and `vignettes/` returns nothing: there are no benchmarking scripts, no analysis notebooks and no publication-specific datasets. The only data shipped are package examples (`data/*.rda`, `inst/extdata/` sample inputs) and three small unit-test fixtures used by [test_analyzeResults.R](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_analyzeResults.R#L83-L102) (e.g. `inst/testdata/anova.csv`); none reproduces the paper's normalization comparison or its sensitivity claims. The methods themselves (limma contrasts, RT-segmented normalization) are implemented in the package, but the results claimed in the publication are not reproducible from the repository, so the criterion is not met.

# Defects noticed

- The `NormalyzerStatistics` class documentation describes slots `filteredDataMat` ("Filtered matrix with low-count rows removed") and `filteringContrast` ("Vector showing which entries are filtered"), but neither slot is declared in the `setClass` call and neither is ever assigned; the accessor methods reference the undeclared slots. [R/NormalyzerStatistics.R L10-L13](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L10-L13) vs [L22-L37](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L37) and [L117-L134](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L117-L134).
- The `NormalyzerDataset` documentation says the `filterrawdata` slot holds a "Reduced raw data matrix where low abundance rows are removed", but the constructor sets it to `rawData[, sampleNames]` — a column subset only, with no rows removed. [R/NormalyzerDataset.R L13-L14](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L13-L14) vs [L71-L72](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDataset.R#L71-L72).
- In `generatePlots`, the p-value histogram page (`plotPHist`) is written to a PNG named `sample_setup.png`, the same name used for the sample mapping page, contradicting the function's documented plot list. [R/generatePlots.R L168-L170](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L168-L170).

# Not run

- The tool, its dependencies and its tests were not executed (skill rule); all evidence is source-traced.
- The rendered PDF report's visual content was not inspected; the report's content was assessed from the plotting code that builds it.
- The online server help pages (quantitativeproteomics.org) referenced by the README and report front page were not consulted; network access was limited to cloning the given repository.