---
title: "DEprot — Normalisation: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: deprot
  part: normalisation
  components:
    - name: DEprot
      repository: https://github.com/sebastian-gregoricchio/DEprot
      version: aadef39325590ac0bb627adf658de331054ec857
      commit: aadef39325590ac0bb627adf658de331054ec857
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✓"
      reason: "Both the MBQN quantile normalisation and the prolfqua robust scaling carry a primary reference and their assumptions. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "Normalisation operates on the count matrix alone; the robust scaling is per-sample, not per-group, and its consequence is documented. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "raw.counts and norm.counts coexist in the object and normalize.counts leaves raw.counts untouched (tested). See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "Tests check structure and parameter storage but not the numeric correctness of the normalised values against known results. See 4."
  features:
    - label: choice among several normalisation methods
      status: not found
    - label: median or mean centring
      status: found
      implementation: "robust.scaling parameter of run.diff.analyses.prolfqua (median of each sample subtracted)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L369-L374"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L29-L38"
    - label: quantile normalisation
      status: found
      implementation: "normalize.counts() using MBQN::mbqnNRI"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L59-L73"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L288-L296"
    - label: variance-stabilising normalisation
      status: not found
    - label: robust scaling (e.g. z-score with robust estimators)
      status: found
      implementation: "robust.scaling parameter of run.diff.analyses.prolfqua (median centring + MAD scaling of each sample)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L400-L401"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L13-L13"
  new_features: []
  defects: []
  not_run:
    - "The tool's code and dependencies were not installed or executed; the MBQN and prolfqua normalised values were not reproduced. All evidence is source-traced."
    - "The pkgdown website (outside the repository) and the generated docs/reference HTML were not read in full; the repository vignettes, man pages and roxygen docstrings were used instead."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: normalisation
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (references at `<repository>/skills/qpda-review`).

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857`.
- Commands run, verbatim, with their exit status:
  - `mkdir -p src && git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD` → exit 0 (`CLONE OK`)
  - `git -C src/DEprot rev-parse HEAD` → `aadef39325590ac0bb627adf658de331054ec857` (exit 0)
  - `ls -la src/DEprot`, `grep -ril "normal" src/DEprot/R`, `nl -ba src/DEprot/R/normalize.counts.R`, `nl -ba src/DEprot/R/run.diff.analyses.prolfqua.R`, `nl -ba src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd`, `nl -ba src/DEprot/tests/testthat/test-normalizations.R`, `nl -ba src/DEprot/R/classes.and.methods.R`, `nl -ba src/DEprot/R/generate.mm.R`, `cat src/DEprot/man/normalize.counts.Rd`, `cat src/DEprot/vignettes/DEprot.Rmd` → all exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot normalises with a single method, the Modified Balanced Quantile Normalization (MBQN), exposed through `normalize.counts()` and documented with a primary reference; a separate robust scaling (median centring + MAD scaling) is applied as a re-normalisation step inside the prolfqua differential-analysis function. The design keeps raw and normalised counts side by side and avoids group labels in normalisation, but the tests check structure and parameter storage rather than the numeric correctness of the normalised values.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✓ | Both methods carry a primary reference and their assumptions are stated. See 1. |
| NRM-UNB-LABELS | ✓ | Normalisation does not use group labels. See 2. |
| NRM-PRV-RAW | ✓ | Raw counts are kept alongside normalised ones. See 3. |
| NRM-STD-TEST | ✗ | No correctness test against known results. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | not found | |
| median or mean centring | found | [`robust.scaling` of `run.diff.analyses.prolfqua`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L369-L374), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L29-L38) |
| quantile normalisation | found | [`normalize.counts()`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L59-L73), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L288-L296) |
| variance-stabilising normalisation | not found | |
| robust scaling (e.g. z-score with robust estimators) | found | [`robust.scaling` of `run.diff.analyses.prolfqua`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L400-L401), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L13-L13) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. NRM-STD-DOC: Each method documented with a primary reference and its assumptions

The primary normalisation method is MBQN. `normalize.counts()` states in its roxygen description that it applies "tail-robust quantile normalization … using the MBQN package" and links to the Brombacher *et al.* (Proteomics, 2020) paper as the primary reference, both in the description and in `@seealso`. The parameters `balancing.function` and `NRI.RI.ratio.threshold` are defined, and the terms "rank invariant (RI)" and "nearly rank invariant (NRI)" are introduced and clarified.

The overview vignette explains the method and its assumptions at length: MBQN "balances the median (or mean) intensity of features (rows) which are rank invariant (RI) or nearly rank invariant (NRI) across samples (columns) before quantile normalization", and why this prevents over-correction. The quick-start vignette and the man page repeat the description. The material-and-methods generator (`generate.mm`) records the method, the balancing function and the NRI/RI threshold, and emits a full sentence describing the normalisation for the report.

The robust scaling used inside `run.diff.analyses.prolfqua` is likewise documented with a reference to the `prolfqua` publication (J Proteome Research, 2023) and with its assumptions and consequences spelled out: the median is subtracted and the value divided by the MAD relative to the average MAD, the effect on fold changes, the consequence on already-normalised or imputed counts, and the advice to set `robust.scaling = FALSE`. Both cited methods therefore meet G1.0 (primary reference) and G1.3 (statistical terminology clarified).

- [normalize.counts description and MBQN reference](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L3-L10)
- [overview vignette, MBQN description and assumptions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L288-L296)
- [quick-start vignette, Normalization section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L60-L70)
- [man page for normalize.counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/normalize.counts.Rd#L26-L28)
- [run.diff.analyses.prolfqua robust scaling reference and assumptions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L3-L38)
- [overview vignette, Re-normalization applied by prolfqua](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1388-L1391)

## 2. NRM-UNB-LABELS: Normalisation does not use group labels

`normalize.counts()` receives only the `DEprot` object and passes `as.matrix(DEprot.object@raw.counts)` to `MBQN::mbqnNRI`. No metadata, condition or group column is read; the normalisation is a pure function of the count matrix.

The robust scaling in `run.diff.analyses.prolfqua` is applied per sample: the median of each sample is subtracted and each value divided by that sample's MAD expressed relative to the average MAD of the samples in the contrast. The scaling factor is computed from the sample's own dispersion (`robscales$mads`) and the mean of the MADs; group membership is not used to decide how any sample is scaled. The consequence for the test is documented: on already-normalised counts this is a second, unrequested normalisation and it can be skipped with `robust.scaling = FALSE`, and the scaling factors are stored for inspection.

- [normalize.counts operates only on the count matrix](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L59-L63)
- [robust scaling is per-sample, not per-group](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L369-L387)
- [documented consequence for the test](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L29-L38)

## 3. NRM-PRV-RAW: Unnormalised values kept alongside normalised ones

The `DEprot` class carries both a `raw.counts` slot and a `norm.counts` slot (and a `normalized` flag). `normalize.counts()` writes the result into `@norm.counts` and sets `@normalized = TRUE` without touching `@raw.counts`. The test `normalize.counts returns a normalized object with the same dimensions` asserts `expect_equal(norm@raw.counts, tb.dpo.raw@raw.counts)`, i.e. the raw counts are left untouched.

- [class slots raw.counts / norm.counts / normalized](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L8-L15)
- [normalize.counts writes norm.counts and leaves raw.counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L65-L73)
- [test that raw counts are preserved](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L7-L17)

## 4. NRM-STD-TEST: Methods tested for correctness against known results

The tests in `test-normalizations.R` exercise `normalize.counts()` for structure and parameter handling: the returned object is a `DEprot`, `normalized` is `TRUE`, dimensions and row/column names are preserved, the method is recorded in `normalization.method`, the balancing function can be changed to `mean` or removed, the NRI/RI threshold is stored, the boxplot is a `ggplot`, an already-normalised object is not silently overwritten, raw counts are required, and wrong classes are rejected. These are shape and bookkeeping assertions; none compares the produced normalised values against a known or reference result.

In particular, the test "the balancing function can be changed or removed" only asserts that `mean`-balanced and unbalanced runs give *different* values (`expect_false(isTRUE(all.equal(...)))`), and "the NRI/RI threshold is stored and changes the result" asserts only that the threshold values appear in `normalization.method`, not that the values differ. There is no comparison against a stored reference, a published output or a second implementation, so G5.4 (correctness against known results) is not met. MBQN quantile normalisation is deterministic, so G5.5 (fixed random seed) is not applicable to it; the robust scaling of `run.diff.analyses.prolfqua` is only covered by a `skip_if_not_installed("prolfqua")` no-error test, again without a correctness check.

- [test-normalizations.R, structure and parameter assertions](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L7-L47)
- [test-normalizations.R, boxplot / overwrite / class checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L50-L75)
- [prolfqua test covers only "no error"](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.prolfqua.R#L20-L26)

# Defects noticed

none

# Not run

- The tool's code and dependencies were not installed or executed; the MBQN and prolfqua normalised values were not reproduced. All evidence is source-traced.
- The pkgdown website (outside the repository) and the generated `docs/reference/*.html` were not read in full; the repository vignettes, man pages and roxygen docstrings were used instead.
- The `harmonize.batches()` batch correction (HarmonizR) was read only to confirm it is a batch-effect correction that also populates `norm.counts`; it is judged under the technical-effect correction part, not under normalisation.
