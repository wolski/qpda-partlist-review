---
title: "prepaired — Workflow: AI-assisted part review"
author: "qpda reviewer (AI-assisted, claude-code (version not recorded) / claude-opus-5-5)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: workflow
  components:
    - name: PrePAIReD
      repository: https://github.com/Ralser-lab/PrePAIReD
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✓"
      reason: "Every run writes env_log.txt (git commit, uncommitted diff, Nextflow version, Docker image name and ID, package versions); parameters including the seed go to Parameter_Files and step logs, and successful runs are archived in run_history/ with input SHA-256 checksums. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "Seeds are fixed per module and a procedure for repeating a run is documented, but no test and no documented procedure shows that a rerun gives identical results (output tables are not checksummed or compared). See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "The repository has no test suite and no CI; the example folder is a notebook demonstrating single-module use, not an end-to-end test of the Nextflow workflow. See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: "found"
      implementation: "nextflow run nextflow.nf (reads Config_data.txt, Config.txt with Run/Order, Parameters.txt, Config_evaluation.txt); run_pipeline.sh wrapper"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1432-L1493"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L505-L516"
    - label: container image (Docker, Apptainer)
      status: "found"
      implementation: "Dockerfile (image unified_env_all, base pinned by digest); nextflow.config params.container_image and docker.enabled; prebuilt ghcr.io/ralser-lab/preprocessing:1.0 referenced"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Dockerfile#L23-L56"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L471-L499"
    - label: pre-execution parameter validation
      status: "found"
      implementation: "INIT_PARAMS process runs Initialization/Initialize.py, which calls error_check.error_check on every parameter (type, allowed values/ranges, file and column existence, flag-dependent completeness) before any module runs; the workflow aborts on ###ERROR###"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L110-L188"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/README.md#L1"
    - label: re-entry or restart from any step
      status: "found"
      implementation: "Config.txt 'Run = <step folder>' starts a new branch from a saved step folder, gated by step_status.txt"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1496-L1587"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L543-L562"
    - label: workflow manager integration (Nextflow, Snakemake)
      status: "found"
      implementation: "Nextflow DSL2 workflow nextflow.nf with processes ENV_LOG, INIT_PARAMS, RUN_ALL_MODULES, plus nextflow.config"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1870-L1921"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L11-L13"
  new_features:
    - label: "per-run history archive of settings, environment record and input checksums"
      implementation: "run_history/<timestamp>_newrun|rerun_from_<step>/ written by writeRunHistory in workflow.onComplete"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L282-L337"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701"
    - label: "automatic retry with increased memory after out-of-memory exits"
      implementation: "nextflow.config errorStrategy retry on exit 137/139/143, memory stepped up to --max_memory"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.config#L50-L148"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L533-L537"
  defects:
    - summary: "README links the manual as docs/Manual_alpha_version.pdf, which does not exist at this commit (the manual is docs/Manual_PrePAIReD.pdf)."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17"
    - summary: "Manual §2.2.4.2 says old environment logs are moved to timestamped directories; the code deletes env_log.txt/env_log.pdf at the start of each run and archives them only for successful runs, so a failed run's env_log is lost at the next run."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1862-L1866"
    - summary: "Manual §2.2.5.2 says to restart from a prior step with 'nextflow run nextflow.nf -resume'; the README and code implement restart via 'Run = <step folder>' in Config.txt."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L543-L547"
  not_run:
    - "No part of the tool was installed, built or executed (by design of the review): the Docker image, the Nextflow workflow and the reproducibility PDFs were not produced, so whether reruns are bit-identical in practice was not checked."
    - "docs/Manual_PrePAIReD.pdf (107+ pages) was only read in part (pages 1-4, 14-15); other manual sections were not checked."
    - "The prebuilt registry image ghcr.io/ralser-lab/preprocessing:1.0 was not pulled or inspected (network limited to cloning the tool)."
    - "The YAML front matter was checked by reading only; a parser check (python yaml.safe_load) was blocked by the harness's permission prompt."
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

