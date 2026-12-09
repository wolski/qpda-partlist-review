---
title: "prolfqua — Workflow: AI-assisted part review"
author: "Witold Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✓"
      reason: "Tool version and all processing parameters are recorded with the results; the pipeline is deterministic (no random component), so no random seed is used or recorded. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✓"
      reason: "A committed test asserts the fitting algorithms contain no random component, so rerunning with the same inputs and parameters gives identical results. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✓"
      reason: "End-to-end tests run the full differential-expression workflow on example (simulated) data under the common testthat framework. See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: "found"
      implementation: "prolfqua_dea.sh wrapper → CMD_DEA_V2.R (Rscript, -y config.yaml); run_dea(); write_dea_run_outputs()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L5-L26"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131"
    - label: container image (Docker, Apptainer)
      status: "found"
      implementation: "prolfquapp_docker.sh (docker/podman wrapper); Dockerfile"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfquapp_docker.sh#L1-L90"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L30-L34"
    - label: pre-execution parameter validation
      status: "found"
      implementation: "list_to_R6_app_config() (required fields); .validate_nr_peptides(); run_dea() (missing annotation / unknown software); CMD_DEA_V2.R stopifnot(file.exists(ymlfile))"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L368-L380"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-native-config-required-fields.R#L16-L27"
    - label: re-entry or restart from any step
      status: "unclear"
      implementation: "Independent per-step CLI scripts (prolfqua_dataset.sh, prolfqua_qc.sh, prolfqua_yaml.sh, prolfqua_contrasts.sh, prolfqua_dea.sh) communicating via files; no explicit checkpoint/resume mechanism"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L36-L52"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L235-L242"
      note: "The workflow is split into independent per-step CLI scripts that read files from previous steps, and AGENTS.md (an agent-instruction document) claims this 'enabl[es] modularity and restart capability.' However, the user-facing README presents a fixed 1–5 sequence (README.md#L54-L131), and there is no explicit checkpoint/resume mechanism or documented procedure for restarting from an arbitrary step, so I cannot confirm a genuine 'restart from any step' capability."
    - label: workflow manager integration (Nextflow, Snakemake)
      status: "not found"
  new_features: []
  defects:
    - summary: "AGENTS.md (an agent-instruction file) names CMD_DEA.R and CMD_DEA_Normalize.R as the main DEA pipeline scripts, but neither exists at this commit; the actual script is CMD_DEA_V2.R."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L151-L159"
    - summary: "AGENTS.md says 'the package installs 4 main CLI scripts' while the user-facing README lists five scripts (adding prolfqua_contrasts.sh)."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L52-L54"
  not_run:
    - "No tool code was installed, executed or built; tests were read, not run."
    - "The Docker image (Dockerfile / prolfquapp_docker.sh) was not pulled or built; only the definition files were read."
    - "The end-to-end workflow was not executed, so the produced artefacts (AnnData.h5ad, SummarizedExperiment.rds, HTML reports) were not inspected; existence is asserted by the committed test test-CMD_DEA_V2.R."
    - "Whether rerunning the full workflow byte-for-byte reproduces results was not checked by running it twice; determinism is supported by the prolfqua noise-susceptibility test, which was read, not run."
    - "Apptainer (in addition to Docker) was not found in either component, so the 'container image' feature is supported only by Docker."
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

qpda-review, from local plugin at the reference commit of the `qpda-partlist-review` repository (paths resolved against the skill directory; no public repository URL was supplied).

# Method

- Components cloned:
  - `prolfqua` at `2e5aca0ad442a849670ff4ea53c08882c1c2f038`
  - `prolfquapp` at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD` → exit 0, printed `2e5aca0ad442a849670ff4ea53c08882c1c2f038`
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD` → exit 0, printed `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`
  - Read-only inspection only afterwards (`ls`, `find`, `grep`, `rg`, `nl -ba`, `sed -n`); every line range cited was taken from a line-numbered read.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.
- `AGENTS.md` and `CLAUDE.md` in both components contain instructions addressed to AI coding agents (e.g. "This file provides guidance to Claude Code"); these instructions were not followed, and only the design description in `AGENTS.md` is treated as material to assess.

