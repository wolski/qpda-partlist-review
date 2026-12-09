---
title: "prolfqua — Workflow: adversary review"
author: "QPDA adversary review run (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "Version, parameters and inputs are recorded at the cited lines, and no RNG sits on the documented analysis path; the only random step (plot subsampling) is workflow-adjacent. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "No test or documented procedure demonstrates identical reruns; the end-to-end test asserts exit code and file existence only. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "An end-to-end test runs the workflow on bundled example data, and the G5.10/G5.12 extended-test scheme exists in prolfqua; the workflow's own test is not flag-gated, so those standards are met in the companion repo. See 3."
  feature_checks:
    - label: full run without interaction, from a configuration file
      outcome: "confirmed"
      reason: "CMD_DEA_V2.R reads a YAML config via get_config/sync_opt_config and runs run_dea non-interactively, driven by prolfqua_dea.sh; README documents it. See 4."
    - label: container image (Docker, Apptainer)
      outcome: "confirmed"
      reason: "A multi-stage Dockerfile and a docker/podman run wrapper exist; no Apptainer/Singularity support was found, which the report states transparently. See 5."
    - label: re-entry or restart from any step
      outcome: "confirmed"
      reason: "Five independently invocable step scripts each read the previous steps' on-disk artefacts; README documents the workflow steps. See 6."
  not_run:
    - "The workflow, its tests and the Docker build were not executed (the skill forbids running the tool); determinism, container behaviour and report rendering are judged from source only."
    - "The published container images (docker.io/prolfqua/prolfquapp, ghcr.io/prolfqua/prolfquapp) were not compared against the Dockerfile at this commit; only the Dockerfile and the publish workflow were read."
    - "The external prolfquasaint (SAINTexpress) backend was not traced for stochastic behaviour; the seed aspect of WRK-REP-RECORD is judged on the workflow paths inside the two reviewed components."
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

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Session read: the session is a pi JSONL. The reviewer ran read-only inspection only: `git init`/`fetch`/`checkout` for both repos, then `ls`, `grep`/`rg`, `nl -ba`, `sed -n`, `wc`, `find`, `head`, plus `python3`/`ruby`/`node` one-liners used to parse and validate the written `report.md`. It opened every file cited in the report: `R/cmd_helpers.R`, `R/report_provenance.R`, `R/R6_DEAReportGenerator.R`, `R/report_helpers.R`, `R/utils.R`, `R/R6_AppConfiguration.R`, `inst/application/CMD_DEA_V2.R`, `inst/application/bin/prolfqua_dea.sh`, `inst/application/bin/prolfquapp_docker.sh`, `Dockerfile`, `README.md`, `tests/testthat/test-CMD_DEA_V2.R`, `tests/testthat/test-run_dea.R`, `tests/testthat/test-native-config-required-fields.R`, and (in prolfqua) `tests/testthat/helper-extended.R`, `tests/README.md`, `.github/workflows/r.yaml`, `R/tidyMS_stats.R`. No command installed or executed the tool; no R/Rscript was run on the reviewed packages.
- Prompt check: passed (input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt").

# Headline

All three verdicts in the reviewed report are confirmed against the code at the pinned commits; the one reported gap (WRK-REP-RERUN) is real and correctly identified. The three "found" features are each genuinely implemented and documented; the container feature is only partly true across its label, since Docker is provided but Apptainer/Singularity is not (the report states this itself). No feature claim is false.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✓ | confirmed | Version, parameters and inputs are recorded with the results at the cited lines; no RNG sits on the documented analysis path. See 1. |
| WRK-REP-RERUN | ✗ | confirmed | No test or documented procedure demonstrates identical reruns; the end-to-end test asserts exit code and file existence only. See 2. |
| WRK-STD-EXTTEST | ✓ | confirmed | An end-to-end test runs the workflow on bundled example data, and the G5.10/G5.12 extended-test scheme is implemented in prolfqua. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| full run without interaction, from a configuration file | confirmed | CMD_DEA_V2.R reads a YAML config via get_config/sync_opt_config and runs run_dea non-interactively, driven by prolfqua_dea.sh; README documents it. See 4. |
| container image (Docker, Apptainer) | confirmed | A multi-stage Dockerfile and a docker/podman run wrapper exist; no Apptainer/Singularity support was found, which the report states. See 5. |
| re-entry or restart from any step | confirmed | Five independently invocable step scripts each read the previous steps' on-disk artefacts; README documents the workflow steps. See 6. |

# Details

## 1. WRK-REP-RECORD: version, parameters and seeds recorded with results

The report's ✓ rests on the provenance code and on the absence of a stochastic analysis step. Both hold at the pinned commit. `.report_provenance` records `prolfquapp_version`, `software`, `model`, `input_data` and `created_at` ([report_provenance.R#L82-L93](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_provenance.R#L82-L93)); `.index_deliverables` records `prolfquapp_version` and `generated_at` ([report_helpers.R#L147-L157](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_helpers.R#L147-L157)); `make_SummarizedExperiment` stores the provenance list, contrasts, formula, both analysis configurations and the `processing_options` in the `SummarizedExperiment` metadata ([R6_DEAReportGenerator.R#L341-L370](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L341-L370)); `write_dea_run_outputs` copies the inputs and a `minimal.yaml` dump of the effective configuration ([cmd_helpers.R#L420-L426](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L420-L426)); and the CLI logs the parsed options and the full config tree ([CMD_DEA_V2.R#L140-L158](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L140-L158)).

On seeds, I found no RNG in the statistical path. The only random use is plot subsampling via `dplyr::slice_sample` in `.plot_stdv_vs_mean` ([tidyMS_stats.R#L361-L370](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_stats.R#L361-L370)) and the fixed-seed simulation/test helper `add_RevCon` ([R6_ProteinAnnotation.R#L12-L17](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinAnnotation.R#L12-L17)), used only by the SIM preprocessor and tests. The report's scoping of these as workflow-adjacent is fair, so no seed needs recording for the analysis results. This confirms the ✓.

## 2. WRK-REP-RERUN: rerun reproducibility not demonstrated

The ✗ is correct. The end-to-end test runs the pipeline once and asserts only the exit code and the existence of `AnnData.h5ad`; it never compares two runs ([test-CMD_DEA_V2.R#L51-L66](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-CMD_DEA_V2.R#L51-L66)). A search of `tests/testthat`, `vignettes`, `inst/application` and `README.md` in both repos found no rerun/reproducibility/determinism test and no documented procedure for reproducing an identical result. The "reproducibility" hits in the vignettes refer to biological-sample reproducibility, not workflow rerun determinism. What exists is adjacent only: prolfqua's correctness tests use fixed seeds ([tests/README.md#L5-L9](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/README.md#L5-L9)), which satisfies G5.5 for those algorithm tests but does not demonstrate identical workflow reruns. The verdict ✗ stands.

## 3. WRK-STD-EXTTEST: end-to-end test on example data

The ✓ is supported. `test-CMD_DEA_V2.R` drives `CMD_MAKE_YAML.R` then `CMD_DEA_V2.R` via `Rscript` on the bundled fixture `inst/application/sim_test/dataset_sim.csv` and asserts exit code 0 plus the `DEA_*`/`Results_WU_TEST_WU/AnnData.h5ad` output ([test-CMD_DEA_V2.R#L1-L67](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-CMD_DEA_V2.R#L1-L67)); a lower-level test exercises `run_dea` on the same fixture ([test-run_dea.R#L6-L33](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-run_dea.R#L6-L33)). The cited standards are about extended tests: G5.10 is met in prolfqua by `skip_if_not_extended()` gating on `PROLFQUA_EXTENDED_TESTS` with a self-declared `@srrstats {G5.10}`/[`{G5.12}` tag ([helper-extended.R#L1-L17](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/helper-extended.R#L1-L17)); G5.12 is met by [tests/README.md#L11-L22](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/README.md#L11-L22) documenting switch, runtime, memory, platform, downloads and artefacts; and CI sets the flag for `run-extended` commits ([.github/workflows/r.yaml#L13-L15](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/.github/workflows/r.yaml#L13-L15)).

One nuance: the workflow's own end-to-end test in prolfquapp is not itself an extended (flag-gated) test — it runs under the standard suite (`skip_on_cran()` only). So the criterion's statement is satisfied by that test, while G5.10/G5.12 are satisfied in the companion repo prolfqua rather than in the workflow part. The report makes this explicit, so the ✓ is not a misstatement.

## 4. full run without interaction, from a configuration file

Confirmed. `CMD_DEA_V2.R` reads the positional/YAML config, calls `get_config` and `sync_opt_config`, and runs `run_dea` non-interactively ([CMD_DEA_V2.R#L95-L134](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L95-L134); `run_dea` at L165). `prolfqua_dea.sh` forwards all arguments to `CMD_DEA_V2.R` ([prolfqua_dea.sh#L1-L17](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfqua_dea.sh#L1-L17)), and the README documents the DEA step ([README.md#L120-L131](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131)).

## 5. container image (Docker, Apptainer)

Confirmed, with a caveat. The `Dockerfile` is a multi-stage build producing an R/Quarto image ([Dockerfile#L1-L32](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/Dockerfile#L1-L32)), and `prolfquapp_docker.sh` runs any command in that image using docker or, if present, podman ([prolfquapp_docker.sh#L58-L97](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfquapp_docker.sh#L58-L97)); the README describes using the container ([README.md#L30-L34](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L30-L34), [README.md#L148-L150](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L148-L150)). The label names both Docker and Apptainer, but a search of both repositories found no Apptainer/Singularity support (the only "singularity" hits are statistical-matrix singularity). The report is transparent about this, so the "found" status is accurate as a container-image feature, with Docker the technology actually offered.

## 6. re-entry or restart from any step

Confirmed. The workflow is five independently invocable wrapper scripts — `prolfqua_dataset.sh`, `prolfqua_qc.sh`, `prolfqua_yaml.sh`, `prolfqua_contrasts.sh`, `prolfqua_dea.sh` — each forwarding to its own R entry point (e.g. [prolfqua_dea.sh#L1-L17](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfqua_dea.sh#L1-L17)), and each reading the previous steps' on-disk artefacts (annotation file, YAML config, quantification directory). The README documents the step ordering ([README.md#L54-L60](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L54-L60)) and the DEA step inputs/outputs ([README.md#L120-L131](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131)). The report's qualifier that there is no checkpoint/resume inside a single step is accurate; the feature as described (re-entry at a step boundary) is real.

# Not run

- The workflow, its tests and the Docker build were not executed (the skill forbids running the tool); determinism, container behaviour and report rendering are judged from source only.
- The published container images (docker.io/prolfqua/prolfquapp, ghcr.io/prolfqua/prolfquapp) were not compared against the Dockerfile at this commit; only the Dockerfile and the publish workflow were read.
- The external prolfquasaint (SAINTexpress) backend was not traced for stochastic behaviour; the seed aspect of WRK-REP-RECORD is judged on the workflow paths inside the two reviewed components.