qpda-review, from local plugin (qpda-partlist-review) at commit unknown.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD && git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4 && git -C src/PrePAIReD checkout -q --detach FETCH_HEAD && git -C src/PrePAIReD rev-parse HEAD` (0)
  - `find src/PrePAIReD -not -path "*/.git/*" -type f` (0)
  - `nl -ba src/PrePAIReD/README.md` (0); `nl -ba src/PrePAIReD/REPRODUCIBILITY.md` (0); `nl -ba src/PrePAIReD/run_pipeline.sh` (0); `nl -ba src/PrePAIReD/nextflow.nf` (0); `nl -ba src/PrePAIReD/nextflow.config` (0); `nl -ba src/PrePAIReD/Initialization/Initialize.py` (0)
  - `grep -n -i -E "seed|version|run_info|sha256|checksum|error_check|validat|^process|^workflow|commit|env_log" src/PrePAIReD/nextflow.nf` (0)
  - `sed -n 205,340p`, `sed -n 415,575p`, `sed -n 1432,1600p` on src/PrePAIReD/nextflow.nf (0)
  - `nl -ba src/PrePAIReD/nextflow.nf | sed -n <range>p` for ranges 340-412, 920-965, 1652-1740, 1740-1870, 1870-1920, 1920-1965 (0)
  - `grep -n -E "^def |raise|###ERROR###" src/PrePAIReD/Initialization/error_check.py` (0)
  - `wc -l` on error_check.py, parameter_generation.py, READMEs, Dockerfile, nextflow.config (0)
  - `cat src/PrePAIReD/Initialization/README.md src/PrePAIReD/example/README.md` (0)
  - `grep -rn -i -E "random_state|np\.random\.seed|set\.seed|random\.seed|default_rng|seed *=" src/PrePAIReD --include=...` (0)
  - `grep -rln -i -E "pytest|testthat|unittest|EXTENDED_TESTS" src/PrePAIReD` (0; only .gitignore matched)
  - `grep -n -E "def get_seed|seed" src/PrePAIReD/modules_python/module_helper.py` (0); `nl -ba ... module_helper.py | sed -n 1170,1192p` and `1425,1440p` (0)
  - `grep -n -i "seed"` on Parameter_Overview.tsv, example 00_GENERAL_Parameters.json, dict_parameters.json, parameter_generation.py, Method_description.tsv (0)
  - `grep -n -E "writeRunHistory|captureSettings\(|onComplete|workflow.success" src/PrePAIReD/nextflow.nf` (0)
  - `grep -n -E "process INIT_PARAMS|..." src/PrePAIReD/nextflow.nf` (0)
  - `grep -n -E "^FROM|^ARG|^COPY|..." src/PrePAIReD/Dockerfile` (0); `nl -ba src/PrePAIReD/Dockerfile | sed -n 1,60p` (0)
  - Read of docs/Manual_PrePAIReD.pdf pages 1-4 and 14-15 (file viewer)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD is built as a Nextflow DSL2 workflow that runs the whole preprocessing chain non-interactively inside a digest-pinned Docker image, from configuration files, with up-front parameter validation and restart from any saved step folder; all five workflow feature rows are found. Run provenance is thorough (git commit and diff, image ID, package versions, settings, seeds, input checksums), so WRK-REP-RECORD is met, but the repository contains no tests at all, so neither end-to-end testing nor demonstrated rerun identity is met.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✓ | env_log.txt records code version, image and package versions; parameters and seeds are saved with the step outputs and archived in run_history/. See 1. |
| WRK-REP-RERUN | ✗ | Seeds fixed and a repeat procedure documented, but no test or documented check shows that reruns give identical results. See 2. |
| WRK-STD-EXTTEST | ✗ | No test suite, no CI, no end-to-end test on example data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | found | [`nextflow run nextflow.nf` reading Config.txt / Config_data.txt / Parameters.txt](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1432-L1493), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L505-L516) |
| container image (Docker, Apptainer) | found | [Dockerfile, base pinned by digest](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Dockerfile#L23-L56), [nextflow.config container setting](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.config#L33-L47), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L471-L499) |
| pre-execution parameter validation | found | [Initialize.py error check per parameter](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L110-L188), [INIT_PARAMS aborts on ###ERROR###](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L490-L540), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/README.md#L1) |
| re-entry or restart from any step | found | [`Run = <step folder>` with step_status check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1496-L1587), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L543-L562) |
| workflow manager integration (Nextflow, Snakemake) | found | [Nextflow processes ENV_LOG → INIT_PARAMS → RUN_ALL_MODULES](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1870-L1921), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L11-L13) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| per-run history archive of settings, environment record and input checksums | [writeRunHistory → run_history/](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L282-L337) |
| automatic retry with increased memory after out-of-memory exits | [nextflow.config memory and errorStrategy](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.config#L50-L148) |

# Details

## 1. WRK-REP-RECORD: version, parameters and seeds are recorded

Before any processing, the workflow collects on the host the pipeline git commit, branch, remote and any uncommitted diff, the Docker image name, image ID, digest and creation date, the Nextflow version, session, command line and profile, and passes them to the `ENV_LOG` process, which writes `env_log.txt` (and a PDF) into the working folder together with the package versions collected inside the container by `environment_versions`; `INIT_PARAMS` only starts after this. Parameters: `Initialize.py` converts `Parameters.txt` into per-module JSON files in `Parameter_Files/`. The seed is a general parameter (`seed`, default 42) and each module sets `seed + counter` and writes "Seed was fixed to …" into its step log. On success, `writeRunHistory` copies Config.txt, Config_data.txt, Config_evaluation.txt, Parameters.txt, env_log, Parameter_Files, the setup log, the report and the Nextflow trace into `run_history/<timestamp>_…/` with a `run_info.txt` including SHA-256 checksums of the original data, metadata and rerun seed table. Tool version, parameters and seeds are therefore all recorded with the results. (Run history is only written for successful runs, which is the documented design.)

- [Host-side run record: git commit, diff, image ID, checksums](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1745-L1859)
- [ENV_LOG process writes env_log.txt](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L340-L412)
- [writeRunHistory and run_info.txt](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L205-L337)
- [Run history written in onComplete](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1923-L1965)
- [Seed = seed + counter](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1173-L1190)
- [Seed set and logged per module](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1431-L1439)
- [README: Run History and Reproducibility](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701)
- [REPRODUCIBILITY.md: image and run records](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/REPRODUCIBILITY.md#L1-L10)

## 2. WRK-REP-RERUN: rerun identity is not shown

The design supports reruns: modules seed their random generators deterministically (Python `np.random.seed(seed + counter)`, R `set.seed(parameter_list[["seed"]] + counter)`), the base image is pinned by digest, and the README describes how to repeat a run ("restore the applicable settings and inputs, confirm the available checksums, and use the recorded command, code, and image"). REPRODUCIBILITY.md describes release checks, but those concern the environment record ("3/3" image checks, "5/5" run checks), not the results. No test exists (see 3), output tables are not checksummed in `run_info.txt` (only inputs are), and no documented procedure compares the outputs of two runs. G5.5 (correctness tests with a fixed random seed) is not met because there are no correctness tests. Met: deterministic seeding and a documented repeat procedure; not met: any test or documented check that a rerun gives identical results.

- [README: how to repeat a run (inputs checksummed, outputs not)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L697-L701)
- [run_info.txt contents: checksums of inputs only](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1791-L1817)
- [REPRODUCIBILITY.md: release checks are environment checks](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/REPRODUCIBILITY.md#L99-L120)
- [Base image pinned by digest](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Dockerfile#L5-L26)

## 3. WRK-STD-EXTTEST: no end-to-end tests

A full file listing of the checkout shows no `tests/` directory, no `test_*.py`, no testthat files and no CI configuration (no `.github/`); a search for `pytest|testthat|unittest|EXTENDED_TESTS` matched only `.gitignore`. The `example/` folder holds a small data set and a Jupyter notebook that, per its README, demonstrates "an example module call as well as manual use of the module functions"; it does not run the Nextflow workflow end to end and makes no assertions. There is thus no extended test switched on by a flag (G5.10) and no developer documentation of test conditions (G5.12).

- [example/README.md: notebook demonstrates module use](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1)
- [README: no testing section; run instructions only](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L21-L39)

# Defects noticed

- README links the manual as `docs/Manual_alpha_version.pdf` (lines 17, 368, 621), which does not exist at this commit; the manual is `docs/Manual_PrePAIReD.pdf`. [README.md#L17](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17)
- Manual §2.2.4.2 (page 14) says old environment logs are moved to timestamped directories; the code deletes `env_log.txt`/`env_log.pdf` at the start of every run and archives them only for successful runs, so the env log of a failed run is lost at the next run. [nextflow.nf#L1862-L1866](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1862-L1866)
- Manual §2.2.5.2 (page 15) says to restart from a prior step with `nextflow run nextflow.nf -resume`; the README and code implement restart via `Run = <step folder>` in Config.txt. [README.md#L543-L547](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L543-L547)

# Not run

- No part of the tool was installed, built or executed (by design of the review): the Docker image, the Nextflow workflow and the reproducibility PDFs were not produced, so whether reruns are bit-identical in practice was not checked.
- docs/Manual_PrePAIReD.pdf (107+ pages) was only read in part (pages 1-4, 14-15); other manual sections were not checked.
- The prebuilt registry image ghcr.io/ralser-lab/preprocessing:1.0 was not pulled or inspected (network limited to cloning the tool).
- The YAML front matter was checked by reading only; a parser check (python yaml.safe_load) was blocked by the harness's permission prompt.
