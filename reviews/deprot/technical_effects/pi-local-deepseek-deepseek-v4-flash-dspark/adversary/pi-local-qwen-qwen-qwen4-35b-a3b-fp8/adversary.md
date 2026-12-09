---
title: "deprot — Technical-effect correction: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "HarmonizR primary reference with DOI, ComBat/limma assumptions and the mode definitions are all present at the cited ranges. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "The HarmonizR description table carries only ID/sample/batch, and every test design uses the condition column only. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "Raw counts survive alongside the corrected norm.counts and the test asserts they are untouched; one minor overstatement noted. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "No test anywhere in tests/testthat injects a known batch effect and asserts its recovery; all harmonization tests are structural. See 4."
  feature_checks:
    - label: technical effects handled as a corrected matrix
      outcome: "confirmed"
      reason: "harmonize.batches() calls HarmonizR and writes the corrected matrix to norm.counts; the man page documents it. See 5."
  not_run:
    - "The numerical behaviour of ComBat/limma via HarmonizR was not executed, per the skill's no-run rule; the correction is read from the code only."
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

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (verified by `git -C src/DEprot rev-parse HEAD`).
- Session read: the session shows the reviewer read `R/harmonize.batches.R` (full, with `nl`), `R/classes.and.methods.R`, `R/generate.mm.R` (twice), `R/run.diff.analyses.limma.R` (grep + `nl` 270–300), `R/run.diff.analyses.proDA.R` (`nl` 419–435), `man/harmonize.batches.Rd` (read + `nl` 1–50), `vignettes/articles/DEprot.overview.vignette.Rmd` (grep + read from line 316), `tests/testthat/test-harmonize.outliers.R` (read + `nl` 25–100), `tests/testthat/test-normalizations.R` (read 81–155), plus greps over `R/`, `tests/`, `vignettes/`, `NEWS.md` for batch/drift/design terms. Every evidence link in the report corresponds to a file the session opened. Nothing of the tool was installed or executed.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt).

# Headline

All four verdicts are confirmed against the pinned commit: the two ✓ verdicts are supported by the code and tests as cited, and the two ✗ verdicts survive a search for counter-evidence (no biological covariate in the HarmonizR call, no batch term in any test design, no recovery test in the whole test suite). The single "found" feature is confirmed with matching code and documentation. No false feature claims; one minor overstatement in a detail paragraph is noted but does not change any verdict.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✓ | confirmed | HarmonizR reference with DOI (vignette L319), ComBat mode definitions (R L8–24), ComBat-vs-limma assumptions (vignette L353–361), HarmonizR/ComBat citations (generate.mm L113–114). See 1. |
| TEC-UNB-BIOLOGY | ✗ | confirmed | `des` holds only ID/sample/batch; limma, proDA and t/Wilcoxon designs use the condition column only. See 2. |
| TEC-PRV-RAW | ✓ | confirmed | Raw counts kept in `raw.counts`, corrected matrix written to `norm.counts`; test asserts raw untouched. See 3. |
| TEC-STD-TEST | ✗ | confirmed | Every harmonization test in the repo checks slots, parameters, algorithms or error handling; none injects a known effect and asserts recovery. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | `harmonize.batches()` at R L117–177 calls `HarmonizR::harmonizR` and assigns the result to `norm.counts`; man page L17–49 documents the arguments. See 5. |

# Details

## 1. TEC-STD-DOC: primary references and assumptions documented

I opened all four cited ranges at the pinned commit. Vignette L318–322 cites HarmonizR (Voß & Schlumbohm, *Nat. Commun.*, 2022) with DOI 10.1038/s41467-022-31007-x and describes DIA/DDA handling. `R/harmonize.batches.R` L8–24 defines all four ComBat modes via `par.prior` and `mean.only`. Vignette L353–361 explains that ComBat adjusts mean and variance and needs at least 2 values per batch, while `removeBatchEffect` corrects batch means only (the cited range extends to L374, which only adds the example block and a separator; the claimed content is within the range). `R/generate.mm.R` L113–114 carries the HarmonizR and ComBat (Johnson et al., 2007) citations. The ✓ is supported.

- [HarmonizR reference in the vignette](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L318-L322)
- [ComBat mode assumptions in the docstring](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L8-L24)
- [ComBat vs. limma assumptions in the vignette](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L353-L361)
- [HarmonizR and ComBat citations](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L113-L114)

