---
title: "msdap — Workflow: AI-assisted part review"
author: "Codex (AI-assisted, codex version unspecified / GPT-6)"
date: 2026-12-08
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
  harness: codex version unspecified
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "WRK-REP-RECORD"
      verdict: "✗"
      reason: "The optional PDF records versions and available command history, but the workflow does not persist resolved settings and random seeds. See 1."
    - criterion: "WRK-REP-RERUN"
      verdict: "✗"
      reason: "Component tests compare repeated calculations, but the full workflow has no repeat-run equality test or documented verification procedure. See 2."
    - criterion: "WRK-STD-EXTTEST"
      verdict: "✗"
      reason: "Example-data tests cover import through statistical results for selected paths, but there is no active full-workflow test through reporting and export. See 3."
  features:
    - label: "full run without interaction, from a configuration file"
      status: "unclear"
      implementation: "analysis_quickstart() in an R script"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L242-L269"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L243-L265"
      note: "The scripted workflow accepts settings as R arguments. No dedicated configuration-file reader was found."
    - label: "container image (Docker, Apptainer)"
      status: "found"
      implementation: "Docker image ftwkoopmans/msdap and msdap_launcher_unix.sh"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L78-L83"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L194-L211"
    - label: "pre-execution parameter validation"
      status: "found"
      implementation: "analysis_quickstart(), filter_dataset()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L209-L229"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/analysis_quickstart.Rd#L88-L97"
    - label: "re-entry or restart from any step"
      status: "unclear"
      implementation: "filter_dataset(), dea(), generate_pdf_report()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L242-L269"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/differential_expression_analysis.md#L82-L107"
      note: "Individual stages are callable and the finished dataset is saved. No documented checkpoint or resume mechanism for arbitrary steps was found."
    - label: "workflow manager integration (Nextflow, Snakemake)"
      status: "not found"
  new_features:
    - label: "full workflow orchestration through an R script"
      implementation: "analysis_quickstart() after import and contrast setup"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L242-L292"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L267-L298"
  defects:
    - summary: "The help section on filtering across all sample groups names filter_within_contrast, but the argument is filter_by_contrast."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/analysis_quickstart.Rd#L123-L131"
    - summary: "The MS-EmpiRe and MSqRob reference tests pass algo_de to dea(), whose current signature uses dea_algorithm."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L45-L50"
  not_run:
    - "Execution of MS-DAP, its examples, tests, and Docker image was outside the qpda-review source-only protocol. Runtime output equality and test pass status were therefore unverified."
    - "Docker registry availability and image contents were not checked. The review used the pinned repository only."
    - "The harness version and individual accountable reviewer were unspecified in the review inputs."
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

