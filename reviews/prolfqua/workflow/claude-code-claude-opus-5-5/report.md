---
title: "prolfqua — Workflow: AI-assisted part review"
author: "unattended run (AI-assisted, claude-code (version not recorded) / claude-opus-5-5)"
date: 2026-12-09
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
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✓"
      reason: "A DEA run writes the prolfquapp version and session info into the reports, R/prolfqua/package versions and step arguments into an analysis-record JSON, and the config YAML plus a minimal.yaml into the result folder; the default run has no random step that needs a seed. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "No test or documented procedure reruns the workflow on the same inputs and compares the results; the end-to-end tests only check that output files exist. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✓"
      reason: "testthat end-to-end tests run the DEA CLI script and run_dea() on the bundled simulated example (SIM reader + dataset_sim.csv) in the regular suite, which runs in CI. See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: "found"
      implementation: "prolfqua_dea.sh -i <dir> -d <annotation> -y config.yaml -s <software> (runs inst/application/CMD_DEA_V2.R); config from prolfqua_yaml.sh / run_make_yaml()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L121-L185"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L96-L131"
    - label: container image (Docker, Apptainer)
      status: "found"
      implementation: "Dockerfile (published as ghcr.io/prolfqua/prolfquapp); prolfquapp_docker.sh wrapper prefixing any CLI command"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/Dockerfile#L138-L157"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L30-L52"
    - label: pre-execution parameter validation
      status: "unclear"
      implementation: "list_to_R6_app_config() required-field check; .validate_nr_peptides(); run_dea() facade and software-key checks"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L368-L380"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L68-L74"
      note: "Code checks required YAML fields, nr_peptides, the model (facade) key and the software key before data are preprocessed (run_dea L293-L317), but other options (transform, aggregate, thresholds) are not checked up front on the YAML path, and no user documentation describes a validation step; only the --nr_peptides help text states a bound. Partial match to the row."
    - label: re-entry or restart from any step
      status: "unclear"
      implementation: "five separate file-coupled CLI steps (dataset, QC, YAML, contrasts, DEA)"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L127-L134"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L54-L60"
      note: "Each CLI step reads files written by earlier steps, so a later step can be rerun alone; but the DEA step itself (preprocess, aggregate, transform, fit, report) always runs from the beginning and has no documented resume or re-entry point."
    - label: workflow manager integration (Nextflow, Snakemake)
      status: "not found"
  new_features:
    - label: "fixed, undated output directory for pipeline use"
      implementation: "--flat_outdir option of prolfqua_dea.sh and prolfqua_qc.sh"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L298-L306"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L94-L94"
    - label: "run log file capturing parameters and error stack trace"
      implementation: "CMD_DEA_V2.R logger tee to prolfqua_<timestamp>.log in the result folder"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L140-L183"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/NEWS.md#L344-L344"
    - label: "LIMS job configuration import"
      implementation: "get_config() falls back to read_BF_yamlR6() for a B-Fabric job YAML"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L500-L554"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L488-L499"
  defects:
    - summary: "prolfquapp_docker.sh, the wrapper the README tells users to download, still pulls docker.io/prolfqua/prolfquapp by default, but NEWS says new images go only to GHCR and the publish workflow pushes only to ghcr.io/prolfqua/prolfquapp."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfquapp_docker.sh#L11-L12"
    - summary: "CMD_DEA_V2.R help text for --workunit says 'yaml configuration file', but the option sets the workunit ID (sync_opt_config)."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L27-L33"
  not_run:
    - "Nothing was installed or executed: the end-to-end tests, the CLI scripts and the Docker build were read, not run. Whether they pass at this commit is not verified."
    - "Whether two identical runs give byte-identical tables was not checked empirically (forbidden by the review rules). VSN and the other external fitting packages were not read to confirm they are deterministic."
    - "The published container images (GHCR, Docker Hub) were not pulled or inspected; only the Dockerfile and the publish workflow were read."
    - "The rendered documentation site (prolfqua.github.io/prolfquapp) was not consulted; only documentation inside the repositories counts."
    - "Harness version could not be recorded without running commands outside the allowed set."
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

