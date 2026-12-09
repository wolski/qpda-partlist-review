---
title: "deprot — Filtering: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "Every filter the report lists is documented with its rule in man pages and the overview vignette, the cited ranges match the code, and none of them implements a published method needing its own primary reference. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "detect.outliers's optional group.column lets group labels enter the documented sample-removal route and the consequence for the test is not documented anywhere. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "Removed proteins and samples are dropped with no stored rule, only a transient console message, and the DEprot class has no provenance slot. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "Known-result tests exist for several filters and samples.filter has edge-case tests, but no filter is tested against an all-missing matrix and proteins.filter has no edge-case tests; a minor sub-claim about load.counts2 is imprecise but does not change the verdict. See 4."
  feature_checks:
    - label: filter by q-value or score
      outcome: "confirmed"
      reason: ".filter.long.report applies q.value/pg.q.value cutoffs to long reports and is called by the import readers at the pinned commit; the man page documents the parameters. See 5."
    - label: filter by detection count across all samples
      outcome: "confirmed"
      reason: "remove.undetected.proteins removes proteins detected (non-NA) in fewer than min.n.samples via rowSums(!is.na(mat)) and is documented in its man page. See 6."
    - label: sample removal by quality-metric outlier flagging
      outcome: "confirmed"
      reason: "detect.outliers flags samples on robust-Z-scored median correlation, Mahalanobis distance and missing rate, the flagged vector feeds samples.filter; the label is neutral and not covered by an existing row of the part. See 7."
  not_run:
    - "Whether the shipped R data object unimputed.counts actually contains all-NA rows could not be verified without loading the package, so the strength of the load.counts2 all-NA test (test-load.counts2.R L110-L113) could not be fully assessed."
    - "Nothing of the package was installed or executed; all statements come from read-only inspection of the clone."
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

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (`git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 <url> <sha> && git -C src/DEprot checkout -q --detach FETCH_HEAD`; `git -C src/DEprot rev-parse HEAD` -> aadef39325590ac0bb627adf658de331054ec857).
- Session read: the reviewer read the qpda-review skill and its references, then ran read-only `git`/`ls`/`grep`/`nl -ba`/`sed -n`/`head`/`wc` over the DEprot clone (R/ source, man pages, vignettes, tests/testthat, NAMESPACE, README), and finally wrote report.md and validated its YAML. No tool, package or dependency was installed or executed; no R process was started. The last command `git -C src/DEprot status --porcelain` returned exit 0 (clone unmodified).
- Prompt check: passed, quoted from input/prompt_check.txt — "passed: the session's first user message equals the rendered prompt".

# Headline

All four verdicts in the checked report are supported by the evidence at the pinned commit and the session shows the reviewer opened the cited ranges; no verdict is disputed. All two found features and the one proposed new feature exist at the pinned commit and do what their labels say; there are no false feature claims. One minor sub-claim in the FLT-STD-TEST section (that the all-NA-row removal in load.counts2 is untested) is imprecise, but it does not affect that verdict.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | Every filter listed is documented with its rule; cited ranges match; no listed filter implements a published method needing its own primary reference. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | group.column lets group labels into the documented sample-removal route; the consequence for the test is not documented. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | Removed proteins/samples are dropped with no stored rule; no provenance slot in the class. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Known-result tests exist, but no all-missing-matrix filter test and proteins.filter has no edge-case tests. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | .filter.long.report with q.value/pg.q.value exists and is called by the import readers; documented in the man page. See 5. |
| filter by detection count across all samples | confirmed | remove.undetected.proteins counts non-NA per row and removes proteins below min.n.samples; documented. See 6. |
| sample removal by quality-metric outlier flagging | confirmed | detect.outliers flags on robust-Z correlation, Mahalanobis distance and missing rate; feeds samples.filter; neutral label, no existing row. See 7. |

# Details

## 1. FLT-STD-DOC: filters documented with their rule

