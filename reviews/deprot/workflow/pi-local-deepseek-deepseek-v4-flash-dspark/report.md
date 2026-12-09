---
title: "deprot — Workflow: AI-assisted part review"
author: "qpda-review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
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
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✓"
      reason: "Parameters and random seeds are stored in the DEprot object slots and the DEprot/R/package versions are recorded by export.report() and generate.mm(). See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✓"
      reason: "A test runs imputation twice with a fixed seed and asserts identical imputed counts, and seeds/parameters are recorded and reused for a documented rerun. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "Tests run individual workflow steps (and samples.filter replays the pipeline) on example data, but there is no end-to-end test running the full workflow from inputs to results, and no extended-test flag (G5.10) or documented extended-test conditions (G5.12). See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: "not found"
    - label: container image (Docker, Apptainer)
      status: "not found"
    - label: pre-execution parameter validation
      status: "found"
      implementation: "load.counts2(), impute.counts(), MA.plot() and the other entry points validate their inputs/parameters before executing"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L55-L100"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/load.counts2.Rd#L20-L40"
    - label: re-entry or restart from any step
      status: "unclear"
      implementation: "samples.filter(), reapply.thresholds()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L1-L19"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2505-L2521"
      note: "samples.filter() re-derives the whole pipeline from the object's recorded settings (a re-entry point) and reapply.thresholds() recomputes the differential status and thresholds without re-running the analyses, but there is no formal workflow with named steps to restart from an arbitrary one, so the row is only partly matched."
    - label: workflow manager integration (Nextflow, Snakemake)
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "The DEprot package was not installed and none of its functions, tests, vignettes or build were executed; all evidence is source-traced from source, documentation and test files."
    - "Whether export.report() renders correctly and whether the imputation reproducibility test passes at this commit was not verified by execution; only the test and function source were read."
    - "Whether the workflow runs non-interactively (for example via Rscript) was not verified by execution."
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

qpda-review, from the local plugin at `<repository>/skills/qpda-review`.

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857` (`git -C src/DEprot rev-parse HEAD`).
- Commands run, verbatim, with their exit status:
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD` → exit 0
  - `git -C src/DEprot rev-parse HEAD` → exit 0, `aadef39325590ac0bb627adf658de331054ec857`
  - read-only inspection only: `ls`, `find`, `nl -ba`, `sed -n`, `grep`, `rg`, `cat` (no shell variables, loops or command substitution).
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot is an R package of composable analysis functions that a user orchestrates in a script or vignette: it builds a `DEprot`/`DEprot.analyses` object from counts and metadata, then applies normalisation, imputation and differential analyses step by step. It records parameters and random seeds in the object and, via `export.report()` and `generate.mm()`, records the DEprot/R/package versions, so the two reproducibility criteria are met; but it provides no containerised, config-file-driven non-interactive full run, no container image and no workflow-manager integration, and its test suite exercises individual steps and the `samples.filter` pipeline replay rather than a single end-to-end run of the whole workflow.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✓ | Parameters and random seeds are stored in the DEprot object slots, and the DEprot/R/package versions are recorded by export.report() and generate.mm(). See 1. |
| WRK-REP-RERUN | ✓ | A test runs imputation twice with a fixed seed and asserts identical imputed counts, and seeds/parameters are recorded and reused for a documented rerun. See 2. |
| WRK-STD-EXTTEST | ✗ | Tests run individual workflow steps (and samples.filter replays the pipeline) on example data, but there is no end-to-end test running the full workflow from inputs to results, and no extended-test flag (G5.10) or documented extended-test conditions (G5.12). See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | not found | |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | found | [load.counts2()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L55-L100), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/load.counts2.Rd#L20-L40) |
| re-entry or restart from any step | unclear | [samples.filter()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L1-L19), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2505-L2521) |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. WRK-REP-RECORD: recording tool version, parameters and random seeds

The design records the parameters and the random seeds of each step in the object, and records the tool and package versions in the artefacts generated from it.

