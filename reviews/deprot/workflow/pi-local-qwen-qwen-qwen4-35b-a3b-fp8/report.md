---
title: "deprot — Workflow: AI-assisted part review"
author: "QPDA partlist review requester (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: WRK-REP-RECORD
      verdict: "✗"
      reason: "Step parameters and random seeds are stored in the object slots and in the export.external/export.report outputs, but the DEprot version is not recorded in the result object nor in the export.analyses bundle. See 1."
    - criterion: WRK-REP-RERUN
      verdict: "✓"
      reason: "A test demonstrates identical results when a stochastic step is rerun with a fixed seed, and seeds are stored in the object and recovered on pipeline replay. See 2."
    - criterion: WRK-STD-EXTTEST
      verdict: "✗"
      reason: "Individual steps and a full pipeline replay (samples.filter) are tested on example data, but no test runs the documented workflow end-to-end (the quick-start vignette skips imputation) and no extended-test framework or developer documentation exists. See 3."
  features:
    - label: full run without interaction, from a configuration file
      status: not found
    - label: container image (Docker, Apptainer)
      status: not found
    - label: pre-execution parameter validation
      status: found
      implementation: "Argument and object-state validation at the top of the entry-point functions (load.counts2, impute.counts, normalize.counts, run.diff.analyses.limma, samples.filter), each raising stop() with a diagnostic message before any computation"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L76-L119"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L206-L208"
    - label: re-entry or restart from any step
      status: found
      implementation: "samples.filter() re-runs every recorded processing step from a saved DEprot/DEprot.analyses object, recovering parameters (including seeds) from the object's slots; intermediate DEprot objects can also be saved and reloaded to resume mid-workflow (export.analyses writes the full object with saveRDS)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L1-L19"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2505-L2515"
    - label: workflow manager integration (Nextflow, Snakemake)
      status: not found
  new_features:
    - label: dependency environment snapshot (renv)
      implementation: "renv.lock at the repository root, restorable with renv::restore(); pre-restored environment builds are referenced from the README"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/renv.lock#L1-L12"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/README.md#L86-L96"
  defects: []
  not_run:
    - "No code was installed or executed; all evidence is source-traced (files read, not run)."
    - "Whether the quick-start vignette actually builds and runs in CI was not verified beyond reading .github/workflows/R-CMD-check.yaml, which passes --compact-vignettes build arguments."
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

