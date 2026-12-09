---
title: "deprot — Summarisation: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "No primary reference for MaxLFQ anywhere in the repository; only the `iq` package is named. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "Both roll-up paths take only protein, sample and quantity columns; no group argument exists. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "The roll-up returns a bare protein x sample matrix and the DEprot class has no precursor-link slot. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "MaxLFQ is dimension-tested only and skipped without `iq`; no fixture has a single precursor. See 4."
  feature_checks:
    - label: sum or top-N
      outcome: "confirmed"
      reason: "`summarization = \"sum\"` aggregates with sum; `top-N` is absent but the row's `sum` arm is satisfied. See 5."
    - label: MaxLFQ
      outcome: "confirmed"
      reason: "`.maxlfq.rollup` implements the roll-up via `iq` and the man page and vignette document it. See 6."
    - label: median summarisation
      outcome: "confirmed"
      reason: "The median branch exists, is documented, and no existing part row covers simple median summarisation (median polish is a different method). See 7."
  not_run:
    - "The tool was not installed or executed (skill rule); runtime behaviour of `iq::fast_MaxLFQ` and the roll-up was assessed from source only."
    - "The pkgdown-rendered `docs/` site was only grepped for MaxLFQ citations, not read page by page; the reviewer excluded it from its own review as well."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: summarisation
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857.
- Session read: the session shows the reviewer cloned the repository, then read `README.md`, `DESCRIPTION`, `NAMESPACE`, `citation.cff`, `R/protein.summary.R`, `R/import.external.R` (L1–220, L340–620), `R/internal_functions.import.R` (L150–295, L280–420, L399–520, L520–600), `R/classes.and.methods.R` (L27–55), `man/import.external.Rd` (full), `man/protein.summary.Rd` (L1–20), `vignettes/articles/DEprot.overview.vignette.Rmd` (L1358–1375, L2840–2935), `tests/testthat/test-import.external.R` (full), `test-import.readers.R` (L140–245), `test-import.internals.R` (L70–140, L140–175, L200–225), `test-import.internals.extra.R` (L230–270), `helper-DEprot.R` (L107–190), plus repository-wide greps for MaxLFQ/Cox/median-polish/top-N/peptide-level and summarisation mentions. Nothing of the tool was installed or executed.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from input/prompt_check.txt).

# Headline

All four verdicts in the report are confirmed against the code at the pinned commit: the two ✗-verdict gaps (no MaxLFQ primary reference; no precursor-link retention) and the ✗ on MaxLFQ test coverage all hold, and the ✓ on group-label independence holds. All three checked feature claims are confirmed with no false claims; the proposed new feature "median summarisation" is distinct from every existing part row. No instructions or suspicious text were found in the repository, and the session shows no execution of the tool.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | ✗ | confirmed | No primary reference for MaxLFQ anywhere; only the `iq` package is named. See 1. |
| SUM-UNB-LABELS | ✓ | confirmed | The roll-up paths receive no group/condition argument and use only id/sample/quantity. See 2. |
| SUM-PRV-LINK | ✗ | confirmed | Roll-up returns a bare matrix; the DEprot class has no precursor-link slot. See 3. |
| SUM-STD-TEST | ✗ | confirmed | MaxLFQ only dimension-tested and `skip_if_not_installed("iq")`; no single-precursor fixture exists. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sum or top-N | confirmed | `summarization = "sum"` exists and is documented; `top-N` does not, but the row's `sum` arm is satisfied. See 5. |
| MaxLFQ | confirmed | `.maxlfq.rollup` at the cited lines performs the MaxLFQ roll-up via `iq`; man page and vignette document it. See 6. |
| median summarisation | confirmed | The `median` branch exists, is documented, and is not covered by any existing part row. See 7. |

# Details

## 1. SUM-STD-DOC: no primary reference for MaxLFQ

