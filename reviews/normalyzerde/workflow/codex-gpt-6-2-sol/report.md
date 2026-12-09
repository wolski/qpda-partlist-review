---
title: "normalyzerde — Workflow: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex version unspecified / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: workflow
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: "Codex (version unspecified)"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: "WRK-REP-RECORD"
      verdict: "✗"
      reason: "The reports show the package version, but the results lack a complete record of run arguments and random seeds. See 1."
    - criterion: "WRK-REP-RERUN"
      verdict: "✗"
      reason: "The worked procedure runs each stage once, and the tests do not compare repeated workflow outputs. See 2."
    - criterion: "WRK-STD-EXTTEST"
      verdict: "✗"
      reason: "The suite tests individual functions on example data, but no test asserts outputs from the full workflow. See 3."
  features:
    - label: "full run without interaction, from a configuration file"
      status: "unclear"
      implementation: "Rscript -e with normalyzer() and normalyzerDE()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L113"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L63-L70"
      note: "Both stages can run through Rscript with explicit arguments. The design TSV describes samples and groups. No package-defined file configures the complete analysis."
    - label: "container image (Docker, Apptainer)"
      status: "unclear"
      implementation: "Optional docker-build-and-push CI job"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/.github/workflows/check-bioc.yml#L310-L354"
      note: "The checkout declares a publishing job with run_docker disabled by default. No Dockerfile or user-facing image instructions were found."
    - label: "pre-execution parameter validation"
      status: "found"
      implementation: "normalyzer(), normalyzerDE()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L117-L155"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L99-L112"
    - label: "re-entry or restart from any step"
      status: "unclear"
      implementation: "Exported stage functions and normalyzerDE() with a saved normalized matrix"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NAMESPACE#L3-L30"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L226-L317"
      note: "The vignette documents calling stages with their required intermediate objects and starting differential expression from a saved matrix. No general checkpoint or resume mechanism was found."
    - label: "workflow manager integration (Nextflow, Snakemake)"
      status: "not found"
  new_features:
    - label: "non-interactive command-line execution with explicit arguments"
      implementation: "Rscript -e with normalyzer() and normalyzerDE()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L316"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L63-L70"
  defects:
    - summary: "The normalization help labels dataPath as an output directory, but the entry point uses it to load the input matrix."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L35-L46"
    - summary: "The normalization help describes 15 as the default for sampleAbundThres, while the usage and function signature set 5."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L48-L56"
    - summary: "Two normalization help examples pass designMatrix, and one also passes retentionTimeWindow. Neither is a formal argument of normalyzer()."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L130-L142"
    - summary: "The zeroToNA option is documented as a toggle, but setupRawDataObject does not use it and the normalization verification step calls preprocessing that replaces zeroes unconditionally."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L72-L107"
    - summary: "The code organization text names normalyzerde as the differential expression entry point. The exported, case-sensitive name is normalyzerDE."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L110-L115"
  not_run:
    - "Tool, dependencies, tests, CI, and vignette examples were not installed, built, or executed under the source-only review. Runtime behavior, generated artifacts, and equality of two actual runs were not checked."
    - "Publication and usability of any external Docker image were not checked. The review was limited to the pinned repository."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: workflow
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d`.
- `cat .agents/skills/qpda-review/SKILL.md; ls -la` (exit 0)
- `git init -q src/NormalyzerDE` (exit 0)
- `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
- `rg -A 60 'id: workflow' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
- `git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d` (exit 0)
- `cat harness.log` (exit 0)
- `rg -n 'G5\.(5|10|12)' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
- `git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (exit 0)
- `sed -n '500,510p;550,580p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
- `rg --files --hidden -g '!.git' src/NormalyzerDE` (exit 0)
- `git -C src/NormalyzerDE rev-parse HEAD` (exit 0)
- `nl -ba src/NormalyzerDE/README.md` (exit 0)
- `nl -ba src/NormalyzerDE/R/NormalyzerDE.R` (exit 0)
- `nl -ba src/NormalyzerDE/R/printMeta.R` (exit 0)
- `nl -ba src/NormalyzerDE/tests/testthat/test_normMethods.R` (exit 0)
- `nl -ba src/NormalyzerDE/tests/testthat/test_calculateStatistics.R` (exit 0)
- `nl -ba src/NormalyzerDE/.github/workflows/check-bioc.yml` (exit 0)
- `nl -ba src/NormalyzerDE/vignettes/vignette.Rmd` (exit 0)
- `rg -n --hidden -g '!.git' -g '!*.tsv' -g '!*.txt' -i 'nextflow|snakemake|docker|apptainer|singularity|set\.seed|\.Random\.seed|sessionInfo|packageVersion|extended_tests|normalyzer(DE)?\(' src/NormalyzerDE` (exit 0)
- `nl -ba src/NormalyzerDE/tests/testthat.R` (exit 0)
- `nl -ba src/NormalyzerDE/R/outputUtils.R` (exit 0)
- `nl -ba src/NormalyzerDE/NAMESPACE` (exit 0)
- `nl -ba src/NormalyzerDE/man/normalyzer.Rd` (exit 0)
- `git -C src/NormalyzerDE status --short` (exit 0)
- `rg -n 'test_that|expect_|skip|stat_runs' src/NormalyzerDE/tests` (exit 0)
- `rg -n '^(getVerifiedNormalyzerObject|setupRawContrastObject|verifyContrasts|calculateContrasts|generateStatsReport|generatePlots)|sample\(|jitter\(|runif\(' src/NormalyzerDE/R` (exit 0)
- `nl -ba src/NormalyzerDE/R/inputVerification.R` (exit 0)
- `rg -n -C 5 'version <-|generateStatsReport <-|pdf\(|Sys.Date' src/NormalyzerDE/R/generatePlots.R` (exit 0)
- `git -C src/NormalyzerDE status --short` (exit 0)
- `rg -n -C 7 'version|FrontPage' src/NormalyzerDE/R/generatePlots.R` (exit 0)
- `rg -n -C 6 'generateStatsReport <-|pdf\(|dev.off' src/NormalyzerDE/R/calculateStatistics.R` (exit 0)
- `rg -n -C 5 'verifyContrasts\(|setMethod\("calculateContrasts' src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 0)
- `rg -n --hidden -g '!.git' -g '!*.tsv' -g '!*.txt' -i 'config file|checkpoint|resume|restart|nextflow|snakemake|identical results|reproducib' src/NormalyzerDE` (exit 1)
- `nl -ba src/NormalyzerDE/tests/testthat/test_inputVerification.R` (exit 0)
- `rg -n -C 6 'setupJobDir <-' src/NormalyzerDE/R/utils.R` (exit 0)
- `rg -n -C 4 'zeroToNA|dataMatrix\[.*== 0' src/NormalyzerDE/R/inputVerification.R` (exit 0)
- `rg -n -C 4 'check\(|no-vignettes|run_docker:' src/NormalyzerDE/.github/workflows/check-bioc.yml` (exit 0)
- `rg -n -C 4 'setupPlotting\(|plotPHist|plotFrontPage' src/NormalyzerDE/R/calculateStatistics.R` (exit 0)
- `rg -n '^(Package|Version|Authors)' src/NormalyzerDE/DESCRIPTION` (exit 0)
- `rg --files --hidden .agents` (exit 0)
- `ruby -ryaml -rdate -e 'header = File.read("report.md").split(/^---\s*$ /x)[1]; data = YAML.safe_load(header, permitted_classes: [Date]); data.fetch("qpda"); puts "YAML front matter parses"'` (exit 0)
- `git -C src/NormalyzerDE status --short` (exit 0)
- `head -n 70 report.md` (exit 0)
- `ruby -ryaml -rdate -e 'header = File.read("report.md").split(/^---\s*$ /x)[1]; review = YAML.safe_load(header, permitted_classes: [Date]).fetch("qpda"); parts = YAML.load_file(".agents/skills/qpda-review/references/partlist.yaml").fetch("parts"); part = parts.find { |entry| entry["id"] == "workflow" }; features = review.fetch("features"); raise "feature labels" unless features.map { |entry| entry["label"] } == part.fetch("features").map { |entry| entry["label"] }; raise "criteria" unless review.fetch("verdicts").map { |entry| entry["criterion"] } == part.fetch("criteria").map { |entry| entry["id"] }; puts "Feature and criterion order verified"'` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE provides separate R workflows for normalization and differential expression. Users can call both from the command line and pass a selected normalized matrix to the differential expression stage. The reports show the package version, while the review found gaps in run metadata, evidence of identical reruns, and automated end-to-end testing.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | The reports show the package version, but the results lack a complete record of run arguments and random seeds. See 1. |
| WRK-REP-RERUN | ✗ | The worked procedure runs each stage once, and the tests do not compare repeated workflow outputs. See 2. |
| WRK-STD-EXTTEST | ✗ | The suite tests individual functions on example data, but no test asserts outputs from the full workflow. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | unclear | [Rscript -e with normalyzer() and normalyzerDE()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L113), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L63-L70). Both stages can run through Rscript with explicit arguments. The design TSV describes samples and groups. No package-defined file configures the complete analysis. |
| container image (Docker, Apptainer) | unclear | [Optional docker-build-and-push CI job](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/.github/workflows/check-bioc.yml#L310-L354). The checkout declares a publishing job with run_docker disabled by default. No Dockerfile or user-facing image instructions were found. |
| pre-execution parameter validation | found | [normalyzer(), normalyzerDE()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L117-L155), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L99-L112) |
| re-entry or restart from any step | unclear | [Exported stage functions and normalyzerDE() with a saved normalized matrix](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NAMESPACE#L3-L30), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L226-L317). The vignette documents calling stages with their required intermediate objects and starting differential expression from a saved matrix. No general checkpoint or resume mechanism was found. |
| workflow manager integration (Nextflow, Snakemake) | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| non-interactive command-line execution with explicit arguments | [Rscript -e with normalyzer() and normalyzerDE()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L268-L316), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L63-L70) |

# Details

## 1. WRK-REP-RECORD: Run metadata

Both workflows call the same report cover function, which renders the installed package version and the job name. The normalization table writer saves data and identifies each normalization method in its filename. The differential expression wrapper saves the annotated statistics table and passes plotting thresholds to the report generator. Neither wrapper writes a run manifest with resolved arguments and RNG state.

- [Normalization output calls](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L169-L198)
- [Normalization report cover call](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L134-L143)
- [Differential expression report cover call](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L149-L171)
- [Version and job name on the report cover](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L225-L269)
- [Normalization table content and filenames](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L40)
- [Differential expression table and report outputs](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L301-L320)

## 2. WRK-REP-RERUN: Repeat-run identity

The vignette specifies the packaged input files, a selected normalized matrix, and a contrast. It contains no second run or comparison of outputs. The normalization tests check dimensions and rounded column sums from individual methods against expected values. They give component-level regression evidence. No fixed-seed workflow equality test or documented procedure demonstrating identical reruns was found. The report cover also prints the creation date.

- [Worked normalization-to-statistics procedure](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L68-L108)
- [Single-method expectations](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L13-L38)
- [Date on generated reports](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L267-L271)

## 3. WRK-STD-EXTTEST: End-to-end example-data tests

The package has a common testthat runner. The test named “Global test” loads bundled files and asserts the parser’s output. Other tests assert results from individual normalization and statistical functions. The vignette demonstrates both entry points on example data without asserting any generated results. No opt-in extended workflow test or documentation for its run conditions was found for G5.10 and G5.12. The CI package check passes `--no-vignettes`.

- [Shared testthat runner](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat.R#L1-L3)
- [Fixture-based input parser test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_inputVerification.R#L1-L41)
- [Welch calculation test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L175-L204)
- [Worked workflow example](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L78-L108)
- [Package check arguments](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/.github/workflows/check-bioc.yml#L259-L268)

# Defects noticed

- The normalization help labels dataPath as an output directory, but the entry point uses it to load the input matrix. [Evidence](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L35-L46), [Input loading call](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L117-L127)
- The normalization help describes 15 as the default for sampleAbundThres, while the usage and function signature set 5. [Evidence](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L48-L56), [Function defaults](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L97)
- Two normalization help examples pass designMatrix, and one also passes retentionTimeWindow. Neither is a formal argument of normalyzer(). [Evidence](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzer.Rd#L130-L142), [Function signature](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L113)
- The zeroToNA option is documented as a toggle, but setupRawDataObject does not use it and the normalization verification step calls preprocessing that replaces zeroes unconditionally. [Evidence](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L72-L107), [Unconditional preprocessing call](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L179-L191), [Zero replacement](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L443-L460)
- The code organization text names normalyzerde as the differential expression entry point. The exported, case-sensitive name is normalyzerDE. [Evidence](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L110-L115), [Exported spelling](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/NAMESPACE#L17-L19)

# Not run

- Tool, dependencies, tests, CI, and vignette examples were not installed, built, or executed under the source-only review. Runtime behavior, generated artifacts, and equality of two actual runs were not checked.
- Publication and usability of any external Docker image were not checked. The review was limited to the pinned repository.