## 2. TEC-UNB-BIOLOGY: no biological protection and no accounting for the correction

`harmonize.batches` builds `des` from exactly three fields — `ID`, `sample`, `batch` — and passes it to `HarmonizR::harmonizR` with no design or covariate argument (L110–126); the function signature offers no biological covariate. The corrected matrix lands in `norm.counts` (L173). Downstream: the limma design is `model.matrix(~ 0 + meta.tb[,contrasts.info[[i]]$metadata.column])` with an optional replicate block (run.diff.analyses.limma.R L277–293); the proDA design is the same condition column plus replicate blocking (run.diff.analyses.proDA.R L420–435); the t/Wilcoxon path in run.diff.analyses.R tests group vectors only (L275–314). A grep for `batch` across all `run.diff.analyses*.R` files returns nothing, so batch is never a model term in any test. The ✗ is supported. The report's reason mentions t/Wilcoxon without a direct citation, but I verified that claim independently and it holds.

- [HarmonizR description from ID/sample/batch only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L110-L126)
- [Corrected matrix written to norm.counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L173-L177)
- [limma design on the condition column only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L277-L293)
- [proDA design on the condition column plus replicate](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L420-L435)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected ones

The `DEprot` class documents both `raw.counts` and `norm.counts` slots (classes.and.methods.R L8–11). `harmonize.batches` errors when `raw.counts` is `NULL` (L92–97) and assigns the corrected matrix only to `norm.counts` (L173). The test at test-harmonize.outliers.R L31–41 asserts `expect_equal(harm@raw.counts, object@raw.counts)` and that the corrected counts land in the normalized slot. The ✓ is supported. One nuance the report's detail overstates: the report says the function "never touches raw.counts", but at L159–171 the function subsets `raw.counts` (along with every other counts slot) when HarmonizR drops samples. This removes columns of samples that could not be corrected; it does not alter or correct any remaining raw value, so the criterion — uncorrected values kept alongside corrected ones — still holds and the verdict stands.

- [Slots raw.counts and norm.counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L8-L11)
- [harmonize.batches requires raw counts](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L92-L97)
- [Slot subsetting when samples are dropped](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L159-L171)
- [Test: raw counts untouched, corrected in the normalized slot](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-harmonize.outliers.R#L31-L41)

## 4. TEC-STD-TEST: no test of a known technical effect

I read both cited test ranges and then searched the whole suite. test-harmonize.outliers.R L31–133 checks slot placement, sample order, stored parameters, all four ComBat modes, limma, blocking, three batches, dropped-protein reporting, sparse-design errors and bad inputs. test-normalizations.R L83–152 adds parameter recording and error cases. A repo-wide grep for batch/harmonize/combat in `tests/` also surfaced test-samples.filter.R L167–186 and test-filter.samples.rebuild.R L255–330 (re-running harmonization after filtering, single-sample batches, column guessing) and test-generate.mm.engines.R L142–152 (methods-paragraph text) — all structural. No test injects a batch effect of known magnitude and asserts its removal or recovery, so the ✗ is supported and no counter-evidence exists elsewhere in the repository.

- [Structural tests of harmonize.batches](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-harmonize.outliers.R#L31-L133)
- [Additional structural tests and errors](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L81-L152)

## 5. Feature: technical effects handled as a corrected matrix

`harmonize.batches()` exists at the pinned commit. L117–126 call `HarmonizR::harmonizR` with the raw counts, the ID/sample/batch description and the chosen algorithm/ComBat mode; L173–177 assign the corrected matrix to `norm.counts`, set `normalized = TRUE` and record the parameters. The cited range L117–177 shows exactly this. The documentation link `man/harmonize.batches.Rd` L17–49 documents all arguments including the four ComBat modes. The label matches the implementation: the technical effect is handled by producing a corrected matrix. Confirmed.

- [harmonize.batches implementation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L117-L177)
- [harmonize.batches documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/harmonize.batches.Rd#L17-L49)

# Not run

- The numerical behaviour of the HarmonizR correction (ComBat or limma's removeBatchEffect) was not executed, per the skill's no-run rule; the correction was verified by reading the code only.