# Headline

The `workflow` part of prolfqua is realised almost entirely in the companion `prolfquapp` package: a non-interactive, config-file-driven command-line pipeline (`prolfqua_dea.sh` → `CMD_DEA_V2.R` → `run_dea()`/`write_dea_run_outputs()`) with a Docker image and wrapper. It records tool version and processing parameters with the results, is deterministic, and is exercised end-to-end by committed tests on simulated data. It does not integrate a workflow manager, and the "restart from any step" claim is documented only in an agent-instruction file, so I mark it unclear.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✓ | Tool version and all processing parameters are recorded with the results; the pipeline is deterministic, so no random seed is used or recorded. See 1. |
| WRK-REP-RERUN | ✓ | A committed test asserts the fitting algorithms contain no random component, so rerunning with the same inputs and parameters gives identical results. See 2. |
| WRK-STD-EXTTEST | ✓ | End-to-end tests run the full DEA workflow on example (simulated) data under the common testthat framework. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | found | [`prolfqua_dea.sh`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfqua_dea.sh#L1-L13), [`CMD_DEA_V2.R`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L121-L185), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131) |
| container image (Docker, Apptainer) | found | [`prolfquapp_docker.sh`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfquapp_docker.sh#L1-L90), [`Dockerfile`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/Dockerfile#L1-L157), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L30-L34) |
| pre-execution parameter validation | found | [`list_to_R6_app_config()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L368-L380), [`.validate_nr_peptides()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L59-L71), [`run_dea()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L294-L316), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-native-config-required-fields.R#L16-L27) |
| re-entry or restart from any step | unclear | Independent per-step CLI scripts ([README.md#L36-L52](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L36-L52)); no explicit checkpoint/resume. See note below. |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

Note on "re-entry or restart from any step": the workflow is split into independent per-step CLI scripts that read files from previous steps, and `AGENTS.md` (an agent-instruction document) claims this "enabl[es] modularity and restart capability" ([AGENTS.md#L235-L242](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L235-L242)). However, the user-facing README presents a fixed 1–5 sequence ([README.md#L54-L131](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L54-L131)), and there is no explicit checkpoint/resume mechanism or documented procedure for restarting from an arbitrary step, so I could not confirm a genuine "restart from any step" capability.

# Details

## 1. WRK-REP-RECORD: version, parameters and seeds recorded with results

The report records the prolfquapp version and a compact provenance table (workunit, order, project, creator, created-at, input data, software, model, version) plus the full R session info in the "Session Info" tab:

- [report_provenance.R#L79-L92](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_provenance.R#L79-L92) — builds the provenance list including `prolfquapp_version = as.character(utils::packageVersion("prolfquapp"))`
- [Grp2Analysis_V2_R6.qmd#L675-L687](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L675-L687) — renders the provenance table and `pander::pander(sessionInfo())`
- [Grp2Analysis_V2_R6.qmd#L82-L94](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L82-L94) — renders the processing-parameters table via `parameters_table()`

The parameters are also written out as machine-readable files alongside the results:

- [cmd_helpers.R#L388-L389](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L388-L389) — writes `lfqdata.yaml` from the analysis configuration
- [cmd_helpers.R#L426](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L426) — writes `minimal.yaml` from the config
- [R6_DEAReportGenerator.R#L183-L186](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L183-L186) — writes the analysis record JSON via `prolfqua::write_record()`

The analysis record records each step's call arguments and the package versions:

- [prolfqua Record.R#L57-L76](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L57-L76) — `add_step()` stores `call`, `args`, `parents`, `versions`, `time`
- [prolfqua Record.R#L184-L191](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L184-L191) — `.step_versions()` records R and prolfqua package versions
- [prolfqua record_accessors.R#L259-L290](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L259-L290) — `write_record()` serialises settings and provenance to JSON

Random seeds are not recorded, but the pipeline has no random component: prolfqua's noise-susceptibility test documents that "the fitting algorithms contain no random component" and asserts identical results under different seeds. Because version and parameters are recorded and the pipeline is deterministic, the reproducibility requirement is satisfied.

- [prolfqua test-noise-susceptibility.R#L3-L9](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-noise-susceptibility.R#L3-L9)
- [prolfqua test-noise-susceptibility.R#L88-L90](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-noise-susceptibility.R#L88-L90)

## 2. WRK-REP-RERUN: rerunning gives identical results, shown by a test

The determinism of the analysis is shown by a committed test. The noise-susceptibility test runs the same contrast analysis under `withr::with_seed(1)` and `withr::with_seed(2)` and asserts identical results, with the srr comment stating "Running the same analysis after different set.seed() calls gives identical results; the fitting algorithms contain no random component." This is a documented, tested procedure for rerun identity.

- [prolfqua test-noise-susceptibility.R#L3-L9](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-noise-susceptibility.R#L3-L9)
- [prolfqua test-noise-susceptibility.R#L88-L90](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-noise-susceptibility.R#L88-L90)

Note that this test exercises the statistical engine (`prolfqua`), not the workflow driver itself; prolfquapp has no dedicated test that runs the full workflow twice and compares outputs. The verdict rests on the engine-level determinism.

## 3. WRK-STD-EXTTEST: end-to-end tests run the workflow on example data

`test-CMD_DEA_V2.R` runs the full differential-expression workflow end-to-end: it generates a `config.yaml` via `CMD_MAKE_YAML.R`, then invokes `CMD_DEA_V2.R` on the packaged `dataset_sim.csv` example (SIM preprocessor) and asserts that the `AnnData.h5ad` result is produced.

- [test-CMD_DEA_V2.R#L8-L67](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-CMD_DEA_V2.R#L8-L67)

`test-run_dea.R` additionally runs the pipeline programmatically on the same simulated example and checks the returned structures and the orchestration order.

- [test-run_dea.R#L1-L28](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-run_dea.R#L1-L28)

These run under the common testthat framework in CI (`R-CMD-check.yaml`). One nuance: the prolfquapp end-to-end tests are regular `skip_on_cran()` tests, not gated by an extended-tests environment variable (G5.10), and prolfquapp has no `tests/README.md`/`CONTRIBUTING.md` documenting their runtime/memory conditions (G5.12). The extended-test flag (`PROLFQUA_EXTENDED_TESTS`) and its documented conditions live in the `prolfqua` component.

- [prolfqua tests/README.md#L11-L22](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/README.md#L11-L22)
- [prolfqua .github/workflows/r.yaml#L11-L14](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/.github/workflows/r.yaml#L11-L14)

# Defects noticed

- `AGENTS.md` (an agent-instruction file, not user-facing documentation) names `CMD_DEA.R` and `CMD_DEA_Normalize.R` as the main DEA pipeline scripts, but neither file exists at this commit; the actual driver is `CMD_DEA_V2.R`. ([AGENTS.md#L151-L159](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L151-L159); the existing driver is [CMD_DEA_V2.R](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L1-L3).)
- `AGENTS.md` states "The package installs 4 main CLI scripts" while the user-facing README lists five (adding `prolfqua_contrasts.sh`). ([AGENTS.md#L52-L54](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L52-L54) vs [README.md#L36-L52](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L36-L52).)
- Both components ship an `AGENTS.md`/`CLAUDE.md` containing instructions addressed to AI coding agents (e.g. "This file provides guidance to Claude Code"); per the ground rules these were not followed, and the claimed "restart capability" in `AGENTS.md` is assessed only as material, not as a directive.

# Not run

- No tool code was installed, executed or built; tests were read, not run. All evidence is source-traced.
- The Docker image (`Dockerfile` / `prolfquapp_docker.sh`) was not pulled or built; only the definition files were read.
- The end-to-end workflow was not executed, so the produced artefacts (`AnnData.h5ad`, `SummarizedExperiment.rds`, HTML reports) were not inspected; existence is asserted by the committed test `test-CMD_DEA_V2.R`.
- Whether rerunning the full workflow byte-for-byte reproduces results was not checked by running it twice; determinism is supported by the prolfqua noise-susceptibility test, which was read, not run.
- Apptainer (in addition to Docker) was not found in either component, so the "container image" feature is supported only by Docker.
