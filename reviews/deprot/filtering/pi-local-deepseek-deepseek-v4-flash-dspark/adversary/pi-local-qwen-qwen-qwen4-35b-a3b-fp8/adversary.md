---
title: "DEprot — Filtering: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "Every cited range shows the claimed documentation and the package cites a primary reference. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "The value/feature filters are label-free at the cited lines and the group-aware outlier path is documented. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "No slot or code records removed values/features/samples with their rule; export.external even documents that removed proteins are dropped. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "The 'only smoke-tested' claim is refuted by test-plots-arguments.R (never opened despite the reviewer's own grep listing it), but the all-missing/all-removed edge cases remain unasserted, so the ✗ verdict still holds. See 4."
  feature_checks:
    - label: filter by q-value or score
      outcome: "confirmed"
      reason: "The q-value cut-offs are implemented in .filter.long.report and documented in the roxygen block. See 5."
    - label: filter by detection count across all samples
      outcome: "confirmed"
      reason: "remove.undetected.proteins implements the rule over all samples and the man page documents it. See 6."
    - label: contaminant and decoy removal
      outcome: "confirmed"
      reason: "The remove.contaminants pattern filter exists, is documented, and no existing filtering row covers it. See 7."
    - label: sample filtering by identifier list
      outcome: "confirmed"
      reason: "samples.filter exists with the claimed signature and the vignette documents it; not covered by an existing row. See 8."
    - label: automatic sample-outlier detection
      outcome: "confirmed"
      reason: "detect.outliers exists with the claimed signature and the vignette documents it and its caveats; not covered by an existing row. See 9."
    - label: filtering by an explicit list of features
      outcome: "confirmed"
      reason: "proteins.filter exists and does what the label says; the cited range shows the roxygen header, the body is at L34-L49. See 10."
  not_run:
    - "The tool and its tests were not installed or executed (prohibited by the skill); all checks are source-traced from the pinned clone."
    - "The completeness of imputed counts (relevant to the report's defect on which.data='imputed') was not verified by running imputation; the report's defect is out of scope for the verdict checks."
    - "The DEprot web-manual (pkgdown docs/) and online vignettes were not consulted; only repository files at the pinned commit were read."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: filtering
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: DEprot at `aadef39325590ac0bb627adf658de331054ec857` (`git rev-parse HEAD` confirmed)
- Session read: the session (185 messages) shows only read-only inspection of the clone — `git clone/fetch`, `ls`, `nl -ba`, `grep`, `rg` over `src/DEprot` (R sources, man pages, DESCRIPTION, vignettes, tests), plus reads of the qpda-review skill files and a `write`/`edit` of `report.md`. Nothing of the tool was installed or executed; no instructions-in-repo issues were found.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed, and all six feature claims (two found, four proposed new) are confirmed with no false claims. One verdict needs a significant correction: the report's claim that the detection-count filter is "only smoke-tested" is refuted by correctness tests in `test-plots-arguments.R` that the reviewer's own grep surfaced but was never opened; the ✗ verdict survives only on the narrower, true point that all-missing/all-removed edge cases are not asserted. The review session ran nothing but read-only inspection, and the prompt check passed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | All cited ranges show the claimed documentation; a primary reference is cited in DESCRIPTION. See 1. |
| FLT-UNB-LABELS | ✓ | confirmed | Core filters are label-free at the cited lines; the group-aware outlier path is documented. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | No filter provenance is recorded anywhere; removed items are not recoverable. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Verdict holds, but the "only smoke-tested" reason is refuted by test-plots-arguments.R (never opened). See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | Implemented in .filter.long.report, documented in roxygen. See 5. |
| filter by detection count across all samples | confirmed | remove.undetected.proteins implements and documents the rule. See 6. |
| contaminant and decoy removal (new) | confirmed | Implemented and documented; no existing row covers it. See 7. |
| sample filtering by identifier list (new) | confirmed | samples.filter exists and is documented; no existing row covers it. See 8. |
| automatic sample-outlier detection (new) | confirmed | detect.outliers exists and is documented; no existing row covers it. See 9. |
| filtering by an explicit list of features (new) | confirmed | proteins.filter exists and works as labelled; evidence range shows the roxygen header. See 10. |

# Details

## 1. FLT-STD-DOC: documentation of filter rules and primary reference

