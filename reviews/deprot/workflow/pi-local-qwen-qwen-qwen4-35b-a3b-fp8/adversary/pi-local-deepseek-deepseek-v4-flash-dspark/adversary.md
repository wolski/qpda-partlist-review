---
title: "deprot — Workflow: adversary review"
author: "QPDA partlist review requester (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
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
      reason: "The version is genuinely absent from the result object and the export.analyses bundle while present in export.external and export.report, so the half-met ✗ is supported. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "The fixed-seed reproducibility test and the seed storage/recovery on samples.filter replay are present as cited. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "No test chains the documented workflow from raw inputs, and no extended-test flag or developer test documentation exists. See 3."
  feature_checks:
    - label: pre-execution parameter validation
      outcome: "confirmed"
      reason: "The validation blocks exist and do what the label says, but the cited documentation link (vignette L206-L208) is about add.protein.info, not validation. See 4."
    - label: re-entry or restart from any step
      outcome: "confirmed"
      reason: "samples.filter re-derives every recorded step from the object slots as described in the implementation and documentation. See 5."
    - label: dependency environment snapshot (renv)
      outcome: "confirmed"
      reason: "renv.lock and the README restore instructions exist, the label is neutral, and no existing workflow row covers it. See 6."
  not_run:
    - "I did not install or run DEprot or its tests; the fixed-seed reproducibility test was read, not executed."
    - "The binary .rda fixtures (test.toolbox, dpo.imputed.counts) were not loaded; their contents are inferred from the R/data.R documentation."
    - "The claim that the non-imputation steps are deterministic was checked by reading the code, not by running it."
    - "Whether the quick-start vignette actually builds and executes in CI was not verified beyond reading the workflow files."
    - "The three 'not found' feature rows (config-file run, container image, workflow-manager integration) were not independently checked, per the skill."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: deprot
