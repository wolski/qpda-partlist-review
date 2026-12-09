---
title: "NormalyzerDE — Workflow: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: "2026-12-09"
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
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
      reason: "Version is printed at start and on the report front page, but no parameters or seeds are written with the results. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "No RNG in the workflow code and fixed expected values in unit tests, but no test or documented procedure demonstrates identical results on rerun. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "No test file calls normalyzer()/normalyzerDE(); no extended-test flag or conditions doc exists. See 3."
  feature_checks:
    - label: pre-execution parameter validation
      outcome: "confirmed"
      reason: "getVerifiedNormalyzerObject() validates and stops on bad input; README documents verification early in the workflow. See 4."
    - label: re-entry or restart from any step
      outcome: "confirmed"
      reason: "The vignette documents stepwise entry points for both pipelines and each cited function exists at the pinned commit. See 5."
  not_run:
    - "No empirical runtime check: per the skill's ground rules the tool was never installed or executed, so the verdicts rest on source, tests and documentation as read."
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

# Method

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
- Session read: the pi session shows the reviewer reading the qpda-review skill files, cloning the repository at the pinned SHA (`git init`/`fetch --depth 1`/`checkout --detach`, `rev-parse HEAD` verified), then read-only inspection: `read` of README.md, R/NormalyzerDE.R, R/inputVerification.R, R/outputUtils.R, R/utils.R, R/printMeta.R, R/printPlots.R, R/generatePlots.R, R/calculateStatistics.R, R/NormalyzerStatistics.R, vignettes/vignette.Rmd, the test files (test_inputVerification.R, test_analyzeResults.R, test_normMethods.R, test_calculateStatistics.R) and .github/workflows/check-bioc.yml; `nl -ba`/`grep`/`find`/`ls` over the repository (including searches for RNG calls, config-file mechanisms, docker/nextflow/snakemake, extended-test flags, CONTRIBUTING.md, tests/README.md); no tool code installed or executed; `write`/`edit` only on ./report.md.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts are confirmed and both found features are confirmed: every cited evidence link was opened by the reviewer and shows what the report says at the pinned commit. No false feature claims; the report's determinism and reproducibility gaps (no parameters/seeds recorded, no rerun demonstration, no end-to-end test) hold against the code. The session shows no installation or execution of the tool and no instructions or prompt-like text in the reviewed repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Version printed at run start and on the report front page; no parameter log, metadata file or seed is written anywhere. See 1. |
| WRK-REP-RERUN | ✗ | confirmed | Only RNG use is in setupTestData(); unit tests pin fixed expected values, but no test or documented procedure reruns the workflow. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | No test file calls normalyzer()/normalyzerDE(); no extended-test env-var flag, no CONTRIBUTING.md or tests/README.md. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation | confirmed | getVerifiedNormalyzerObject() (R/inputVerification.R#L179-L253) verifies design matrix, numbers, replicates and stops with diagnostics; README#L104 documents early verification. See 4. |
| re-entry or restart from any step | confirmed | The "Stepwise processing" sections of vignette.Rmd#L226-L317 document and call the individual step functions, all of which exist at the pinned commit. See 5. |

# Details

## 1. WRK-REP-RECORD: version recorded, parameters and seeds not

Verified at the pinned commit: `normalyzer()` prints the package version at R/NormalyzerDE.R#L115 and `normalyzerDE()` at #L273; `plotFrontPage()` (R/generatePlots.R#L225-L277) writes project name, version, report date and citation on the front page. `writeNormalizedDatasets()` (R/outputUtils.R#L21-L85) writes only annotation columns plus method matrices and the raw table; `normalyzerDE()` writes `<jobName>_stats.tsv` plus the report (R/NormalyzerDE.R#L310-L316). A repository-wide search found no `sessionInfo`, `writeLines`, JSON export, and `set.seed`/`runif`/`rnorm` occur only in `setupTestData()` (R/utils.R#L142-L146), which is not part of the workflow. The ✗ verdict holds: version is recorded, run parameters and seeds are not.

- [normalyzer() version message](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L115)
- [plotFrontPage() front page](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L225-L277)
- [writeNormalizedDatasets() writes only data](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L85)

## 2. WRK-REP-RERUN: deterministic design, no demonstration

The only RNG calls in R/ are `stats::rnorm` and `stats::runif` inside `setupTestData()` (R/utils.R#L142-L146), which builds synthetic data for tests/examples and is not on the workflow path. `tests/testthat/test_normMethods.R#L13-L24` pins exact expected dimensions and column sums for `globalIntensityNormalization`, matching the report's claim. A search for "reproduc|rerun|re-run" across the repository returns nothing, so there is no test rerunning `normalyzer()`/`normalyzerDE()` and no documented rerun procedure; the ✗ verdict (criterion requires it to be shown by a test or documented procedure) holds.

- [setupTestData(): the only RNG use](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L142-L146)
- [Fixed expected values in test_normMethods.R](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_normMethods.R#L13-L24)

## 3. WRK-STD-EXTTEST: no end-to-end test

`grep -rn "normalyzer(\|normalyzerDE(" tests/` returns no matches: the seven test files exercise individual functions only. `tests/testthat/test_analyzeResults.R#L25-L31` assembles objects via `getVerifiedNormalyzerObject()`, `normMethods()` and `analyzeNormalizations()` directly, as the report says. Tests are dispatched via `test_check("NormalyzerDE")` (tests/testthat.R#L1-L3). The repository root contains only README.md — no CONTRIBUTING.md, no tests/README.md — and a search for extended-test environment-variable flags finds none. The vignette does call `normalyzer()` and `normalyzerDE()` on `tiny_data.tsv` (vignettes/vignette.Rmd#L82-L102), but a vignette is a demonstration, not a test; the ✗ verdict holds.

- [Test setup calls individual functions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_analyzeResults.R#L25-L31)
- [tests/testthat.R dispatches test_check](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat.R#L1-L3)

## 4. pre-execution parameter validation: confirmed

`getVerifiedNormalyzerObject()` (R/inputVerification.R#L179-L253) checks that the group column is present, then calls `verifyDesignMatrix()`, `verifyValidNumbers()`, `getLowCountSampleFiltered()` with `stopIfTooFew`, `verifyMultipleSamplesPresent()` and `validateSampleReplication()`, stopping with diagnostic messages on bad input. README.md#L104 documents that "the input is verified to capture standard errors early on using code in inputVerification.R". The cited range shows exactly this code; the feature is on the documented `normalyzer()` path (R/NormalyzerDE.R#L125-L128 calls `setupRawDataObject`/verification).

- [getVerifiedNormalyzerObject()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L179-L253)
- [README documents early input verification](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L104)

## 5. re-entry or restart from any step: confirmed

vignettes/vignette.Rmd#L226-L317 contains "Stepwise processing (normalization part)" (Steps 1–5: `setupRawDataObject`/`getVerifiedNormalyzerObject`, `normMethods`, `analyzeNormalizations`, `setupJobDir`/`writeNormalizedDatasets`, `generatePlots`) and "Stepwise processing (differential expression analysis part)" (Steps 1–3: `setupRawContrastObject`/`NormalyzerStatistics`, `calculateContrasts`, `generateAnnotatedMatrix`/`generateStatsReport`), stating "The workflow can be run as a whole, or step by step." All named functions exist in R/ at the pinned commit and the same call patterns appear in `normalyzer()`/`normalyzerDE()` themselves, so the stepwise path is the documented pipeline, not an isolated probe.

- [Stepwise processing in the vignette](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L226-L317)

# Not run

- No empirical runtime check: per the skill's ground rules the tool was never installed or executed, so the verdicts rest on source, tests and documentation as read.