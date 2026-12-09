---
title: "msdap — Workflow: AI-assisted part review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: workflow
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "Tool version and session/package versions are recorded in the QC report, but pipeline parameters only via an RStudio command-history section and random seeds are hardcoded, not recorded. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✓"
      reason: "Reproducibility of the stochastic pipeline stages is shown by dedicated testthat tests, backed by hardcoded seeds. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "Tests exercise pipeline stages on example data, but no test runs the documented full-run entry point analysis_quickstart() end to end, and there is no extended-test framework or developer documentation of test conditions. See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: "unclear"
      implementation: "analysis_quickstart(dataset, ...) called from an R script"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L107-L138"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L112-L141"
      note: "The tool offers a full, non-interactive run of the pipeline from a script (README quickstart and the example scripts in examples/), but all parameters are R function arguments in the script; no configuration-file mechanism (no YAML/JSON/INI parameter file loader) was found in the code or documentation, and the Docker launcher opens an interactive RStudio Server session instead of a batch run."
    - label: container image (Docker, Apptainer)
      status: "found"
      implementation: "docker/Dockerfile plus launcher scripts (msdap_launcher_unix.sh, msdap_launcher_windows.ps1) that pull and run the ftwkoopmans/msdap Docker image"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/Dockerfile#L1-L55; https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L47-L83"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L220-L241; https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L111-L140"
    - label: pre-execution parameter validation
      status: "found"
      implementation: "analysis_quickstart() validates output_dir, filter parameters, legacy contrasts and dataset integrity before running any time-consuming step; check_dataset_integrity() is an exported validation entry point"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L140-L165; https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L214-L230; https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L64-L97"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L64-L68; https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L487-L494"
    - label: re-entry or restart from any step
      status: "not found"
    - label: workflow manager integration (Nextflow, Snakemake)
      status: "not found"
  new_features: []
  defects:
    - summary: "Test test_pipeline-vs-msqrob.R calls msdap::dea() with an argument algo_de that does not exist in dea()'s signature (the documented parameter is dea_algorithm), so the test contradicts the tool's own documented API"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L76; https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L140"
    - summary: "docker/msdap_launcher_unix.sh line 48 uses an invalid POSIX shell assignment ('MSDAP_IMAGE_LOCAL = $(...)' with spaces around '='), so the local-image check can never succeed and the script always pulls the image"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L48-L53"
    - summary: "The committed Dockerfile installs a local build artifact (temp/msdap_1.2.3.tar.gz) and copies temp/exampledata, neither of which is in the repository at this commit, and pins msdap 1.2.3 while DESCRIPTION states version 1.2.4, so the container build as committed cannot be reproduced from the repository alone"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/Dockerfile#L33-L48"
  not_run:
    - "The test suite was read, not executed (per review rules), so it was not checked whether test_pipeline-vs-msqrob.R and test_pipeline-vs-msempire.R currently pass, e.g. despite the algo_de argument mismatch noted under defects."
    - "The published Docker image and release artifacts were not checked; network access was limited to cloning the given repository, and the image build context (docker/temp/) is not part of the repository."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: workflow
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (<repository>/skills/qpda-review).

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD && git -C src/msdap rev-parse HEAD` — exit 0
  - `ls`, `find`, `grep`, `nl -ba`, `wc` reads of the cloned repository — all exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP's workflow part is a single all-in-one R entry point, `analysis_quickstart()`, that chains import-state checking, filtering, normalization, DEA and report output in one scripted, non-interactive call, plus a Docker image that runs RStudio Server. Reproducibility of the stochastic statistics is well covered by hardcoded seeds and dedicated reproducibility tests, and the entry point validates parameters and dataset integrity before doing any work. What is missing is provenance of the run itself (parameters and seeds are not recorded with the results outside an interactive RStudio history capture) and any test that actually runs the documented full-run entry point end to end on example data.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Version recorded in the QC report, but parameters only via an RStudio-history capture and seeds hardcoded, not recorded. See 1. |
| WRK-REP-RERUN | ✓ | Dedicated reproducibility tests plus hardcoded seeds show identical results on rerun. See 2. |
| WRK-STD-EXTTEST | ✗ | Stage-level tests on example data exist, but no test runs `analysis_quickstart()` end to end; no extended-test framework or test-condition docs. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | unclear | `analysis_quickstart(dataset, ...)` called from a script ([code](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L107-L138), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L112-L141)); the run is non-interactive, but parameters are function arguments, not a configuration file — no config-file loader found |
| container image (Docker, Apptainer) | found | [docker/Dockerfile + launcher scripts](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/Dockerfile#L1-L55), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L111-L140) |
| pre-execution parameter validation | found | [analysis_quickstart() validation block](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L140-L165), [check_dataset_integrity()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L64-L97), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L64-L68) |
| re-entry or restart from any step | not found | |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. WRK-REP-RECORD: version recorded, parameters and seeds not

The tool records its own version with the QC report: `inst/rmd/report.Rmd` prints `msdap::msdap_version()` in the subtitle (L3) and an "R session info" section listing the platform and the loaded version of every R package (L697-717), the latter explicitly framed as facilitating reproducibility. The in-run log (`append_log`/`logger.default`) is collected in memory and printed into the report, not written as a standalone log file.

Parameters are only recorded indirectly. The report contains an "R command history" section that replays the R session history from the last `import_dataset...` call "thereby automatically documenting the parameters/settings used" (report.Rmd L661-692), captured by `generate_pdf_report()` via `savehistory()` (report_as_rmarkdown.R L129-145). This depends on an interactive RStudio session run by selecting lines rather than `source()`-ing a script (the report itself warns about this at L689-691); in a scripted or Docker-batch context the capture can be empty. The quickstart parameters themselves are not stored in the output: `analysis_quickstart()` never writes its argument list to any output file or into the saved `dataset.RData` (quickstart.R L140-293 in full). Random seeds are hardcoded constants inside the stochastic algorithms (`set.seed(123)` before MS-EmpiRe and MSqRob calls, stats_differential_abundance.R L324-326, L409-410, L495-496; `set.seed(1234)` for the foldchange bootstrap, dea.R L442-443) and are documented as hardcoded in the function help (dea.R L345-348), but they are not recorded with the results as run parameters. Since the criterion asks for tool version, parameters and random seeds recorded with the results, and only the version (plus package versions) is reliably recorded, the verdict is ✗: version recording is met; parameter and seed recording is not.

- [report.Rmd version subtitle](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L1-L3)
- [report.Rmd R command history section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L661-L692)
- [report.Rmd R session info section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L697-L717)
- [report_as_rmarkdown.R history capture](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L129-L145)
- [stats_differential_abundance.R hardcoded seeds](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L324-L326)
- [quickstart.R outputs (no parameter record)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L243-L293)

## 2. WRK-REP-RERUN: reproducibility shown by tests and hardcoded seeds

The tool's documented design is that rerunning the stochastic stages on the same input gives identical results: the MS-EmpiRe wrapper fixes `set.seed(123)` explicitly "to ensure MS-EmpiRe results are always the same (given the exact same input data)" (stats_differential_abundance.R L324-326), with the same guard repeated before the MSqRob custom-formula and MSEmpiRe calls (L409-410, L495-496), and the permutation-based foldchange-threshold bootstrap fixes `set.seed(1234)` (dea.R L442-443), documented in the function help as hardcoding the seed (dea.R L345-348).

Two testthat files demonstrate the behaviour: `test_dea_reproducibility.R` runs the ebayes, msqrob and msempire interfaces repeatedly on simulated example datasets, drawing a random number between runs to ensure no reliance on prior RNG state, and asserts identical protein IDs, log2 fold-changes and q-values (L17-28); `test_normalization_reproducibility.R` does the same for every normalization algorithm and asserts identical normalized matrices (L12-26). An exploration script documents the underlying MS-EmpiRe reproducibility problem and its seed fix (tests/exploration/msempire_reproducibility_needs_set-seed.R). The remaining pipeline stages (filtering, export) are deterministic transformations of the dataset object as far as can be read from the source. The criterion is met at the level of the pipeline's stochastic components; a full-workflow rerun test is absent, but that gap is judged under WRK-STD-EXTTEST.

- [test_dea_reproducibility.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L17-L28)
- [test_normalization_reproducibility.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L12-L26)
- [hardcoded seed before MS-EmpiRe](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L324-L326)
- [hardcoded seed before bootstrap](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L442-L443)
- [exploration script documenting the MS-EmpiRe seed need](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/exploration/msempire_reproducibility_needs_set-seed.R#L58-L64)

## 3. WRK-STD-EXTTEST: no end-to-end test of the full run on example data

The documented full-run entry point is `analysis_quickstart()` (README.md L112-141, userguide.md L197-278). Searching every test file, no test calls `analysis_quickstart()`: the single call in the test suite is entirely commented out and depends on private local paths (test_fragpipe_parser.R L31-51). What the test suite does contain are tests that run substantial parts of the workflow on example data: `test_pipeline-vs-msqrob.R` imports the MSqRobSum example dataset through the MS-DAP importer, applies MS-DAP filtering and DEA, and asserts equality with the reference MSqRobSum results (L57-119); `test_pipeline-vs-msempire.R` does the analogous comparison for MS-EmpiRe; the reproducibility and normalization tests run on the MS-EmpiRe yeast spike-in and the bundled Skyline DIA dataset (prepare_test_datasets.R L1-40). These are valuable correctness tests, but they exercise individual stages, not the full workflow with its output writing, QC report and export steps, so the documented end-to-end run is never exercised by a test.

The cited standards add two further gaps: G5.10 asks that extended tests run under a common framework switched on by a flag — no such flag or extended-test framework exists anywhere in the repository — and G5.12 asks that conditions necessary to run tests (platform, runtime, artefacts) be described in developer documentation; the repository contains no CONTRIBUTING.md, no tests/README and no CI configuration at this commit (`tests/testthat.R` itself is a commented-out TODO stub). The verdict is ✗: stage-level example-data tests are met, end-to-end execution, extended-test framework and test-condition documentation are not.

- [commented-out analysis_quickstart() call in tests](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_fragpipe_parser.R#L31-L51)
- [stage-level pipeline test on example data](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L57-L119)
- [tests/testthat.R TODO stub](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat.R#L1-L12)
- [README documented full run](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L112-L141)

## Features detail

**full run without interaction, from a configuration file — unclear.** `analysis_quickstart()` runs the entire pipeline in one non-interactive call (filtering, normalization, DEA, differential detection, exports, QC report), and the README (L112-141) and `examples/example_Klaassen2018_pmid26931375.R` (L29-45) document exactly this scripted usage. However, the row asks for a *configuration file*: parameters are R function arguments typed into a script, and no loader for a parameter file (YAML/JSON/INI/etc.) exists in the code — a repository-wide search for nextflow/snakemake/yaml/json/config-file terms found nothing relevant — and the Docker path is explicitly interactive (the launcher opens RStudio Server on port 3839, msdap_launcher_unix.sh L68-83). Non-interactive full run: offered. From a configuration file: not offered. Hence unclear.

**container image (Docker, Apptainer) — found.** `docker/Dockerfile` builds an `rocker/verse:4.4.0`-based image with all system and R dependencies and installs MS-DAP; launcher scripts pull and run the published image `ftwkoopmans/msdap` with the working directory mounted at `/data`. Documented in README.md L220-241 ("Using containers guarantees the exact same software versions ... users can re-run analyses on any legacy MS-DAP release by simply pulling the respective container version") and in doc/docker.md L111-140. No Apptainer/Singularity definition exists; the row is satisfied by Docker alone.

**pre-execution parameter validation — found.** Before any time-consuming code runs, `analysis_quickstart()` errors on an invalid `output_dir`, checks write access and creates the output directory (quickstart.R L140-165, with the comment at L191 "check if all output files we want to write to are accessible, before running any time-consuming code"), errors if no peptide filter parameter is set (L214-216), rejects datasets with legacy contrast definitions (L140-141; error_legacy_contrast_definitions, sample_metadata.R L487-494), and runs `check_dataset_integrity()` plus a decoy check (L225-230); `check_dataset_integrity()` (exported; dataset.R L64-97) validates the dataset list structure, required properties, tibble schemas and cross-table identifier consistency with diagnostic error messages. The validation entry points are documented by their docstrings in the repository (dataset.R L64-68, sample_metadata.R L487-490).

**re-entry or restart from any step — not found.** The pipeline stages are exposed as individual exported functions (`filter_dataset()`, `dea()`, `differential_detect()`, ...) that operate on a dataset object which can be saved and reloaded (`dataset.RData` is written by every quickstart run), so a user could in principle resume manually; but no re-entry, checkpoint or restart mechanism is implemented or documented, and searches for restart/resume/checkpoint terms across README, doc/ and R/ found no such claim.

**workflow manager integration (Nextflow, Snakemake) — not found.** No Nextflow, Snakemake, CWL or WDL definition, configuration or mention exists anywhere in the repository at this commit.

# Defects noticed

- `tests/testthat/test_pipeline-vs-msqrob.R` L76 calls `msdap::dea(dataset, qval_signif = 0.01, algo_de = "msqrob")`, but `dea()` has no `algo_de` parameter — the documented parameter is `dea_algorithm` (dea.R L140) — so the test contradicts the tool's own documented API. [test L76](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L76), [dea() signature](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L140)
- `docker/msdap_launcher_unix.sh` L48 writes `MSDAP_IMAGE_LOCAL = $(docker images -q ...)` with spaces around `=`, which is not a valid POSIX shell assignment; the local-image check can never work and the script always pulls. [launcher L48-L53](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L48-L53)
- The committed `docker/Dockerfile` depends on build artifacts absent from the repository (`temp/msdap_1.2.3.tar.gz`, `temp/exampledata`, L33-48) and pins msdap 1.2.3 while `DESCRIPTION` states version 1.2.4, so the image cannot be rebuilt from the repository alone as committed. [Dockerfile L33-L48](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/Dockerfile#L33-L48)

# Not run

- The test suite was read, not executed (per review rules), so it was not checked whether the pipeline-vs tests currently pass, e.g. despite the `algo_de` argument mismatch noted under Defects noticed.
- The published Docker image and GitHub release artifacts were not inspected; network access was limited to cloning the given repository, and the Docker build context (`docker/temp/`) is not part of the repository.
- No probes or experiments were run to test rerun behaviour or validation error paths; verdicts rest on reading the tests and source only.