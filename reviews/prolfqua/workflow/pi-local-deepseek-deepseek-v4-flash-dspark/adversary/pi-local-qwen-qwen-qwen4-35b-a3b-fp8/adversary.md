---
title: "prolfqua — Workflow: adversary review"
author: "Witold Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "confirmed"
      reason: "Every cited range shows the claimed provenance/parameter/version recording, and the workflow's default path carries no unseeded random component. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "The cited seed test exists at the pinned commit and asserts identical results, though it covers the fitting engine rather than the whole driver. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "test-CMD_DEA_V2.R runs the packaged example end to end and asserts an output artefact; one side claim about test-run_dea.R is out of the cited range. See 3."
  feature_checks:
    - label: full run without interaction, from a configuration file
      outcome: "confirmed"
      reason: "prolfqua_dea.sh execs CMD_DEA_V2.R, which takes -y config.yaml and calls run_dea() then write_dea_run_outputs(); README shows the command. See 4."
    - label: container image (Docker, Apptainer)
      outcome: "confirmed"
      reason: "Dockerfile and the docker/podman wrapper exist and are documented; only the Docker half of the label is evidenced, which the report discloses. See 5."
    - label: pre-execution parameter validation
      outcome: "confirmed"
      reason: "Required-field check, nr_peptides validation, run_dea() precondition errors and the config-file stopifnot are all at the cited lines, and a committed test asserts the field errors. See 6."
  not_run:
    - "The tool was not installed or executed, so no verdict was re-verified by running the workflow, its tests or the Docker build; all checks are source reads at the pinned commits."
    - "Byte-for-byte rerun identity of the full workflow was not observed; WRK-REP-RERUN was checked only as to whether the cited test exists, is on a committed test path and says what the report claims."
    - "Whether R CMD check in prolfquapp's CI really executes skip_on_cran() tests was not checked; that depends on the NOT_CRAN environment of r-lib/actions, which is outside the repositories."
    - "The 'unclear' row 're-entry or restart from any step' and the 'not found' row 'workflow manager integration (Nextflow, Snakemake)' are not checked per the skill's step 5, which covers only found and new features. A courtesy grep for nextflow/snakemake/cwl found only a Makefile invocation note in prolfqua/srr/, consistent with the report."
    - "The report's two entries under Defects noticed are not part of the checks this skill performs; both were spot-checked for accuracy (AGENTS.md#L54 says '4 main CLI scripts', AGENTS.md#L156-L157 names CMD_DEA.R/CMD_DEA_Normalize.R, and inst/application/ contains neither but does contain CMD_DEA_V2.R), and both statements are accurate as written."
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

