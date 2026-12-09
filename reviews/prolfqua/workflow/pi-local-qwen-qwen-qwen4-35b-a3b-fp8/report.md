---
title: "prolfqua — Workflow: AI-assisted part review"
author: "QPDA unattended review run (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: prolfqua
  part: workflow
  components:
    - name: prolfqua
      repository: https://github.com/fgcz/prolfqua
      version: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
      commit: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
    - name: prolfquapp
      repository: https://github.com/prolfqua/prolfquapp
      version: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
      commit: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✓"
      reason: "Tool version, run parameters and inputs are recorded with the results; the documented workflow path has no stochastic step, so there is no seed to record. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "No test or documented procedure shows that rerunning the workflow with the same inputs and parameters gives identical results. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✓"
      reason: "An end-to-end test drives the full CLI workflow on the bundled simulated example data under the shared testthat framework; the extended-test flag and developer documentation cited by G5.10/G5.12 exist in prolfqua. See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: "found"
      implementation: "prolfqua_dea.sh, which runs inst/application/CMD_DEA_V2.R: an optparse command-line script that reads a YAML configuration file (get_config, sync_opt_config) and runs the full pipeline non-interactively via run_dea"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L95-L134, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfqua_dea.sh#L1-L17"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131"
    - label: container image (Docker, Apptainer)
      status: "found"
      implementation: "Dockerfile (multi-stage build of the R/Quarto environment, published image) plus inst/application/bin/prolfquapp_docker.sh, a wrapper that runs any command in the image with docker or podman"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/Dockerfile#L1-L32, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfquapp_docker.sh#L58-L97"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L30-L34, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L148-L150"
    - label: pre-execution parameter validation
      status: "unclear"
      implementation: "list_to_R6_app_config (required-field check on the YAML config), .validate_nr_peptides, run_dea input checks (annotation file, facade model, software key), and stopifnot(file.exists(ymlfile)) in CMD_DEA_V2.R"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L368-L388, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L293-L317, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-native-config-required-fields.R#L10-L28"
      note: "Validation code exists and is tested, but no documentation in either repository (README, man pages, vignettes, prolfquapp-dea/SKILL.md) describes the pre-execution validation behaviour, so it cannot be marked found under the skill's rules."
    - label: re-entry or restart from any step
      status: "found"
      implementation: "The workflow is split into five independently invocable step scripts (prolfqua_dataset.sh, prolfqua_qc.sh, prolfqua_yaml.sh, prolfqua_contrasts.sh, prolfqua_dea.sh), each reading the previous steps' on-disk artefacts; any step can be re-entered or re-run"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfqua_dea.sh#L1-L17, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L420-L426"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L54-L60, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131"
    - label: workflow manager integration (Nextflow, Snakemake)
      status: "not found"
  new_features: []
  defects:
    - summary: "The -w/--workunit option of CMD_DEA_V2.R carries the help text 'yaml configuration file' (a copy of the -y/--yaml help), contradicting the option's actual role of setting the workunit id."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L27-L33"
  not_run:
    - "The workflow, its tests and the Docker build were not executed (the skill forbids running the tool); determinism, container behaviour and report rendering are judged from source only."
    - "The published image docker.io/prolfqua/prolfquapp was not checked against the Dockerfile at this commit (network downloads other than the given repositories are not allowed)."
    - "The saint model backend (prolfquasaint, an external dependency not among the reviewed components) was not traced for stochastic behaviour; the seed aspect of WRK-REP-RECORD was judged on the workflow paths inside the two components."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: workflow
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review at fb228a87c32f2963946e26f09c15f6880805a8ac.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status (all exit status 0):
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD`
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD`
  - read-only inspection only otherwise: `ls`, `grep`/`rg`, `nl -ba`, `sed -n`, `wc`, `find`, `git -C <skill repo> remote -v` / `rev-parse HEAD`, `env | grep -i "^PI_"`, and one `grep -m1 '"version"'` on the pi package.json; all exited 0.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The workflow part lives in prolfquapp: a five-step, command-line differential-expression workflow (dataset → QC → YAML config → contrasts → DEA) that runs non-interactively from a YAML configuration file, ships a Docker image with a run wrapper, validates configuration before the run, and records version, parameters and inputs with the results. An end-to-end test drives the full CLI on bundled simulated data, and the companion repo prolfqua implements the flag-gated, documented extended-test scheme cited by the criterion's standards. The one gap: nothing demonstrates that rerunning the workflow reproduces identical results — the recorded provenance makes reruns possible, but no test or documented procedure shows they are identical.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✓ | Version, parameters and inputs are recorded with the results; the workflow path has no stochastic step, so no seed exists to record. See 1. |