qpda-review, from local plugin (`.qpda-plugin/skills/qpda-review`), commit unknown.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, all with exit status 0:
  - `git init -q src/prolfqua`, `git init -q src/prolfquapp`
  - `git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038`
  - `git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`
  - `git -C src/prolfqua checkout -q --detach FETCH_HEAD`, `git -C src/prolfquapp checkout -q --detach FETCH_HEAD`
  - `git -C src/prolfqua rev-parse HEAD`, `git -C src/prolfquapp rev-parse HEAD`
  - read-only inspection: `find src/prolfquapp -not -path "*/.git/*" -type f`; `nl -ba` on README.md, CMD_DEA_V2.R, R/cmd_helpers.R, R/utils.R, R/report_provenance.R, R/R6_AppConfiguration.R, R/R6_DEAReportGenerator.R, R/filter_by_peptide_count.R, R/preprocess_SIM.R, Dockerfile, prolfquapp_docker.sh, prolfqua_dea.sh, publish_docker.yml, R-CMD-check.yaml, the test files test-CMD_DEA_V2.R, test-run_dea.R, test-native-config-required-fields.R, test-flat_outdir.R, and prolfqua R/Record.R; `sed -n` ranges of R/report_helpers.R, R/quarto_report_helpers.R, NEWS.md, vignettes/Grp2Analysis_V2_R6.qmd, vignettes/QCandSSE_tabset.qmd, prolfqua R/record_accessors.R, R/tidyMS_stats.R, R/LFQDataStats.R; `grep -n`/`grep -rn` searches for validation, seeds, sessionInfo, packageVersion, write_record, nextflow/snakemake/apptainer/singularity, restart/rerun/deterministic.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

