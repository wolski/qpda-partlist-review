---
title: "deprot — Normalisation: AI-assisted part review"
author: "qpda review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "The primary reference (MBQN, Brombacher et al. 2020) is cited in the man page and vignette, but the method's assumptions are nowhere stated. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "normalize.counts passes only the raw counts matrix to MBQN; no group or condition labels enter the normalisation. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "Normalisation writes to @norm.counts and leaves @raw.counts untouched; a test asserts the raw table is unchanged. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "Tests check object class, dimensions, the recorded method and error paths, but never compare normalised values against a known or reference result. See 4."
  features:
    - label: choice among several normalisation methods
      status: "unclear"
      implementation: "normalize.counts (one method, MBQN quantile normalization, with balancing.function and NRI.RI.ratio.threshold options); harmonize.batches (algorithm = \"ComBat\" or \"limma\", ComBat.mode 1–4), documented in the vignette as replacing the normalization"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L60-L73 ; https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L53-L60"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L318-L327"
      note: "The dedicated normalisation entry point normalize.counts offers only one method (MBQN quantile normalization) with tunable balancing; the only genuine method alternative is harmonize.batches, which the vignette positions as batch-effect correction that 'replaces the normalization' and which the part list places under technical-effect correction. Whether this counts as a choice among normalisation methods is a mapping judgement, hence unclear."
    - label: median or mean centring
      status: "not found"
    - label: quantile normalisation
      status: "found"
      implementation: "normalize.counts(), which calls MBQN::mbqnNRI (tail-robust / modified balanced quantile normalization)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L60-L73"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L288-L296"
    - label: variance-stabilising normalisation
      status: "not found"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "MBQN and HarmonizR are external packages; their internal implementations and their own correctness testing were not reviewed, only DEprot's use of them."
    - "No code was executed; test expectations were read, not run, so the tests' actual pass/fail state is unknown."
    - "Only keyword searches (normaliz, centering, quantile, variance-stabil, vsn, robust, median, MBQN) were used to confirm no further normalisation entry points exist; no exhaustive file-by-file audit of all ~90 R files."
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

