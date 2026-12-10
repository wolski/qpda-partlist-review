---
title: "prepaired — workflow: AI-assisted part review"
author: "QPDA review (AI-assisted, pi / DeepSeek-V4-Flash-DSpark)"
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
  harness: pi
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✓"
      reason: "Tool version (git commit, image ID, Nextflow), the four settings files and the generated Parameter_Files (which include the random seed) are copied to run_history/<timestamp>_newrun/. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✓"
      reason: "The workflow records a documented rerun/reproduce procedure and a fixed, recorded random seed; there is no automated identical-result test, only the documented procedure. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "There are no end-to-end tests that run the workflow on example data; no tests/ directory, no pytest/testthat or CI, and the example folder only shows a single module in a notebook. See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: "found"
      implementation: "nextflow run nextflow.nf (also wrapped by run_pipeline.sh)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1432-L1490"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L505-L512"
    - label: container image (Docker, Apptainer)
      status: "found"
      implementation: "Dockerfile (docker build -t unified_env_all:1.0 .) plus params.container_image in nextflow.config"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Dockerfile#L23-L38"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L471-L503"
    - label: pre-execution parameter validation
      status: "found"
      implementation: "Initialization/Initialize.py read_parameters_file -> error_check.error_check; plus the workflow's mustExist/die checks before the modules run"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L110-L140"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L358-L389"
    - label: re-entry or restart from any step
      status: "found"
      implementation: "Run = <seed step> in Config.txt, with step_status.txt / step_log.txt seed checks in the workflow"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1495-L1605"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L543-L578"
    - label: workflow manager integration (Nextflow, Snakemake)
      status: "found"
      implementation: "nextflow.nf, nextflow.config, run_pipeline.sh"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/run_pipeline.sh#L79-L82"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L505-L512"
  new_features: []
  defects:
    - summary: "The README links to docs/Manual_alpha_version.pdf, which does not exist at this commit; the bundled manual is docs/Manual_PrePAIReD.pdf."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17"
  not_run:
    - "The pipeline was not executed (no Docker/Java/Nextflow in this environment; the skill's ground rules forbid running the tool)."
    - "docs/Manual_PrePAIReD.pdf was not parsed; only the README and in-repo text/TSV documentation were used."
    - "Bit-identical results on rerun were not verified by executing the workflow; the WRK-REP-RERUN verdict rests on the documented procedure and the recorded fixed seed."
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

qpda-review, from the local plugin at `<repository>/skills/qpda-review`.

# Method

