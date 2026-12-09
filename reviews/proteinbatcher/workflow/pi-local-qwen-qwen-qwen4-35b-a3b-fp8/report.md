---
title: "proteinbatcher — Workflow: AI-assisted part review"
author: "Pi harness user (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "The workflow is documented as reproducible, but no tool version, run parameters or random seed is recorded in the returned object, the SummarizedExperiment metadata or the written files, and the LDV imputation draws are unseeded. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✗"
      reason: "LDV imputation uses unseeded stats::rnorm; run_proteomics_pipeline neither sets nor records a seed, no test asserts two runs are identical, and no rerun procedure is documented for the workflow. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✓"
      reason: "An end-to-end test runs run_proteomics_pipeline on the package's shipped HaCaT example data and asserts output structure; no extended-test framework exists, so G5.10/G5.12 have nothing to apply to. See 3."
  features:
    - label: "full run without interaction, from a configuration file"
      status: "unclear"
      note: "A full non-interactive run exists via the single R function run_proteomics_pipeline(), driven by function arguments (documented in README, man page and vignette), but no configuration-file entry point was found anywhere in the repository; the row's configuration-file half is not offered."
      implementation: "run_proteomics_pipeline()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L371"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L26-L31"
    - label: "container image (Docker, Apptainer)"
      status: "not found"
    - label: "pre-execution parameter validation"
      status: "found"
      implementation: ".pp_validate_inputs(), called first in run_proteomics_pipeline() before any processing"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L286"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L149"
    - label: "re-entry or restart from any step"
      status: "not found"
    - label: "workflow manager integration (Nextflow, Snakemake)"
      status: "not found"
  new_features:
    - label: "single-call code-driven full pipeline run"
      implementation: "run_proteomics_pipeline()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L371"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L26-L31"
  defects:
    - summary: "Documentation calls the workflow 'reproducible', but the LDV imputation step draws imputed values from unseeded stats::rnorm and neither run_proteomics_pipeline nor its documentation sets or records a seed, so repeated runs give different imputed values."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L88-L102"
  not_run:
    - "The package, its examples and its tests were not installed or executed; all findings are source-traced (the review skill forbids running the tool's code)."
    - "CI/build status could not be checked: the repository at this commit contains no .github directory or CI configuration, and the network was used only for the given clone."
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

qpda-review, from local plugin (<repository>/skills/qpda-review).

# Method

