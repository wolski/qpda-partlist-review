---
title: "deprot — Normalisation: adversary review"
author: "qpda adversary review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "The man page and vignette cite the MBQN primary reference and clarify RI/NRI terminology, and no statement of the method's assumptions is present in the normalisation docs. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "normalize.counts passes only the raw counts matrix to MBQN::mbqnNRI; no group or condition label is read or passed. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "normalize.counts writes @norm.counts and never assigns @raw.counts, and a test asserts the raw table is unchanged. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "The normalisation tests check structure, provenance and error paths but never compare normalised values against a known result; no stored reference data exist. See 4."
  feature_checks:
    - label: quantile normalisation
      outcome: "confirmed"
      reason: "normalize.counts calls MBQN::mbqnNRI and the vignette documents it as Modified Balanced Quantile Normalization. See 5."
  not_run:
    - "The internal implementations and correctness of the external MBQN and HarmonizR packages were not reviewed, only DEprot's use of them."
    - "No code of the tool was executed (per ground rules); test expectations were read, not run, so pass/fail state is unverified."
    - "The report's 'not found' and 'unclear' feature rows were not checked; only the 'found' row (quantile normalisation) and new features (none) fall within feature-check scope."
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

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (verified `git rev-parse HEAD` = aadef39325590ac0bb627adf658de331054ec857).
- Session read: the reviewer read the qpda-review skill, `references/partlist.yaml`, `references/report-template.md`, and the G1.0/G1.3/G5.4/G5.5 standards; cloned the repo; read `R/normalize.counts.R`, `man/normalize.counts.Rd`, `tests/testthat/test-normalizations.R` via `read`, and `R/harmonize.batches.R`, `R/generate.mm.R`, `vignettes/articles/DEprot.overview.vignette.Rmd`, `vignettes/DEprot.Rmd`, `README.md` via `nl -ba`/`sed -n`/`grep -n`; ran keyword searches (`normaliz`, `median cent`/`mean cent`/`centering`/`variance.stabil`/`vsn`/`quantile`, `mbqn`/`MBQN`) and `pi --version`. It then wrote `report.md` and validated its YAML. No tool code was installed or executed; nothing in the cloned repo was modified (`git status` clean).
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"; confirmed verbatim against session message 4 and the report's `# Prompt` block.

# Headline

All four verdicts in the reviewed report are confirmed against the code at the pinned commit: NRM-STD-DOC ✗, NRM-UNB-LABELS ✓, NRM-PRV-RAW ✓, NRM-STD-TEST ✗. The one "found" feature (quantile normalisation) is confirmed; there are no false feature claims and no new features. Every cited evidence link was opened by the reviewer, and the session shows no install or execution of the tool.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | Primary reference and RI/NRI terminology documented; no statement of the method's assumptions. See 1. |
| NRM-UNB-LABELS | ✓ | confirmed | Only the raw counts matrix reaches MBQN; no group labels. See 2. |
| NRM-PRV-RAW | ✓ | confirmed | Raw counts preserved next to normalised counts, asserted by a test. See 3. |
| NRM-STD-TEST | ✗ | confirmed | Tests cover structure/provenance/errors, not correctness against a known result. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| quantile normalisation | confirmed | `normalize.counts` calls `MBQN::mbqnNRI`; documented as Modified Balanced Quantile Normalization. See 5. |

# Details

## 1. NRM-STD-DOC: primary reference yes, assumptions no — confirmed

The report's evidence is accurate. `man/normalize.counts.Rd` L26–28 describes the function as "tail-robust quantile normalization of the counts using the [MBQN package]" with the DOI link 10.1002/pmic.202000068; `R/normalize.counts.R` L3 carries the same one-line roxygen description; the vignette (L288) names the method "Modified Balanced Quantile Normalization (MBQN)" by Brombacher et al. (Proteomics, 2020) and explains the RI/NRI balancing mechanism.

To test the ✗ half I searched the whole package for assumption statements about the method: no `assum`/`assumption` text appears in `man/normalize.counts.Rd`, the vignette's Data normalization section, or `R/normalize.counts.R`. The only nearby statement is `R/generate.mm.R` L416–427, which generates the methods-report prose ("rank-invariant and nearly rank-invariant features are centred before the normalization"); that is runtime report prose describing the mechanism, not a statement of the method's assumptions about the data. The criterion is conjunctive (primary reference and assumptions), so ✗ is supported.

