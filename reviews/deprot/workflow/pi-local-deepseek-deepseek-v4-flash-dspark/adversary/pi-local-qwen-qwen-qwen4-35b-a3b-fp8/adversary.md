---
title: "deprot — Workflow: adversary review"
author: "qpda-adversary-review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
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
      reason: "Slots, imputation seed, and the version/parameter/sessionInfo blocks in export.report() and generate.mm() all exist exactly at the cited lines. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "The fixed-seed reproducibility test and the parameter/seed recovery documented in samples.filter() and generate.mm() are at the cited lines. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "No test chains load→normalise→impute→differential analysis; the pipeline replay starts from a pre-built fixture and the CI has no extended-test gate. See 3."
  feature_checks:
    - label: pre-execution parameter validation
      outcome: "confirmed"
      reason: "load.counts2(), impute.counts() and MA.plot() all stop on invalid inputs/parameters before executing; the man page documents the parameters. See 4."
  not_run:
    - "Nothing was executed: the DEprot package, its tests, vignettes and build were not run; all checks are source reads at the pinned commit."
    - "Whether the imputation reproducibility test and export.report() rendering actually pass at this commit was not verified by execution, only the source was read."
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

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857` (`git -C src/DEprot rev-parse HEAD`)
- Session read: the session shows the reviewer read the qpda-review skill and references, cloned DEprot at the pinned commit (`git init`/`fetch`/`checkout`, `rev-parse HEAD`), then only read-only inspection (`ls`, `read`, `grep`, `rg`, `nl -ba`/`sed -n`, `cat`, `find`) over README, DESCRIPTION, NAMESPACE, vignettes, R/, man/, tests/, .github/workflows/, helper-DEprot.R, and the cited files; it also ran `pi --version` and `date` for its own metadata. Nothing of the tool was installed or executed; every file the report cites appears in the session's tool calls.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts are confirmed: the cited code and test lines exist verbatim at the pinned commit and support both ✓ reproducibility verdicts and the ✗ end-to-end-test verdict, and I found no test that chains the full workflow from raw input to results. The single found feature ("pre-execution parameter validation") is confirmed with no false claims; no new features were proposed. The session shows the reviewer read every cited evidence link and never executed the tool's code.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✓ | confirmed | Method-parameter slots, the seed stored in `imputation.method`, and the version/parameter/sessionInfo blocks in `export.report()` and `generate.mm()` are exactly at the cited lines. See 1. |
| WRK-REP-RERUN | ✓ | confirmed | The "imputation is reproducible with a fixed seed" test runs imputation twice with `seed = 42` and asserts identical counts; `samples.filter()` documents recovery and reuse of the recorded parameters and seeds. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | No test chains load → normalise → impute → differential analysis; the replay tests start from pre-built fixtures and are skipped on CRAN, and the CI has no extended-test flag (G5.10) or developer documentation of extended-test conditions (G5.12). See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation | confirmed | `load.counts2()` L55–100 stops on missing/invalid inputs; `impute.counts()` (L78–117) and `MA.plot()` (L79–106) validate class, availability and parameters before executing; the man page documents them. See 4. |

# Details

## 1. WRK-REP-RECORD: version, parameters and seeds recorded with the results

I opened every cited range at the pinned commit. `R/classes.and.methods.R` L27–45 shows the `DEprot` class with the `randomization.method`, `normalization.method` and `imputation.method` slots, and L72–76 shows `DEprot.analyses` with `contrasts` and `differential.analyses.params`. `R/impute.counts.R` L598–608 stores `seed = seed` in the `imputation.method` list. `R/export.report.R` captures `DEprot.version` via `packageVersion` at L181–182, emits the raw → normalisation → randomization → imputation parameter blocks at L399–465, and prints `sessionInfo()` with R version, platform, package versions and full session information at L706–728. `R/generate.mm.R` records the R and DEprot versions plus dataset parameters at L361–368 and appends per-package versions to the reference citations at L946–961. The report's nuance (no version slot in the object; version captured at report time) matches the code. The criterion — tool version, parameters and random seeds recorded with the results — is supported.

- [DEprot slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)
- [imputation.method with seed](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L598-L608)
- [export.report session block](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L706-L728)
- [generate.mm R/DEprot version](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L361-L368)

## 2. WRK-REP-RERUN: reproducibility test and seed reuse

`R/impute.counts.R` L123–132 handles the seed (random when null, coerced to integer otherwise) and calls `set.seed(seed)`. `tests/testthat/test-impute.counts.R` L127–136 is exactly the test the report describes: `"the imputation is reproducible with a fixed seed"` runs `impute.counts` twice with `seed = 42` and `expect_equal(a@imputed.counts, b@imputed.counts)`. `R/samples.filter.R` L63–100 (its `@details` roxygen block) documents that every step's parameters, including the randomization and imputation seeds, are recovered from the object's slots and the saved seeds re-used so the re-computation is reproducible; `R/generate.mm.R` L481–529 reads and reports the randomization and imputation seeds. This satisfies G5.5 (fixed random seed in the correctness test) and the criterion's "shown by a test or documented procedure" with both. Confirmed.

- [fixed-seed test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-impute.counts.R#L127-L136)
- [samples.filter parameter recovery docs](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L63-L100)
- [seed handling in impute.counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L123-L132)

## 3. WRK-STD-EXTTEST: no end-to-end test on example data

I searched the whole test suite for a test that chains the documented workflow (`load.counts2` → `normalize.counts` → `impute.counts` → `run.diff.analyses*`) from raw input to results and found none: the tests calling `normalize.counts` (test-normalizations.R) stop at the normalisation step, `impute.counts` tests operate on the `make.dpo()` fixture, and the differential-analysis tests run on the shipped `DEprot::test.toolbox$dpo.imp` object. The cited ranges check out: `test-run.diff.analyses.R` L24–31 runs on the fixture, `test-impute.counts.R` L11–28 on fixture counts, `test-filter.samples.rebuild.R` L28–36 and `test-samples.filter.R` L208–225 replay the pipeline via `samples.filter()` but start from pre-built objects and are gated by `skip_on_cran()`/`skip_if_not_installed()`, not by an extended-test flag. `.github/workflows/R-CMD-check.yaml` L1–43 runs the standard r-lib check with no extended-test env, and there is no `CONTRIBUTING.md` or `tests/README` describing extended-test conditions (G5.12). The strongest counter-evidence I could find — the `samples.filter` pipeline replay, which does re-run normalisation, randomization, imputation and differential analyses on example objects — is already disclosed in the report's reason and still starts from a processed fixture rather than raw inputs, so it does not overturn the ✗. The `test-generate.mm.engines.R` L1–8 header confirms the authors themselves avoided re-running analyses in tests. Confirmed.

- [pipeline replay test on fixture](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-filter.samples.rebuild.R#L28-L36)
- [R-CMD-check without extended-test gate](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/.github/workflows/R-CMD-check.yaml#L1-L43)
- [slots edited instead of re-running](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-generate.mm.engines.R#L1-L8)

## 4. pre-execution parameter validation: validation at the entry points

`R/load.counts2.R` L55–100 stops on missing `counts`/`metadata`/`data.type`/`log.base`, checks rownames (null, empty, duplicated), validates `data.type` against the accepted set, and requires a matrix/data.frame — all before any work. `R/impute.counts.R` validates the object class (L78), the state of the object (L87–103) and the method name (L117); `R/MA.plot.R` validates its arguments and contrast (L79–106). `man/load.counts2.Rd` L20–40 documents each parameter. The label "pre-execution parameter validation" and the found status are accurate. Confirmed.

- [load.counts2 input checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L55-L100)
- [load.counts2 man page](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/load.counts2.Rd#L20-L40)

# Not run

- Nothing was installed or executed: the DEprot package, its tests, vignettes and build were not run; all checks are source reads at commit `aadef39325590ac0bb627adf658de331054ec857`.
- Whether the imputation reproducibility test passes and whether `export.report()` renders correctly at this commit was not verified by execution; only the source was read.
- The `re-entry or restart from any step` feature is marked "unclear" in the report, so it was not checked as a found feature; the cited lines for it were read and match the report's description.