> Part: workflow
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857
- Session read: the reviewer cloned DEprot and then inspected it read-only (`ls`, `find`, `grep`, `nl -ba`, `sed -n`, `cat`, `head`, `wc`), read `R/classes.and.methods.R`, `vignettes/DEprot.Rmd` and the qpda-review skill, and parsed the report YAML with `python3`/`ruby` and checked the harness with `pi --version`. It did not install or execute the tool; all evidence is source-traced.
- Prompt check: passed (quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt")

# Headline

All three verdicts (WRK-REP-RECORD ✗, WRK-REP-RERUN ✓, WRK-STD-EXTTEST ✗) are confirmed by the evidence at the pinned commit, and all two found features plus the one new feature are confirmed with no false claims. One citation in the report is wrong: the documentation link given for the "pre-execution parameter validation" feature (overview vignette L206-L208) describes `add.protein.info`/annotation, not parameter validation; the feature itself does exist.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Version absent from object and export.analyses bundle but present in export.external and export.report; the half-met reading holds. See 1. |
| WRK-REP-RERUN | ✓ | confirmed | Fixed-seed test plus stored/recovered seeds satisfy the criterion and G5.5. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | No end-to-end test from raw inputs; no extended-test flag or developer test docs. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation | confirmed | Exists and does what the label says, but the cited documentation link does not describe it. See 4. |
| re-entry or restart from any step | confirmed | samples.filter re-derives every recorded step from the object slots. See 5. |
| dependency environment snapshot (renv) | confirmed | renv.lock + README restore section; neutral label, no existing row. See 6. |

# Details

## 1. WRK-REP-RECORD: versions, parameters and seeds recorded with results

The factual claims all hold. The `DEprot` class stores `normalization.method`, `randomization.method` and `imputation.method` ([classes.and.methods.R#L27-L45](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)); `DEprot.analyses` adds `contrasts` and `differential.analyses.params` ([classes.and.methods.R#L72-L76](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L72-L76)). `normalize.counts` writes the parameter table into `normalization.method` ([normalize.counts.R#L65-L73](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L65-L73)); `impute.counts` writes method, settings, `data.used` and `seed` into `imputation.method` ([impute.counts.R#L598-L608](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L598-L608)), documented at [impute.counts.R#L18](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L18).

For the version, a search of `R/` shows `packageVersion`/`sessionInfo` only in the export and report paths: `export.external` writes `DEprot.version` into the exported metadata ([internal_functions.export.R#L241-L254](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.export.R#L241-L254)), and `export.report` renders DEprot/R versions and full session info ([export.report.R#L181-L182](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L181-L182), [export.report.R#L704-L711](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L704-L711)). `generate.mm.R` also records R and DEprot versions as dataset parameters, but that is a manuscript generator. The `DEprot` object has no version slot, and `export.analyses` writes the object RDS and the differential-parameters TSV with no version or session ([export.analyses.R#L84-L86](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L84-L86), [export.analyses.R#L138-L151](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.analyses.R#L138-L151)). The report acknowledges version is present in two of the three output paths and still judges the criterion not fully met because it is missing from the result object and the main export bundle; that is a defensible reading of a conjunctive criterion. Confirmed.

## 2. WRK-REP-RERUN: rerunning with the same inputs and parameters

`test-impute.counts.R` runs `impute.counts` (SVD, stochastic) twice on the same object with `seed = 42` and asserts the imputed matrices are equal ([test-impute.counts.R#L127-L136](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L127-L136)), satisfying G5.5. The seed handling is explicit: a user seed is coerced to integer, an automatic seed is drawn, and `set.seed` is applied ([impute.counts.R#L123-L132](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L123-L132)); missForest's parallel streams are tied to the same seed via `doRNG::registerDoRNG` ([impute.counts.R#L569-L571](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L569-L571)). `samples.filter` recovers the randomization seed from `randomization.method` ([samples.filter.R#L458-L464](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L458-L464)) and the imputation seed into `imp.args` from `imputation.method` ([samples.filter.R#L497-L502](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L497-L502)). The criterion asks for rerun identity "shown by a test or documented procedure"; the fixed-seed test plus stored/recovered seeds meet it. Confirmed. (The reviewer reached the `registerDoRNG` lines via a `grep` for `seed` rather than a line-numbered read, but the content was seen and is correct.)

## 3. WRK-STD-EXTTEST: end-to-end tests on example data

The package ships example data and a pre-built `test.toolbox` fixture ([data.R#L100-L118](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/data.R#L100-L118), [helper-DEprot.R#L8-L12](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/helper-DEprot.R#L8-L12)). Individual steps are exercised: normalization on `tb.dpo.raw` ([test-normalizations.R#L7-L8](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L7-L8)), imputation on synthetic counts ([test-impute.counts.R#L11-L29](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L11-L29)), differential functions on `tb.dpo.imp` ([test-run.diff.analyses.R#L24-L31](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.R#L24-L31)). The closest to end-to-end is `test-samples.filter.R`, which replays the recorded pipeline on example-data objects and runs in CI because `NOT_CRAN: true` ([test-samples.filter.R#L208-L225](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-samples.filter.R#L208-L225), [test-coverage.yaml#L15-L17](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/.github/workflows/test-coverage.yaml#L15-L17)), but it starts from a pre-built `DEprot.analyses` object rather than from raw input. The quick-start vignette runs the chain but its imputation chunk is `eval = FALSE` and replaced by loading a pre-built imputed object ([DEprot.Rmd#L74-L88](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L74-L88)). I searched `tests/` for a test that chains load→normalize→impute→diff and found none. `tests/` contains only `testthat/` and `testthat.R`; there is no `CONTRIBUTING.md` or `tests/README.md`, and no `EXTENDED_TESTS` flag anywhere in `tests/` or `.github/`. So G5.10 and G5.12 are unmet and the end-to-end requirement is not demonstrated. Confirmed.

## 4. pre-execution parameter validation (found)

The feature exists. `impute.counts` validates the object class, the already-imputed state, the availability of the requested `which.data`, and the method, each with `stop()` before any computation ([impute.counts.R#L76-L119](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L76-L119)); `load.counts2` ([load.counts2.R#L56-L59](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L56-L59)) and `run.diff.analyses.limma` ([run.diff.analyses.limma.R#L107-L133](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L107-L133)) do the same. However the documentation link the report gives, [DEprot.overview.vignette.Rmd#L206-L208](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L206-L208), describes attaching protein annotation with `add.protein.info` ("The annotation does not need to be provided at loading … `overwrite = TRUE` … `protein.info = NULL`"), not parameter validation. The feature is confirmed, but this documentation citation is wrong.

## 5. re-entry or restart from any step (found)

`samples.filter` documents that it fully re-derives every processing step from the object's slots and re-runs the DEprot functions in order ([samples.filter.R#L1-L19](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L1-L19)); the documentation section explains that it reads the settings off the object and replays each step on the retained samples ([DEprot.overview.vignette.Rmd#L2505-L2515](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2505-L2515)). The parameter (including seed) recovery is visible at [samples.filter.R#L458-L464](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L458-L464) and [samples.filter.R#L497-L502](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L497-L502). Confirmed.

## 6. dependency environment snapshot (renv) (new)

`renv.lock` at the repository root pins the R version and packages ([renv.lock#L1-L12](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/renv.lock#L1-L12)), and the README documents restoring the environment with `renv::restore()` and points to pre-built builds ([README.md#L86-L96](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/README.md#L86-L96)). The label is neutral and no existing workflow row (config-file run, container image, pre-execution validation, re-entry/restart, workflow-manager integration) covers it, so it is not a duplicate. Confirmed.

# Not run

- I did not install or run DEprot or its tests; the fixed-seed reproducibility test was read, not executed.
- The binary `.rda` fixtures (`test.toolbox`, `dpo.imputed.counts`) were not loaded; their contents are inferred from the `R/data.R` documentation.
- The claim that the non-imputation steps (MBQN/HarmonizR normalization, t/Wilcoxon, limma, proDA, prolfqua) are deterministic was checked by reading the code, not by running it.
- Whether the quick-start vignette actually builds and executes in CI was not verified beyond reading the workflow files.
- The three "not found" feature rows (full config-file run, container image, workflow-manager integration) were not independently checked, per the skill.
