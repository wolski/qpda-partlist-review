---
title: "proteinbatcher — Technical-effect correction: adversary review"
author: "Adversary reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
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
      reason: "The method is documented in vignette and man pages, and a repo-wide search finds no primary academic reference (G1.0 not met); terminology is clarified. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "Batch and block enter the limma design as a formula term and duplicateCorrelation blocking term; condition is modeled separately and no corrected matrix is produced. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "No batch-correction code path exists and the pipeline returns se_raw/se_filt/se_imp, so no corrected matrix is produced; 'not claimed' is right. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "The batch/block tests assert only structure, column presence, and clean errors; the injected condition effect is never verified and no known technical effect is tested. See 4."
  feature_checks:
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "design_formula/formula carries batch and condition:batch into the limma design and block_effect/block_var uses limma::duplicateCorrelation(); vignette documents the design. See 5."
  not_run:
    - "The tool and its dependencies were never installed or executed (ground rule); the behaviour of the external limma::duplicateCorrelation() was assessed from its call site and documentation only, not by running it."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteinbatcher
> Part: technical_effects
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35 (verified with `git rev-parse HEAD`)
- Session read: the session shows the reviewer cloned the repo at the pinned SHA, then read README.md, DESCRIPTION, NAMESPACE, NEWS.md, R/Step2_DE_limma.R, R/test_limma_helpers.R, R/Step6_Wrapper_Workflow.R, R/ProteinBatcher-package.R, R/Step1_Filter_Imputation.R (grep), R/Wrapper_Imputation_helpers.R (grep), vignettes/Vignette.Rmd, man/run_proteomics_pipeline.Rd, man/test_limma_customized.Rd, tests/testthat/test-block_var.R, test-test_limma_customized.R, test-run_proteomics_pipeline.R; ran only read-only greps/`nl`/`sed` and the standard git commands; nothing of the tool was installed or executed; no repository file was modified (git status clean at the end)
- Prompt check: "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt)

# Headline

All four verdicts are confirmed and the one found feature is confirmed; no false feature claims and no disputed verdicts. The report's cited evidence lines all match the code at the pinned commit, the session shows every cited file was opened, and the tool was never executed. No adversarial or instruction-like text was found in the reviewed repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | Method documented, but no primary reference exists anywhere in the repo; G1.0 unmet. See 1. |
| TEC-UNB-BIOLOGY | ✓ | confirmed | Batch/block are model terms (formula + duplicateCorrelation); condition modeled separately; no corrected matrix. See 2. |
| TEC-PRV-RAW | not claimed | confirmed | No batch-correction code path; pipeline keeps se_raw/se_filt/se_imp; nothing corrected exists to preserve. See 3. |
| TEC-STD-TEST | ✗ | confirmed | Tests assert structure and clean errors only; no recovery of a known condition or technical effect is checked. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a model term | confirmed | batch enters the design formula and block via duplicateCorrelation at the pinned commit; cited evidence and documentation lines show it. See 5. |

# Details

## 1. TEC-STD-DOC: documentation exists, no primary reference

I re-ran the report's search across R/, man/, vignettes/, README.md, NEWS.md and DESCRIPTION for `Ritchie`, `Smyth`, `Phipson`, `citation`, `doi`, `references`, `publication`, `J. Stat` and `Bioconductor`. The only hits are prose mentions of the Bioconductor ecosystem and the word "references" in a code comment; no citation of limma, of any batch/blocking method, or any DOI/paper exists, so G1.0 is not met. The method itself is documented: the vignette describes `batch` as "a batch or sample-preparation factor (e.g. acquisition day), used as a covariate" (L159-160) and the design `~ 0 + condition + batch + condition:batch` (L212-217); `man/run_proteomics_pipeline.Rd` L64-67 documents `formula`, and `man/test_limma_customized.Rd` L48-56 documents `block_effect`/`block_var`. Terminology (batch, block, condition) is clarified, so G1.3 is met but the criterion requires both; the ✗ verdict stands.

