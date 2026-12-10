---
title: "prepaired — Workflow: AI-assisted part review"
author: "QPDA review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: workflow
  components:
    - name: PrePAIReD
      repository: "https://github.com/Ralser-lab/PrePAIReD"
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✓"
      reason: "Successful runs save copies of all settings files, generated parameters, git commit, image name and ID, command line, data checksums and the documented random-seed parameter to run_history/. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "A documented rerun procedure exists and a fixed seed is a parameter, but no test and no documented statement show that rerunning yields identical results; the repository contains no test suite at all. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "No end-to-end tests exist; the example folder holds one small dataset and a single-module notebook, and there is no test framework or CI configuration. See 3."
  features:
    - label: "full run without interaction, from a configuration file"
      status: "found"
      implementation: "`nextflow run nextflow.nf`, driven by Config_data.txt, Config.txt, Config_evaluation.txt and Parameters.txt in the working directory"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1436-L1493"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L505-L516"
    - label: "container image (Docker, Apptainer)"
      status: "found"
      implementation: "Dockerfile building `unified_env_all:1.0`; selected via `params.container_image` and `docker.enabled` in nextflow.config"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Dockerfile#L23-L26"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L471-L485"
    - label: "pre-execution parameter validation"
      status: "found"
      implementation: "Initialize.py (run_error_check = True) calling error_check.error_check for every parameter, executed by the INIT_PARAMS task before any module runs"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L240-L283"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L1-L11"
    - label: "re-entry or restart from any step"
      status: "found"
      implementation: "`Run = <seed step>` entry in Config.txt; the workflow validates the seed folder's step_status.txt / step_log.txt and restarts from that step"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1495-L1584"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L543-L562"
    - label: "workflow manager integration (Nextflow, Snakemake)"
      status: "found"
      implementation: "The tool is itself a Nextflow workflow (nextflow.nf, DSL 2) run through nextflow.config"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1-L1"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L13-L15"
  new_features:
    - label: "automatic retry of killed tasks with increased memory"
      implementation: "errorStrategy retry on exit 137/139/143 with a per-attempt memory ramp in nextflow.config"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.config#L106-L109"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L533-L537"
    - label: "run-history archive of settings and environment"
      implementation: "writeRunHistory() writes run_history/<timestamp>_<newrun|rerun_from_step>/ with settings copies, run_info.txt, logs and trace after a successful run"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L296-L337"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701"
  defects:
    - summary: "README links to docs/Manual_alpha_version.pdf, but the repository contains docs/Manual_PrePAIReD.pdf; the linked manual does not exist at this commit"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17-L17"
    - summary: "Initialize.py exits with code 0 (success) after logging a module parameter-validation error (###ERROR###); the task only fails because the INIT_PARAMS script separately greps logfile_setup.txt for ###ERROR### and exits 100"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L176-L184"
  not_run:
    - "The pipeline, Initialize.py, error_check.py and all module code were read, not executed or installed (skill rule: never run the tool's code)."
    - "docs/Manual_PrePAIReD.pdf is a binary PDF and was not read; documentation verdicts for the workflow rely on README.md, REPRODUCIBILITY.md and code comments."
    - "image_versions/image_versions_unified_env_all_1.0.pdf was not read (binary PDF)."
    - "Whether the pinned base-image digest in the Dockerfile resolves, and whether the prebuilt ghcr.io image exists, was not checked (no docker available/allowed)."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: workflow