qpda-review, from local plugin (no repository URL or commit given for the skill).

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857
- Commands run (all exit status 0 unless noted):
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD && git -C src/DEprot rev-parse HEAD`
  - `find src/DEprot -type f | grep -v '.git/' | sort`
  - `read` of R/normalize.counts.R, man/normalize.counts.Rd, tests/testthat/test-normalizations.R, R/harmonize.batches.R, R/generate.mm.R
  - `nl -ba` / `sed -n` / `grep -n` on the files cited above and on vignettes/DEprot.Rmd, vignettes/articles/DEprot.overview.vignette.Rmd, README.md
  - `grep -rln -i "median cent\|mean cent\|centering\|variance.stabil\|vsn\|quantile" src/DEprot/R/`
  - `grep -rn "mbqn\|MBQN" src/DEprot/tests/ src/DEprot/R/`
  - `pi --version`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot's normalisation part is a single dedicated entry point, `normalize.counts()`, which wraps the MBQN tail-robust (modified balanced) quantile normalization, plus `harmonize.batches()` (HarmonizR/ComBat/limma), which the vignette documents as an alternative that replaces normalisation. Raw counts are kept alongside normalised ones and no group labels enter the step, but the method's assumptions are not documented and the tests never check normalised values against a known result.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Primary reference cited (MBQN), but assumptions of the method are not documented. See 1. |
| NRM-UNB-LABELS | ✓ | Only the raw counts matrix is passed to the normalisation; no group labels. See 2. |
| NRM-PRV-RAW | ✓ | Raw counts are preserved next to normalised counts, asserted by a test. See 3. |
| NRM-STD-TEST | ✗ | Tests cover structure, provenance slots and error paths, not correctness against known results. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | unclear | `normalize.counts` offers one method (MBQN quantile normalization, with `balancing.function` / `NRI.RI.ratio.threshold` options); `harmonize.batches` offers ComBat/limma alternatives but is documented as batch-effect correction that "replaces the normalization" ([vignette](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L318-L327)) |
| median or mean centring | not found | |
| quantile normalisation | found | [`normalize.counts`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L60-L73), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L288-L296) |
| variance-stabilising normalisation | not found | |
| robust scaling (e.g. z-score with robust estimators) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. NRM-STD-DOC: primary reference yes, assumptions no

The dedicated normalisation entry point is `normalize.counts()`. Its man page documents the method as "tail-robust quantile normalization of the counts using the MBQN package" and links the MBQN paper (doi:10.1002/pmic.202000068), and the overview vignette adds a paragraph naming the method (Modified Balanced Quantile Normalization, Brombacher et al., Proteomics 2020) and explaining its mechanism: it "balances the median (or mean) intensity of features (rows) which are rank invariant (RI) or nearly rank invariant (NRI) across samples … before quantile normalization", which "prevents an over-correction of the intensity profiles of RI and NRI features by classical quantile normalization". The terminology RI/NRI is thereby clarified (G1.3) and a primary reference is listed (G1.0).

What is missing is the second half of the criterion: the assumptions of the method are nowhere stated — neither the man page (which is one sentence plus parameter descriptions) nor the vignette says what MBQN assumes about the data (e.g. anything about the fraction of features expected to be rank-invariant or unchanged between samples, or the role of the NRI/RI ratio threshold as an assumption-laden parameter beyond its mechanical definition). The criterion is conjunctive, so the verdict is ✗: the primary reference is documented, the assumptions are not.

- [man/normalize.counts.Rd (description with MBQN link)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/normalize.counts.Rd#L26-L28)
- [vignette: Data normalization section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L278-L296)
- [R/normalize.counts.R (roxygen description, same one-line reference)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L3-L3)

## 2. NRM-UNB-LABELS: no group labels in the normalisation

`normalize.counts()` takes a `DEprot.object`, a `balancing.function`, an `NRI.RI.ratio.threshold` and an `overwrite.normalization` flag; the call it makes passes only the raw counts matrix to `MBQN::mbqnNRI(as.matrix(DEprot.object@raw.counts), ...)`. No condition, group or contrast column is read or passed, so the normalisation cannot use group labels. The sibling entry point `harmonize.batches()` reads one metadata column, the batch annotation (a technical, not a biological, label), and records it in the `normalization.method` slot; the vignette documents that batch harmonization is meant to replace MBQN normalization. The differential analyses live in separate functions (`run.diff.analyses*`), so no group labels enter this step.

- [R/normalize.counts.R (signature and mbqnNRI call)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L60-L73)
- [R/harmonize.batches.R (signature: batch.column, algorithm)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L53-L60)

## 3. NRM-PRV-RAW: raw counts kept alongside normalised ones

`normalize.counts()` writes the result to `DEprot.object@norm.counts`, sets `@normalized = TRUE` and records package, method, balancing function and threshold in the `@normalization.method` data.frame; it never touches `@raw.counts`. The test suite asserts this explicitly ("the raw counts must be left untouched": `expect_equal(norm@raw.counts, tb.dpo.raw@raw.counts)`), and a further test guards the overwrite path (an already-normalized object errors unless `overwrite.normalization = TRUE`, and overwriting requires raw counts to be present). The vignette's normalization example also prints the raw table head next to the normalized results, and `export.external` can export raw and normalized assays side by side.

- [R/normalize.counts.R (norm.counts written, raw.counts untouched, method recorded)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L60-L73)
- [tests/testthat/test-normalizations.R (dimensions + raw untouched assertions)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L7-L17)

## 4. NRM-STD-TEST: no correctness tests against known results

`tests/testthat/test-normalizations.R` is the only test file exercising the normalisation. Its assertions cover: object class and dimensions of `@norm.counts`, row/column names preserved, raw counts unchanged, the `normalization.method` data.frame recording "MBQN" and "median", that changing or removing `balancing.function` changes the result and is recorded, that the NRI/RI threshold is stored, that the boxplot is produced, and the error paths (wrong class, already normalized, missing raw counts). None of these compares normalised values against a known or reference output (e.g. a hand-computed quantile normalization or a published example), which is what G5.4 asks of a correctness test; the closest, `expect_false(isTRUE(all.equal(mean.balanced@norm.counts, unbalanced@norm.counts)))`, only checks that two settings differ. No random seed is involved (MBQN is deterministic), so G5.5's fixed-seed requirement is not applicable, but the correctness-test half of the criterion is not met.

- [tests/testthat/test-normalizations.R (normalize.counts tests, L7–L77)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L7-L77)

# Defects noticed

- none

# Not run

- MBQN and HarmonizR are external packages; their internal implementations and their own correctness testing were not reviewed, only DEprot's use of them.
- No code was executed; test expectations were read, not run, so the tests' actual pass/fail state is unknown.
- Only keyword searches (normaliz, centering, quantile, variance-stabil, vsn, robust, median, MBQN) were used to confirm no further normalisation entry points exist; no exhaustive file-by-file audit of all ~90 R files.