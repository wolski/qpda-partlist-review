---
title: "deprot — Technical-effect correction: adversary review"
author: "qpda adversary review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "The vignette cites the HarmonizR primary reference and spells out ComBat/limma assumptions, the roxygen defines the four ComBat modes, and generate.mm carries the HarmonizR/ComBat/limma citations and emits the batch-correction paragraph. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "harmonize.batches takes no biological covariate, passes only the count matrix plus sample/batch to HarmonizR, and all four differential engines build fixed designs from the contrast metadata column (optionally the replicate); batch is never a model term. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "Correction requires raw counts, writes the corrected matrix to @norm.counts and leaves @raw.counts untouched; the test asserts expect_equal(harm@raw.counts, object@raw.counts) and which.data='raw' is available downstream. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "The harmonization tests only assert object structure, stored parameters and error handling on dummy batches; none injects a known technical effect or recovers parameters, so G5.4/G5.6 are not met. See 4."
  feature_checks:
    - label: technical effects handled as a corrected matrix
      outcome: "confirmed"
      reason: "harmonize.batches exists at the pinned commit, wraps HarmonizR::harmonizR (ComBat or limma removeBatchEffect), writes to @norm.counts, and is documented in the vignette section. See 5."
    - label: sample-level median/MAD rescaling before testing
      outcome: "confirmed"
      reason: "robust.scaling (default TRUE) in run.diff.analyses.prolfqua applies per-sample median-centring and MAD scaling before the fit via transformer$robscale(); it is documented in the roxygen and not covered by an existing technical_effects row. See 6."
  not_run:
    - "The external HarmonizR::harmonizR implementation (a Bioconductor package outside the checked-out component) was not inspected; whether it protects a biological design internally was not verified, matching the reviewed report's own not-run note."
    - "The package tests were read, not executed; no code of the tool was run or installed."
    - "The generated docs/ HTML site was not reviewed as evidence; source vignettes, man pages and roxygen comments were used, matching the reviewed report."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: deprot
> Part: technical_effects
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857
- Session read: the pi session (`toolCall` blocks) shows the reviewer cloned DEprot at the pinned commit and then only ran read-only inspection: `find`, `ls`, `rg` searches for "batch", "drift/order/injection/run.order/QC", "confound/biological/condition", "~|design|formula", and `nl -ba` reads of R/harmonize.batches.R, man/harmonize.batches.Rd, R/generate.mm.R, R/run.diff.analyses.R, R/run.diff.analyses.limma.R (via grep), R/run.diff.analyses.prolfqua.R, R/run.diff.analyses.proDA.R (via grep), vignettes/articles/DEprot.overview.vignette.Rmd, tests/testthat/test-normalizations.R, tests/testthat/test-harmonize.outliers.R, R/run.diff.analyses.prolfqua.R. It also wrote report.md, ran a YAML sanity check and `git status`. No tool code was installed or executed.
- Prompt check: passed — `input/prompt_check.txt` reads "passed: the session's first user message equals the rendered prompt".

# Headline

All four verdicts in the reviewed report are confirmed against the code at the pinned commit, and both checked features (the found "corrected matrix" feature and the proposed new "sample-level median/MAD rescaling" feature) are confirmed; there are no false feature claims. The reviewed session opened every cited evidence link (via `nl` reads or greps that displayed the cited ranges) and never executed the tool, so the report's not-run notes and the "no code executed" statement hold.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✓ | confirmed | Primary reference and assumptions are documented in the vignette and roxygen, and generate.mm carries the citations and emits the batch paragraph. See 1. |
| TEC-UNB-BIOLOGY | ✗ | confirmed | No biological covariate is accepted, no design is passed to HarmonizR, and no differential engine exposes batch as a model term. See 2. |
| TEC-PRV-RAW | ✓ | confirmed | Raw counts are required and kept untouched; the corrected matrix goes to a separate slot and a test asserts it. See 3. |
| TEC-STD-TEST | ✗ | confirmed | Tests check structure, parameters and errors only; no test removes or recovers a known technical effect. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | harmonize.batches exists and writes a corrected matrix; documented in the vignette. See 5. |
| sample-level median/MAD rescaling before testing | confirmed | robust.scaling applies per-sample median/MAD rescaling before the fit; documented and not duplicated in the part. See 6. |

# Details

## 1. TEC-STD-DOC: primary references and assumptions