I re-opened each cited range at the pinned commit. `proteins.filter` man page L9-L21 documents the protein-ID vector and `mode` keep/remove; the vignette "Filter proteins" (L2457-L2463) states the rule and the caveat that filtering before normalisation/batch correction/imputation is discouraged. `remove.undetected.proteins` man page L13-L25 documents "detected in at least n samples" with `min.n.samples`/`which.data`. `samples.filter` man page L19-L28 documents the remove/keep rule; the vignette "Filter samples" (L2505-L2515) states that the whole pipeline is re-derived. `import.external` man page L55-L59 documents `q.value` and `pg.q.value`. `reapply.thresholds` has a man page and the vignette section "Re-apply thresholds" (L2519-L2534). None of these implements a published method: they are rules over counts or metadata, and the methods `samples.filter` replays (MBQN, ComBat/HarmonizR, missForest) carry their own documentation/references in their own steps. The report's list of exported filter functions is complete (`proteins.filter`, `reapply.thresholds`, `remove.undetected.proteins`, `samples.filter` in NAMESPACE, plus the `import.external` q-value cutoffs). I note one nuance: `detect.outliers` (handled by the report under FLT-UNB-LABELS and as a new feature, not in this list) uses the Mahalanobis distance, a classical published statistic, without a primary reference; because the report treats the outlier-flagging combination as a simple rule over standard primitives and because `detect.outliers` is not among the filters assessed under FLT-STD-DOC, this does not overturn the ✓.

