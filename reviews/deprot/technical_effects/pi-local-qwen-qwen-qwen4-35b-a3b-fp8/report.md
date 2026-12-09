---
title: "deprot — Technical-effect correction: AI-assisted part review"
author: "qpda review pipeline (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✓"
      reason: "Vignette cites the HarmonizR paper, explains ComBat's and limma's assumptions and the primary references (HarmonizR, ComBat, limma) are carried in the generated methods report. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "The correction receives only the batch column, never a biological covariate, and the corrected matrix feeds the tests without any accounting for the estimated batch parameters; batch is not a model term either. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "Correction requires raw counts, writes the corrected matrix to a separate slot and leaves @raw.counts untouched, a behaviour the tests assert. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "Tests exercise the correction on dummy batches but only check object structure, stored parameters and error handling; no test checks that a known technical effect is removed or recovered. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: found
      implementation: "harmonize.batches (wraps HarmonizR::harmonizR with ComBat or limma::removeBatchEffect; result written to the normalized-counts slot)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L53-L60"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L318-L361"
    - label: technical effects handled as a model term
      status: not found
    - label: run-order drift correction
      status: not found
  new_features:
    - label: "sample-level median/MAD rescaling before testing"
      implementation: "robust.scaling argument of run.diff.analyses.prolfqua (default TRUE)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L370-L404"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L29-L49"
  defects: []
  not_run:
    - "The external HarmonizR::harmonizR function was not inspected (it lives in a Bioconductor package outside the checked-out component); the verdicts rest on what DEprot itself passes to it and documents."
    - "No code was executed, including the package tests; all statements about tested behaviour come from reading the test files."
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

