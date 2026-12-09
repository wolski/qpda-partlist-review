---
title: "msdap — Workflow: AI-assisted part review"
author: "Reviewer (AI-assisted, pi / DeepSeek-V4-Flash-DSpark)"
date: "2026-12-08"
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
  harness: pi
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "The PDF report records the tool version and the user's parameters, but the random seeds used internally are not recorded with the results. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✓"
      reason: "Reproducibility tests rerun DEA and normalisation several times with random draws in between and assert identical results; the stochastic algorithms hardcode seeds. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "Tests run pipeline components on example data, but there is no end-to-end test of the full analysis_quickstart workflow, no extended-test switch, and no developer documentation of test conditions. See 3."
  features:
    - label: "full run without interaction, from a configuration file"
      status: "unclear"
      implementation: "analysis_quickstart()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L107-L293"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L112-L131"
      note: "analysis_quickstart() runs the whole pipeline non-interactively in one R call, but all settings are passed as R function arguments; I found no configuration file (YAML/JSON/INI or similar) that drives a run, so the 'from a configuration file' part is only partly matched and I could not decide."
    - label: "container image (Docker, Apptainer)"
      status: "found"
      implementation: "docker/Dockerfile builds the image; docker/msdap_launcher_unix.sh and docker/msdap_launcher_windows.ps1 run the container; docs use docker pull ftwkoopmans/msdap:<version>"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/Dockerfile#L1-L53"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L14-L22 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L220-L241"
    - label: "pre-execution parameter validation"
      status: "found"
      implementation: "analysis_quickstart() (output_dir type/write-access checks, filter-parameter check, dataset integrity check, decoy check) and dea() input validation"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L143-L230 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L140-L174"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L197-L265"
    - label: "re-entry or restart from any step"
      status: "not found"
    - label: "workflow manager integration (Nextflow, Snakemake)"
      status: "not found"
  new_features: []
  defects:
    - summary: "The launcher script assigns MSDAP_IMAGE_LOCAL with spaces around '=', which is not a valid shell assignment, so the local-image check does not work as documented."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L48"
    - summary: "Version inconsistency: DESCRIPTION declares 1.2.4 while the Dockerfile and launcher script pin MS-DAP 1.2.3."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/DESCRIPTION#L6 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/Dockerfile#L36 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L6"
  not_run:
    - "The tool, its dependencies and its tests were not installed or executed (read-only review per the skill ground rules)."
    - "The Docker image referenced in the documentation (ftwkoopmans/msdap:1.0.3 / :1.2.3) was not pulled or inspected; network use was limited to cloning the repository."
    - "The launcher scripts were not executed, so the invalid shell assignment defect was identified by reading the file, not by running it."
    - "Whether the testthat tests actually pass (e.g. test_dea_reproducibility, test_pipeline-vs-msqrob) could not be verified without running them."
    - "Whether analysis_quickstart yields identical results across a full run (including report generation) is not covered by a test in the repository, so it was not checked."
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

qpda-review, from a local plugin at `<repository>/skills/qpda-review` (no upstream repository URL recorded).

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a`.
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD && git -C src/msdap rev-parse HEAD` → `8af39053b3b0df82601ee63d75eda275b7cedf6a` (exit 0)
  - Read-only inspection only: `ls`, `find`, `grep`, `rg`, `nl -ba`, `sed -n`, `wc`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP runs a full analysis through the single entry point `analysis_quickstart()`, which performs filtering, normalisation, DEA and report generation in one non-interactive R call, and it ships a Docker image plus launcher scripts for a containerised, reproducible run. The workflow is therefore reproducible and containerised, but it is driven by R function arguments rather than a configuration file, offers no restart-from-a-step mechanism, and its test suite exercises pipeline components on example data rather than the full workflow end-to-end, so the reproducibility-recording and end-to-end-test criteria are only partly met.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Tool version and user parameters are recorded in the PDF report, but the random seeds used internally are not recorded with the results. See 1. |
| WRK-REP-RERUN | ✓ | Reproducibility tests rerun DEA and normalisation several times with random draws in between and assert identical results; the stochastic algorithms hardcode seeds. See 2. |
| WRK-STD-EXTTEST | ✗ | Tests run pipeline components on example data, but there is no end-to-end test of the full `analysis_quickstart` workflow, no extended-test switch, and no developer documentation of test conditions. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | unclear | [analysis_quickstart()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L107-L293), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L112-L131); no configuration file found |
| container image (Docker, Apptainer) | found | [Dockerfile](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/Dockerfile#L1-L53), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L14-L22) |
| pre-execution parameter validation | found | [analysis_quickstart() parameter checks](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L143-L230), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L197-L265) |
| re-entry or restart from any step | not found | |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

None.

# Details

## 1. WRK-REP-RECORD: version and parameters are recorded, but not the random seeds

The generated PDF report records the MS-DAP version in its subtitle, the R session (system and package versions), the pipeline log, and the R command history that contains the user's parameter settings.