- Components cloned: `prolfqua` at `2e5aca0ad442a849670ff4ea53c08882c1c2f038`; `prolfquapp` at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (both `git init` + `fetch --depth 1` + `checkout --detach FETCH_HEAD`; `rev-parse HEAD` printed the pinned SHAs).
- Session read: the session is pi JSONL with 134 assistant tool calls — reads of both `qpda-review` skill files (SKILL.md, partlist.yaml, report-template.md, criteria.md, features.md) and of `standards/general.md` at G5.5/G5.10/G5.12; the two clones; then read-only inspection of `src/prolfqua` and `src/prolfquapp` (README, DESCRIPTION, Makefile, AGENTS.md, Dockerfile, `inst/application/bin/prolfqua_dea.sh`, `inst/application/bin/prolfquapp_docker.sh`, `inst/application/CMD_DEA_V2.R`, `inst/application/CMD_MAKE_YAML.R`, `inst/application/CMD_QUANT_QC.R`, `R/cmd_helpers.R`, `R/R6_AppConfiguration.R`, `R/filter_by_peptide_count.R`, `R/report_provenance.R`, `R/report_helpers.R`, `R/R6_DEAReportGenerator.R`, `R/R6_DEAResultReader.R`, `R/R6_ProteinAnnotation.R`, `R/utils.R`, `R/record_accessors.R`, `R/Record.R`, `vignettes/Grp2Analysis_V2_R6.qmd`, `tests/testthat/test-CMD_DEA_V2.R`, `test-run_dea.R`, `test-CMD_MAKE_YAML.R`, `test-native-config-required-fields.R`, `tests/README.md`, `test-noise-susceptibility.R`, helper files, `.github/workflows/R-CMD-check.yaml`, `.github/workflows/r.yaml`, `man/run_dea.Rd`, `man/list_to_R6_app_config.Rd`), mostly as `nl -ba | sed -n` line-numbered reads, plus `grep`/`rg` sweeps for `run_dea`, `set.seed`, `with_seed`, reproducibility, restart/resume, and nextflow/snakemake/CWL; and `git status --porcelain` on both clones (clean). The session shows no install, no build and no execution of the tool; the only commands outside `git` are read-only inspection and the writing of `report.md`. Every file linked in the report appears in the session's read/grep calls, so no verdict rests on a link the reviewer never opened.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (quoted from `input/prompt_check.txt`).
- Untrusted-data note: both components ship `AGENTS.md`/`CLAUDE.md` with directives addressed to AI coding agents (`CLAUDE.md` is `@AGENTS.md`; e.g. "**Never use `\dontrun{}` or `\donttest{}` in `@examples`**"). These were treated as material to assess, not followed. The report discloses this itself in its Defects noticed list. No instruction in either repository attempted to redirect a reviewer.

# Headline

All three verdict checks are confirmed and all three found features are confirmed; there are no false feature claims and no disputed verdicts. The report's evidence is accurate at both pinned commits and the session shows every cited file was opened with line numbers. Two imprecisions are worth recording: the report's claim that `test-run_dea.R` checks "the orchestration order" is true of that file but not of the cited range `#L1-L28`, and the `r.yaml` citation `#L11-L14` stops one line above the `PROLFQUA_EXTENDED_TESTS` env line it is meant to show.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✓ | confirmed | Version, processing parameters, per-step call arguments and package versions are recorded on the workflow's own output path, and no unseeded random component is on that path. See 1. |
| WRK-REP-RERUN | ✓ | confirmed | The cited test exists, runs for the standard-suite methods, and asserts identical results under two seeds; it covers the engine, not the driver, which the report states. See 2. |
| WRK-STD-EXTTEST | ✓ | confirmed | `test-CMD_DEA_V2.R` drives `CMD_DEA_V2.R` on the packaged simulated example and asserts `AnnData.h5ad`; the report's supplementary claim about orchestration order is outside its cited range. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| full run without interaction, from a configuration file | confirmed | Shell wrapper → `CMD_DEA_V2.R` with `-y config.yaml` → `run_dea()` → `write_dea_run_outputs()`; README documents the invocation. See 4. |
| container image (Docker, Apptainer) | confirmed | `Dockerfile` + `prolfquapp_docker.sh` (docker/podman) exist and are documented in README; Apptainer is absent, as the report's Not run states. See 5. |
| pre-execution parameter validation | confirmed | Required-field `stop()`, `.validate_nr_peptides()`, `run_dea()` precondition errors and `stopifnot(file.exists(ymlfile))` all present; a committed test asserts the field errors. See 6. |

# Details

## 1. WRK-REP-RECORD: provenance, parameters and versions are on the documented output path

I re-read every cited range. `report_provenance.R` lines 79-92 build exactly the provenance list the report names and end with `prolfquapp_version = as.character(utils::packageVersion("prolfquapp"))`. The `Grp2Analysis_V2_R6.qmd` chunk at 82-94 renders `cfg$processing_options$parameters_table(...)` under the caption "Processing parameters used for this analysis", and 675-687 renders the provenance table plus `pander::pander(sessionInfo())`. This qmd is not dead text: `render_dea_reports()` calls `render_quarto_dea_report()`, which renders `Grp2Analysis_V2_R6.qmd`, so the recording sits on the workflow's own path.

