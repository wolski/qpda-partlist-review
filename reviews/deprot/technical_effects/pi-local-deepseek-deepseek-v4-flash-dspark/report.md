---
title: "deprot — Technical-effect correction: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: deprot
  part: technical_effects
  components:
    - name: DEprot
      repository: https://github.com/sebastian-gregoricchio/DEprot
      version: aadef39325590ac0bb627adf658de331054ec857
      commit: aadef39325590ac0bb627adf658de331054ec857
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✓"
      reason: "The batch-correction entry point documents its primary references and the ComBat/limma assumptions. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "Correction fits the batch model with no biological covariate, and the corrected matrix feeds tests that neither account for the degrees of freedom used by the correction nor include batch as a model term. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "Uncorrected raw counts are kept alongside the corrected normalized counts. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "Tests exercise the plumbing (slots, parameters, error handling) but no test asserts recovery of a known technical effect. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "found"
      implementation: "harmonize.batches()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L117-L177"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/harmonize.batches.Rd#L17-L49"
    - label: technical effects handled as a model term
      status: "not found"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "The statistical behaviour of the HarmonizR correction (ComBat or limma) was not executed: the skill forbids running the tool or installing its dependencies, so the tests were read but not run."
    - "Whether HarmonizR is installed in the reviewing environment, and the exact numeric result of a correction, were not verified; the correction is read from the code only."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: technical_effects
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (verified by `git -C src/DEprot rev-parse HEAD`).
- Commands run, verbatim, with their exit status:
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/DEprot rev-parse HEAD` — exit 0, output `aadef39325590ac0bb627adf658de331054ec857`
  - Read-only inspection: `ls`, `grep`, `rg`, `nl -ba` over `R/`, `man/`, `vignettes/`, `tests/`, `NEWS.md`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The part is offered as a matrix-level batch correction: `harmonize.batches()` wraps HarmonizR (ComBat or limma's `removeBatchEffect`) and writes the corrected matrix into the `norm.counts` slot while leaving `raw.counts` untouched. The method and its ComBat/limma assumptions are documented with primary references, and the raw values survive alongside the corrected ones, but the correction is fitted on the batch only (no biological covariate) and the corrected matrix feeds tests that neither account for the correction's degrees of freedom nor treat batch as a model term; the tests verify plumbing rather than recovery of a known technical effect.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✓ | Primary references (HarmonizR, ComBat) and the ComBat/limma assumptions are documented. See 1. |
| TEC-UNB-BIOLOGY | ✗ | No biological covariate in the correction, and the corrected matrix feeds tests that do not account for the correction's degrees of freedom nor use batch as a model term. See 2. |
| TEC-PRV-RAW | ✓ | Raw (uncorrected) counts are kept alongside the corrected normalized counts. See 3. |
| TEC-STD-TEST | ✗ | Tests exercise object slots, stored parameters and error handling, but not recovery of a known technical effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [harmonize.batches()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L117-L177), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/harmonize.batches.Rd#L17-L49) |
| technical effects handled as a model term | not found | |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. TEC-STD-DOC: each method documented with a primary reference and its assumptions

The part's method is the batch correction. The overview vignette presents `harmonize.batches` and cites the primary reference for HarmonizR (Voß & Schlumbohm, *Nat. Commun.*, 2022) with its DOI, and describes how it handles both DIA and DDA data. The generated methods paragraph in `generate.mm` also carries the full citations for HarmonizR and for ComBat (Johnson et al., 2007), so the references are available in the repository.

The assumptions of the two algorithms are spelled out. The function documentation (and the generated man page) defines each of the four ComBat modes in terms of `par.prior` (parametric vs. non-parametric empirical priors) and `mean.only` (mean only vs. mean and variance), and the vignette explains that ComBat adjusts each batch for mean and variance while `limma`'s `removeBatchEffect` corrects the batch means only, and that ComBat needs at least two values per batch.

- [HarmonizR primary reference in the overview vignette](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L318-L322)
- [ComBat mode assumptions in the function docstring](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L8-L24)
- [ComBat vs. limma assumptions in the vignette](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L353-L374)
- [HarmonizR and ComBat citations in generate.mm](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L113-L114)

## 2. TEC-UNB-BIOLOGY: correction protects biological differences, and the corrected matrix accounts for the correction's degrees of freedom (or batch is a model term)

`harmonize.batches` builds the HarmonizR description table from only three fields — `ID`, `sample` and `batch` — and passes it to `HarmonizR::harmonizR`; there is no argument for a biological covariate or design matrix. ComBat (or limma's `removeBatchEffect`) is therefore fitted on the batch factor alone, so a biological group that is confounded with batch is not protected from removal.

The corrected matrix is written to `norm.counts` and is the input to the downstream tests. Those tests are built on the condition column only: in the limma-based differential analysis the design is `~ 0 + <metadata.column>` (with an optional replicate block), and batch is not added as a model term; the same holds for the t/Wilcoxon and proDA designs. The corrected matrix therefore feeds a test that neither accounts for the degrees of freedom consumed by the correction nor models batch as a term.

- [HarmonizR description built from ID/sample/batch only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L110-L126)
- [Corrected matrix written to norm.counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L173-L177)
- [limma design uses only the metadata (condition) column](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L277-L292)
- [proDA design uses only the metadata column plus replicate](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L421-L434)

## 3. TEC-PRV-RAW: uncorrected values are kept alongside corrected ones

The `DEprot` class holds both a `raw.counts` slot and a `norm.counts` slot. `harmonize.batches` requires `raw.counts` to be present (it errors when the slot is `NULL`) and only overwrites `norm.counts` with the corrected matrix; it never touches `raw.counts`. The test suite asserts this explicitly: after a correction the raw counts equal the input raw counts while the corrected counts land in the normalized slot.

- [DEprot slots: raw.counts and norm.counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L8-L11)
- [harmonize.batches requires raw counts and writes norm.counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L92-L97)
- [Test: raw counts left untouched, corrected counts in the normalized slot](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-harmonize.outliers.R#L31-L40)

## 4. TEC-STD-TEST: correction is tested against data with a known technical effect

The harmonization tests check structural behaviour: that the corrected counts land in `norm.counts`, that the sample order is preserved, that the parameters are stored, that every ComBat mode and the limma algorithm are accepted, that a blocking variable is passed through, that three batches are handled, that uncorrectable proteins are dropped and reported, and that bad inputs are rejected. None of the tests introduces a batch effect with a known magnitude and asserts that the correction removes or recovers it, so there is neither a correctness test against a fixed dataset with a known technical effect (G5.4) nor a parameter-recovery test on data with known properties (G5.6).

- [Structural tests of harmonize.batches (slots, parameters, algorithms)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-harmonize.outliers.R#L31-L90)
- [Additional structural tests (parameter recording, errors, sparse design)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L81-L152)

# Defects noticed

- none

# Not run

- The statistical behaviour of the HarmonizR correction (ComBat or limma) was not executed: the skill forbids running the tool or installing its dependencies, so the tests were read but not run.
- Whether HarmonizR is installed in the reviewing environment, and the exact numeric result of a correction, were not verified; the correction is read from the code only.