- [proteins.filter.Rd](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/proteins.filter.Rd#L9-L21)
- [vignette Filter proteins](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2457-L2463)
- [remove.undetected.proteins.Rd](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/remove.undetected.proteins.Rd#L13-L25)
- [samples.filter.Rd](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/samples.filter.Rd#L19-L28)
- [import.external.Rd q-value parameters](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L55-L59)

## 2. FLT-UNB-LABELS: group labels in the sample-removal route

The protein-level filters are label-free: `remove.undetected.proteins` uses `rowSums(!is.na(mat))` (L85) with no metadata reference, and `proteins.filter` acts on a user-supplied ID vector. But `detect.outliers` has an optional `group.column` (signature L70) and, when provided, computes the median correlation only against the other samples of the same group (L190-L194: `partners = samples[groups == groups[...] & samples != s]`). Its man page states "the vector of flagged samples can be passed directly to samples.filter" (L8) and the vignette's own example passes `group.column = "condition"` (L1120) and then feeds `outliers@outliers` to `samples.filter(mode = "remove")` (L1155-L1158). I searched the vignette and the `detect.outliers`/`samples.filter` man pages for any statement of the consequence of group-informed flags for the subsequent differential test and found none. The ✗ verdict is therefore supported.

- [remove.undetected.proteins.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93)
- [detect.outliers.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L3-L13)
- [vignette detect.outliers example](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1108-L1161)

## 3. FLT-PRV-RECORD: no record of what was removed and why

The `DEprot` class slots (L6-L45) are metadata, protein.info, the four counts tables, log/normalization/randomization/imputation flags and methods, and the four boxplots; the `DEprot.analyses` class (L72-L76) adds analyses.result.list, contrasts and differential.analyses.params. There is no filtering-provenance slot. `proteins.filter` subsets protein.info, the four counts tables and the analyses result list and returns the object without recording the removed IDs (L52-L70). `remove.undetected.proteins` prints the list of proteins to remove via `message` (L89) and then calls `proteins.filter` (L90), without attaching the message to the object. `samples.filter` prints how many samples are retained/removed (L229-L231) and rebuilds a fresh object from the retained samples; the removed samples are not stored. The ✗ verdict is supported.

- [classes.and.methods.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L6-L23)
- [proteins.filter.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L52-L70)
- [remove.undetected.proteins.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93)
- [samples.filter.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L229-L231)

## 4. FLT-STD-TEST: partial test coverage of the filters

The report's claims about what is covered check out: `remove.undetected.proteins` is tested against a known result (one protein set to NA in all but one sample is removed at `min.n.samples = 3`; at `min.n.samples = 1` the retained count is asserted equal to the count of proteins detected at least once) in test-plots-arguments.R L514-L539; the `import.external` q-value filter is tested against a hand-built report (test-import.readers.R L183-L211); `proteins.filter` is tested for annotation/counts alignment (test-protein.info.R L282-L304); `samples.filter` is tested for remove/keep complementarity and edge cases of empty/missing sample vectors and refusal to remove all samples (test-samples.filter.R L33-L64). What is not covered is also accurate: no filter is fed an all-NA matrix or an empty counts table (the closest is the near-all-NA protein in test-plots-arguments.R L520), and `proteins.filter` has no edge-case tests at all — its dedicated test is a single `expect_no_error` (test-data.manipulation.R L1-L3). One sub-claim is imprecise: the report says the all-NA-row removal in `load.counts2` is "itself untested", but test-load.counts2.R L110-L113 does exercise it, asserting that the annotation follows the proteins retained after rows containing only NAs are discarded. That test is weak (it does not assert which specific rows were dropped) and concerns an import function rather than one of the part's filters, so it does not overturn the ✗ verdict.

- [test-plots-arguments.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-plots-arguments.R#L514-L539)
- [test-import.readers.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.readers.R#L183-L211)
- [test-protein.info.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-protein.info.R#L282-L304)
- [test-samples.filter.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-samples.filter.R#L33-L64)
- [test-data.manipulation.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-data.manipulation.R#L1-L3)
- [test-load.counts2.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-load.counts2.R#L110-L113)

## 5. filter by q-value or score

`.filter.long.report` exists at the pinned commit (R/import.external.R L298-L341) and applies `q.value` to the precursor q-value column and `pg.q.value` to the protein-group q-value column (L311-L319), also removing contaminants. It is called from the long-report readers `.read.diann` (L377) and another reader (L519). The man page `import.external.Rd` L55-L59 documents both parameters. The feature label "filter by q-value or score" is satisfied by the q-value filtering (an OR in the label). Confirmed.

- [import.external.R .filter.long.report](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L298-L341)
- [import.external.Rd q-value parameters](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L55-L59)

## 6. filter by detection count across all samples

`remove.undetected.proteins` computes `n.present.values = rowSums(!is.na(mat))` (L85) and, when any protein is detected in fewer than `min.n.samples` samples, removes it via `proteins.filter` (L90); otherwise returns the object unchanged (L92). The evidence range L84-L93 shows the counting and removal logic, and the man page L13-L25 documents the rule. The label "across all samples" is accurate: the count is over all columns of the chosen counts table, with no group split. Confirmed.

- [remove.undetected.proteins.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93)
- [remove.undetected.proteins.Rd](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/remove.undetected.proteins.Rd#L13-L25)

## 7. sample removal by quality-metric outlier flagging (new feature)

`detect.outliers` (signature L66-L83) computes three per-sample metrics: median correlation (with robust Z-score, L188-L209), a PC-space Mahalanobis distance (L216-L251) and the missing rate (L258-L311), then combines the flags with `min.flags` (L316-L336) and returns a `DEprot.outliers` object whose `outliers` slot holds the flagged sample IDs (L358). The vignette shows the flagged vector being passed to `samples.filter(mode = "remove")` (L1155-L1158). The feature is a genuine new row: the part's existing rows are "filter by q-value or score", "filter by number of peptides per protein", "filter by detection count across all samples" and "filter by detection count per group", none of which covers sample removal by quality-metric outlier flagging. The label is neutral. Confirmed.

- [detect.outliers.R](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L66-L83)
- [vignette detect.outliers and samples.filter](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1108-L1161)

# Not run

- Whether the shipped R data object `unimputed.counts` actually contains all-NA rows could not be verified without loading the package, so the strength of the load.counts2 all-NA test (test-load.counts2.R L110-L113) could not be fully assessed.
- Nothing of the package was installed or executed, including its test suite; all statements about the tests come from reading the test files.