- [Vignette: batch as covariate](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L159-L162)
- [Vignette: design formula](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L212-L217)
- [DESCRIPTION: Imports list limma but cites no reference](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L23-L34)

## 2. TEC-UNB-BIOLOGY: technical effects are model terms, biology protected

`test_limma_customized()` (Step2_DE_limma.R L138-163) takes `design_formula`, releveles `condition` to the reference level (L157), builds the design with `.tl_make_design()` (L162) and fits with `.tl_fit_limma()` (L163), which calls `limma::duplicateCorrelation(raw, design, block = cd[[block_var]])` and `limma::lmFit(..., block, correlation)` when `block_effect = TRUE` (test_limma_helpers.R L79-95). The wrapper forwards `formula`, `block_effect` and `block_var` (Step6_Wrapper_Workflow.R L305-311). Condition is estimated as its own design term while batch is adjusted for, and no code path removes batch from the intensity matrix, so the criterion's model-term alternative applies and the ✓ verdict stands.

- [test_limma_customized: design_formula, relevel, fit call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L163)
- [.tl_fit_limma: duplicateCorrelation blocking](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L95)
- [run_proteomics_pipeline: forwards block_effect/block_var](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L303-L311)

## 3. TEC-PRV-RAW: no corrected matrix exists, so nothing is kept alongside

My own grep for `ComBat`, `RemoveBatchEffect`, `sva`, `batchcorrect`, `drift`, `run-order`, `run order` and `acquisition order` across R/, vignettes/, README.md and man/ found no hits, confirming the report's search. `run_proteomics_pipeline()` returns `se_raw`, `se_filt`, `removed`, `se_imp`, `effects` (Step6_Wrapper_Workflow.R L364-370) — no corrected matrix — and the only before/after tables written are for imputation QC (Vignette.Rmd L300-304). With no corrected values produced, the "not claimed" verdict is the correct treatment of TEC-PRV-RAW.

- [run_proteomics_pipeline: return value](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L370)
- [Vignette: before/after tables are imputation QC](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L300-L304)

## 4. TEC-STD-TEST: tests check structure and errors, not effect recovery

In test-block_var.R the five tests assert only `expect_s4_class` / p-value-column presence / `expect_error` (e.g. L48-71); the injected condition effect `X[, 5:8] <- X[, 5:8] + 3` (L15-16) is never checked for recovery, and no test injects a known batch/technical effect. In test-test_limma_customized.R the batch-in-design run asserts structure and column naming only (L56-84); the third test there checks an LDV imputation-FDR property, not the batch/block handling. I also grepped the whole tests/ directory for `expect_equal`/`logFC`/`recover`/`known`: the exact-value assertions concern mzTab reading and imputation helpers, not effect recovery for technical effects. G5.4/G5.6 are unmet for this part and the ✗ verdict stands.

- [test-block_var.R: structure-only assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L48-L71)
- [test-block_var.R: condition effect injected, not verified](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L15-L16)
- [test-test_limma_customized.R: batch design, structure assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L56-L84)

## 5. Feature "technical effects handled as a model term": exists and does what the label says

At the pinned commit `test_limma_customized()` accepts `design_formula` (e.g. `~ 0 + condition + batch`) and `block_effect`/`block_var` (Step2_DE_limma.R L138-143), and `run_proteomics_pipeline()` exposes `formula` (man/run_proteomics_pipeline.Rd L64-67, wrapper forwarding at Step6_Wrapper_Workflow.R L305-311). The cited evidence range R/Step2_DE_limma.R#L138-L163 shows exactly this, and the cited vignette range L212-217 documents the batch + interaction design. This matches the part-list row "technical effects handled as a model term" (technical factor as covariate or blocking term in the model used for inference), so the found feature is confirmed and not a duplicate of any other row.

- [test_limma_customized signature and design/fit](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L163)
- [Vignette: documented batch design](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L212-L217)

# Not run

- The tool and its dependencies were never installed or executed (ground rule); the behaviour of the external `limma::duplicateCorrelation()` was assessed from its call site and documentation only, not by running it.