- Components cloned: PrePAIReD at `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`.
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD` — exit 0
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` — exit 0
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/PrePAIReD rev-parse HEAD` — `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`
  - Read-only inspection only: `ls`, `find`, `grep`, `rg`, `nl -ba`, `cat`, `head`, `wc`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD is a Nextflow-based preprocessing workflow that runs a full, non-interactive analysis from configuration files, inside a Docker image, with a `Run = <seed step>` mechanism for re-entering from an intermediate step. The feature rows are all found; the reproducibility criteria are largely met (tool version, parameters and the fixed random seed are recorded, and a documented rerun/reproduce procedure exists), but there are no end-to-end tests running the workflow on example data, so the extended-test criterion fails.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✓ | Tool version, settings and the random seed are recorded with the results. See 1. |
| WRK-REP-RERUN | ✓ | A documented rerun/reproduce procedure plus a recorded fixed seed; no automated identical-result test. See 2. |
| WRK-STD-EXTTEST | ✗ | No end-to-end tests run the workflow on example data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | found | [`nextflow run nextflow.nf`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1432-L1490), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L505-L512) |
| container image (Docker, Apptainer) | found | [`Dockerfile`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Dockerfile#L23-L38), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L471-L503) |
| pre-execution parameter validation | found | [`Initialize.py`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L110-L140), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L358-L389) |
| re-entry or restart from any step | found | [`nextflow.nf`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1495-L1605), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L543-L578) |
| workflow manager integration (Nextflow, Snakemake) | found | [`run_pipeline.sh`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/run_pipeline.sh#L79-L82), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L505-L512) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| | |

# Details

## 1. WRK-REP-RECORD: tool version, parameters and random seeds are recorded with the results

The workflow records the provenance of a run in two places. `env_log.txt` / `env_log.pdf` is written by the `ENV_LOG` process and collects the run details collected on the host: Nextflow version and build, session id, command line, profile, run mode, steps, working path, data and metadata paths, git commit/branch/remote, the Docker image name, its unique image ID, digest, creation date and platform, and the compute settings (Docker version, host system, Java, CPUs, memory). The pipeline version (git commit), image, and the four settings files are recorded here.

On success, `workflow.onComplete` calls `writeRunHistory`, which copies the startup settings files (`Config.txt`, `Config_data.txt`, `Config_evaluation.txt`, `Parameters.txt`, and any imputation-procedures file) plus `Parameter_Files/`, `logfile_setup.txt`, `env_log.txt/pdf`, `report.pdf` and `nextflow_trace.txt` into `run_history/<start time>_<newrun|rerun_from_step>/`, and writes `run_info.txt` with the same header lines and SHA-256 checksums of the original data, metadata and (for a rerun) the seed table.

The random seed is part of the recorded parameters. The general parameters file contains `"seed": 42`, and the generated `Parameter_Files/00_GENERAL_Parameters.json` is one of the folders copied into `run_history/`. In addition, every Python module derives its seed via `get_seed(parameters_dict, counter) = parameters_dict["seed"] + counter`, sets `np.random.seed(seed)`, and logs `"Seed was fixed to <seed>"` into the module log; the R modules call `set.seed(parameter_list[["seed"]] + counter)`. So the seed value actually used is recorded both in the parameters and in the step logs.

- [nextflow.nf: env_log header built on the host (git commit, image ID, compute)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1819-L1860)
- [nextflow.nf: writeRunHistory writes run_info.txt and copies the settings + Parameter_Files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L282-L337)
- [nextflow.nf: onComplete copies Parameter_Files and other artifacts into run_history/](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1935-L1952)
- [module_helper.py: get_seed returns seed + counter and sets np.random.seed](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1173-L1190)
- [README.md: Run History and Reproducibility](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L702)

## 2. WRK-REP-RERUN: rerunning with the same inputs and parameters gives identical results, shown by a test or documented procedure

There is no automated test asserting identical results on rerun (there is no tests/ directory, no pytest/testthat code and no CI workflow in the repository), so the criterion is met through a documented procedure rather than a test. The README documents how to rerun from an intermediate step (`Run = <seed step>`) and how to reproduce a run: restore the settings and inputs, confirm the SHA-256 checksums recorded at the start, and use the recorded command, code and image. The `run_info.txt` explicitly instructs the user how to repeat or restart a run from the saved folder. `REPRODUCIBILITY.md` describes the version checks in `image_versions.pdf` (3/3) and `env_log.pdf` (5/5).

Determinism is supported by a fixed, recorded seed: every Python module sets `np.random.seed(seed)` with `seed = parameters_dict["seed"] + counter` and the R modules call `set.seed(parameter_list[["seed"]] + counter)`. The seed is a general parameter (default 42), so it is the same across a rerun that restores the same parameters.

- [nextflow.nf: rerun-from-step seed checks and selection of the start folder](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1495-L1605)
- [README.md: Rerunning from a Step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L543-L578)
- [nextflow.nf: run_info.txt instructions to repeat or restart a run](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L321-L331)
- [REPRODUCIBILITY.md: reproducibility checks of image and run](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/REPRODUCIBILITY.md#L1-L16)
- [module_helper.py: seed is fixed and recorded in the module log](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1431-L1437)

## 3. WRK-STD-EXTTEST: end-to-end tests run the workflow on example data

The repository contains no end-to-end tests that run the workflow. There is no `tests/` directory, no `testthat`/`pytest`/`unittest` code, and no GitHub Actions or other CI workflow (`.github/` is absent). The `example/` folder contains test data (`data_02__test__.tsv`, `data_03__test__.tsv`, `Metadata.tsv`, `id_mapping.tsv`, normalisation parameters) and `Example_normalisation.ipynb`, but the example README describes it as "A small test data set processed in a Jupyter Notebook to highlight an example module call as well as manual use of the module functions", and the notebook exercises a single module (normalisation) manually rather than running the whole workflow. Consequently standards G5.10 (extended tests under a common framework switched on by a flag) and G5.12 (conditions to run extended tests documented in `CONTRIBUTING.md` or `tests/README.md`) are not met; there is no `CONTRIBUTING.md` or `tests/README.md` in the repository.

- [example/README.md: example is a manual single-module notebook](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1)
- [example/Example_normalisation.ipynb: imports a single module and runs the normalisation step manually, not the workflow](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L15-L17)

# Defects noticed

- The README links to `docs/Manual_alpha_version.pdf` in three places (lines 17, 368, 621), but the only manual in `docs/` at this commit is `docs/Manual_PrePAIReD.pdf`; `docs/Manual_alpha_version.pdf` does not exist, so the inline manual links are broken. ([README.md#L17](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17))

# Not run

- The pipeline was not executed (no Docker/Java/Nextflow in this environment; the skill's ground rules forbid running the tool).
- `docs/Manual_PrePAIReD.pdf` was not parsed; only the README and the in-repo text/TSV documentation were used.
- Bit-identical results on rerun were not verified by executing the workflow; the WRK-REP-RERUN verdict rests on the documented procedure and the recorded fixed seed.
