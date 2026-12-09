---
title: "normalyzerde — Workflow: AI-assisted part review"
author: "QPDA review operator, unattended run (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: workflow
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "The tool version is stamped into the PDF report front pages, but run parameters and random seeds are recorded nowhere with the results; no RNG is used in the analysis code. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "Golden-output tests demonstrate identical results for the normalization-to-evaluation chain, but no test or documented procedure covers a full entry-point run or the differential-expression workflow, and no fixed seed is set. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "Tests run the normalization steps on in-package example data, but no end-to-end test invokes the workflow entry points (normalyzer, normalyzerDE) or their file outputs. See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: unclear
      implementation: "normalyzer() and normalyzerDE() entry points, runnable non-interactively via Rscript -e with inline arguments"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L119"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L63-L70"
      note: "A full run without interaction is offered, but only through function arguments passed inline (e.g. Rscript -e); the repository contains no configuration-file loading (no YAML/JSON parsing, no getopt/commandArgs/argparse usage anywhere in R/), so the 'from a configuration file' half of the row is not offered."
    - label: container image (Docker, Apptainer)
      status: not found
    - label: pre-execution parameter validation
      status: found
      implementation: "getVerifiedNormalyzerObject() with verifyDesignMatrix(), verifyValidNumbers(), getLowCountSampleFiltered(), validateSampleReplication(), verifyMultipleSamplesPresent(); called by normalyzer() before any normalization; normalyzerDE() checks comparisons and SummarizedExperiment input up front"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L179-L253"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L155-L175"
    - label: re-entry or restart from any step
      status: unclear
      implementation: "Exported step functions setupRawDataObject(), getVerifiedNormalyzerObject(), normMethods(), analyzeNormalizations(), setupJobDir(), writeNormalizedDatasets(), generatePlots(); skipAnalysis flag in normalyzer()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L226-L278"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L226-L278"
      note: "The vignette documents 'Stepwise processing' — the workflow can be run as a whole or step by step — and every step is an exported function, but intermediate objects (NormalyzerDataset, NormalyzerResults) are never persisted to disk, so a restart means re-running the preceding steps within one live R session; there is no checkpointing or re-entry from saved state."
    - label: workflow manager integration (Nextflow, Snakemake)
      status: not found
  new_features:
    - label: "non-interactive full run from command-line arguments"
      implementation: "Rscript -e 'NormalyzerDE::normalyzer(...)' / Rscript -e 'NormalyzerDE::normalyzerDE(...)'"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L113"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L63-L70"
  defects:
    - summary: "The normalyzer() docstring describes the input argument dataPath as 'Specify an output directory for generated files. Defaults to current working directory', which contradicts its use as the input data file path in the body."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L24-L25"
    - summary: "The normalyzer() examples call the function with a designMatrix= argument (L74, L80), which is not a formal parameter (the parameter is designPath); the examples would error if run."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L72-L85"
    - summary: "createDirectory returns a try-error string instead of stopping when the job directory already exists, and setupJobDir passes that string on as the job directory, so re-running with the same jobName does not fail cleanly; the docstring says 'return error if already present' but nothing halts the run."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L53-L66"
  not_run:
    - "No code was installed or executed, including the test suite; all test evidence was read, not run, so whether the golden-output assertions actually pass at this commit was not verified."
    - "The online server mentioned in the README (quantitativeproteomics.org/normalyzerde) was not inspected; its code is not part of the given component."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: workflow
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (`<repository>/skills/qpda-review`).

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD && git -C src/NormalyzerDE rev-parse HEAD` (exit 0)
  - `ls -R` of R/, tests/, inst/, vignettes/ (exit 0)
  - `grep -n "export" NAMESPACE` (exit 0)
  - `rg -in "docker|singularity|apptainer|nextflow|snakemake|cwl|wdl|set.seed|yaml|json|config"` over the repository (exit 0; only README badge URLs matched)
  - `rg -n "normalyzer\(|normalyzerDE\(" tests` (exit 1; no matches)
  - `rg -n "stat_runs|NormalyzerDE::normalyzer|getVerifiedNormalyzerObject|normMethods\(|analyzeNormalizations\(" tests R` (exit 0; stat_runs unused by tests)
  - `rg -n "commandArgs|getopt|argparse|optparse|yaml::"` over R/ (exit 1; no matches)
  - `rg -n "runif|rnorm|rbinom|rpois|sample\(|set\.seed"` over R/ (exit 0; RNG only in setupTestData, R/utils.R)
  - `nl -ba` reads of R/NormalyzerDE.R, R/inputVerification.R, R/utils.R, R/outputUtils.R, R/generatePlots.R, R/calculateStatistics.R, vignettes/vignette.Rmd, README.md, tests/testthat/test_analyzeResults.R, tests/testthat/test_normMethods.R, tests/testthat/test_utils.R, tests/testthat/test_inputVerification.R, .github/workflows/check-bioc.yml (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE offers two one-call pipelines — `normalyzer()` (load, verify, normalize with many methods, evaluate, write matrices and a PDF report) and `normalyzerDE()` (contrasts via limma or Welch, annotated table and PDF report) — each also runnable step by step, with thorough pre-execution input validation and non-interactive command-line execution documented. The reproducibility picture is weaker: the tool version is stamped into report front pages but parameters and seeds are not recorded, and the test suite pins golden outputs for the normalization-to-evaluation chain yet never exercises either entry point end-to-end.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Version is written into the PDF reports, but parameters and random seeds are recorded nowhere. See 1. |
| WRK-REP-RERUN | ✗ | Golden-output tests cover the normalization/evaluation chain only; no test or documented procedure covers a full entry-point run or the DE workflow. See 2. |
| WRK-STD-EXTTEST | ✗ | Tests run workflow steps on example data but no end-to-end test runs the workflow entry points. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | unclear | Non-interactive full runs exist via [`normalyzer()`/`normalyzerDE()`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L119) through `Rscript -e` ([docs](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L63-L70)), but no configuration-file loading exists anywhere in the repository. |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | found | [`getVerifiedNormalyzerObject()` and the verify* helpers](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L179-L253), [documented in the roxygen docstring](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L155-L175) |
| re-entry or restart from any step | unclear | [Stepwise processing is documented](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L226-L278) and every step is exported, but intermediate objects are not persisted, so restarting means re-running earlier steps in one session. |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| non-interactive full run from command-line arguments | [`Rscript -e 'NormalyzerDE::normalyzer(...)'`](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L63-L70) |

# Details

## 1. WRK-REP-RECORD: version recorded in reports, parameters and seeds recorded nowhere

The `normalyzer()` and `normalyzerDE()` entry points print the package version to the console at run time (R/NormalyzerDE.R L115, L273) and the PDF reports produced by both workflows carry a front page with "NormalyzerDE (ver <version>)" and "Report created on: <date>" (`plotFrontPage`, used by both `generatePlots` and `generateStatsReport`). However, none of the run parameters is written into any output: `writeNormalizedDatasets()` writes only annotation columns plus the normalized matrix and the raw matrix (R/outputUtils.R L21-L91), and `normalyzerDE()` writes only the annotated statistics table and the PDF report (R/NormalyzerDE.R L310-L316). No random seed exists or is recorded: the only RNG calls in R/ are inside `setupTestData()`, a test-data generator not used by the analysis pipelines (R/utils.R L142-L154), and `set.seed` appears nowhere. So the version is recorded with the report output, but parameters and seeds are not — half of the criterion, hence ✗.

- [normalyzer() console version message](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L115)
- [plotFrontPage version and date stamp](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L232-L271)
- [writeNormalizedDatasets writes only data](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L91)
- [setupTestData is the only RNG user](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L142-L154)

## 2. WRK-REP-RERUN: golden-output tests cover the computation chain, not a full run

The test suite demonstrates rerun-identity for the normalization-to-evaluation chain: `test_analyzeResults.R` builds a verified dataset from the in-package `example_wide_data`, runs `normMethods()` and `analyzeNormalizations()` (setup "equivalent to regression_test_nr", L10-L30), and asserts the computed correlation vectors, ANOVA p-values and low-variable-feature lists equal stored golden values from `inst/testdata/*.csv` (e.g. L99-L116, L171-L175) or hard-coded expected numbers. `test_normMethods.R` pins each single normalization's column sums to exact stored values. Since the analysis code contains no RNG (see 1), these tests plus the deterministic pipeline are meaningful evidence that the same inputs give the same numbers for these steps.

What is not met: no test invokes either entry point — `rg "normalyzer\(|normalyzerDE\(" tests` finds no matches — so no test demonstrates that a full run (input files, job directory, written matrices, PDF reports) reproduces; the differential-expression workflow is covered only by unit tests of individual functions (`filterLowRep`, `calculateWelch*`, `calculateLimmaContrast*` in `test_calculateStatistics.R`), with no golden-output or rerun assertion for the chain; and no documented procedure for rerunning exists. Additionally, the golden run outputs under `inst/extdata/stat_runs/` (including `normal/unit_test_run_stat` artifacts) are referenced by no test — the commented lines `# expected_out <- anovaP(regression_test_ner)` suggest stored regression outputs that are no longer used — and no fixed random seed is set anywhere (G5.5), though with no random component this is moot. Half met, hence ✗.

- [Regression setup running the normalization chain](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_analyzeResults.R#L10-L30)
- [Golden-value assertion against stored CSV](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_analyzeResults.R#L99-L116)
- [Stored stat-run artifacts not referenced by tests](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/inst/extdata/stat_runs/normal/normal_stats.tsv)

## 3. WRK-STD-EXTTEST: no end-to-end test of the workflow entry points

`tests/testthat/test_inputVerification.R` loads the bundled `inst/extdata/tiny_data.tsv`/`tiny_design.tsv` and checks that `setupRawDataObject()` parses them correctly, and `test_analyzeResults.R` runs `getVerifiedNormalyzerObject()` → `normMethods()` → `analyzeNormalizations()` on the in-package example datasets. So the workflow's steps are exercised on example data inside the regular test suite (which Bioc's R-CMD-check runs, per `.github/workflows/check-bioc.yml`). But an end-to-end test would run the workflow from inputs to results, i.e. through an entry point: no test calls `normalyzer()` or `normalyzerDE()`, and nothing tests the output steps (`setupJobDir()`, `writeNormalizedDatasets()`, `generatePlots()`, `generateStatsReport()`), so the chain from file input to written result files is untested. The cited standards G5.10 and G5.12 concern extended tests behind a flag with conditions described in developer documentation; no extended-test mechanism exists and the bundled data are tiny, so those standards apply vacuously — the ✗ rests on the criterion statement itself.

- [Input-parsing test on bundled example data](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_inputVerification.R#L1-L42)
- [Step-chain test ending before any file output](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_analyzeResults.R#L25-L30)
- [Entry points normalyzer()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L113)

# Defects noticed

- The `normalyzer()` roxygen describes `dataPath` as "Specify an output directory for generated files. Defaults to current working directory", but the body uses it as the input data file path — a copy-paste error in the documented design. [R/NormalyzerDE.R#L24-L25](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L24-L25)
- The `normalyzer()` examples pass `designMatrix="design.tsv"`, which is not a formal parameter of the function (the parameter is `designPath`); the documented examples would error if executed. [R/NormalyzerDE.R#L72-L85](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L72-L85)
- `createDirectory()` returns a `try-error`-classed string when the job directory already exists instead of calling `stop()` (the `stop()` on the next line is unreachable), and `setupJobDir()` returns that string as the job directory without checking; re-running with the same `jobName` therefore proceeds with a bogus directory path rather than failing cleanly, although the docstring says "Create empty directory ... or return error if already present". [R/utils.R#L48-L66](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L48-L66)

# Not run

- No code was installed or executed, including the test suite; all test evidence was read, not run, so whether the golden-output assertions actually pass at this commit was not verified.
- The online server mentioned in the README (quantitativeproteomics.org/normalyzerde) was not inspected; its code is not part of the given component.