- [man/normalize.counts.Rd (description with MBQN link)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/normalize.counts.Rd#L26-L28)
- [vignette: Data normalization section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L278-L296)
- [R/generate.mm.R (generated report prose, no assumptions)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/generate.mm.R#L416-L427)

## 2. NRM-UNB-LABELS: no group labels in the normalisation — confirmed

`normalize.counts` (L29–33) takes only `DEprot.object`, `balancing.function`, `NRI.RI.ratio.threshold` and `overwrite.normalization`. The body calls `MBQN::mbqnNRI(as.matrix(DEprot.object@raw.counts), FUN = ..., low_thr = ..., verbose = ...)` at L60–63; no metadata, condition, group or contrast column is read. `harmonize.batches` (L53–60) reads a single `batch.column` from metadata, which is a technical (batch) annotation, and is documented in the vignette (L318–327) as batch-effect correction. The differential analyses live in separate `run.diff.analyses*` functions. The ✓ verdict holds.

- [R/normalize.counts.R (signature and mbqnNRI call)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L60-L73)
- [R/harmonize.batches.R (signature: batch.column, algorithm)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L53-L60)

## 3. NRM-PRV-RAW: raw counts kept alongside normalised ones — confirmed

`normalize.counts` writes `@norm.counts` (L66), sets `@normalized = TRUE` (L67) and records package/method/balancing/threshold in `@normalization.method` (L68–73); it never assigns `@raw.counts`. `tests/testthat/test-normalizations.R` L15–16 asserts `expect_equal(norm@raw.counts, tb.dpo.raw@raw.counts)` ("the raw counts must be left untouched"). The overwrite guards (L47–55) error on an already-normalized object unless `overwrite.normalization = TRUE` and require raw counts. The supporting `export.external` claim (assays `raw`, `normalized`, `randomized`, `imputed`, L35–40) is also accurate.

One nuance, not a refutation: `harmonize.batches` can drop uncorrectable proteins/samples from `@raw.counts` too (L159–171, L218–221). The report treats `harmonize.batches` as technical-effect correction rather than normalisation, and for the retained items raw values are still kept alongside normalised ones, so the criterion remains met. The ✓ verdict is confirmed.

- [R/normalize.counts.R (norm.counts written, raw.counts untouched, method recorded)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L60-L73)
- [tests/testthat/test-normalizations.R (dimensions + raw untouched assertions)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L7-L17)

## 4. NRM-STD-TEST: no correctness tests against known results — confirmed

`tests/testthat/test-normalizations.R` is the only test file calling `normalize.counts`/`mbqnNRI`. Its assertions (L7–77) cover class and dimensions, row/column names, raw unchanged, the recorded method ("MBQN", "median"), that changing/removing `balancing.function` changes the result and is recorded, that the NRI/RI threshold is stored, that the boxplot is produced, and error paths (wrong class, already normalized, missing raw counts). The only value comparison is L37 `expect_false(isTRUE(all.equal(mean.balanced@norm.counts, unbalanced@norm.counts)))`, which checks that two settings differ, not that either is correct. A search found no stored reference data (no `.rds`/`.RData`/`.csv`/`.tsv` fixtures), so no correctness test against a known output exists. The harmonize.batches tests (L83–152) likewise check structure and recorded parameters, not correctness. The ✗ verdict is supported.

- [tests/testthat/test-normalizations.R (normalize.counts tests, L7–L77)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-normalizations.R#L7-L77)

## 5. quantile normalisation: found — confirmed

`normalize.counts` L60–63 calls `MBQN::mbqnNRI` (Modified Balanced Quantile Normalization), and L66 stores the result in `@norm.counts`. The vignette (L288) documents it as "Modified Balanced Quantile Normalization (MBQN)" and L290–296 shows the `normalize.counts` call. The implementation exists at the pinned commit, the cited lines show it, the documentation link describes it, and it does what the label "quantile normalisation" says.

- [R/normalize.counts.R (mbqnNRI call)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L60-L73)
- [vignette: MBQN documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L288-L296)

# Not run

- The internal implementations and correctness of the external MBQN and HarmonizR packages were not reviewed, only DEprot's use of them.
- No code of the tool was executed (per ground rules); test expectations were read, not run, so the tests' actual pass/fail state is unverified.
- The report's "not found" (median/mean centring, variance-stabilising, robust scaling) and "unclear" (choice among several normalisation methods) feature rows were not checked; per the skill only the "found" row and new features (none) fall within feature-check scope.