- [report.Rmd subtitle records the version](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L1-L13): `subtitle: "version: r msdap::msdap_version()"`.
- [report.Rmd 'R command history' section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L660-L692) documents the parameters/settings used, with the caveat that it only works if the script is run line-by-line rather than via `source()`.
- [report.Rmd 'R session info' section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L697-L723) shows the system and package versions.
- [report.Rmd log section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L617-L657) prints the pipeline log into the report.

However, the random seeds that the stochastic DEA algorithms use are hardcoded in the code and are not written to the report or any output file. A search of the report template and the `doc/` vignettes for the word "seed" returned no match.

- [de_msempire() hardcodes set.seed(123)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L320-L326), and [de_msqrobsum_msqrob() also sets set.seed(123)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L405-L410).
- [permute_ab() hardcodes set.seed(1234)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L437-L443) for the bootstrap fold-change threshold.

So the criterion is half met: version and parameters are recorded with the results, but the seeds are not. Because there is no "partial" verdict, this is ✗.

## 2. WRK-REP-RERUN: rerunning gives identical results, shown by tests

The test suite demonstrates that the stochastic parts of the pipeline are reproducible when rerun with the same inputs. Each test reruns the computation several times and inserts a random draw (`rnorm(1)`) between runs to ensure the result does not depend on the RNG state.

- [test_dea_reproducibility.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L17-L29) runs eBayes, MSqRob and MS-EmpiRe three times each and asserts identical protein_id, log2 fold-change and q-value.
- [test_normalization_reproducibility.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L12-L26) runs every normalisation algorithm three times and asserts identical results.
- [test_pipeline-vs-msempire.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L36-L41) asserts that MS-EmpiRe's p-values are identical when `set.seed(123)` is used, and the corresponding MS-DAP path hardcodes that seed (see 1).
- [test_pipeline-vs-msqrob.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L68-L76) runs the MS-DAP filter + DEA path on the MSqRobSum example dataset and asserts equality with the reference package's output.

Because the stochastic algorithms hardcode their seeds and the tests confirm identical results on repeated runs, this criterion is met.

## 3. WRK-STD-EXTTEST: component tests exist, but no full end-to-end workflow test and no extended-test framework

The tests do run on example data and exercise substantial parts of the pipeline (import → filter → DEA, and normalisation), comparing the output to reference packages. But none of them call `analysis_quickstart()`, the documented full-workflow entry point, so the complete end-to-end run (including report generation and output tables) is not tested. The cited standards G5.10 and G5.12 are also not met.

- The pipeline-component tests are [test_pipeline-vs-msqrob.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L68-L76) (which calls `msdap::filter_dataset()` and `msdap::dea()`), [test_pipeline-vs-msempire.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L45-L48), [test_dea_reproducibility.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L1-L30) and [test_normalization_reproducibility.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L1-L29). The full-run entry point `analysis_quickstart()` is not invoked by any test.
- The other test files in `tests/testthat/` ([test_filtering.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_filtering.R#L1-L4), [test_normalization.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization.R#L1-L4), [test_fragpipe_parser.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_fragpipe_parser.R#L1-L4)) are almost entirely commented out.
- No `CONTRIBUTING.md` or `tests/README.md` exists, and no extended-test flag (e.g. an environment-variable switch per G5.10) is used; `grep` for `extended`/`skip_on_cran`/`Sys.getenv` in the test tree returned no match.

The criterion is therefore only partly met (component tests on example data exist), and since the full end-to-end workflow is not tested and the G5.10/G5.12 extended-test framework is absent, this is ✗.

# Defects noticed

- [docker/msdap_launcher_unix.sh#L48](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L48) assigns `MSDAP_IMAGE_LOCAL = $(...)` with spaces around `=`. In a POSIX shell this is not an assignment, so the variable is never set and the local-image check described in [doc/docker.md](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L162-L170) ("the launcher script will automatically download the MS-DAP container (if needed)") does not behave as documented.
- [DESCRIPTION#L6](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/DESCRIPTION#L6) declares version 1.2.4, while the [Dockerfile#L36](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/Dockerfile#L36) installs `msdap_1.2.3.tar.gz` and the [launcher script pins VERSION="1.2.3"](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L6); the container assets do not match the package version.

# Not run

- The tool, its dependencies and its tests were not installed or executed (read-only review per the skill ground rules).
- The Docker image referenced in the documentation (`ftwkoopmans/msdap:1.0.3` / `:1.2.3`) was not pulled or inspected; network use was limited to cloning the repository.
- The launcher scripts were not executed, so the invalid shell assignment defect was identified by reading the file, not by running it.
- Whether the testthat tests actually pass (e.g. `test_dea_reproducibility`, `test_pipeline-vs-msqrob`) could not be verified without running them.
- Whether `analysis_quickstart()` yields identical results across a full run (including report generation) is not covered by a test in the repository, so it was not checked.