qpda-review, from local plugin.

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md && ls -a` (exit 0)
  - `git init -q src/msdap` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 105 'id: workflow' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a` (exit 0)
  - `rg -n 'G5\.(5|10|12)\b' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/msdap checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '498,507p;550,575p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/msdap rev-parse HEAD` (exit 0)
  - `git -C src/msdap ls-files` (exit 0)
  - `rg -n -i 'set.seed|random.seed|sessioninfo|docker|apptainer|singularity|nextflow|snakemake|process_dataset|run_pipeline|restart|resume' src/msdap/R src/msdap/README.md src/msdap/vignettes src/msdap/tests src/msdap/.github` (exit 2)
  - `nl -ba src/msdap/R/quickstart.R` (exit 0)
  - `nl -ba src/msdap/docker/Dockerfile` (exit 0)
  - `nl -ba src/msdap/doc/docker.md` (exit 0)
  - `rg -n -i 'apptainer|singularity|nextflow|snakemake|restart|resume|config(uration)? file|saveRDS|readRDS|sessioninfo|msdap_version|subset_relevant_code' src/msdap/doc src/msdap/R src/msdap/docker src/msdap/man -g '!*.svg'` (exit 0)
  - `nl -ba src/msdap/tests/testthat.R` (exit 0)
  - `nl -ba src/msdap/tests/testthat/helper.R` (exit 0)
  - `nl -ba src/msdap/tests/testthat/test_dea_reproducibility.R` (exit 0)
  - `nl -ba src/msdap/tests/testthat/test_normalization_reproducibility.R` (exit 0)
  - `nl -ba src/msdap/tests/testthat/test_pipeline-vs-msempire.R` (exit 0)
  - `nl -ba src/msdap/tests/testthat/test_pipeline-vs-msqrob.R` (exit 0)
  - `rg -n 'analysis_quickstart|save\(|load\(|params|version|seed|generate_pdf' src/msdap/R/quickstart.R src/msdap/R/report_as_rmarkdown.R src/msdap/inst/rmd/report.Rmd src/msdap/doc/rpackage.md src/msdap/tests/prepare_test_datasets.R src/msdap/examples -g '*.R' -g '*.md' -g '*.Rmd'` (exit 0)
  - `rg -n -i 'analysis_quickstart|extended.tests|skip_on|skip_if|rscript|dataset\.rdata|provenance|reproducib|non.interactive|checkpoint|cached' src/msdap/doc src/msdap/tests src/msdap/R src/msdap/docker src/msdap/README.md -g '*.R' -g '*.md' -g '*.sh'` (exit 0)
  - `rg -n '^' src/msdap/R/quickstart.R -g '*.R'` (exit 0)
  - `rg -n -C 4 'session_info|rcode|commandArgs|history|render\(' src/msdap/R/report_as_rmarkdown.R src/msdap/inst/rmd/report.Rmd` (exit 0)
  - `nl -ba src/msdap/docker/msdap_launcher_unix.sh` (exit 0)
  - `rg -n -C 4 'check_parameter|filter_min_detect|norm_algorithm' src/msdap/R/filter_peptides.R -m 23` (exit 0)
  - `rg -n -C 3 'type == "error"|stop\(' src/msdap/R/util_log.R` (exit 0)
  - `rg -n '^' src/msdap/doc/differential_expression_analysis.md -m 166` (exit 0)
  - `rg -n '^' src/msdap/examples/example_Klaassen2018_pmid26931375.R` (exit 0)
  - `rg -n -i 'nextflow|snakemake|cwl|wdl|apptainer|singularity|config(uration)? file|checkpoint|extended_tests|skip_if|skip_on' src/msdap -g '*.R' -g '*.md' -g '*.Rmd' -g '*.Rd' -g '*.sh' -g '*.ps1'` (exit 1)
  - `rg -n '^(Version|Suggests|Config)|testthat' src/msdap/DESCRIPTION` (exit 0)
  - `rg -n -C 3 'filter_within_contrast|filter_by_contrast|at least 1' src/msdap/man/analysis_quickstart.Rd` (exit 0)
  - `rg -n '^' src/msdap/docker/Dockerfile` (exit 0)
  - `rg -n -C 2 'date:|subtitle:' src/msdap/inst/rmd/report.Rmd` (exit 0)
  - `rg -n -C 3 'dea = function|dea_algorithm.*=' src/msdap/R/dea.R -m 5` (exit 0)
  - `rg -n '^' src/msdap/tests/testthat/test_fragpipe_parser.R -m 65` (exit 0)
  - `rg -n -C 2 'QC report|command history|parameters|analysis_quickstart' src/msdap/doc/userguide.md -m 14` (exit 0)
  - `rg -n -C 2 'msdap_version|PackageVersion' src/msdap/R/util_generic.R -m 4` (exit 0)
  - `rg -n -C 2 'set.seed\(123\)' src/msdap/R/stats_differential_abundance.R -m 3` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP runs filtering, normalization, differential analysis and result export from an imported R dataset. It provides a Docker image and checks selected parameters before analysis. All three criteria have gaps in run provenance, full-workflow rerun verification or end-to-end test coverage.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | The optional PDF records versions and available command history, but the workflow does not persist resolved settings and random seeds. See 1. |