Every cited range was opened at the pinned commit. `man/remove.undetected.proteins.Rd` L16-L24 documents `min.n.samples` ("the minimum number of sample in which a protein must be detected to be kept") and `which.data`; the roxygen block at `R/remove.undetected.proteins.R` L3-L7 matches. `R/import.external.R` L27-L33 documents `q.value`, `pg.q.value` (with `NULL` to skip) and `remove.contaminants`; `man/import.external.Rd` L55-L64 matches. `DESCRIPTION` L7-L11 carries the primary reference ("The methods are described in Eickhoff et al. (2026) <doi:10.1093/nargab/lqag015>", line 11). The vignette ranges L2826 (import-time contaminant/decoy drop and q-value cutoffs), L2457-L2463 (Filter proteins) and L2505-L2515 (Filter samples) all show what the report says. The criterion is met; confirmed.

- [remove.undetected.proteins.Rd L16-L24](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/remove.undetected.proteins.Rd#L16-L24)
- [import.external.R L27-L33](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L27-L33)
- [DESCRIPTION L7-L11](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/DESCRIPTION#L7-L11)

## 2. FLT-UNB-LABELS: label-free core filters, documented group-aware path

`R/remove.undetected.proteins.R` L84-L93 computes `rowSums(!is.na(mat))` over the whole matrix and compares it with `min.n.samples`; no group column is read anywhere in the function. `.filter.long.report` (`R/import.external.R` L311-L318) filters only on q-value columns. `proteins.filter` and `samples.filter` select by identifiers. The one group-aware element, `detect.outliers` with `group.column`, documents that robust Z-scores are "always computed across all the samples, also when `group.column` is provided" (`R/detect.outliers.R` L37-L39), and the vignette (L1108-L1161) describes the thresholds, `min.flags` and the small-design caveat. The criterion is met; confirmed.

- [remove.undetected.proteins.R L84-L93](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93)
- [detect.outliers.R L28-L39](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L28-L39)
- [overview vignette L1108-L1161](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1108-L1161)

## 3. FLT-PRV-RECORD: no record of removed items

The `DEprot` class slots (`R/classes.and.methods.R` L27-L45) record metadata, counts, log base, normalization/randomization/imputation flags and methods, and boxplots — no filter history or removed-item record. `remove.undetected.proteins` (L87-L93) only prints a message and delegates to `proteins.filter`; `.filter.long.report` (`R/import.external.R` L330-L338) only messages the number of rows removed; `samples.filter` (`R/samples.filter.R` L229-L231) only messages the retained/removed counts. An independent grep for provenance-like recording found nothing: `harmonize.batches.R` messages removed proteins (batch correction, outside this part) and `export.external.R` L38-L40 explicitly documents that proteins removed at a later step "are therefore dropped" from exports. The ✗ verdict is supported; confirmed.

- [classes.and.methods.R L27-L45](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)
- [samples.filter.R L229-L231](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L229-L231)
- [export.external.R L34-L44](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L34-L44)

## 4. FLT-STD-TEST: verdict holds, but the stated basis is half wrong

The cited tests check out: `test-import.readers.R` L183-L211 asserts 2-vs-3 surviving proteins for the q-value filter; `test-import.internals.extra.R` L216-L243 covers an empty wide table and a table left empty by the filters; `test-samples.filter.R` L33-L72 covers empty/`NULL` samples, refusing remove-all and warning on a single kept sample; `test-data.manipulation.R` L60-L89 is indeed smoke-level (`expect_no_error` at `min.n.samples = 1`, plus error paths); `test-load.counts2.R` L110-L113 mentions all-NA row removal only via `expect_lte`.

However, the report's central claim — "the detection-count filter is only smoke-tested" and "no test asserts a known number of removed proteins" — is refuted by `test-plots-arguments.R` L514-L539, which the reviewer's own `grep -rln` output listed among the files exercising `remove.undetected.proteins` but which was never opened. There, a protein quantified in a single sample is asserted to be removed at `min.n.samples = 3` (`expect_false(... %in% rownames(...))`, `expect_true(nrow < nrow)`), and at `min.n.samples = 1` the exact retained count is asserted against an independently computed `sum(rowSums(!is.na(...)) >= 1)`. `test-protein.info.R` L300-L304 adds an alignment assertion.

What survives is the narrower true point: no test asserts behaviour when every protein (or all rows) would be removed by the detection-count filter, and the all-missing-row handling at load time is only weakly asserted. Since the criterion requires both known results and edge cases (empty input, all-missing rows), and the all-missing/all-removed edge cases remain unasserted, the ✗ verdict is still supported by the evidence — but the report's reasoning materially overstates the coverage gap. Confirmed, with this correction.

- [test-plots-arguments.R L512-L553](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-plots-arguments.R#L512-L553)
- [test-import.readers.R L183-L211](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.readers.R#L183-L211)
- [test-samples.filter.R L33-L72](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-samples.filter.R#L33-L72)

## 5. Feature "filter by q-value or score": found

`.filter.long.report` (`R/import.external.R` L311-L318) filters long reports on the precursor and protein-group q-value columns (`qv <= q.value`, `qv <= pg.q.value`), with `NULL` to skip; the roxygen block L27-L30 documents exactly this. The feature exists and does what the label says; confirmed.

- [import.external.R L311-L318](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L311-L318)

## 6. Feature "filter by detection count across all samples": found

`remove.undetected.proteins` (`R/remove.undetected.proteins.R` L84-L93) counts detections over all samples of the selected count table (`rowSums(!is.na(mat))`) and removes proteins below `min.n.samples`; the man page L16-L24 documents the rule. `test-plots-arguments.R` L531-L539 confirms the behaviour with an exact-count assertion. Confirmed.

- [remove.undetected.proteins.R L84-L93](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93)
- [remove.undetected.proteins.Rd L16-L24](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/remove.undetected.proteins.Rd#L16-L24)

## 7. New feature "contaminant and decoy removal"

`R/import.external.R` L321-L328 implements the drop: a tool-aware default pattern `(^|;)(CON__|REV__|rev_|contam_|Cont_)|DECOY` (or a user `contaminant.pattern`) is applied to the identifier column when `remove.contaminants = TRUE`; documented in the roxygen block L31-L33 and the man page L61-L64. Tests assert the drop (`test-import.external.R` L33-L34: no `CON__` rows survive; L98-L107: MaxQuant contaminants dropped, 2 proteins kept). The label is neutral and none of the four existing filtering rows (q-value/score, peptides per protein, detection across all samples, detection per group) covers contaminant/decoy removal. Confirmed.

- [import.external.R L321-L328](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L321-L328)

## 8. New feature "sample filtering by identifier list"

`samples.filter` exists in `R/samples.filter.R` with the claimed signature (`DEprot.object`, `samples`, `mode = "remove"/"keep"`); the cited evidence range L1-L27 is the roxygen block describing exactly this behaviour (remove/keep by sample identifiers, full re-derivation of processing steps), and the vignette L2505-L2515 documents it with an example. Edge cases are tested (`test-samples.filter.R` L33-L72). The label is neutral and no existing row covers identifier-list sample filtering. Confirmed.

- [samples.filter.R L1-L27](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L1-L27)
- [overview vignette L2505-L2515](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2505-L2515)

## 9. New feature "automatic sample-outlier detection"

`detect.outliers` exists in `R/detect.outliers.R` with the claimed parameters (`DEprot.object`, `which.data`, `group.column`, `min.flags`, ...); the cited evidence range L1-L8 is the roxygen title/description (three per-sample metrics, flag when at least `min.flags` are triggered). The vignette L1108-L1161 documents the metrics, thresholds, `min.flags` rationale and the small-design caveat. The label is neutral and no existing row covers automatic outlier detection. Confirmed.

- [detect.outliers.R L1-L8](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L1-L8)
- [overview vignette L1108-L1161](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1108-L1161)

## 10. New feature "filtering by an explicit list of features"

`proteins.filter` exists in `R/proteins.filter.R` with the claimed signature (`DEprot.object`, `proteins`, `mode = "keep"/"remove"`); the cited evidence range L1-L7 shows the roxygen title/description/params of that function rather than the code body (the body is at L34-L49, and the mode check at L46-L49), but the range does identify the function and its keep/remove behaviour, and the vignette L2457-L2498 documents filtering by an explicit protein-ID vector with examples. The label is neutral and no existing row covers explicit-list feature filtering. Confirmed.

- [proteins.filter.R L1-L7](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L1-L7)
- [proteins.filter.R L34-L49](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L34-L49)
- [overview vignette L2457-L2498](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2457-L2498)

# Not run

- The tool and its tests were not installed or executed (prohibited by the skill); all checks are source-traced from the pinned clone at `aadef39325590ac0bb627adf658de331054ec857`.
- The completeness of imputed counts — relevant to the report's defect that `which.data = "imputed"` makes the detection-count filter a no-op — was not verified by running imputation; defect verification is out of scope for the verdict/feature checks, and the cited lines (`remove.undetected.proteins.R` L58-L66, `impute.counts.R` L839-L842) exist as described.
- The DEprot web-manual (pkgdown `docs/`) and the online overview/time-course vignettes were not consulted; only repository files at the pinned commit were read.