In prolfqua the workflow part is provided by the companion package prolfquapp: five shell scripts (dataset, QC, YAML, contrasts, DEA) that call Rscript, with the DEA run (`prolfqua_dea.sh` → `CMD_DEA_V2.R` → `run_dea()` + `write_dea_run_outputs()`) taking a YAML configuration and needing no interaction, plus a Docker image and a wrapper script. Results carry package versions, the parameters and an analysis record, and end-to-end tests run the DEA on simulated example data (✓, ✓). No test or documented procedure shows that a rerun gives identical results (✗). There is no workflow-manager integration. Parameter validation and restart are only partly covered.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✓ | The reports carry the prolfquapp version and sessionInfo, an analysis-record JSON carries R, prolfqua and package versions with step arguments, and the config YAML plus minimal.yaml are copied next to the results. The default run has no random step. See 1. |
| WRK-REP-RERUN | ✗ | No test or documented procedure reruns the workflow on the same inputs and compares the results. See 2. |
| WRK-STD-EXTTEST | ✓ | The end-to-end tests run CMD_DEA_V2.R and run_dea() on the bundled simulated example, in the regular suite run by CI. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | found | [`prolfqua_dea.sh -y config.yaml` → CMD_DEA_V2.R](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L121-L185), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L96-L131) |
| container image (Docker, Apptainer) | found | [Dockerfile `full` target](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/Dockerfile#L138-L157), [prolfquapp_docker.sh](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfquapp_docker.sh#L58-L97), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L30-L52) |
| pre-execution parameter validation | unclear | [Required-field check](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L368-L380), [nr_peptides check](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L56-L71) and [facade/software checks before preprocessing](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L293-L317) exist. Transform, aggregate and thresholds are not checked up front, and only the [`--nr_peptides` help text](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L68-L74) documents any of the checks. |
| re-entry or restart from any step | unclear | The [CLI steps are file-coupled](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L54-L60), so any one CLI step can be rerun alone. Inside the DEA step, [run_dea()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L293-L364) always runs from preprocessing, and no resume is documented. |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| fixed, undated output directory for pipeline use | [`--flat_outdir` / `get_zipdir()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L298-L306), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L94-L94) |
| run log file capturing parameters and error stack trace | [CMD_DEA_V2.R logger tee](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L140-L183), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/NEWS.md#L344-L344) |
| LIMS job configuration import | [get_config() / read_BF_yamlR6()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L500-L554), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L488-L499) |

# Details

## 1. WRK-REP-RECORD: versions and parameters are stored with the results

**Versions.**
- `DEAReportGenerator$write_DEA()` calls `prolfqua::write_record()` on the fitted contrast object and writes `DE_WU<id>_analysis_record.json` into the results directory.
- `write_record()` writes every step's call, arguments and `versions`. `.step_versions()` fills `versions` with the R version, the prolfqua version and the versions of any further packages the step names.
- The main DEA report renders a provenance table that includes `prolfquapp_version`, followed by `sessionInfo()`.

**Parameters.**
- `CMD_DEA_V2.R` logs all options and the full configuration tree to a log file in the result folder.
- `write_dea_run_outputs()` copies the input YAML, the annotation and the data files into `Inputs_WU_<id>/` and writes the effective configuration as `minimal.yaml`.
- The SummarizedExperiment metadata carries `processing_options`, the analysis and contrast configurations, the formula and the model.

**Random seeds.** The only random draw found in the DEA path is `slice_sample()` in the SD-vs-mean plot. That plot is off by default (`plot_sd_vs_mean = FALSE`) when the DEA run renders the sample-size report, so a default run has no seed to record.

- [write_DEA() writes the analysis record](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L183-L187)
- [write_record() steps with versions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L259-L290)
- [.step_versions(): R, prolfqua, packages](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L181-L191)
- [Report provenance including prolfquapp_version](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_provenance.R#L79-L93)
- [DEA report renders provenance table and sessionInfo](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L680-L686)
- [Parameters logged to run log](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L140-L158)
- [Inputs, config YAML and minimal.yaml copied to results](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L420-L427)
- [SummarizedExperiment metadata with processing_options and configurations](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L341-L371)
- [SSE report rendered with plot_sd_vs_mean = FALSE by default](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L103-L119)
- [Random subsample only inside the SD-vs-mean plot](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_stats.R#L361-L370)

## 2. WRK-REP-RERUN: no rerun-identity test or procedure

I searched the prolfquapp tests, README and vignettes, and the prolfqua tests, for a rerun or determinism check at workflow level. I found none.
- The end-to-end CLI test only checks the exit status and that `AnnData.h5ad` exists.
- The `run_dea()` tests check object classes, contrasts and the dispatch order. None of them runs the analysis twice and compares the results.
- The simulated input has a fixed seed (`sim_lfq_data(seed = 1234)`), which meets G5.5 for these tests, but no test uses it to show that results are identical across runs.

The design records what a rerun would need (see 1) but neither shows nor documents that a rerun gives identical results.

- [CLI e2e test asserts only exit status and file existence](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-CMD_DEA_V2.R#L51-L66)
- [run_dea() test asserts classes and contrasts](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-run_dea.R#L6-L33)
- [Simulated data use a default seed](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/simulate_LFQ_data.R#L163-L173)

## 3. WRK-STD-EXTTEST: end-to-end tests on example data

`test-CMD_DEA_V2.R` runs the full workflow the way a user would:
- it generates `config.yaml` with `CMD_MAKE_YAML.R`;
- it runs `CMD_DEA_V2.R` through Rscript on the bundled `dataset_sim.csv`, with the `prolfquapp.SIM` reader, which simulates peptide data with a fixed seed;
- it asserts the dated `DEA_` folder and `AnnData.h5ad`.

`test-run_dea.R` exercises `run_dea()` on the same example.

These tests sit in the regular testthat suite (skipped only on CRAN), and the GitHub Actions R-CMD-check workflow runs that suite on every push and pull request. G5.10 (flag-gated extended tests) and G5.12 (documented conditions for extended tests) do not apply, because the end-to-end tests are part of the default suite rather than a separate extended suite.

- [CLI end-to-end test](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-CMD_DEA_V2.R#L8-L67)
- [Example annotation used by the tests](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/sim_test/dataset_sim.csv#L1-L13)
- [SIM reader used as example input](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_SIM.R#L31-L90)
- [CI runs R CMD check, including testthat](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/.github/workflows/R-CMD-check.yaml#L1-L55)

# Defects noticed

- The Docker wrapper `prolfquapp_docker.sh`, which the README tells users to download, defaults to `docker.io/prolfqua/prolfquapp`. NEWS states that new images are published only to GHCR, and the publish workflow pushes only to `ghcr.io/prolfqua/prolfquapp`, so the wrapper would pull a stale image by default. Links: [wrapper default](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/bin/prolfquapp_docker.sh#L11-L12), [NEWS](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/NEWS.md#L291-L293), [publish workflow](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/.github/workflows/publish_docker.yml#L14-L15).
- In `CMD_DEA_V2.R`, the help text for `--workunit` reads "yaml configuration file", but [`sync_opt_config()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/utils.R#L38-L41) uses the option as the workunit ID. [Help text](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_DEA_V2.R#L27-L33).
- Note (not a defect, not in the YAML list): both repositories contain text addressed to AI agents: the README section "Using an LLM agent", and `CLAUDE.md`/`AGENTS.md` with developer instructions. This review treated that text as material and did not follow it. [README](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L13-L18).

# Not run

- Nothing was installed or executed: the end-to-end tests, the CLI scripts and the Docker build were read, not run. Whether they pass at this commit is not verified.
- Whether two identical runs give byte-identical tables was not checked empirically, because the review rules forbid running the tool. VSN and the other external fitting packages were not read to confirm they are deterministic.
- The published container images (GHCR, Docker Hub) were not pulled or inspected; only the Dockerfile and the publish workflow were read.
- The rendered documentation site (prolfqua.github.io/prolfquapp) was not consulted; only documentation inside the repositories counts.
- The harness version could not be recorded without running commands outside the allowed set.
