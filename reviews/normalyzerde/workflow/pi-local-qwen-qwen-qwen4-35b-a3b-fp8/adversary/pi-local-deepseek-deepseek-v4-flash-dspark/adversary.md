---
title: "normalyzerde — Workflow: adversary review"
author: "QPDA adversary review operator (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: normalyzerde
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
      reason: "Version is stamped into both report front pages, but no output records parameters and the only RNG in R/ is setupTestData(); the ✗ (parameters/seeds not recorded) holds. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "confirmed"
      reason: "Golden-output tests cover only the normalize-evaluate chain; no test calls either entry point and no rerun procedure is documented, so the ✗ holds. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "confirmed"
      reason: "Tests exercise workflow steps on bundled example data but none calls an entry point or an output step, so no end-to-end test exists; the ✗ holds. See 3."
  feature_checks:
    - label: "pre-execution parameter validation"
      outcome: "confirmed"
      reason: "getVerifiedNormalyzerObject() calls the verify* helpers before any normalization, and normalyzerDE() checks comparisons and SummarizedExperiment up front; evidence and docs lines match. See 4."
    - label: "non-interactive full run from command-line arguments"
      outcome: "confirmed"
      reason: "Both entry points are exported and the README 'Executing from command line' section documents Rscript -e; the label is neutral and is not covered by the existing config-file row (different mechanism). See 5."
  not_run:
    - "No tool code was installed or executed, including the test suite; whether the golden-output assertions actually pass at this commit was not verified (matches the report's own Not run)."
    - "The createDirectory/setupJobDir defect was inspected only enough to confirm it does not affect any verdict or feature; the defect's mechanism wording ('setupJobDir passes that string on') is not literally what the code does (setupJobDir ignores the return value), but this is outside the verdict/feature checks."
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

- Components cloned: NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d (git fetch/checkout, `rev-parse HEAD` returns the pinned SHA).
- Session read: the review session's tool calls were all read-only inspection of the local clone (`ls`, `ls -R`, `grep`, `rg`, `nl -ba`, `sed -n`, `head`, `read`), plus the clone command, `env | grep PI_`, `pi --version` and `date`, and the final `write` of `report.md`. No install and no execution of the tool, its tests or its build. The report's own Method list matches the session's tool calls.
- Prompt check: passed, quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt".
- Every evidence link cited by the report corresponds to a file the session actually opened (R/NormalyzerDE.R, R/generatePlots.R 190-280, R/outputUtils.R, R/utils.R 125-165, R/inputVerification.R, tests/testthat/test_analyzeResults.R 1-30/84-120/150-175, tests/testthat/test_inputVerification.R, README.md 40-72, .github/workflows/check-bioc.yml 1-60, tests/testthat/test_normMethods.R). The one link not opened by content (inst/extdata/stat_runs/normal/normal_stats.tsv) was nonetheless established by the session via `ls -R` and `rg` (the file exists and is referenced by no test).

# Headline

All three verdicts (WRK-REP-RECORD, WRK-REP-RERUN, WRK-STD-EXTTEST) are confirmed: the evidence at the pinned commit supports the report's ✗ assessments, and the report's cited files were actually read by the review session. Both checked features — the found "pre-execution parameter validation" and the new "non-interactive full run from command-line arguments" — are confirmed; no false feature claims were found.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | confirmed | Version is recorded in both report front pages, but parameters and random seeds are recorded nowhere in the outputs, so the criterion is not met. See 1. |
| WRK-REP-RERUN | ✗ | confirmed | Golden-output tests demonstrate rerun-identity only for the normalize-evaluate chain; no test or documented procedure covers a full entry-point run or the DE workflow. See 2. |
| WRK-STD-EXTTEST | ✗ | confirmed | Tests exercise workflow steps on example data but none runs an entry point or an output step, so no end-to-end test exists. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| pre-execution parameter validation | confirmed | Implementation exists at the pinned commit and does what the label says; the evidence and documentation lines show the verify* helpers. See 4. |
| non-interactive full run from command-line arguments | confirmed | Both entry points are exported and the README documents `Rscript -e`; neutral label, not covered by the existing config-file row. See 5. |