qpda-review, from local plugin (`<repository>/skills/qpda-review`).

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857
- Commands run, verbatim, with their exit status:
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD && git -C src/DEprot rev-parse HEAD` (exit 0)
  - `find src/DEprot -type f | head -100` (exit 0)
  - `rg -il "batch" src/DEprot --glob '!*.pdf'` (exit 0)
  - `rg -il "drift|order|injection|run.order|QC" src/DEprot/R src/DEprot/vignettes src/DEprot/man` (exit 0)
  - `rg -in "batch" src/DEprot/R/` and per-file greps (exit 0)
  - `rg -in "confound|biological|condition" src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd` (exit 0)
  - `rg -in "~ |design|formula" src/DEprot/R/run.diff.analyses.limma.R src/DEprot/R/run.diff.analyses.prolfqua.R src/DEprot/R/run.diff.analyses.proDA.R` (exit 0)
  - `nl -ba` reads of R/harmonize.batches.R, man/harmonize.batches.Rd, R/generate.mm.R, R/run.diff.analyses.R, R/run.diff.analyses.limma.R, R/run.diff.analyses.prolfqua.R, vignettes/articles/DEprot.overview.vignette.Rmd, tests/testthat/test-normalizations.R, tests/testthat/test-harmonize.outliers.R (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot handles technical (batch) effects through one exported function, `harmonize.batches`, which delegates to the HarmonizR package (ComBat or limma's `removeBatchEffect`) and returns a corrected matrix in the `DEprot` object; batch is never a model term in any of its four differential-testing engines, and no run-order drift correction exists. The correction is well documented (primary references and assumptions) and preserves the uncorrected counts, but the correction is blind to biological groups and its tests never verify against a known technical effect.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✓ | Primary references and assumptions for ComBat, limma and HarmonizR are documented in the vignette and in the generated methods report. See 1. |
| TEC-UNB-BIOLOGY | ✗ | No biological covariate can be passed to the correction, the corrected matrix feeds the tests without degrees-of-freedom accounting, and batch is not available as a model term. See 2. |
| TEC-PRV-RAW | ✓ | The correction requires raw counts, writes corrected values to a separate slot and leaves `@raw.counts` untouched, as the tests assert. See 3. |
| TEC-STD-TEST | ✗ | Tests check object structure, stored parameters and error handling on dummy batches, but never that a known technical effect is removed. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [harmonize.batches](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L53-L60), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L318-L361) |
| technical effects handled as a model term | not found | |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| sample-level median/MAD rescaling before testing | [robust.scaling in run.diff.analyses.prolfqua](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L370-L404) |

# Details

## 1. TEC-STD-DOC: primary references and assumptions

The overview vignette introduces the batch-correction section with the primary reference for the wrapper package (Voss & Schlumbohm et al., *Nat. Commun.* 2022, with DOI) and describes what HarmonizR does; a following note and a dedicated subsection "When to use `limma` instead of `ComBat`" spell out the assumptions of both engines: ComBat adjusts each batch for mean and variance and needs at least two values per batch to estimate a per-batch variance, whereas limma's `removeBatchEffect` corrects batch means only and leaves real variance differences in the data. The roxygen documentation of `harmonize.batches` documents every parameter, including the four ComBat modes (parametric vs non-parametric priors, mean-only vs mean-and-scale adjustment). The methods-report generator carries full citations for HarmonizR (Voss 2022), ComBat (Johnson, Li & Rabinovic 2007) and limma (Ritchie 2015), and emits a batch-correction paragraph naming the algorithm, mode and blocking used. This meets G1.0 (primary reference) and G1.3 (terms such as the ComBat modes are defined).

- [harmonize.batches roxygen: algorithm and ComBat.mode documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L3-L29)
- [Vignette: batch effect correction section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L318-L361)
- [generate.mm reference database (HarmonizR, ComBat, limma citations)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L100-L124)
- [generate.mm: batch-correction methods text](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L429-L450)

## 2. TEC-UNB-BIOLOGY: protection of biological differences and degrees of freedom

The signature of `harmonize.batches` accepts only the object, the batch column, the algorithm, ComBat mode, blocking, cores and verbosity; there is no argument for a biological covariate or design matrix, and the call to `HarmonizR::harmonizR` passes only the count matrix and the sample/batch description (no model matrix, no condition). Neither the vignette nor the man page warns about batch–condition confounding or tells the user to keep groups balanced across batches. On the testing side, all four differential engines build a fixed design from the contrast metadata column only — `~ 0 + group` in `run.diff.analyses.limma` (and `run.diff.analyses.proDA`, plus a replicate term), `log_protein_abundance ~ Group` in `run.diff.analyses.prolfqua` — so a matrix corrected by `harmonize.batches` feeds a test that does not account for the batch parameters estimated during correction, and batch cannot be entered as a model term instead. The documented design therefore neither protects biological differences during correction nor accounts for the correction's degrees of freedom afterwards.

- [harmonize.batches signature (no covariate argument)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L53-L60)
- [harmonize.batches call to HarmonizR (no design passed)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L110-L126)
- [run.diff.analyses.limma: fixed ~ 0 + group design](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L277-L292)
- [run.diff.analyses.prolfqua: fixed Group-only formulas](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L271-L276)
- [run.diff.analyses.proDA: fixed group (+ replicate) design](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L421-L431)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected ones

`harmonize.batches` stops if no raw counts are stored (it requires "raw" input data), then copies the input object and writes only the corrected matrix into `@norm.counts`, recording the correction parameters in `@normalization.method`; the `@raw.counts` slot is carried over unchanged (columns are subset only when HarmonizR drops samples, keeping raw and corrected tables aligned). When samples are dropped or proteins are uncorrectable, the removal is applied to raw as well, with warnings, so the two tables always describe the same experiment. The test "the corrected counts land in the normalized slot and keep the sample order" explicitly asserts `expect_equal(harm@raw.counts, object@raw.counts)`, and the downstream functions can select `which.data = "raw"` to test on the uncorrected values.

- [harmonize.batches: raw-counts requirement](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L92-L97)
- [harmonize.batches: corrected matrix into @norm.counts, raw slot kept](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L154-L177)
- [test asserting raw counts are untouched](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-harmonize.outliers.R#L31-L41)
- [run.diff.analyses: which.data includes 'raw'](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L18)

## 4. TEC-STD-TEST: testing against a known technical effect

The correction is exercised by two test files (`test-normalizations.R` lines 81–151 and `test-harmonize.outliers.R`), both on dummy batch labels added to the bundled raw dataset. The assertions cover class and dimensions, the stored correction parameters, acceptance of all four ComBat modes and of the limma algorithm, blocking pass-through, warnings on dropped proteins, and errors on missing batch column, missing raw counts and too-sparse designs. None of them injects a known batch effect into the data and checks that the corrected matrix removes it, nor compares against a reference implementation's output; the corrections themselves are never asserted on values (e.g. equal batch means after correction). Per G5.4 (correctness tests against fixed datasets with expected results) and G5.6 (parameter recovery on data with known properties), the criterion is not met.

- [test-normalizations.R: harmonize.batches tests](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L81-L151)
- [test-harmonize.outliers.R: structural and parameter assertions only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-harmonize.outliers.R#L31-L109)

### Feature notes

**technical effects handled as a model term — not found.** All differential engines fix the design to the contrast's metadata column (and optionally the replicate): `run.diff.analyses.limma` builds `model.matrix(~ 0 + <metadata column>)` with no user-supplied formula, `run.diff.analyses.proDA` the same plus a replicate blocking term, `run.diff.analyses.prolfqua` the fixed formula `log_protein_abundance ~ Group (+ (1|rep))`, and `run.diff.analyses` performs pairwise tests. No entry point exposes batch or any other technical factor as a model term.

**run-order drift correction — not found.** Searches for "drift", "order", "injection", "run order" and "QC" across `R/`, `man/` and `vignettes/` return no correction of acquisition/run-order effects: the only matches concern sorting of plots and results, the order in which metadata steps were applied, and a descriptive mention in `missingness.diagnostic` that missingness structured by acquisition order should be kept in mind. No function models or removes run-order drift.

# Defects noticed

- none

# Not run

- The external `HarmonizR::harmonizR` implementation (Bioconductor package) was not inspected; whether it can protect a biological design internally was therefore not checked. The verdict for TEC-UNB-BIOLOGY rests on the DEprot-level design, which passes no covariate and documents no protection.
- The package tests were read, not executed (per the skill's rules), so test outcomes were not verified.
- The generated `docs/` HTML site was not reviewed as evidence; the source vignettes, man pages and roxygen comments were used instead.