The `DEprot` class stores the method slots that carry the parameters of each step (`randomization.method`, `normalization.method`, `imputation.method`), and the `DEprot.analyses` extension adds `contrasts` and `differential.analyses.params`:

- [DEprot slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)
- [DEprot.analyses slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L72-L76)

The seed actually used by imputation is saved into the `imputation.method` list:

- [imputation method list, including `seed`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L598-L608)

The DEprot version, the analysis parameters and the full session/package versions are recorded by `export.report()`:

- [DEprot version captured at report time](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L181-L182)
- [Analysis parameters block (raw, normalisation, randomization, imputation)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L399-L465)
- [Packages and session information](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L706-L728)

`generate.mm()` similarly records the R version, the DEprot version, the per-step parameters and the package versions appended to each citation:

- [R version, DEprot version and dataset parameters](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L361-L368)
- [Package versions appended to the reference list](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L946-L961)

One nuance: the `DEprot` object itself has no version slot, so the version is captured at report/`generate.mm` time rather than being stored in the object that produced the results. In the usual same-session usage this records the correct version; the criterion is nonetheless met because the version, parameters and seeds are all recorded with the results.

## 2. WRK-REP-RERUN: reproducible rerun with the same inputs and parameters

The random steps accept a fixed seed, the seed is recorded in the object, and a test demonstrates reproducibility.

- [Imputation seed handling (fixed seed, integer coercion, `set.seed`)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L123-L132)
- [Test: "the imputation is reproducible with a fixed seed" runs imputation twice with `seed = 42` and asserts identical imputed counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L127-L136)
- [samples.filter() recovers the parameters from the object and re-uses the saved seeds so the re-computation is reproducible](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L63-L100)
- [generate.mm() reads and reports the randomization and imputation seeds](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L481-L529)

This satisfies G5.5 (fixed random seed) and provides both a test (imputation reproducibility) and a documented procedure (the recorded seeds/parameters, surfaced by `generate.mm()` and reused by `samples.filter()`) for rerunning with identical results.

## 3. WRK-STD-EXTTEST: end-to-end tests on example data

The test suite exercises the individual workflow steps on the shipped example objects and replays the pipeline in `samples.filter()`, but there is no single end-to-end test that runs the full workflow (load → normalise → impute → differential analysis) from inputs to results, and the extended-test standards (G5.10, G5.12) are not met.

- [Differential analyses run on the shipped example object (`test.toolbox$dpo.imp`)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.R#L24-L31)
- [Imputation run on example counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L11-L28)
- [samples.filter() re-derives the pipeline (normalisation, randomization, imputation, differential analyses) on example objects](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-filter.samples.rebuild.R#L28-L36)
- [Differential analyses recomputed on retained samples](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-samples.filter.R#L208-L225)

These tests start from pre-built `DEprot`/`DEprot.analyses` objects (the `test.toolbox` fixtures) rather than from a raw input table through to results, and the pipeline-replay tests are gated by `skip_on_cran()` / `skip_if_not_installed()` rather than by an extended-test environment flag. The CI workflow runs the standard check with no extended-test gate:

- [R-CMD-check workflow (no extended-test flag)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/.github/workflows/R-CMD-check.yaml#L1-L43)

The workaround used in one test file makes the absence explicit: instead of re-running the analyses, it edits the parameter slots to reach the branches of `generate.mm()`, because re-running "would cost minutes for a paragraph of text":

- [test-generate.mm.engines.R header: slots edited instead of re-running the analyses](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-generate.mm.engines.R#L1-L8)

Because the criterion requires end-to-end tests on example data and the cited standards G5.10 (extended tests switched on by a flag) and G5.12 (conditions documented in developer documentation) are not satisfied, and because what exists is only partly end-to-end, the verdict is ✗.

# Defects noticed

none

# Not run

- The DEprot package was not installed and none of its functions, tests, vignettes or build were executed; all evidence is source-traced from source, documentation and test files.
- Whether `export.report()` renders correctly and whether the imputation reproducibility test passes at this commit was not verified by execution; only the test and function source were read.
- Whether the workflow runs non-interactively (for example via Rscript) was not verified by execution.