- Components cloned: ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/ProteinBatcher rev-parse HEAD` (exit 0)
  - `find src/ProteinBatcher -maxdepth 2 -not -path '*/.git*' | sort` (exit 0)
  - `wc -l src/ProteinBatcher/R/*.R src/ProteinBatcher/README.md src/ProteinBatcher/vignettes/Vignette.Rmd src/ProteinBatcher/tests/testthat/* src/ProteinBatcher/man/run_proteomics_pipeline.Rd` (exit 0)
  - read of `R/Step6_Wrapper_Workflow.R`, `R/Step1_Filter_Imputation.R` (L170-267), `R/Wrapper_Imputation_helpers.R` (L60-125, L120-269, L530-563), `tests/testthat/test-run_proteomics_pipeline.R`, `tests/testthat/test-impute_se.R` (L41-61), `tests/testthat/test-wrapper_imputation_helpers.R` (L1-70), `vignettes/Vignette.Rmd` (L125-164), `README.md`, `DESCRIPTION`, `tests/testthat.R` (all exit 0)
  - `grep -rn -i "docker|singularity|apptainer|nextflow|snakemake|set.seed|sessionInfo|config|yaml|json|rerun|restart|checkpoint" ...` over R/, vignettes/, README (exit 0)
  - `grep -rn "set.seed" src/ProteinBatcher/tests src/ProteinBatcher/vignettes src/ProteinBatcher/man src/ProteinBatcher/R` (exit 0)
  - `find src/ProteinBatcher -iname "*docker*" -o -iname "*container*" -o -iname "*.yaml" -o -iname "*.yml" -o -iname "config*"` (exit 0, no matches)
  - `ls -la src/ProteinBatcher` (exit 0, no `.github` directory)
  - `nl -ba` line-numbered reads of every range cited below (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher's workflow part is a single R function, `run_proteomics_pipeline()`, that chains import, missingness filtering, mean/LDV imputation, limma testing and optional plotting in one non-interactive call, with input validation up front and a testthat end-to-end test on shipped example data. It offers no configuration-file driver, container image, restart mechanism or workflow-manager integration. Reproducibility is the weak point: the workflow is documented as "reproducible", yet the LDV imputation draws from an unseeded RNG and neither parameters, versions nor seeds are recorded with results, nor is identical rerunning shown by any test or documented procedure.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | No tool version, parameters or seeds are recorded with results. See 1. |
| WRK-REP-RERUN | ✗ | Unseeded LDV draws; no test or documented procedure shows identical reruns. See 2. |
| WRK-STD-EXTTEST | ✓ | End-to-end test runs the full pipeline on shipped example data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | unclear | A full non-interactive run exists via [run_proteomics_pipeline()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L371), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L26-L31), but it is driven by function arguments; no configuration-file entry point exists in the repository. |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | found | [.pp_validate_inputs()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L128-L223), called first in [run_proteomics_pipeline()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L286), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L149) |
| re-entry or restart from any step | not found | |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| single-call code-driven full pipeline run | [run_proteomics_pipeline()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L371) |

# Details

## 1. WRK-REP-RECORD: version, parameters and seeds are not recorded with results

The workflow's own documentation calls it "a reproducible downstream analysis" (roxygen line 3 of `R/Step6_Wrapper_Workflow.R`, mirrored in `man/run_proteomics_pipeline.Rd` L129), so recording what produced a result is part of the claimed design. I looked for that recording in every place the wrapper writes or returns. The return value is a plain list of SummarizedExperiment objects and effect objects (`R/Step6_Wrapper_Workflow.R` L364-L370) with no parameters, versions or seed element. The imputation metadata carries only `imputation_map`, `exp_type` and `level` (`R/Wrapper_Imputation_helpers.R` L120-L123 and L558-L559). The only files the wrapper writes unconditionally are the filtered-out features CSV and the before/after imputation matrices (`R/Wrapper_Imputation_helpers.R` L244-L267); a repository-wide search found no `packageVersion`/`sessionInfo` call and no file that writes the run's parameters. Because the LDV step draws imputed values from `stats::rnorm` (L97), the seed in effect is part of what determines the result, and it is not recorded. The criterion is a candidate-family REP criterion; what the design provides is not met: nothing of version, parameters or seeds accompanies the results.

- [run_proteomics_pipeline return value](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L371)
- [files written by the wrapper](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L267)
- ["reproducible" claim in the entry point's documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L1-L9)

## 2. WRK-REP-RERUN: identical rerunning is neither shown nor enabled

Re-running with the same inputs and parameters cannot give identical results in this tool: `impute_se()`'s LDV step fills every remaining NA with `stats::rnorm(1L, mean = mu_j, sd = sd_prot[i])` (`R/Wrapper_Imputation_helpers.R` L88-L102), and `run_proteomics_pipeline()` calls it without setting a seed (L283-L299 of `R/Step6_Wrapper_Workflow.R`). A repository-wide search for `set.seed` found it only in the `impute_se()` example (`R/Step1_Filter_Imputation.R` L231) and in individual test files; the workflow function and its documentation never mention seeding. No test asserts reproducibility: `tests/testthat/test-impute_se.R` L43-L49 calls `impute_se()` twice after a single `set.seed(123)` and asserts structural properties, but never compares the two assays. No documented rerun procedure exists for the workflow either (README, vignette and man page were read). The cited standard G5.5 (fixed seed for tests with random components) is likewise not applied at the workflow level: the end-to-end test in `test-run_proteomics_pipeline.R` runs the pipeline without any seed. The criterion is therefore not met.

- [unseeded LDV draw](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L88-L102)
- [run_proteomics_pipeline body: no seed handling](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L310)
- [test that runs imputation twice without asserting identity](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L43-L61)

## 3. WRK-STD-EXTTEST: end-to-end test on example data

`tests/testthat/test-run_proteomics_pipeline.R` L1-L82 runs `run_proteomics_pipeline()` end to end on the package's shipped example data (`inst/extdata/annotation_HaCaT.tsv` and `inst/extdata/2024MK017_HaCaT_Stimulation_1to24_Astral_report.pg_matrix.tsv`) with three contrasts, and asserts the returned list structure, the SummarizedExperiment classes, filtering sanity (filtered rows ≤ raw rows), that the imputed assay has no NAs, and that the imputation provenance metadata (`imputation_map`, `rowData$imputed`) is present. A second test (L84-L100) asserts the pipeline fails clearly on missing input files. The test suite is the standard testthat setup (`tests/testthat.R` L9-L12), so this end-to-end test runs under the common framework with the rest of the suite. The package has no extended-test suite, no large-data assets and no CI configuration at this commit, so the aspects of G5.10 and G5.12 that concern flag-gated extended tests and their developer documentation have nothing to apply to; the criterion's core claim — end-to-end tests running the workflow on example data — is met.

- [end-to-end test on shipped example data](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L1-L82)
- [failure-mode test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L84-L100)
- [standard testthat entry point](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat.R#L9-L12)

# Defects noticed

- The entry point's documentation describes the workflow as performing "a reproducible downstream analysis" ([R/Step6_Wrapper_Workflow.R L3](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L3), [man/run_proteomics_pipeline.Rd L129](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L129)), but the LDV imputation it performs draws from unseeded `stats::rnorm` ([R/Wrapper_Imputation_helpers.R L88-L102](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L88-L102)) with no seed set or recorded anywhere in the workflow, so repeated runs produce different imputed matrices. This was kept out of the verdicts (WRK-REP-RERUN is already ✗ on the design) and is reported for the authors.

# Not run

- The package, its examples and its test suite were not installed or executed; the skill forbids running the tool's code, so all statements about behaviour are read from source, documentation and test assertions.
- CI status and Bioc Check results could not be verified: the repository at this commit contains no `.github` directory or other CI configuration, and no external services were queried.
- Whether the Bioconductor submission URL in DESCRIPTION matches the cloned `bioc/ProteinBatcher` remote was not investigated beyond accepting the prompt's repository URL.