The vignette section "Batch effect correction" (lines 318-361) cites the HarmonizR primary reference (H.Voß & S.Schlumbohm, *Nat.Commun.*, 2022, with DOI at line 319) and, in the subsection "When to use `limma` instead of `ComBat`" (lines 358-361), spells out the assumptions of both engines (ComBat adjusts mean and variance and needs ≥2 values per batch; limma's `removeBatchEffect` corrects means only and leaves real variance differences). The roxygen for `harmonize.batches` (lines 8-24) documents all four ComBat modes in terms of `par.prior` and `mean.only`. `generate.mm` carries full citations for HarmonizR (line 113), ComBat (line 114) and limma (line 124), and emits a batch-correction paragraph naming the algorithm, mode and blocking (lines 429-450). This meets G1.0 and G1.3 as the report claims.

- [harmonize.batches roxygen: algorithm and ComBat.mode](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L8-L24)
- [Vignette: Batch effect correction section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L318-L361)
- [generate.mm reference database (HarmonizR, ComBat, limma citations)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L100-L124)
- [generate.mm: batch-correction methods text](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L429-L450)

## 2. TEC-UNB-BIOLOGY: protection of biological differences and degrees of freedom

`harmonize.batches` takes only `DEprot.object`, `batch.column`, `algorithm`, `ComBat.mode`, `block`, `cores`, `verbose` (lines 53-60): there is no biological covariate or design argument. The call to `HarmonizR::harmonizR` (lines 118-126) passes only the count matrix and a description frame built from `column.id` and the batch factor (lines 111-114) — no model matrix, no condition. None of the differential engines accepts batch as a term: `run.diff.analyses.limma` builds `model.matrix(~ 0 + <metadata.column>)` (line 278), `run.diff.analyses.proDA` the same plus a replicate block (lines 425-434), and `run.diff.analyses.prolfqua` fixes the formulas to `log_protein_abundance ~ Group` (+ `(1|rep)`) (lines 273-276). A search for "confound"/"balanced"/"biological" across `R/`, `vignettes/`, `man/` finds no warning about batch–condition confounding. The ✗ verdict is supported.

- [harmonize.batches signature (no covariate argument)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L53-L60)
- [harmonize.batches call to HarmonizR (no design passed)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L110-L126)
- [run.diff.analyses.limma: fixed ~ 0 + group design](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L277-L292)
- [run.diff.analyses.prolfqua: fixed Group-only formulas](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L271-L276)
- [run.diff.analyses.proDA: fixed group (+ replicate) design](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L421-L434)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected ones

`harmonize.batches` stops if `@raw.counts` is NULL (lines 92-97), copies the input object (line 157), writes only the corrected matrix into `@norm.counts` (line 173) and records the parameters in `@normalization.method` (lines 175-177). `@raw.counts` is only subset when HarmonizR drops samples (lines 159-170), keeping raw and corrected tables aligned, with a warning (lines 142-148). The test "the corrected counts land in the normalized slot and keep the sample order" asserts `expect_equal(harm@raw.counts, object@raw.counts)` (test-harmonize.outliers.R line 39). Downstream, `run.diff.analyses` documents `which.data` including 'raw' (run.diff.analyses.R line 18). The ✓ verdict is supported.

- [harmonize.batches: raw-counts requirement](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L92-L97)
- [harmonize.batches: corrected matrix into @norm.counts, raw slot kept](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L154-L177)
- [test asserting raw counts are untouched](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-harmonize.outliers.R#L31-L41)
- [run.diff.analyses: which.data includes 'raw'](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L18)

## 4. TEC-STD-TEST: testing against a known technical effect

The harmonization tests (`test-normalizations.R` lines 81-151 and `test-harmonize.outliers.R` lines 31-109) use dummy batch labels on the bundled raw dataset and assert class, dimensions, stored parameters, all four ComBat modes, the limma algorithm, blocking pass-through, warnings on dropped proteins and errors on missing batch column, missing raw counts and sparse designs. None injects a known batch effect and checks that the corrected matrix removes it, nor compares against a reference implementation. (Additional harmonization-related tests in `test-filter.samples.rebuild.R` and `test-samples.filter.R` also only assert structural consistency after sample filtering.) G5.4 and G5.6 are therefore not met. The ✗ verdict is supported.

- [test-normalizations.R: harmonize.batches tests](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L81-L151)
- [test-harmonize.outliers.R: structural and parameter assertions only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-harmonize.outliers.R#L31-L109)

## 5. Feature: technical effects handled as a corrected matrix (found)

`harmonize.batches` exists at the pinned commit (signature at lines 53-60) and wraps `HarmonizR::harmonizR` with `algorithm` = "ComBat" or "limma" (lines 118-126; the vignette line 361 confirms the limma path is `removeBatchEffect`), writing the result to `@norm.counts` (line 173). The vignette section "Batch effect correction" (lines 318-361) documents it as a corrected-matrix operation. The implementation does what the label says and matches the PrePAIReD row "Matrix-level technical-effect correction".

- [harmonize.batches signature](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L53-L60)
- [Vignette: Batch effect correction documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L318-L361)

## 6. New feature: sample-level median/MAD rescaling before testing

`run.diff.analyses.prolfqua` declares `robust.scaling = TRUE` (line 94). Before the fit, the code applies per-sample median-centring and MAD scaling via `transformer$robscale()` when `robust.scaling` is TRUE (lines 400-404), and collects per-sample scaling factors (lines 379-398). The roxygen (lines 29-49) documents this median/MAD rescaling, its effect on fold changes, and how to disable it. The label is neutral and no existing `technical_effects` row ("corrected matrix", "model term", "run-order drift") covers it, so it is not a duplicate within the part.

- [run.diff.analyses.prolfqua roxygen: robust.scaling documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L29-L49)
- [run.diff.analyses.prolfqua: robust.scaling implementation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L370-L404)

# Not run

- The external `HarmonizR::harmonizR` implementation (a Bioconductor package outside the checked-out component) was not inspected; whether it can protect a biological design internally was not verified. The TEC-UNB-BIOLOGY verdict rests on the DEprot-level design, which passes no covariate and documents no protection.
- No code of the tool was run or installed, and the package tests were read but not executed; test outcomes were not verified.
- The generated `docs/` HTML site was not reviewed as evidence; source vignettes, man pages and roxygen comments were used instead.