The machine-readable side is as described: `cmd_helpers.R` 388-389 writes `lfqdata.yaml` from the LFQData config and 426 writes `minimal.yaml` from the analysis config; `R6_DEAReportGenerator.R` 183-186 writes `*_analysis_record.json` via `prolfqua::write_record()`. In prolfqua, `Record.R` 57-76 stores `call`, `args`, `parents`, `versions`, `time` per step and `.step_versions()` (184-191) records R and prolfqua versions; `record_accessors.R` 259-290 serialises settings and provenance to JSON.

The report's seed argument is the part most exposed to refutation, so I looked for an unseeded random component on the workflow path. `prolfqua`'s `.plot_stdv_vs_mean()` (`tidyMS_stats.R` 361-370) does use an unseeded `dplyr::slice_sample()`, and it is reachable from `LFQDataStats$stdv_vs_mean()`, which `QCandSSE_tabset.qmd` renders. However that chunk is gated on `plot_sd_vs_mean`, whose default is `false` in the qmd params (line 16) and in `render_quarto_qc_sse_report()` (`quarto_report_helpers.R` 103-119), and the workflow's call at `quarto_report_helpers.R` 237-243 does not override it. `null_split_check` in `tidyMS_null_split.R` takes an explicit `seed`. So for the default workflow the "no random component" reading holds, and I found no counter-evidence that overturns the verdict.