| WRK-REP-RERUN | ✗ | No test or documented procedure shows rerunning with the same inputs and parameters gives identical results. See 2. |
| WRK-STD-EXTTEST | ✓ | An end-to-end test runs the full CLI workflow on bundled example data; extended tests are flag-gated and documented per G5.10/G5.12 in prolfqua. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | found | [prolfqua_dea.sh → CMD_DEA_V2.R](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L95-L134), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131) |
| container image (Docker, Apptainer) | found | [Dockerfile](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/Dockerfile#L1-L32) + [prolfquapp_docker.sh](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfquapp_docker.sh#L58-L97), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L30-L34). Docker (and podman via the wrapper) are offered; no Apptainer/Singularity support was found in either repository. |
| pre-execution parameter validation | unclear | Validation code exists ([required-field check](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L368-L388), [run_dea checks](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L293-L317), [tested](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-native-config-required-fields.R#L10-L28)), but no documentation in the repositories describes it. |
| re-entry or restart from any step | found | [Five independent step scripts](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfqua_dea.sh#L1-L17), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L54-L60). Each step is a separate command reading the previous steps' on-disk artefacts, so any step can be re-entered; there is no checkpoint/resume inside a single step. |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. WRK-REP-RECORD: version, parameters and seeds recorded with results

The DEA run records its provenance in several places. The HTML reports carry a provenance table that includes the prolfquapp version ([`.report_provenance`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_provenance.R#L82-L93)), and the generated index page records `prolfquapp_version` and the generation time ([`​.index_deliverables`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_helpers.R#L147-L157)). The `SummarizedExperiment` metadata carries the provenance list, the contrasts, the formula, the raw/modelled data configuration, the contrast-facade configuration and the full `processing_options` ([`make_SummarizedExperiment`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L341-L370)). After the run, the input directory copy stores the quantification files, FASTA, the YAML config, the annotation file, the shell scripts and a `minimal.yaml` dump of the effective configuration ([`write_dea_run_outputs`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L420-L426)), and the CLI writes a timestamped log into the result directory containing the parsed CLI options and the full config tree ([CMD_DEA_V2.R](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L140-L158)).

On random seeds: no stochastic step was found on the documented workflow path. The only random-number use in the two components' workflow-adjacent code is plot subsampling ([`.plot_stdv_vs_mean`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_stats.R#L361-L370) in prolfqua) and test/simulation helpers; a search for `set.seed`/`sample(`/`rnorm`/`runif` in `prolfquapp/R` and `prolfqua/R` found no RNG in the preprocess → aggregate → transform → fit → contrast path of `run_dea`. The workflow therefore has no seed to record; version and parameters — the parts of the criterion that have an object here — are recorded with the results.

## 2. WRK-REP-RERUN: rerun reproducibility not demonstrated

The criterion requires that rerunning with the same inputs and parameters gives identical results, shown by a test or documented procedure. No such test or procedure exists in either repository. The end-to-end test [`test-CMD_DEA_V2.R`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-CMD_DEA_V2.R#L51-L66) runs the pipeline once and asserts only the exit code and the existence of `AnnData.h5ad`; it does not compare two runs. A search of `prolfquapp/tests`, `prolfquapp/README.md` and the vignettes for rerun/reproducibility/determinism assertions found nothing comparable.

What does exist is adjacent but not sufficient: prolfqua's correctness tests use fixed seeds ([tests/README.md](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/README.md#L5-L9), satisfying G5.5 for the algorithm tests), and the run outputs record everything needed to rerun (see 1). But the criterion asks for the *demonstration* of identical reruns, and neither a test nor a documented procedure provides it. Since the tool claims the workflow part, the verdict is ✗: the design lacks this demonstration.

## 3. WRK-STD-EXTTEST: end-to-end test on example data

[`test-CMD_DEA_V2.R`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-CMD_DEA_V2.R#L1-L67) is a true end-to-end test: it invokes `CMD_MAKE_YAML.R` and then `CMD_DEA_V2.R` through `Rscript` (the same entry points the user calls via `prolfqua_dea.sh`), on the bundled simulated example fixture `inst/application/sim_test/dataset_sim.csv`, and asserts exit code 0 plus the creation of the dated `DEA_*` result directory containing `AnnData.h5ad`. It runs under the shared testthat suite (`skip_on_cran()` only). A lower-level test additionally exercises `run_dea` on the same fixture ([`test-run_dea.R`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-run_dea.R#L6-L33)).

The cited standards concern extended tests: G5.10 (extended tests in the common framework, switched on by a flag) and G5.12 (conditions described in developer documentation). prolfquapp itself has no flag-gated extended tests, so those standards have no object there; in the companion repository prolfqua they are implemented exactly as cited — [`helper-extended.R`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/helper-extended.R#L1-L17) gates extended tests behind `PROLFQUA_EXTENDED_TESTS` (self-declared `@srrstats {G5.10}`/`{G5.12}`), [`tests/README.md`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/README.md#L11-L22) documents runtime, memory, platform, downloads and artefacts, and CI sets the flag for `run-extended` commits ([`.github/workflows/r.yaml`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/.github/workflows/r.yaml#L13-L15)). The workflow's end-to-end test exists and runs on example data, so the verdict is ✓.

# Defects noticed

- The `-w/--workunit` option of `CMD_DEA_V2.R` carries the help text "yaml configuration file", a copy of the `-y/--yaml` help; the option actually sets the workunit id ([CMD_DEA_V2.R#L27-L33](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L27-L33), used in [`sync_opt_config`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/utils.R#L38-L41)).
- No instruction-like or prompt-injection text addressed to reviewers was found in either repository; the `AGENTS.md`/`CLAUDE.md`/`prolfquapp-dea/SKILL.md` files contain developer/agent guidance about the tool itself, which was treated as data only.

# Not run

- The workflow, its tests and the Docker build were not executed (the skill forbids running the tool); determinism, container behaviour and report rendering are judged from source only.
- The published image `docker.io/prolfqua/prolfquapp` (and `ghcr.io/prolfqua/prolfquapp`) was not compared against the `Dockerfile` at this commit; only the `Dockerfile` and the publish workflow were read.
- The `saint` model backend lives in the external `prolfquasaint` package, which is not among the reviewed components; its stochastic behaviour was not traced (see the WRK-REP-RECORD verdict reasoning).
- Vignette rendering (Quarto reports) was read as source but not rendered; the claim that report rendering succeeds end-to-end rests on the tests and code paths read, not on execution.