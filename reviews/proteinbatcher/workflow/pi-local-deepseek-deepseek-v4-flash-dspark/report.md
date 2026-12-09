---
title: "proteinbatcher — Workflow: AI-assisted part review"
author: "QPDA review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: workflow
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "The pipeline returns SEs and CSVs that record only a subset of import parameters (log2transform/exp/level/exp_type) and the per-cell imputation map, but no package version, no workflow parameters and no random seed. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "LDV imputation draws from rnorm with no internal set.seed and no documented reproducibility procedure; no test asserts identical rerun results (the 'reproducible' impute test never compares two runs). See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✓"
      reason: "End-to-end tests run the full workflow on the shipped example data; they are regular testthat tests, so the extended-test standards G5.10/G5.12 are not applicable. See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: unclear
      implementation: "run_proteomics_pipeline()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L370"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L19-L27"
      note: "The tool offers a full non-interactive run in a single R function call (no prompts/GUI), but parameters are supplied as R function arguments; there is no configuration-file mechanism (no YAML/JSON/INI reader, no CLI, no config parser anywhere in the repository). It partly matches the row: non-interactive full run yes, from a configuration file no."
    - label: container image (Docker, Apptainer)
      status: not found
    - label: pre-execution parameter validation
      status: found
      implementation: ".pp_validate_inputs()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L128-L223"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L149"
    - label: re-entry or restart from any step
      status: not found
    - label: workflow manager integration (Nextflow, Snakemake)
      status: not found
  new_features: []
  defects:
    - summary: "man/run_proteomics_pipeline.Rd and the roxygen in R/Step6_Wrapper_Workflow.R state that batch, replicate and block are required annotation columns, but NEWS 0.99.7 and .pp_validate_inputs make them optional (only file, sample, sample_name, condition required) and there is no 'block' column in the schema (block_var defaults to 'donor_id')."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L19-L27"
    - summary: "The vignette 'Sample annotation structure' lists replicate, batch and donor_id as required columns, contradicting NEWS 0.99.7 and .pp_validate_inputs which require only file, sample, sample_name and condition."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L162"
    - summary: "README.md states block_effect = TRUE uses colData(se)$block, but the code uses the block_var parameter (default 'donor_id'); the 'block' column is not part of the schema."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L41-L43"
    - summary: "test-impute_se.R is titled 'reproducible with seed' but runs impute_se twice after a single set.seed and never asserts equality of the two results (the RNG advances between calls, so they would in fact differ), so it does not test reproducibility."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L43-L60"
  not_run:
    - "Nothing was executed: no package installation, no tests run, no examples run. All evidence is source-traced from read-only inspection."
    - "The random-seed behaviour of the full pipeline (whether two runs with a fixed user-supplied seed give identical outputs) was not demonstrated by any test; it could not be checked by execution."
    - "The behaviour of the pipeline on a configuration file, container images, re-entry/restart and workflow-manager integration was assessed only by a repository-wide search for the relevant artefacts; none were found."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: workflow
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (skill path `<repository>/skills/qpda-review`).

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD` → `ffbf19397bf870f036fd6920889c236a320c6e35` (exit 0)
  - `ls`, `find`, `grep`, `nl -ba`, `sed -n` (read-only inspection; all exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher exposes a single non-interactive entry point, `run_proteomics_pipeline()`, that chains import → missingness filtering → imputation → limma testing → effect organisation → optional plotting, returning a list of `SummarizedExperiment` objects. The part is offered, but reproducibility is weak: the outputs record only a subset of import parameters and the per-cell imputation map (no package version, no workflow parameters, no random seed), and no test demonstrates that rerunning gives identical results. The workflow is instead validated up front and is exercised end-to-end on the shipped example data.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | The outputs record only partial import parameters and the imputation map; no tool version, no workflow parameters, no random seed. See 1. |
| WRK-REP-RERUN | ✗ | LDV imputation is random with no internal seed and no documented rerun procedure; no test asserts identical reruns. See 2. |
| WRK-STD-EXTTEST | ✓ | End-to-end tests run the full workflow on the shipped example data; extended-test standards are not applicable. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | unclear | [run_proteomics_pipeline()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L370), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L19-L27) |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | found | [.pp_validate_inputs()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L128-L223), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L149) |
| re-entry or restart from any step | not found | |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. WRK-REP-RECORD: Tool version, parameters and random seeds are recorded with the results

I inspected the return value of `run_proteomics_pipeline()` and the files/objects it produces. The wrapper returns a named list of `se_raw`, `se_filt`, `removed`, `se_imp`, `effects` (Step6_Wrapper_Workflow.R L364-370). The only metadata attached to the containers is set at import time in `make_se_customized` — `metadata = list(log2transform, exp, lfq_type, exp_type, level)` (Wrapper_Imputation_helpers.R L479-L484) — plus, after imputation, `metadata(se_imp)$imputation_map` and `rowData(se)$imputed` (Step1_Filter_Imputation.R L184-L185). The CSV files written when `plots = TRUE` are the removed-protein table and the before/after imputation matrices (Wrapper_Imputation_helpers.R L244-L262), which contain data but no provenance. None of these record the package version, the workflow-level parameters (`percent_missing`, `threshold`, `ldv_source`, `tests`, `tests_interaction`, `formula`, `reference_condition`, `paired`, `block_effect`, `plots`) or the random seed used for LDV imputation. Verdict ✗.

- [run_proteomics_pipeline return value](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L360-L370)
- [import metadata recorded](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L479-L484)
- [imputation metadata recorded](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L184-L185)
- [CSV outputs contain data only](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L262)

## 2. WRK-REP-RERUN: Rerunning with the same inputs and parameters gives identical results, shown by a test or documented procedure (G5.5)

The LDV imputation draws from `stats::rnorm(1L, mean = mu_j, sd = sd_prot[i])` (Wrapper_Imputation_helpers.R L89-L102, rnorm at L97), so results depend on the RNG state. The package code contains no `set.seed` call and the vignette's reproducible-pipeline claim ("a single, reproducible function call", Vignette.Rmd L26-L27) is not backed by a documented rerun procedure; its run example does not set a seed. Tests: `test-pipeline_plots.R` sets `set.seed(123)` before a single run (L34-L45) but never compares two runs. `test-impute_se.R`, titled "impute_se imputes NAs and is reproducible with seed", runs `impute_se` twice after one `set.seed(123)` (L43-L45) and then never asserts `X1 == X2` (L47-L60); because the RNG advances between the two calls the results would in fact differ, so the test does not demonstrate identical reruns. Verdict ✗.

- [random LDV draws](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L89-L102)
- [reproducible pipeline claim without a procedure](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L19-L27)
- [single-run seed in plots test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-pipeline_plots.R#L34-L45)
- [impute reproducibility test never compares runs](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L43-L60)

## 3. WRK-STD-EXTTEST: End-to-end tests run the workflow on example data (G5.10, G5.12)

`test-run_proteomics_pipeline.R` calls `run_proteomics_pipeline()` end-to-end on the shipped HaCaT example (annotation and pg_matrix from `system.file("extdata", ...)`) and asserts the structure of the returned list and the `SummarizedExperiment` outputs (L1-L81). `test-pipeline_plots.R` runs the same pipeline with `plots = TRUE` and asserts that plot/CSV files are written and that the contrast-keyed `effects` structure and `<stat>_<contrast>` rowData columns are present (L34-L81). These are regular testthat tests in `tests/testthat/`, not flag-gated extended tests. A repository-wide search found no `tests/README.md`, no `CONTRIBUTING.md`, and no extended-test environment-variable switch, so the extended-test standards G5.10 (flag-gated extended tests) and G5.12 (developer documentation of extended-test conditions) are not applicable — the tool has no extended tests. The criterion's requirement, end-to-end tests running the workflow on example data, is met. Verdict ✓.

- [end-to-end run on example data (no plots)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L1-L81)
- [end-to-end run on example data (plots = TRUE)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-pipeline_plots.R#L34-L81)

# Defects noticed

- The roxygen and man page for `run_proteomics_pipeline` say "Additional columns are required (batch, replicate, block)", but NEWS 0.99.7 and `.pp_validate_inputs` make `batch`, `donor_id`, `replicate` optional (only `file`, `sample`, `sample_name`, `condition` are required) and there is no `block` column in the schema (`block_var` defaults to `donor_id`). [roxygen](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L19-L27), [NEWS](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NEWS.md#L5-L10)
- The vignette's "Sample annotation structure" lists `replicate`, `batch`, `donor_id` as required columns, contradicting NEWS 0.99.7 and the validator. [vignette](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L162)
- README states `block_effect = TRUE` uses `colData(se)$block`, but the code uses the `block_var` parameter (default `donor_id`); `block` is not part of the schema. [README](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L41-L43)
- `test-impute_se.R` is titled "reproducible with seed" but never compares the two imputation results, so it does not actually test reproducibility. [test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L43-L60)

# Not run

- Nothing of the tool was installed or executed; no tests, examples, scripts or vignette chunks were run. All evidence is source-traced from read-only inspection of documentation and source/test files.
- Whether two full-pipeline runs with a fixed user-supplied seed produce identical results could not be established by any existing test (no test asserts equality across runs), and it was not checked by execution because running the tool is disallowed.
- The behaviour of the pipeline on a configuration file, container images, re-entry/restart and workflow-manager integration was assessed only by a repository-wide search for the relevant artefacts (Dockerfile, Nextflow/Snakemake files, YAML/JSON/INI readers, config parser, restart checkpoints); none were found.