> Components, each to be cloned at the given version:
> - PrePAIReD: https://github.com/Ralser-lab/PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (skill directory `<repository>/skills/qpda-review`).

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD` — 0
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` — 0
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` — 0
  - `git -C src/PrePAIReD rev-parse HEAD` — 0 (5269d1639d8ce5c39d3073b47224da1f4b5d1df4)
  - Read-only inspection commands (`ls`, `wc`, `grep -n`, `nl -ba`, `find`, `head`, `cat`, `git status --porcelain`, `git ls-files`) — all exit 0 except two: a `find` with `-o` and no `-print` (exit 1, no matches printed) and one `grep` chain whose first pattern had no matches (exit 1); both are noted in the body where relevant.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD is a Nextflow-based preprocessing workflow for MS-based bottom-up proteomics, run non-interactively from configuration files inside a Docker container, with a documented restart-from-step mechanism and an extensive run-history/reproducibility record. The reproducibility recording is strong (✓): successful runs archive settings, parameters, git commit, image identity and data checksums, and a random seed is a fixed, documented parameter. However, the repository contains no test suite at all, so neither the reproducibility-of-rerun criterion nor the end-to-end-test criterion is met (both ✗): rerunning is documented as a procedure, but identity of results is never claimed or demonstrated, and no test exercises the workflow on example data.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✓ | Settings copies, generated parameters, git commit, image name/ID, command line, data checksums and the seed parameter are recorded with every successful run. See 1. |
| WRK-REP-RERUN | ✗ | Rerun procedure is documented and the seed is fixed, but no test or documented statement shows identical results; no test suite exists. See 2. |
| WRK-STD-EXTTEST | ✗ | No end-to-end tests on example data; the example folder holds one dataset and a single-module notebook; no test framework or CI. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | found | [`nextflow run nextflow.nf` driven by Config_data.txt / Config.txt / Parameters.txt](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1436-L1493), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L505-L516) |
| container image (Docker, Apptainer) | found | [Dockerfile + `params.container_image`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Dockerfile#L23-L26), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L471-L485) (Docker only; no Apptainer/Singularity support found in the repository) |
| pre-execution parameter validation | found | [Initialize.py `run_error_check` → error_check.error_check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L240-L283), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L1-L11) |
| re-entry or restart from any step | found | [`Run = <seed step>` in Config.txt](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1495-L1584), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L543-L562) |
| workflow manager integration (Nextflow, Snakemake) | found | [Nextflow workflow (DSL 2)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1-L1), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L13-L15) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| automatic retry of killed tasks with increased memory | [`errorStrategy` retry on 137/139/143 with memory ramp](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.config#L106-L109) |
| run-history archive of settings and environment | [`writeRunHistory()`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L296-L337) |

# Details

## 1. WRK-REP-RECORD: version, parameters and seed recorded with results

The workflow captures the four settings files (Config.txt, Config_data.txt, Config_evaluation.txt, Parameters.txt) plus any imputation-procedures file at the start of every run ([nextflow.nf L1781-L1790](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1781-L1790)). After a successful run, `workflow.onComplete` writes them, together with the generated `Parameter_Files/`, `logfile_setup.txt`, `env_log.txt/pdf`, the final `report.pdf` and the Nextflow trace, into `run_history/<timestamp>_<newrun|rerun_from_step>/` via `writeRunHistory()` ([nextflow.nf L1935-L1953](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1935-L1953), [L296-L337](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L296-L337)).

The version is recorded in `run_info.txt` and `env_log.txt`: git commit, branch, remote, uncommitted changes, Docker image name, image ID and digest, Nextflow version, command line and SHA-256 checksums of the original data, metadata and rerun seed table ([nextflow.nf L1803-L1817](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1803-L1817), [L1819-L1845](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1819-L1845)). The random seed is a documented GENERAL parameter (`seed`, int, default 42, range [1, ∞), "seed used for random states", [Parameter_Overview.tsv L6](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L6-L6)) present in the example parameters file ([00_GENERAL_Parameters.json L6](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/00_GENERAL_Parameters.json#L6-L6)) and used as `random_state` in the correction module ([module_correction.py L79](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L79-L79)); because Parameters.txt and Parameter_Files/ are archived with every run, the seed used is recorded with the results. The README documents this under "Run History and Reproducibility" ([README.md L695-L701](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701)).

- [nextflow.nf — captureSettings call](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1784-L1790)
- [nextflow.nf — writeRunHistory](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L296-L337)
- [nextflow.nf — onComplete saves history](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1935-L1953)
- [README.md — Run History and Reproducibility](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701)

## 2. WRK-REP-RERUN: rerunning with identical results

The tool provides a documented procedure for repeating a run: `run_info.txt` in each history folder tells the user to copy the settings files back and restart ([nextflow.nf L321-L329](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L321-L329)), and the README's "Run History and Reproducibility" section says to "restore the applicable settings and inputs, confirm the available checksums, and use the recorded command, code, and image" ([README.md L695-L701](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701)). REPRODUCIBILITY.md documents release-time reproducibility checks (image PDF 3/3, run PDF 5/5) ([REPRODUCIBILITY.md L1-L10](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/REPRODUCIBILITY.md#L1-L10)).

But the criterion asks that identical results be *shown by a test or documented procedure*, and what is documented is how to rerun, not that the rerun reproduces the same numbers. Nothing in the repository claims bit-identical or equivalent outputs across reruns, and no test demonstrates it: the repository has no test suite at all (no `tests/` directory, no CI configuration — `find` for `*test*` matched only the environment file and two example data files named `*_test_*.tsv`). The cited standard G5.5 ("Correctness tests should be run with a fixed random seed") is therefore unmet: although a fixed seed exists as a parameter (see 1), there are no correctness tests to run it in. Half met — documented rerun procedure yes, demonstrated identity no — so the verdict is ✗.

- [README.md — Run History and Reproducibility](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701)
- [REPRODUCIBILITY.md — release reproducibility checks](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/REPRODUCIBILITY.md#L1-L10)
- [nextflow.nf — repeat-this-run instructions in run_info.txt](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L321-L329)

## 3. WRK-STD-EXTTEST: end-to-end tests on example data

The repository contains no test framework, no test directory and no CI configuration. The only example material is `example/`, whose README describes it as "A small test data set processed in a Jupyter Notebook to highlight an example module call as well as manual use of the module functions" ([example/README.md L1](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1-L1)); the notebook (`Example_normalisation.ipynb`) exercises a single module (normalisation) manually, not the workflow end to end. There is no flag-gated extended-test suite (G5.10) and no developer documentation of test conditions (G5.12, e.g. a `CONTRIBUTING.md` or `tests/README.md` — neither exists). The tool claims the workflow part (it *is* a workflow), so the criterion is judged against its design: ✗.

- [example/README.md — scope of the example](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1-L1)
A `find` over the checkout for `*test*`, `*.yml` and `*.yaml` matched only `environment.yml`, `example/data_02__test__.tsv` and `example/data_03__test__.tsv`; there is no `tests/` directory, no CI configuration and no `CONTRIBUTING.md` at this commit.

# Defects noticed

- The README links the manual as `docs/Manual_alpha_version.pdf` in three places ([L17](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17-L17), [L368](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L368-L368), [L621](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L621-L621)), but the repository at this commit contains `docs/Manual_PrePAIReD.pdf`; the linked file does not exist.
- `Initialize.py` catches module parameter-validation errors, writes `###ERROR###` to the log, then calls `sys.exit(0)` — a success exit code ([Initialize.py L176-L184](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L176-L184)). The overall design still fails the run, because the INIT_PARAMS task greps `logfile_setup.txt` for `###ERROR###` and exits 100 ([nextflow.nf L530-L539](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L530-L539)), but the exit code of the validation script itself contradicts its documented purpose ("checks parameters and values from the user input", [error_check.py L497-L518](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L497-L518)).
- No instructions addressed to reviewers or AI agents were found in the repository.

# Not run

- The pipeline, `Initialize.py`, `error_check.py` and all module code were read, not executed or installed (skill rule: never run the tool's code); no test was run.
- `docs/Manual_PrePAIReD.pdf` and `image_versions/image_versions_unified_env_all_1.0.pdf` are binary PDFs and were not read; the workflow documentation judgments rest on README.md, REPRODUCIBILITY.md, code comments and the one-line Initialization/README.md.
- Whether the pinned base-image digest in the Dockerfile resolves and whether the prebuilt `ghcr.io/ralser-lab/preprocessing:1.0` image exists was not checked (no Docker, and no network beyond cloning).
- The example notebook `example/Example_normalisation.ipynb` was located but its cell contents were not reviewed in detail; its stated scope (single module, manual) comes from `example/README.md`.