# Details

## 1. WRK-REP-RECORD: ✗ confirmed

The report claims the tool version is recorded but parameters and seeds are not. Verified:

- `normalyzer()` prints the version (R/NormalyzerDE.R L115) and `normalyzerDE()` too (L273); both are gated by `!quiet`.
- Both reports carry a front page with the version and a date via `plotFrontPage` (R/generatePlots.R L232-L271: "NormalyzerDE (ver <version>)" and "Report created on: <Sys.Date>"). `plotFrontPage` is used by `generatePlots` (R/generatePlots.R L141) and by `generateStatsReport` (R/calculateStatistics.R L169), so both workflows stamp the version.
- No run parameter is written to any output. `writeNormalizedDatasets()` (R/outputUtils.R L21-L91) writes only the annotation columns plus the normalized matrix and the raw matrix; the optional ANOVA/paired/CV columns default to `FALSE`. `normalyzerDE()` writes only the annotated statistics table and the PDF report (R/NormalyzerDE.R L310-L316). `printMeta()` (R/printMeta.R) records only plot name, page and project name.
- No random component: the only RNG calls in R/ are `stats::rnorm`/`stats::runif` inside `setupTestData()` (R/utils.R L142-L154), a `@keywords internal` test-data generator not called by either pipeline; `set.seed` appears nowhere.

The criterion is a conjunction (version AND parameters AND seeds); since parameters and seeds are not recorded, the ✗ is supported.

