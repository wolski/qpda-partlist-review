---
title: "NormalyzerDE — Workflow: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: "2026-12-09"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "The tool prints its version at start and writes it on the report front page, but run parameters and random seeds are not recorded with the results. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "Processing is deterministic (no RNG in the code) and unit tests pin fixed expected values, but there is no test or documented procedure demonstrating identical results on rerun of the workflow. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "No test in tests/testthat calls the top-level normalyzer()/normalyzerDE(); there is no end-to-end workflow test, no extended-test env-var flag (G5.10) and no CONTRIBUTING.md or tests/README.md documenting extended-test conditions (G5.12). See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: unclear
      implementation: "normalyzer() and normalyzerDE() (single-call pipelines), invoked from the command line via Rscript"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L198"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L43-L70"
      note: "The tool runs the full analysis non-interactively in one call (normalyzer/normalyzerDE, also via Rscript), but all parameters are passed as function arguments; no configuration file is read. A repository search found no config-file/JSON/YAML parameter file mechanism, so the row is only partly matched."
    - label: container image (Docker, Apptainer)
      status: not found
    - label: pre-execution parameter validation
      status: found
      implementation: "normalyzer() -> getVerifiedNormalyzerObject() (R/inputVerification.R); normalyzerDE() -> setupRawContrastObject() and calculateContrasts() -> verifyContrasts(); loadData()/loadDesign() validate the inputFormat and design columns"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L179-L253"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L104"
    - label: re-entry or restart from any step
      status: found
      implementation: "Stepwise entry points: setupRawDataObject, getVerifiedNormalyzerObject, normMethods, analyzeNormalizations, writeNormalizedDatasets, generatePlots (normalization); setupRawContrastObject, NormalyzerStatistics, calculateContrasts, generateAnnotatedMatrix, generateStatsReport (statistics)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L226-L317"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L226-L317"
    - label: workflow manager integration (Nextflow, Snakemake)
      status: not found
  new_features: []
  defects:
    - summary: "createDirectory() never reaches its stop('Directory already exists') branch (a try-error class is set and always returns), so an existing job directory is silently reused; setupJobDir() discards the returned value."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L48-L66"
  not_run:
    - "Nothing of the tool was installed or executed; the workflow, its entry points and the tests were read from source only. Consequently the actual determinism of a rerun and the runtime behaviour of the end-to-end workflow were not empirically confirmed by running the code."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d.
- Commands run, verbatim, with their exit status:
  - `git init -q src/NormalyzerDE && git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d && git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/NormalyzerDE rev-parse HEAD` (exit 0, printed 172959e0bd190b656dd78f94e7cf3799df61f06d)
  - read-only inspection: `ls`, `find`, `grep`, `rg`, `nl -ba` over the repository.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE offers two scripted, single-call pipelines: `normalyzer()` (normalisation evaluation) and `normalyzerDE()` (differential-expression), each runnable non-interactively via `Rscript` and each composed of documented steps that can also be invoked individually. The workflow part is therefore offered, but its reproducibility and end-to-end testing are thin: the tool records its version on the report front page but not parameters or seeds, no test exercises the full `normalyzer()`/`normalyzerDE()` entry points, and there is no container image or workflow-manager integration.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Version is printed and written on the report front page, but parameters and random seeds are not recorded with the results. See 1. |
| WRK-REP-RERUN | ✗ | Processing is deterministic and unit tests pin fixed expected values, but no test or documented procedure demonstrates identical results on rerun. See 2. |
| WRK-STD-EXTTEST | ✗ | No end-to-end test runs the workflow on example data; no extended-test flag (G5.10) or conditions doc (G5.12). See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | unclear | [normalyzer()/normalyzerDE()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L198) run the full analysis non-interactively (also via Rscript), but parameters are passed as function arguments; no configuration file is read. |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | found | [getVerifiedNormalyzerObject()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L179-L253), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L104) |
| re-entry or restart from any step | found | [Stepwise processing in the vignette](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L226-L317) |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |

# Details

## 1. WRK-REP-RECORD: version, parameters and seeds with the results

Both entry points print the package version to the console when a run starts, and the generated report front page records the project name, package version, report creation date and citation.

- [normalyzer() prints version](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L115)
- [normalyzerDE() prints version](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L273)
- [plotFrontPage(): project name, version, date, citation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L225-L277)

However, the values written by the workflow are the data themselves: `writeNormalizedDatasets()` writes only annotation columns plus the normalised matrix (optionally p-values/FDR/CV) to `<method>-normalized.txt` and the raw data to `submitted_rawdata.txt`, with no parameters or seed; and `normalyzerDE()` writes `<jobName>_stats.tsv` (annotated statistics) plus a report.

- [writeNormalizedDatasets(): only data matrices written](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L79)
- [normalyzerDE() writes the stats table](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L310-L316)

No metadata or parameter-log file is written, and no random seed is set or recorded anywhere in the processing code. The version is recorded, but run parameters (thresholds, contrast list, normalisation settings, retention-time windows) and seeds are not, so the criterion is not met.

## 2. WRK-REP-RERUN: identical results on rerun, shown by a test or procedure

The normalisation and statistics code contains no random-number-generator calls; the only `rnorm`/`runif` use is in `setupTestData()`, which builds synthetic test data and is not part of the workflow. The unit tests pin exact expected values for each normalisation method, which would fail if the method output were not stable across runs.

- [No RNG in workflow code; only setupTestData() uses rnorm/runif](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L141-L147)
- [Fixed expected column sums for a normalisation method](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L13-L24)

But there is no test that reruns the full `normalyzer()`/`normalyzerDE()` workflow and compares results, and no documented procedure for checking reproducibility. The design is deterministic, but the criterion asks for it to be shown by a test or documented procedure, which is absent; G5.5 (fixed random seed) is not applicable since there is no RNG. Verdict ✗.

## 3. WRK-STD-EXTTEST: end-to-end tests on example data

The `tests/testthat` suite exercises individual functions, not the pipeline entry points. `test_analyzeResults.R` assembles objects by calling `getVerifiedNormalyzerObject()`, `normMethods()` and `analyzeNormalizations()` directly; none of the test files calls `normalyzer()` or `normalyzerDE()`. There is no extended-test framework switched on by an environment-variable flag (G5.10), and there is no `CONTRIBUTING.md` or `tests/README.md` describing extended-test conditions (G5.12).

- [Test setup calls individual functions, not the pipeline entry point](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_analyzeResults.R#L25-L31)
- [No test file calls normalyzer()/normalyzerDE(); tests are dispatched via test_check](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat.R#L1-L3)
- [Repository has only README.md; no CONTRIBUTING.md or tests/README.md](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md)

The vignette runs `normalyzer()` and `normalyzerDE()` on example data (`tiny_data.tsv`), but that is a demonstration, not a test. Verdict ✗.

# Defects noticed

- In `createDirectory()`, the `stop("Directory already exists")` line is unreachable: an error handler is created, given class `try-error`, and `inherits(..., "try-error")` always returns it, so the function returns a string instead of stopping. `setupJobDir()` discards this return value, so an existing job directory is silently reused rather than rejected, contradicting the documented intent ("Create directory, or return error if already present").
  - [createDirectory(): dead stop() branch and swallowed return](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L48-L66)
  - [setupJobDir(): ignores the createDirectory() return value](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L11-L22)

# Not run

- Nothing of the tool was installed or executed; the workflow, its entry points and the tests were read from source only. Consequently the actual determinism of a rerun and the runtime behaviour of the end-to-end workflow were not empirically confirmed by running the code. This is the same as recorded in the front matter's `not_run`.