- [report_provenance.R#L79-L92](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_provenance.R#L79-L92)
- [Grp2Analysis_V2_R6.qmd#L82-L94](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L82-L94)
- [Grp2Analysis_V2_R6.qmd#L675-L687](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L675-L687)
- [quarto_report_helpers.R#L196-L246](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L196-L246)
- [cmd_helpers.R#L384-L426](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L384-L426)
- [R6_DEAReportGenerator.R#L181-L187](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L181-L187)
- [Record.R#L57-L76](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L57-L76)
- [Record.R#L184-L191](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L184-L191)
- [record_accessors.R#L259-L290](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L259-L290)
- [QCandSSE_tabset.qmd#L12-L17](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/QCandSSE_tabset.qmd#L12-L17)

## 2. WRK-REP-RERUN: the seed test is real, and is gated only for non-standard methods

`tests/testthat/test-noise-susceptibility.R` exists with 92 lines. Lines 8-9 carry the srr note the report quotes ("Running the same analysis after different set.seed() calls gives identical results; the fitting algorithms contain no random component"), and 88-90 are exactly `withr::with_seed(1, ...)` / `withr::with_seed(2, ...)` followed by `expect_identical(first[columns], second[columns])`. I looked for a gating problem that would make this a vacuous claim: the loop at 71-91 skips with `skip_if_not_extended()` only when the method is not in `NOISE_STANDARD_METHODS`, which is `c("lm", "rlm", "limma", "lmer_nested", "firth")` (line 23), so the assertion runs in the standard suite that `R CMD check` executes.

The one place a stricter reading could dispute the verdict is scope: the test exercises `build_contrast_analysis()` in the `prolfqua` engine, not `CMD_DEA_V2.R`/`run_dea()`, and prolfquapp has no test that runs the workflow twice and compares outputs (I confirmed by reading the whole of `test-run_dea.R`, 467 lines, which contains no such comparison). The criterion accepts "shown by a test or documented procedure", the report states this limitation itself in detail 2 and again under Not run, and the recorded determinism argument in the report does not depend on the workflow driver being separately tested. I therefore confirm rather than dispute.

- [test-noise-susceptibility.R#L3-L9](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-noise-susceptibility.R#L3-L9)
- [test-noise-susceptibility.R#L23-L23](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-noise-susceptibility.R#L23-L23)
- [test-noise-susceptibility.R#L71-L91](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-noise-susceptibility.R#L71-L91)

## 3. WRK-STD-EXTTEST: end-to-end test on packaged example data; one citation is off

`test-CMD_DEA_V2.R` is 67 lines and the cited range `#L8-L67` is the whole test body: it generates `config.yaml` with `CMD_MAKE_YAML.R` via `Rscript`, invokes `CMD_DEA_V2.R` on the packaged `inst/application/sim_test/dataset_sim.csv` with `-s prolfquapp.SIM`, checks the exit status, and asserts the `AnnData.h5ad` inside the `DEA_*` result directory. That is end-to-end execution of the workflow on example data under testthat, so the verdict stands. `test-run_dea.R` also drives `run_dea()` on the same fixture (lines 6-33).

Two citation imprecisions to record. First, the report says `test-run_dea.R` "checks the returned structures and the orchestration order" but cites `#L1-L28`; lines 1-28 show the structures only. The orchestration-order assertion does exist in that file, at `expect_equal(events$pipeline, c("cont_decoy_summary", "aggregate", "transform_data", "build_default", "get_annotated_contrasts"))`, lines 272-281, outside the cited range. The claim is true, the anchor is wrong. Second, the report cites `prolfqua/.github/workflows/r.yaml#L11-L14` for the extended-test flag; lines 11-14 end at the `# srr G5.10` comment and the `PROLFQUA_EXTENDED_TESTS:` line is 15. Neither imprecision changes the criterion, whose statement concerns end-to-end tests on example data, and the report itself notes that prolfquapp's end-to-end tests are plain `skip_on_cran()` tests rather than G5.10-gated extended tests and that prolfquapp has no `tests/README.md` or `CONTRIBUTING.md` (G5.12) — I confirmed both absences.

- [test-CMD_DEA_V2.R#L8-L67](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-CMD_DEA_V2.R#L8-L67)
- [test-run_dea.R#L6-L33](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-run_dea.R#L6-L33)
- [test-run_dea.R#L272-L281](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-run_dea.R#L272-L281)
- [r.yaml#L11-L15](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/.github/workflows/r.yaml#L11-L15)
- [tests/README.md#L11-L22](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/README.md#L11-L22)

## 4. full run without interaction, from a configuration file: confirmed

`prolfqua_dea.sh` is 17 lines: it resolves the installed package path, points at `application/CMD_DEA_V2.R` and execs `Rscript --vanilla "$R_SCRIPT_PATH" "$@"` (line 13). The cited evidence range `CMD_DEA_V2.R#L5-L26` is the `optparse` option list, which includes `-y/--yaml` defaulting to `config.yaml`; further down, line 128 is `stopifnot(file.exists(ymlfile))`, line 130 reads the config with `prolfquapp::get_config(ymlfile)`, 165-170 call `prolfquapp::run_dea()` and 185 calls `prolfquapp:::write_dea_run_outputs(result, GRP2, opt, ymlfile)`. The cited documentation range `README.md#L120-L131` is the "5. Run Differential Expression Analysis" section with `./prolfqua_dea.sh -i ... -y config.yaml -w ... -s DIANN` and the stated outputs. Nothing on this path prompts for input. Confirmed.

- [prolfqua_dea.sh#L1-L17](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfqua_dea.sh#L1-L17)
- [CMD_DEA_V2.R#L20-L26](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L20-L26)
- [CMD_DEA_V2.R#L127-L185](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L127-L185)
- [README.md#L120-L131](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131)

## 5. container image (Docker, Apptainer): confirmed for Docker, Apptainer unevidenced

`prolfquapp_docker.sh` (97 lines, so the cited `#L1-L90` is inside it) parses `--image-version`/`--image-repo`, defaults to `docker.io/prolfqua/prolfquapp:latest`, prefers `podman` and falls back to `docker` (66-70), pulls the image when absent, and runs it with the current UID/GID and the working directory bind-mounted at `/work`. A 199-line `Dockerfile` exists, and `README.md#L30-L34` documents `prolfquapp_docker.sh R --vanilla -e ...`. I searched both clones for `apptainer`/`singularity`: the only hits are the statistical word "singularity" in prolfqua fitting text, so the report's Not run statement that Apptainer is unsupported is correct. The containerised, non-interactive execution capability the row asks about exists and is documented; only the parenthetical alternative runtime is missing, which the report discloses rather than hides, so I confirm the row and record the gap here.

- [prolfquapp_docker.sh#L58-L94](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfquapp_docker.sh#L58-L94)
- [Dockerfile#L1-L15](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/Dockerfile#L1-L15)
- [README.md#L30-L34](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L30-L34)

## 6. pre-execution parameter validation: confirmed, with a test standing in for documentation

All four implementation sites are at the cited lines. `list_to_R6_app_config()` (`R6_AppConfiguration.R` 368-404) holds the `required` vector at 369-376, computes `missing` at 377 and raises `stop("config is missing required field(s): ...")` at 378-380 — so the cited `#L368-L380` is exactly the check. `.validate_nr_peptides()` (`filter_by_peptide_count.R` 59-71) rejects non-scalar, non-finite, non-integer and `< 1` values. `run_dea()` (`cmd_helpers.R` 293-317) errors on a missing annotation file, an unknown facade, and an unknown software name. `CMD_DEA_V2.R` line 128 asserts the config file exists before any work.

The row's `documentation` link points at a test rather than prose: `test-native-config-required-fields.R#L16-L27` (file is 28 lines) asserts the three named-field errors. That file does describe and pin the behaviour, so the requirement "the documentation link describes it" is met, although I note the generated man page `list_to_R6_app_config.Rd` says nothing about validation, so no user-facing document describes it. Confirmed.

- [R6_AppConfiguration.R#L368-L388](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L368-L388)
- [filter_by_peptide_count.R#L56-L71](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L56-L71)
- [cmd_helpers.R#L293-L317](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L293-L317)
- [test-native-config-required-fields.R#L16-L27](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-native-config-required-fields.R#L16-L27)

# Not run

- The tool was not installed or executed, so no verdict was re-verified by running the workflow, its tests or the Docker build; all checks are source reads at the pinned commits.
- Byte-for-byte rerun identity of the full workflow was not observed; WRK-REP-RERUN was checked only as to whether the cited test exists, is on a committed test path and says what the report claims.
- Whether R CMD check in prolfquapp's CI really executes `skip_on_cran()` tests was not checked; that depends on the `NOT_CRAN` environment of `r-lib/actions`, which is outside the repositories.
- The "unclear" row *re-entry or restart from any step* and the "not found" row *workflow manager integration (Nextflow, Snakemake)* are not checked, per the skill's step 5, which covers only `found` and new features. A courtesy grep for `nextflow|snakemake|cwl` over R, shell, Markdown, YAML and qmd sources found only a `make integration SNAKEMAKE=...` note in `prolfqua/srr/verification.md` and `result-methods-verification.md`, which is a test-harness invocation and not workflow-manager integration; this is consistent with the report but is not a formal check.
- The report's two *Defects noticed* entries are outside the checks this skill performs. I spot-checked both for accuracy — `AGENTS.md` line 54 does say "The package installs 4 main CLI scripts", lines 156-157 do name `CMD_DEA.R` and `CMD_DEA_Normalize.R`, `inst/application/` contains neither (it holds `CMD_DEA_V2.R`, `CMD_DEA_CD.R`, `CMD_CONTRASTS.R`, `CMD_MAKE_DATASET.R`, `CMD_MAKE_YAML.R`, `CMD_QUANT_QC.R`), and README lines 36-44 do list five shell scripts — and found both statements accurate as written.
- The Docker image was not built or pulled, and the produced artefacts (`AnnData.h5ad`, `SummarizedExperiment.rds`, HTML reports) were not inspected, so their existence rests on the committed test rather than on observation.