- [normalyzer() console version message](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L115)
- [plotFrontPage version and date stamp](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/generatePlots.R#L232-L271)
- [writeNormalizedDatasets writes only data](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/outputUtils.R#L21-L91)
- [setupTestData is the only RNG user](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L142-L154)

## 2. WRK-REP-RERUN: ✗ confirmed

The report says golden-output tests cover only the normalization-to-evaluation chain and that no full-run or DE-workflow rerun is demonstrated. Verified:

- `test_analyzeResults.R` builds a dataset from the in-package example data and runs `getVerifiedNormalyzerObject()` → `normMethods()` → `analyzeNormalizations()` (L10-L30), then compares computed outputs to stored `inst/testdata/*.csv` (e.g. `calculateSummarizedCorrelationVector_pearson.csv` at L99-L116, `anova.csv` at L171-L175) or hard-coded values. `test_normMethods.R` pins each method's column sums to exact stored values.
- No test invokes either entry point: `rg "normalyzer\(|normalyzerDE\(" tests/` returns no match (exit 1). The same search for `setupJobDir|writeNormalizedDatasets|generatePlots|generateStatsReport` in tests/ also returns nothing.
- No documented rerun procedure: `rg` for reproduce/rerun/same-result/identical/seed over README, vignettes, R/ and man/ finds only unrelated text (an "identical distribution" comment in normMethods.R).
- The golden run artifacts under `inst/extdata/stat_runs/` (including `normal/Norm-stats-report-unit_test_run_stat.pdf` and `normal_stats.tsv`) are referenced by no test; the `# expected_out <- anovaP(regression_test_ner)` commented line confirms the stored regression outputs are no longer used.
- No `set.seed` anywhere; but since the analysis code has no RNG (see 1), G5.5 is moot, as the report notes.

So the ✗ (half-met) is grounded in the actual code.

- [Regression setup running the normalization chain](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_analyzeResults.R#L10-L30)
- [Golden-value assertion against stored CSV](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_analyzeResults.R#L99-L116)
- [Stored stat-run artifacts not referenced by tests](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/inst/extdata/stat_runs/normal/normal_stats.tsv)

## 3. WRK-STD-EXTTEST: ✗ confirmed

The report says the workflow's steps are exercised on example data but no end-to-end test runs the entry points. Verified:

- `test_inputVerification.R` loads the bundled `inst/extdata/tiny_data.tsv`/`tiny_design.tsv` and checks that `setupRawDataObject()` parses them correctly.
- `test_analyzeResults.R` runs `getVerifiedNormalyzerObject()` → `normMethods()` → `analyzeNormalizations()` on in-package example data, ending before any file output (L25-L30).
- No test calls `normalyzer()`, `normalyzerDE()`, `setupJobDir()`, `writeNormalizedDatasets()`, `generatePlots()` or `generateStatsReport()`.
- `.github/workflows/check-bioc.yml` runs `rcmdcheck` (which runs testthat) and has no extended-test flag (`run_docker` is `false`; no `*_EXTENDED_TESTS` env), so G5.10/G5.12 apply vacuously, as the report states.

The criterion statement "End-to-end tests run the workflow on example data" is not met, so the ✗ holds.

- [Input-parsing test on bundled example data](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_inputVerification.R#L1-L42)
- [Step-chain test ending before any file output](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_analyzeResults.R#L25-L30)
- [Entry points normalyzer()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L113)

## 4. pre-execution parameter validation: confirmed

The implementation exists at the pinned commit and does what the label says:

- `getVerifiedNormalyzerObject()` (R/inputVerification.R L179-L253) calls `verifyDesignMatrix()` (L210), `verifyValidNumbers()` (L211), `getLowCountSampleFiltered()` (L217), `verifyMultipleSamplesPresent()` (L227) and `validateSampleReplication()` (L234).
- `normalyzer()` calls `getVerifiedNormalyzerObject()` before any normalization (R/NormalyzerDE.R L130, before `normMethods()` at L145).
- `normalyzerDE()` checks `comparisons` (R/NormalyzerDE.R L279) and, for a `SummarizedExperiment` input, `verifySummarizedExperiment()` (L293).
- The documentation link (R/inputVerification.R L155-L175) is the roxygen docstring for `getVerifiedNormalyzerObject`, describing the input checks.

- [getVerifiedNormalyzerObject and verify* helpers](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L179-L253)
- [Documented in the roxygen docstring](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/inputVerification.R#L155-L175)

## 5. non-interactive full run from command-line arguments: confirmed

- Both `normalyzer()` and `normalyzerDE()` are exported (R/NormalyzerDE.R L86-L113 and L268) and are callable without interaction.
- The README "Executing from command line" section documents exactly this: `Rscript -e 'NormalyzerDE::normalyzer(...)'` and `Rscript -e 'NormalyzerDE::normalyzerDE(...)'` (README.md L63-L70).
- The label is neutral and descriptive.
- It is not a duplicate of the existing row "full run without interaction, from a configuration file": that row's mechanism is configuration-file loading, which is not offered (no YAML/JSON/getopt/commandArgs/argparse anywhere in R/, confirmed by `rg`). The proposed row names the command-line-argument mechanism, which is what the tool actually offers. It is a distinct capability.

- [normalyzer() entry point](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L86-L113)
- [README "Executing from command line"](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/README.md#L63-L70)

# Not run

- No tool code was installed or executed, including the test suite; whether the golden-output assertions actually pass at this commit was not verified. This matches the report's own Not run.
- The online server referenced in the README (quantitativeproteomics.org/normalyzerde) was not inspected; its code is not part of the given component.
- One defect in the report was inspected only as far as needed to confirm it does not affect any verdict or feature check: the `createDirectory` defect (R/utils.R L53-L66) is real (a `try-error`-classed string is returned when the directory exists, and the `stop()` at L61 is unreachable), but the report's wording that `setupJobDir` "passes that string on as the job directory" is not literally what the code does — `setupJobDir()` (R/utils.R L11-L22) ignores `createDirectory()`'s return value and returns the computed `jobDir` path. This does not change any verdict outcome.