| WRK-REP-RERUN | ✗ | Component tests compare repeated calculations, but the full workflow has no repeat-run equality test or documented verification procedure. See 2. |
| WRK-STD-EXTTEST | ✗ | Example-data tests cover import through statistical results for selected paths, but there is no active full-workflow test through reporting and export. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | unclear | [analysis_quickstart() in an R script](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L242-L269), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L243-L265). The scripted workflow accepts settings as R arguments. No dedicated configuration-file reader was found. |
| container image (Docker, Apptainer) | found | [Docker image ftwkoopmans/msdap and msdap_launcher_unix.sh](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/docker/msdap_launcher_unix.sh#L78-L83), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L194-L211) |
| pre-execution parameter validation | found | [analysis_quickstart(), filter_dataset()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L209-L229), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/analysis_quickstart.Rd#L88-L97) |
| re-entry or restart from any step | unclear | [filter_dataset(), dea(), generate_pdf_report()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L242-L269), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/differential_expression_analysis.md#L82-L107). Individual stages are callable and the finished dataset is saved. No documented checkpoint or resume mechanism for arbitrary steps was found. |
| workflow manager integration (Nextflow, Snakemake) | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| full workflow orchestration through an R script | [analysis_quickstart()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L242-L292), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L267-L298) |

# Details

## 1. WRK-REP-RECORD: Provenance saved with results

The optional PDF prints the installed MS-DAP version and R session information. Its parameter record relies on command history, which the template explicitly says can contain only the call to `source()` when the analysis script is sourced. The renderer tries to read history and can proceed without it.

The workflow saves the processed dataset and exports tables before generating the optional PDF. The export path has no run-level record of all resolved parameter values and seeds. For example, the MS-EmpiRe wrapper sets a fixed seed in code without a corresponding seed field in the workflow output path.

- [Dataset save and optional report](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L259-L287)
- [Version in the report header](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L1-L5)
- [R command history and documented limitations](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L661-L690)
- [R session information](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L699-L717)
- [History capture](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L129-L144)
- [Fixed MS-EmpiRe seed](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L324-L328)

## 2. WRK-REP-RERUN: Identical results on rerun

The normalization and DEA tests repeat component calls between random draws and compare their results. The MS-EmpiRe comparison also explicitly repeats the upstream method with seed 123, which provides fixed-seed evidence relevant to G5.5 at that level. The Docker guide describes reusing a versioned environment and running an example, and it points to a prepared PDF. It provides no comparison procedure for establishing full-run equality, and the component assertions do not compare repeated full-workflow outputs.

- [Normalization repeat-run assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L12-L23)
- [DEA repeat-run assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L17-L27)
- [Fixed-seed reference comparison](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L35-L49)
- [Versioned Docker usage](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L194-L219)
- [Example workflow and prepared report](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L243-L296)

## 3. WRK-STD-EXTTEST: End-to-end example-data test

The MSqRob comparison imports example data, assigns metadata and contrasts, filters with normalization disabled, and asserts properties of differential expression results. The MS-EmpiRe comparison imports an already filtered ExpressionSet and checks its DEA results against a reference. The FragPipe file contains a commented full-workflow example with local paths. The documented Docker example demonstrates the full workflow through output generation for manual use.

The repository has testthat files, but its top-level `test_check()` call is commented out. No active full-workflow test through report and table export, flag to enable such an extended test in a shared test framework (G5.10), or developer instructions specifying its requirements and outputs (G5.12) were found.

- [MSqRob example-data analysis](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L56-L78)
- [MSqRob reference assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L113-L117)
- [MS-EmpiRe analysis](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L45-L50)
- [MS-EmpiRe reference assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L81-L86)
- [Commented FragPipe workflow](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_fragpipe_parser.R#L23-L53)
- [Manual example through export](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/docker.md#L254-L298)
- [Top-level test file](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat.R#L15-L20)

# Defects noticed

- The help section on filtering across all sample groups names filter_within_contrast, but the argument is filter_by_contrast. [Help section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/analysis_quickstart.Rd#L123-L131) [Function signature](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L107-L119)

- The MS-EmpiRe and MSqRob reference tests pass algo_de to dea(), whose current signature uses dea_algorithm. [MS-EmpiRe test](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L45-L50) [MSqRob test](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L67-L78) [DEA signature](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L137-L143)

# Not run

- Execution of MS-DAP, its examples, tests, and Docker image was outside the qpda-review source-only protocol. Runtime output equality and test pass status were therefore unverified.
- Docker registry availability and image contents were not checked. The review used the pinned repository only.
- The harness version and individual accountable reviewer were unspecified in the review inputs.
