---
title: "prolfqua — Workflow: AI-assisted part review"
author: "Witold Wolski (AI-assisted, Codex / GPT-6)"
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "The workflow saves parameters and package versions, but the run record has no random-seed field. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "The CLI test checks run completion and file creation without comparing results across identical runs. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "An end-to-end test runs under testthat, but the CLI test lacks an explicit extended-test opt-in and dedicated documentation of its run conditions. See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: "found"
      implementation: "prolfqua_dea.sh --yaml"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L121-L185"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131"
    - label: container image (Docker, Apptainer)
      status: "found"
      implementation: "prolfquapp_docker.sh"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfquapp_docker.sh#L58-L97"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L24-L52"
    - label: pre-execution parameter validation
      status: "found"
      implementation: "prolfqua_dea.sh --model / --nr_peptides (run_dea(), sync_opt_config(), get_config())"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L293-L325"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L51-L74"
    - label: re-entry or restart from any step
      status: "unclear"
      implementation: "DEA report template consumes a saved DEAnalyse.rds"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L172-L205"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L36-L46"
      note: "Saved results support re-entry into report rendering only. The documented CLI exposes no arbitrary-stage restart."
    - label: workflow manager integration (Nextflow, Snakemake)
      status: "not found"
  new_features: []
  defects:
    - summary: "The Docker wrapper defaults to Docker Hub although the release notes say new images are published to GHCR."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfquapp_docker.sh#L10-L19"
    - summary: "Both repositories contain agent-facing development directions. prolfquapp also ships an agent skill for operating the CLI. These instructions were treated as review material."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/prolfquapp-dea/SKILL.md#L1-L12"
  not_run:
    - "Package installation, examples, workflows and test execution were outside the source-only review. Observed repeat-run equality, output contents on disk and report rendering were therefore unverified."
    - "Container build, registry availability and container execution were unverified under the source-only and clone-only network rules."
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

qpda-review, from local plugin.

# Method