qpda-review, from local plugin (<repository>/skills/qpda-review).

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857
- Commands run, verbatim, with their exit status:
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD && git -C src/DEprot rev-parse HEAD` — exit 0, HEAD = aadef39325590ac0bb627adf658de331054ec857
  - read-only inspection only: `ls`, `find`, `grep`, `rg`-style searches, `nl -ba`, `sed -n`, `head`, `cat`, `wc`, `date`, `pi --version` — all exit 0 (one `grep` over `.Rbuildignore`/`renv.lock`/vignette for container keywords exited 1 with no matches, reported as such)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot is an R package whose "workflow" is a sequence of function calls on an S4 `DEprot`/`DEprot.analyses` object (load → normalize → randomize → impute → differential analyses → export), with no configuration-file driver, no container and no workflow-manager integration. The design is strong on in-object provenance: every step writes its parameters (and random seeds) into object slots, and `samples.filter` can replay the whole pipeline from those stored parameters. Verdicts: parameter/seed recording is met but the tool version is missing from the result object and the main export bundle (✗); rerun identity is demonstrated by a fixed-seed test (✓); no test runs the full documented workflow end-to-end (✗).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| WRK-REP-RECORD | ✗ | Parameters and seeds are recorded with the results; the DEprot version is recorded only in two of the three output paths. See 1. |
| WRK-REP-RERUN | ✓ | A test shows identical results on rerun with a fixed seed; seeds are stored and recovered on replay. See 2. |
| WRK-STD-EXTTEST | ✗ | Steps are tested on example data and the pipeline is replayed by `samples.filter` tests, but no end-to-end test of the documented workflow exists. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| full run without interaction, from a configuration file | not found | |
| container image (Docker, Apptainer) | not found | |
| pre-execution parameter validation | found | [validation blocks in impute.counts / run.diff.analyses.limma / load.counts2](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L76-L119), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L206-L208) |
| re-entry or restart from any step | found | [samples.filter](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L1-L19), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2505-L2515) |
| workflow manager integration (Nextflow, Snakemake) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| dependency environment snapshot (renv) | [renv.lock](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/renv.lock#L1-L12), [README section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/README.md#L86-L96) |

# Details

## 1. WRK-REP-RECORD: versions, parameters and seeds recorded with results

The result objects carry the step parameters and the random seeds. The `DEprot` class stores `normalization.method`, `randomization.method` and `imputation.method` slots ([classes.and.methods.R#L27-L45](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)); `normalize.counts` writes the full parameter table into `normalization.method` ([normalize.counts.R#L65-L73](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L65-L73)); `impute.counts` writes the method, its settings, `data.used` and the `seed` into `imputation.method` ([impute.counts.R#L598-L608](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L598-L608), documented at [impute.counts.R#L18](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L18)); `DEprot.analyses` adds `contrasts` and `differential.analyses.params` ([classes.and.methods.R#L72-L76](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L72-L76)).

The tool version, however, is not part of the object. Searching `R/` for `packageVersion`/`sessionInfo` finds it only in the export and report paths: `export.external` writes `DEprot.version` (with all step parameters, including the seeds carried in the method lists) into the metadata of the exported container ([internal_functions.export.R#L241-L254](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.export.R#L241-L254)), and `export.report` renders the DEprot version, R version and full session info into the HTML report ([export.report.R#L181-L182](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L181-L182), [export.report.R#L704-L711](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L704-L711)). The results bundle written by `export.analyses` — the full object as RDS plus counts, metadata and the differential-parameters table — records neither the tool version nor the session ([export.analyses.R#L84-L86](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L84-L86), [export.analyses.R#L138-L151](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L138-L151)). Since the criterion asks for tool version, parameters and seeds recorded with the results, and the version is missing from the result object and the main export bundle while present in the other two output paths, this is half met: ✗.

- [DEprot class slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)
- [impute.counts stores the seed in imputation.method](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L598-L608)
- [export.external metadata includes DEprot.version](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.export.R#L241-L254)
- [export.report session/version section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L704-L711)
- [export.analyses bundle: object RDS + parameters TSV, no version](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L138-L151)

## 2. WRK-REP-RERUN: rerunning with the same inputs and parameters

Rerun identity is demonstrated by a test: `test-impute.counts.R` runs `impute.counts` (SVD, a stochastic method) twice on the same object with `seed = 42` and asserts the imputed matrices are equal ([test-impute.counts.R#L127-L136](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L127-L136)), satisfying the cited standard G5.5 (correctness tests with a fixed random seed). The seed handling is explicit in the implementation: a user seed is coerced to integer, an automatic seed is drawn, and `set.seed` is applied ([impute.counts.R#L123-L132](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L123-L132)); missForest's parallel streams are tied to the same seed via `doRNG::registerDoRNG` ([impute.counts.R#L569-L571](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L569-L571)).

Because the seeds are stored in the object (see 1) and `samples.filter` recovers them when replaying the pipeline — the randomization seed from `randomization.method` ([samples.filter.R#L458-L464](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L458-L464)) and the imputation seed into `imp.args` ([samples.filter.R#L497-L502](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L497-L502)) — a full pipeline replay reuses the recorded seeds. The remaining steps (MBQN/HarmonizR normalization, t/Wilcoxon, limma, proDA, prolfqua) are deterministic in their documented use. The criterion asks that rerun identity be "shown by a test or documented procedure"; the fixed-seed test plus the stored/recovered seeds meet it. ✓

- [Reproducibility test with fixed seed](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L127-L136)
- [Seed set and stored](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L123-L132)
- [samples.filter recovers the imputation seed](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L497-L502)

## 3. WRK-STD-EXTTEST: end-to-end tests on example data

The package ships example data (`unimputed.counts`, `sample.config`, `dpo.imputed.counts`) and a pre-built `test.toolbox` of pipeline objects used as test fixtures ([data.R#L100-L118](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/data.R#L100-L118), [helper-DEprot.R#L8-L12](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/helper-DEprot.R#L8-L12)). Individual workflow steps are exercised on these: normalization runs on `tb.dpo.raw` ([test-normalizations.R#L7-L8](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L7-L8)), imputation on synthetic counts ([test-impute.counts.R#L11-L29](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L11-L29)), and the differential functions on `tb.dpo.imp` ([test-run.diff.analyses.R#L24-L31](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.R#L24-L31)). The closest thing to an end-to-end test is `test-samples.filter.R`, which replays the whole recorded pipeline (normalization, randomization, imputation, limma) on example-data objects; these run in CI because `NOT_CRAN: true` is set ([test-samples.filter.R#L208-L225](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-samples.filter.R#L208-L225), [test-coverage.yaml#L15-L17](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/.github/workflows/test-coverage.yaml#L15-L17)).

What is missing: no test chains the documented workflow from inputs to results. The quick-start vignette is the only document that runs the chain (`load.counts2` → `normalize.counts` → … → `run.diff.analyses.limma` → `get.results`), but its imputation chunk is `eval = FALSE` and replaced by loading a pre-built imputed object ([DEprot.Rmd#L74-L88](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L74-L88)), and a vignette is documentation, not a test. The cited standards also ask for extended tests behind a flag (G5.10) and developer documentation of the conditions needed to run them (G5.12); searching `tests/` and `.github/` for an extended-tests mechanism (e.g. an `*_EXTENDED_TESTS` environment variable) or a `tests/README`/CONTRIBUTING document found neither. The workflow is therefore exercised step-wise and via one replay path, but not end-to-end: ✗.

- [Quick-start vignette: workflow chain with imputation skipped](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L74-L88)
- [samples.filter replay test on example data](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-samples.filter.R#L208-L225)
- [CI sets NOT_CRAN so replay tests run](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/.github/workflows/test-coverage.yaml#L15-L17)

# Defects noticed

- none

# Not run

- No code was installed or executed; tests, vignettes and scripts were read, not run (per the skill's rules).
- Whether the quick-start vignette actually builds and executes in CI was not verified beyond reading `.github/workflows/R-CMD-check.yaml`, which passes `--compact-vignettes` build arguments (i.e. vignettes are built, implying they are executed).
- The contents of the pre-built `.rda` fixtures (`test.toolbox`, `dpo.imputed.counts`) were not inspected beyond their documented descriptions in `R/data.R`, since inspecting binary data would require loading the package.