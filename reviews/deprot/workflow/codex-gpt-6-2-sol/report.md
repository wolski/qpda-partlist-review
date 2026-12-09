---
title: "deprot — Workflow: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: deprot
  part: workflow
  components:
    - name: DEprot
      repository: https://github.com/sebastian-gregoricchio/DEprot
      version: aadef39325590ac0bb627adf658de331054ec857
      commit: aadef39325590ac0bb627adf658de331054ec857
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "The analysis object retains settings and preprocessing seeds, but the optional HTML report captures the DEprot version at export time. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "Fixed-seed tests compare selected outputs, but whole-workflow result equality is not demonstrated. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "The time-course suite covers a counts-to-results example, but the standard LFQ workflow lacks a test from raw counts through preprocessing to results. See 3."
  features:
    - label: "full run without interaction, from a configuration file"
      status: "not found"
    - label: "container image (Docker, Apptainer)"
      status: "not found"
    - label: "pre-execution parameter validation"
      status: "unclear"
      implementation: "load.counts2() argument and input checks"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L56-L98"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L36-L55"
      note: "Input and import arguments are checked at the loading step. No workflow-wide validation pass was identified."
    - label: "re-entry or restart from any step"
      status: "unclear"
      implementation: "load.counts2(data.type = ...), samples.filter()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L281-L324"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L74-L88"
      note: "The package can work from prepared count tables and replay steps after filtering. The restart point for filtering is chosen from available count layers, with no documented arbitrary-step restart."
    - label: "workflow manager integration (Nextflow, Snakemake)"
      status: "not found"
  new_features:
    - label: "scripted analysis through composable R functions"
      implementation: "load.counts2(), normalize.counts(), impute.counts(), run.diff.analyses.limma(), get.results()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L620-L644"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L44-L129"
    - label: "analysis replay after sample filtering"
      implementation: "samples.filter()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L281-L324"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/samples.filter.Rd#L87-L93"
    - label: "HTML quality control report from a workflow result"
      implementation: "export.report()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L707-L723"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2091-L2101"
  defects:
    - summary: "The sample-filtering documentation describes replay of the prolfqua moderated-variance setting. The regression test for that branch explicitly skips it and reports a compatibility failure with the installed prolfqua."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-filter.samples.rebuild.R#L367-L377"
  not_run:
    - "DEprot installation, vignette builds, workflow examples and test execution were skipped for the source-only review. Runtime completion, report contents and result equality were not verified."
    - "Externally hosted Zenodo environment bundles and examples were not inspected. The review was limited to the pinned repository."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: workflow
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857`.
- Commands run, with exit status:
  - ``cat .agents/skills/qpda-review/SKILL.md; ls -a`` (exit 0)
  - ``cat .agents/skills/qpda-review/references/report-template.md`` (exit 0)
  - ``rg -n -A 47 'id: workflow' .agents/skills/qpda-review/references/partlist.yaml`` (exit 0)
  - ``git init -q src/DEprot`` (exit 0)
  - ``ls -a .agents/skills/qpda-review`` (exit 0)
  - ``rg -n 'G5\.(5|10|12)\b' .agents/skills/qpda-review/references/standards/general.md`` (exit 0)
  - ``git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857`` (exit 0)
  - ``head -30 harness.log`` (exit 0)
  - ``sed -n '496,579p' .agents/skills/qpda-review/references/standards/general.md`` (exit 0)
  - ``git -C src/DEprot checkout -q --detach FETCH_HEAD`` (exit 0)
  - ``nl -ba src/DEprot/README.md`` (exit 0)
  - ``git -C src/DEprot rev-parse HEAD`` (exit 0)
  - ``git -C src/DEprot ls-files`` (exit 0)
  - ``nl -ba src/DEprot/vignettes/DEprot.Rmd`` (exit 0)
  - ``rg -n 'load.counts|run.diff.analyses|set.seed|reproduc|extended' src/DEprot/tests/testthat/test-export.R src/DEprot/tests/testthat/helper-DEprot.R src/DEprot/tests/testthat/test-run.diff.analyses.R`` (exit 0)
  - ``rg -n 'sessionInfo|packageVersion|seed|metadata|saveRDS|write' src/DEprot/R/export.report.R src/DEprot/R/export.analyses.R src/DEprot/R/run.diff.analyses.R src/DEprot/R/impute.counts.R`` (exit 0)
  - ``rg -ni 'nextflow|snakemake|docker|apptainer|singularity|config(uration)? file|checkpoint|restart|resume|commandArgs|optparse|preflight' src/DEprot/R src/DEprot/man src/DEprot/vignettes src/DEprot/inst src/DEprot/README.md src/DEprot/.github`` (exit 0)
  - ``rg -n 'export.report|export.analyses|seed|saveRDS|readRDS' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd`` (exit 0)
  - ``rg -l 'run.diff.analyses|analyze.timecourse' src/DEprot/tests/testthat`` (exit 0)
  - ``rg -n 'DEprot.version|Parameters|analyses.parameters|sessionInfo|imputation.method|normalization.method|rmarkdown::render|fit.call' src/DEprot/R/export.report.R src/DEprot/R/run.diff.analyses.limma.R src/DEprot/R/export.analyses.R`` (exit 0)
  - ``nl -ba src/DEprot/.github/workflows/R-CMD-check.yaml`` (exit 0)
  - ``nl -ba src/DEprot/tests/testthat.R`` (exit 0)
  - ``rg -n 'test_that|load.counts|import.external|normalize.counts|impute.counts|run.diff.analyses|export.report|expect_identical|skip_' src/DEprot/tests/testthat/test-export.R src/DEprot/tests/testthat/test-impute.counts.R`` (exit 0)
  - ``codex --version`` (exit 0)
  - ``rg -n -A 18 'si <- utils::sessionInfo' src/DEprot/R/export.report.R`` (exit 0)
  - ``rg -n -A 64 'if \(isTRUE\(dpo@normalized\)' src/DEprot/R/export.report.R`` (exit 0)
  - ``rg -n 'read.|stop|config' src/DEprot/R/load.counts.R src/DEprot/man/load.counts.Rd src/DEprot/man/sample.config.Rd`` (exit 0)
  - ``rg -n -A 25 'DEprot.version      =' src/DEprot/R/export.report.R`` (exit 0)
  - ``rg -n -A 28 'The full object can' src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd`` (exit 0)
  - ``rg -n 'test_that|load.counts|run.diff.analyses|normalize.counts|impute.counts|expect_' src/DEprot/tests/testthat/test-filter.samples.rebuild.R src/DEprot/tests/testthat/test-run.diff.analyses.limma.R`` (exit 0)
  - ``rg -n -A 32 '# Export diff analyses parameters' src/DEprot/R/export.analyses.R`` (exit 0)
  - ``rg -n 'skip_if|workflow|end.to.end|pipeline|EXTENDED_TESTS' src/DEprot/tests src/DEprot/cran-comments.md`` (exit 0)
  - ``rg -n -A 19 'the imputation is reproducible' src/DEprot/tests/testthat/test-impute.counts.R`` (exit 0)
  - ``rg -n -A 65 'differential.analyses.params =' src/DEprot/R/run.diff.analyses.limma.R`` (exit 0)
  - ``rg -n -A 48 'We restart from' src/DEprot/R/samples.filter.R`` (exit 0)
  - ``rg -n -A 30 'Differential analys' src/DEprot/R/export.report.R`` (exit 0)
  - ``rg -n -A 22 'an HTML report is rendered' src/DEprot/tests/testthat/test-export.R`` (exit 0)
  - ``rg -n 'test_that|load.counts|expect_|analyze.timecourse' src/DEprot/tests/testthat/test-timecourse.R`` (exit 0)
  - ``rg -n 'rebuild|recomput|replay' src/DEprot/man/samples.filter.Rd`` (exit 0)
  - ``rg -n 'counts|stop\(' src/DEprot/R/load.counts2.R`` (exit 0)
  - ``git --no-optional-locks -C src/DEprot status --porcelain`` (exit 0)
  - ``rg -n 'version|seed|params = list' src/DEprot/R/timecourse.R`` (exit 0)
  - ``rg -n 're-runs|normalize.counts|impute.counts|run.diff.analyses' src/DEprot/R/samples.filter.R`` (exit 0)
  - ``rg -n -A 35 "^'"\\details' src/DEprot/man/samples.filter.Rd`` (exit 0)
  - ``rg -n 'Version:|Config/testthat' src/DEprot/DESCRIPTION`` (exit 0)
  - ``rg -n -B 14 -A 15 'differential.analyses.params = list' src/DEprot/R/run.diff.analyses.limma.R`` (exit 0)
  - ``rg -n -A 18 "^tb <-" src/DEprot/tests/testthat/test-export.R`` (exit 1)
  - ``nl -ba src/DEprot/cran-comments.md`` (exit 0)
  - ``rg -n -A 13 'saveRDS\(object = DEprot.analyses.object,' src/DEprot/R/export.analyses.R`` (exit 0)
  - ``rg -n -A 24 "^sim <-" src/DEprot/tests/testthat/test-timecourse.R`` (exit 0)
  - ``rg -n 'quick start|load.counts2|seed|already' src/DEprot/vignettes/articles/DEprot.timecourse.vignette.Rmd`` (exit 0)
  - ``rg -n -A 14 'missForest.max.iterations = missForest.max.iterations' src/DEprot/R/impute.counts.R`` (exit 1)
  - ``rg -n 'tb.limma|tb.dpo.imp' src/DEprot/tests/testthat/helper-DEprot.R`` (exit 0)
  - ``rg -n -A 19 'rebuilds a fresh' src/DEprot/man/samples.filter.Rd`` (exit 0)
  - ``rg '"type":"item.started".*"type":"command_execution"' harness.log`` (exit 0)
- The review used source inspection only. DEprot and its dependencies were neither installed nor executed. Tests were read.
- The cloned working tree was clean after inspection.

# Headline

DEprot documents a workflow assembled from R functions that load LFQ counts and sample metadata, normalize and impute counts, run differential analysis, and extract results. The result objects retain analysis settings and preprocessing seeds, and the tests cover individual stages and a time-course example. The reviewed evidence falls short of recording the analysis-time DEprot version, showing whole-workflow result equality, and testing the standard LFQ workflow end to end.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | The analysis object retains settings and preprocessing seeds, but the optional HTML report captures the DEprot version at export time. See 1. |
| WRK-REP-RERUN | ✗ | Fixed-seed tests compare selected outputs, but whole-workflow result equality is not demonstrated. See 2. |
| WRK-STD-EXTTEST | ✗ | The time-course suite covers a counts-to-results example, but the standard LFQ workflow lacks a test from raw counts through preprocessing to results. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | not found |  |
| container image (Docker, Apptainer) | not found |  |
| pre-execution parameter validation | unclear | [load.counts2() argument and input checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L56-L98), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L36-L55). Input and import arguments are checked at the loading step. No workflow-wide validation pass was identified. |
| re-entry or restart from any step | unclear | [load.counts2(data.type = ...), samples.filter()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L281-L324), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L74-L88). The package can work from prepared count tables and replay steps after filtering. The restart point for filtering is chosen from available count layers, with no documented arbitrary-step restart. |
| workflow manager integration (Nextflow, Snakemake) | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| scripted analysis through composable R functions | [load.counts2(), normalize.counts(), impute.counts(), run.diff.analyses.limma(), get.results()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L620-L644), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L44-L129) |
| analysis replay after sample filtering | [samples.filter()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L281-L324), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/samples.filter.Rd#L87-L93) |
| HTML quality control report from a workflow result | [export.report()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L707-L723), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2091-L2101) |

# Details

## 1. WRK-REP-RECORD: Recording workflow provenance

The limma result carries normalization, randomization and imputation settings, contrasts and differential-analysis parameters. DEprot documents storing the imputation seed and recovering both preprocessing seeds when applicable. The standard export serializes the result object and writes a differential-analysis parameter table. The optional HTML report renders the stored settings alongside summaries, but it obtains the DEprot package version and session information from the report-generation session. The result and its RDS therefore lack a record of the DEprot version that produced the analysis.

- [Limma result construction](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L620-L644)
- [Preprocessing settings and seed recovery](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/samples.filter.Rd#L95-L117)
- [Result object export](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L85-L94)
- [Parameter table export](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L138-L151)
- [HTML preprocessing settings](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L414-L464)
- [HTML differential-analysis parameters](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L572-L577)
- [Installed version lookup at export](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L181-L183)
- [Report-generation session information](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L707-L723)

## 2. WRK-REP-RERUN: Reproducing results

The quick start specifies a seed for missForest, then uses a bundled pre-imputed object in its evaluated example. The SVD imputation test calls imputation twice with seed 42 and compares the matrices. A time-course test compares adjusted p-values and clustering assignments across two fits with the same seed. These address fixed-seed testing under G5.5 for individual steps and outputs. The reviewed procedures and assertions do not demonstrate identical results across two complete runs from the same workflow inputs.

- [Quick-start imputation example and bundled object](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L74-L88)
- [Fixed-seed SVD imputation test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L127-L136)
- [Fixed-seed time-course comparison](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-timecourse.R#L285-L292)
- [Environment restoration instructions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/README.md#L86-L104)

## 3. WRK-STD-EXTTEST: End-to-end testing

The testthat suite exercises a time-course example from simulated complete counts and metadata through fitted results, asserting the result class, dimensions and columns. The standard LFQ quick start substitutes a pre-imputed object, the limma test starts with a pre-imputed fixture, and the HTML export test starts with a precomputed limma result. These checks leave the standard raw-count workflow through preprocessing and differential results uncovered by a single end-to-end test.

For G5.10, the repository uses a common testthat entry point with package-check CI. The HTML rendering test is gated on CRAN status, dependencies and Pandoc availability. For G5.12, the CRAN notes describe the local check environment and optional dependencies. No extended test of the full standard LFQ workflow or instructions covering the requirements and outputs of such a test were identified.

- [Time-course example setup](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-timecourse.R#L3-L21)
- [Time-course result assertions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-timecourse.R#L152-L162)
- [Quick-start preprocessing](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L60-L88)
- [Limma test using a pre-imputed fixture](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.limma.R#L24-L34)
- [Export fixture declarations](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/helper-DEprot.R#L11-L12)
- [HTML rendering test and prerequisites](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-export.R#L173-L190)
- [testthat entry point](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat.R#L1-L4)
- [Package-check CI setup](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/.github/workflows/R-CMD-check.yaml#L33-L55)
- [CRAN check environment and optional dependencies](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/cran-comments.md#L1-L15)

# Defects noticed

- The sample-filtering documentation describes replay of the prolfqua moderated-variance setting. The regression test for that branch explicitly skips it and reports a compatibility failure with the installed prolfqua. The failure was reported by the repository and was not reproduced during this review. [Documented recovery of the prolfqua settings](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/samples.filter.Rd#L115-L126), [skipped regression test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-filter.samples.rebuild.R#L367-L377).

# Not run

- DEprot installation, vignette builds, workflow examples and test execution were skipped for the source-only review. Runtime completion, report contents and result equality were not verified.
- Externally hosted Zenodo environment bundles and examples were not inspected. The review was limited to the pinned repository.