- Components cloned: prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038`, prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`.
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/prolfqua` (exit 0)
  - `git init -q src/prolfquapp` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 90 'id: workflow' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038` (exit 0)
  - `git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (exit 0)
  - `rg -n -A 5 'G5\.(5|10|12)' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -n 25 harness.log` (exit 0)
  - `git -C src/prolfqua checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/prolfquapp checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/prolfqua rev-parse HEAD` (exit 0)
  - `git -C src/prolfquapp rev-parse HEAD` (exit 0)
  - `ls -a src/prolfquapp` (exit 0)
  - `ls -a src/prolfqua` (exit 0)
  - `rg --files --hidden src/prolfquapp -g '!.git'` (exit 0)
  - `rg -in 'nextflow|snakemake|apptainer|docker|prolfquapp|extended_tests|end.to.end' src/prolfqua -g '*.md' -g '*.Rmd' -g '*.yml' -g '*test*.R'` (exit 0)
  - `rg -n -i 'docker|yaml|restart|nextflow|snakemake|test|provenance|seed|validate' src/prolfquapp/README.md` (exit 0)
  - `rg -n 'run_dea|set.seed|provenance|validate|write|config|version' src/prolfquapp/inst/application/CMD_DEA_V2.R` (exit 0)
  - `rg -n -i 'version|seed|param|session' src/prolfquapp/R/report_provenance.R src/prolfqua/R -g '*record*' -g 'report_provenance.R'` (exit 0)
  - `rg -n 'test_that|skip|expect_|run_dea' src/prolfquapp/tests/testthat/test-CMD_DEA_V2.R src/prolfquapp/tests/testthat/test-run_dea.R` (exit 0)
  - `rg -n -i --hidden -g '!.git' -g '!*.html' 'nextflow|snakemake|apptainer|checkpoint|restart from|resume from' src/prolfqua src/prolfquapp` (exit 0)
  - `nl -ba src/prolfqua/tests/README.md` (exit 0)
  - `rg -n '^[# ]|must|should' src/prolfqua/AGENTS.md src/prolfquapp/AGENTS.md src/prolfqua/CLAUDE.md src/prolfquapp/CLAUDE.md -m 10` (exit 0)
  - `nl -ba src/prolfquapp/inst/application/CMD_DEA_V2.R` (exit 0)
  - `rg -n 'write_dea_run_outputs|run_dea <-|sync_opt_config <-|get_config <-|set.seed|Random.seed|sessionInfo' src/prolfquapp/R src/prolfquapp/inst/application -g '*.R'` (exit 0)
  - `nl -ba src/prolfquapp/tests/testthat/test-CMD_DEA_V2.R` (exit 0)
  - `nl -ba src/prolfquapp/.github/workflows/R-CMD-check.yaml` (exit 0)
  - `nl -ba src/prolfquapp/inst/application/bin/prolfquapp_docker.sh` (exit 0)
  - `nl -ba src/prolfquapp/.github/workflows/publish_docker.yml` (exit 0)
  - `nl -ba src/prolfquapp/README.md` (exit 0)
  - `rg -n -i 'repeatab|determin|reproduc|same inputs|rerun|resume|staged' src/prolfquapp -g '*.md' -g '*.Rd' -g '*.R' -g '!NEWS.md' -m 3` (exit 0)
  - `rg -n '^' src/prolfquapp/R/cmd_helpers.R -g '*.R' -A 175 -e '^run_dea <-'` (exit 2)
  - `nl -ba src/prolfquapp/R/utils.R` (exit 0)
  - `nl -ba src/prolfquapp/R/report_provenance.R` (exit 0)
  - `nl -ba src/prolfquapp/man/run_dea.Rd` (exit 0)
  - `nl -ba src/prolfquapp/man/sync_opt_config.Rd` (exit 0)
  - `nl -ba src/prolfquapp/inst/application/bin/prolfqua_dea.sh` (exit 0)
  - `rg -n 'seed|RNG|sample\(' src/prolfqua/R -g '*.R' -m 2` (exit 0)
  - `rg -n 'tests|Testing|testthat|quarto|pandoc' src/prolfquapp/AGENTS.md src/prolfquapp/DESCRIPTION src/prolfquapp/prolfquapp-dea/SKILL.md` (exit 0)
  - `nl -ba src/prolfquapp/tests/testthat.R` (exit 0)
  - `nl -ba src/prolfquapp/R/preprocess_SIM.R` (exit 0)
  - `rg -n -i 'seed|validate|nr_peptides' src/prolfquapp/R/R6_AppConfiguration.R src/prolfquapp/man/ProcessingOptions.Rd` (exit 0)
  - `rg -n 'report_provenance|packageVersion|write_record|readRDS|render_dea_reports' src/prolfquapp/R src/prolfquapp/vignettes -g '*.R' -g '*.qmd'` (exit 0)
  - `rg -n -i 'repeatab|same inputs|rerun|determin' src/prolfqua/tests src/prolfqua/vignettes -m 2` (exit 0)
  - `rg -n '^' src/prolfquapp/AGENTS.md -m 47` (exit 0)
  - `rg -n '^' src/prolfqua/AGENTS.md -m 28` (exit 0)
  - `rg -n '^Authors|cre|Version' src/prolfquapp/DESCRIPTION src/prolfqua/DESCRIPTION` (exit 0)
  - `rg -n 'set.seed|with_seed|seed = ' src/prolfqua/R/simulate_LFQ_data.R` (exit 0)
  - `rg -n 'report|skip|quarto' src/prolfquapp/tests/testthat/test-render-dea-reports.R -m 28` (exit 0)
  - `rg -n -A 28 -e '\.validate_nr_peptides <-' src/prolfquapp/R` (exit 0)
  - `rg -n -A 42 -B 12 -e 'popR6\$nr_peptides <-' src/prolfquapp/R/R6_AppConfiguration.R` (exit 0)
  - `rg -n -A 12 -B 8 -e 'record_file <-' -e 'write_DEA_all = ' src/prolfquapp/R/R6_DEAReportGenerator.R` (exit 0)
  - `rg -n -A 35 -e '^write_record <-' src/prolfqua/R/record_accessors.R` (exit 0)
  - `rg -n -i 'resume|restart|render_quarto_dea_report|DEAResultReader' src/prolfquapp/README.md src/prolfquapp/man src/prolfquapp/prolfquapp-dea -m 4` (exit 0)
  - `rg -n -i 'test|skip' src/prolfquapp/tests/testthat/test-CMD_DEA_CD.R -m 12` (exit 0)
  - `rg -n -A 8 -B 3 'ghcr|docker.io' src/prolfquapp/NEWS.md -m 5` (exit 0)
  - `git -C src/prolfquapp status --short` (exit 0)
  - `git -C src/prolfqua status --short` (exit 0)
  - `rg -n -A 24 -B 3 -e '^get_config <-' src/prolfquapp/R/R6_AppConfiguration.R` (exit 0)
  - `rg -n -A 9 -B 4 -e 'minimum.*peptide|missing required' src/prolfquapp/NEWS.md -m 6` (exit 0)
  - `rg -n -A 23 -B 3 -e '^test_that' src/prolfquapp/tests/testthat/test-native-config-required-fields.R -m 3` (exit 0)
  - `rg -n -A 34 -e '^render_dea_reports <-' src/prolfquapp/R/quarto_report_helpers.R` (exit 0)
  - `rg -n '^' src/prolfquapp/prolfquapp-dea/SKILL.md -m 20` (exit 0)
  - `rg -n '^[[:space:]]*(arg|\.record_step|\.record_add_step)|packageVersion' src/prolfqua/R/Record.R -m 12` (exit 0)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.
- The workspace date and the package maintainer were used for the header. The harness version and exact model variant were unavailable.

# Headline

prolfquapp runs differential expression analysis from prepared quantification files, sample annotation and YAML settings, calling prolfqua for the statistical analysis and writing results and reports. The run preserves settings and version information but lacks a run-level seed record or an identical-rerun check. An end-to-end test exists for simulated data, with gaps in extended-test controls and documentation.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | The workflow saves parameters and package versions, but the run record has no random-seed field. See 1. |
| WRK-REP-RERUN | ✗ | The CLI test checks run completion and file creation without comparing results across identical runs. See 2. |
| WRK-STD-EXTTEST | ✗ | An end-to-end test runs under testthat, but the CLI test lacks an explicit extended-test opt-in and dedicated documentation of its run conditions. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | found | [prolfqua_dea.sh --yaml](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L121-L185), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131) |
| container image (Docker, Apptainer) | found | [prolfquapp_docker.sh](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfquapp_docker.sh#L58-L97), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L24-L52) |
| pre-execution parameter validation | found | [prolfqua_dea.sh --model / --nr_peptides (run_dea(), sync_opt_config(), get_config())](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L293-L325), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L51-L74) |
| re-entry or restart from any step | unclear | [DEA report template consumes a saved DEAnalyse.rds](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L172-L205), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L36-L46). Saved results support re-entry into report rendering only. The documented CLI exposes no arbitrary-stage restart. |
| workflow manager integration (Nextflow, Snakemake) | not found |  |

New features (no row yet):

none

# Details

## 1. WRK-REP-RECORD: Run provenance

The CLI logs the resolved options and configuration. The output writer copies the original YAML and other inputs into the output tree and serializes the resolved configuration as `minimal.yaml`. Its report generator also writes a contrast analysis JSON sidecar with step arguments, package versions and events. The DEA report includes a provenance table with the prolfquapp version. These writers provide no run-level random-seed field or general capture of RNG state.

- [Resolved options and configuration in the CLI log](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L140-L158)
- [Archived inputs and resolved YAML](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L420-L427)
- [DEA analysis sidecar](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L181-L187)
- [Core JSON fields](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L259-L289)
- [Report provenance fields](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_provenance.R#L79-L112)

## 2. WRK-REP-RERUN: Identical reruns

The README documents how to launch DEA with the same input paths and YAML. The CLI test generates a configuration and runs DEA once. Its assertions cover process exit, the results directory and the presence of `AnnData.h5ad`. They do not compare tables or serialized analysis results between runs. The SIM reader uses a simulation with a default seed of 1234, and also generates random annotation strings. The fixed simulation seed addresses part of G5.5 for the test fixture. No workflow-level equality assertion or documented comparison procedure was found.

- [Documented command](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131)
- [Single-run test and assertions](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-CMD_DEA_V2.R#L1-L67)
- [SIM data generation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_SIM.R#L31-L42)
- [SIM annotation strings](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_SIM.R#L75-L89)
- [Core simulation default seed](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/simulate_LFQ_data.R#L164-L173)

## 3. WRK-STD-EXTTEST: End-to-end coverage

prolfquapp uses the same testthat framework for its CLI test and other package tests. The CLI test starts an R subprocess on the packaged SIM annotation fixture and checks for a final AnnData output. It skips on CRAN or when required installed files are missing. The test also skips if YAML generation leaves no configuration. This demonstrates end-to-end test coverage in the design.

For G5.10 the CLI check runs under the common framework outside CRAN, with no separate user-controlled extended-test opt-in identified. For G5.12 the developer instructions give generic test commands, while the CLI fixture requirements and output assertion reside in the test source. The prolfqua core separately documents a flag and runtime, memory, platform and artifact expectations for its extended tests. Those instructions describe core statistical tests and do not cover the prolfquapp CLI test.

- [CLI fixture, skip conditions and assertions](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-CMD_DEA_V2.R#L1-L67)
- [Common testthat entry point](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat.R#L9-L12)
- [Package CI check](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/.github/workflows/R-CMD-check.yaml#L47-L55)
- [prolfquapp developer test commands](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L37-L43)
- [prolfqua extended-test documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/README.md#L11-L22)

# Defects noticed

- The Docker wrapper defaults to Docker Hub although the release notes say new images are published to GHCR. [Wrapper defaults](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfquapp_docker.sh#L10-L19), [Release notes](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/NEWS.md#L291-L293).
- Both repositories contain agent-facing development directions. prolfquapp also ships an agent skill for operating the CLI. These instructions were treated as review material. [prolfqua agent instructions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L16), [prolfquapp agent instructions](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L1-L17), [Bundled prolfquapp skill](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/prolfquapp-dea/SKILL.md#L1-L12).

# Not run

- Package installation, examples, workflows and test execution were outside the source-only review. Observed repeat-run equality, output contents on disk and report rendering were therefore unverified.
- Container build, registry availability and container execution were unverified under the source-only and clone-only network rules.