The parameter is restricted to `"maxlfq"`, `"sum"`, `"median"`, `"none"` by `match.arg` with default `"maxlfq"` ([R/import.external.R#L126-L151](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L126-L151)). The man page names only the `iq` CRAN package ([man/import.external.Rd#L102-L103](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L102-L103)) and the vignette explains the default via the `iq` package ([vignettes/articles/DEprot.overview.vignette.Rmd#L2851](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2851)), exactly as the report describes. My own repository-wide grep for `maxlfq|cox|mann|delayed normalization|maximal peptide` finds no primary citation: the only "Cox/Mann" hit is an unrelated example string in `generate.mm.R` (`quantification.reference = paste0("Cox J., Mann M. MaxQuant ", ...)`), matching the report's description. I also grepped the pkgdown-rendered `docs/` site (which the reviewer had excluded) and found no MaxLFQ publication reference there either, so the verdict does not depend on that exclusion. ✗ verdict confirmed.

## 2. SUM-UNB-LABELS: group labels never enter the roll-up

`.maxlfq.rollup` keeps only `primary.id`, `secondary.id`, `sample.col` and `quantity.col` ([R/internal_functions.import.R#L345-L346](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L345-L346)); `.long.to.matrix` pivots `id`/`sample`/`value` only ([R/internal_functions.import.R#L218-L235](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L218-L235)). The reader signatures `.read.diann(tb, quantity, protein.id, sample.id, summarization, ...)` ([R/import.external.R#L362-L363](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L362-L363)) and `.read.spectronaut(...)` ([R/import.external.R#L504-L505](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L504-L505)) carry no condition/group argument. The ✓ verdict is confirmed.

## 3. SUM-PRV-LINK: precursor link not retained

`.maxlfq.rollup` returns `as.matrix(res$estimate)` — a numeric log2 matrix ([R/internal_functions.import.R#L370](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L370)); `.long.to.matrix` likewise returns a matrix with protein row names and sample column names ([R/internal_functions.import.R#L237-L245](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L237-L245)). The `DEprot` class slots ([R/classes.and.methods.R#L27-L45](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)) contain no slot mapping protein values to their precursors; `.finalize.import` stores the matrix via `load.counts2` ([R/internal_functions.import.R#L527-L536](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L527-L536)). ✗ verdict confirmed.

## 4. SUM-STD-TEST: MaxLFQ coverage gap and missing single-peptide case

`sum` is tested against a known value (`30`) in [tests/testthat/test-import.internals.R#L80-L93](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.R#L80-L93), and `sum = 90`/`median = 20` in [tests/testthat/test-import.internals.extra.R#L246-L260](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.extra.R#L246-L260). The MaxLFQ tests assert only `is.matrix` and row/column names, behind `skip_if_not_installed("iq")` ([tests/testthat/test-import.internals.R#L145-L165](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.R#L145-L165), [tests/testthat/test-import.external.R#L67-L80](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L67-L80)); the end-to-end maxlfq test also asserts only class and `log.base`. The all-NA, empty-matrix and empty-wide-table edge cases are covered as cited ([tests/testthat/test-import.internals.R#L115-L123](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.R#L115-L123), [L209-L219](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.R#L209-L219), [tests/testthat/test-import.internals.extra.R#L216-L243](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.extra.R#L216-L243)). I independently checked all test fixtures: every long-format fixture (`write.diann.report`, `write.spectronaut.long` at [helper-DEprot.R#L113-L116](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/helper-DEprot.R#L113-L116) and L307-L309) uses `expand.grid` with exactly two precursors per protein, so the single-peptide edge case named by the criterion is indeed untested. ✗ verdict confirmed. Minor note: the session displayed only L230–270 of `test-import.internals.extra.R`, so the L216–229 part of the cited range was not shown in the session; I verified those lines myself and they say what the report claims, so this does not change the outcome.

## 5. Feature "sum or top-N": sum branch present

[import.external.R#L408-L418](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L408-L418) selects `sum(x, na.rm = TRUE)` when `summarization == "sum"`, and [man/import.external.Rd#L50-L53](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L50-L53) documents it, as claimed. `top-N` selection does not exist, but the row is disjunctive ("sum or top-N") and the sum arm is fully satisfied; the label does what it says. Confirmed.

## 6. Feature "MaxLFQ": implementation and documentation exist

`.maxlfq.rollup` ([R/internal_functions.import.R#L317-L373](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L317-L373)) preprocesses precursor-level data with `iq::preprocess` and computes the MaxLFQ protein table via `iq::fast_MaxLFQ` (falling back to `create_protein_list`/`create_protein_table`), returning log2 estimates — a genuine MaxLFQ roll-up, not a rebranding. It is wired in for both DIA-NN and Spectronaut long reports as the default ([R/import.external.R#L384-L392](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L384-L392), [L526-L537](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L526-L537)) and documented in the man page and the cited vignette line. Confirmed.

## 7. New feature "median summarisation": exists and is not a duplicate

The median branch is the `else` arm of the `FUN` selection ([R/import.external.R#L410-L414](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L410-L414), and analogously [L554-L556](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L554-L556)), documented in [man/import.external.Rd#L50-L53](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L50-L53), and tested against a known median value. The label is neutral. No existing summarisation row covers it: "sum or top-N" is a different aggregation, "median polish or Tukey's median polish" is an iterative two-way decomposition rather than a simple per-protein median, and "MaxLFQ" is a different algorithm. Not a duplicate; confirmed.

# Not run

- The tool was not installed or executed (skill rule); runtime behaviour of `iq::fast_MaxLFQ` and the roll-up was assessed from source only.
- The pkgdown-rendered `docs/` site was only grepped for MaxLFQ citations, not read page by page; the reviewer excluded it from its own review as well.