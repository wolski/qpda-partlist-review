---
title: "deprot — Summarisation: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: deprot
  part: summarisation
  components:
    - name: DEprot
      repository: https://github.com/sebastian-gregoricchio/DEprot
      version: aadef39325590ac0bb627adf658de331054ec857
      commit: aadef39325590ac0bb627adf658de331054ec857
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "The MaxLFQ method (the default) is documented but no primary reference is cited; only the `iq` package is named. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "Group labels never enter the summarisation step; the roll-up uses only protein, sample and quantity. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✗"
      reason: "The output is a protein x sample matrix; the link to the precursors/peptides that produced each value is not retained. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "sum/median are tested against known values and all-missing/empty cases, but MaxLFQ is only dimension-tested (and skipped without `iq`) and the single-peptide edge case is not covered. See 4."
  features:
    - label: sum or top-N
      status: "found"
      implementation: "import.external(..., summarization = \"sum\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L408-L418"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L50-L53"
    - label: median polish or Tukey's median polish
      status: "not found"
    - label: MaxLFQ
      status: "found"
      implementation: "import.external(..., summarization = \"maxlfq\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L317-L373"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2851"
    - label: robust linear model per protein
      status: "not found"
    - label: peptide-level model without summarisation
      status: "not found"
  new_features:
    - label: median summarisation
      implementation: "import.external(..., summarization = \"median\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L410-L414"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L50-L53"
  defects: []
  not_run:
    - "The tool was not installed or executed; all evidence is read from source, man pages, vignettes and tests."
    - "The optional `iq` package was not run. The MaxLFQ correctness was assessed from the code and the test file, which assert output dimensions and class only (and are skipped when `iq` is absent), not the computed values."
    - "The pkgdown-rendered website under `docs/` was not inspected; the repository's source documentation (man pages and vignette .Rmd) was used instead."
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

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857.
- Commands run, verbatim, with their exit status:
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD` → exit 0
  - `git -C src/DEprot rev-parse HEAD` → `aadef39325590ac0bb627adf658de331054ec857`
  - read-only inspection (`ls`, `nl -ba`, `grep -rn`) of `R/`, `man/`, `vignettes/`, `tests/testthat/`, `README.md`, `DESCRIPTION`, `NAMESPACE`, `NEWS.md`, `citation.cff`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

In DEprot, summarisation (rolling precursor/fragment-level values up to proteins) happens at import time, inside `import.external()`, through the `summarization` parameter with choices `"maxlfq"`, `"sum"`, `"median"` and `"none"`. The tool offers `sum` and `MaxLFQ` roll-ups (and a `median` roll-up not covered by a part-list row), but no median polish, no robust linear model per protein and no peptide-level model. The roll-up does not use group labels, but it does not retain the precursor link, does not cite a primary reference for MaxLFQ, and its tests leave the default MaxLFQ method and the single-peptide edge case unverified.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | The MaxLFQ method (the default) is documented but no primary reference is cited; only the `iq` package is named. See 1. |
| SUM-UNB-LABELS | ✓ | Group labels never enter the summarisation step; the roll-up uses only protein, sample and quantity. See 2. |
| SUM-PRV-LINK | ✗ | The output is a protein x sample matrix; the link to the precursors/peptides that produced each value is not retained. See 3. |
| SUM-STD-TEST | ✗ | sum/median are tested against known values and all-missing/empty cases, but MaxLFQ is only dimension-tested (and skipped without `iq`) and the single-peptide edge case is not covered. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [import.external(..., summarization = "sum")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L408-L418), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L50-L53) |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | found | [import.external(..., summarization = "maxlfq")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L317-L373), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2851) |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| median summarisation | [import.external(..., summarization = "median")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L410-L414) |

# Details

## 1. SUM-STD-DOC: each method documented with a primary reference and its assumptions

The roll-up is exposed by `import.external()` through the `summarization` parameter, restricted by `match.arg` to `"maxlfq"`, `"sum"`, `"median"`, `"none"` ([R/import.external.R#L150-L151](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L150-L151)). The man page describes the parameter and the four choices ([man/import.external.Rd#L50-L53](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L50-L53)), and the overview vignette explains that the default `"maxlfq"` "applies the MaxLFQ algorithm to the precursor intensities through the `iq` package" ([vignettes/articles/DEprot.overview.vignette.Rmd#L2851](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2851)).

G1.0 requires a primary reference from published academic literature. For the MaxLFQ method (a published algorithm) the documentation names only the `iq` CRAN package as the engine ([man/import.external.Rd#L102-L103](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L102-L103)); no primary reference for MaxLFQ (e.g. the original MaxLFQ publication) is cited anywhere in the repository. A repository-wide search for `MaxLFQ`, `Cox`, `delayed normalization` and `maximal peptide ratio` returns only the `iq` dependency name, the DEprot self-citation (`citation.cff`, `DESCRIPTION`) and an unrelated MaxQuant reference in `generate.mm`. The `sum` and `median` options are trivial aggregations (not published methods) and are documented, but the default MaxLFQ method lacks the required primary reference. G1.3 (terminology) is reasonably satisfied — "summarization" is defined as rolling precursor/fragment-level reports up to the protein level — but the G1.0 gap makes the criterion unmet. Verdict: ✗.

## 2. SUM-UNB-LABELS: summarisation does not use group labels

The roll-up functions operate only on protein identifier, sample identifier and quantity. `.maxlfq.rollup` builds its input from `primary.id`, `secondary.id`, `sample.col` and `quantity.col` ([R/internal_functions.import.R#L345-L372](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L345-L372)); `.long.to.matrix` pivots `id` / `sample` / `value` only ([R/internal_functions.import.R#L210-L246](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L210-L246)). The readers `.read.diann` and `.read.spectronaut` receive `tb`, `protein.id`, `sample.id`, `quantity` and `summarization`, with no condition/group/contrast argument ([R/import.external.R#L362-L419](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L362-L419)). The metadata, which carries group labels, is only reconciled in `.finalize.import` after the matrix is built, for sample renaming/subsetting — it does not influence how precursors are aggregated. Verdict: ✓.

## 3. SUM-PRV-LINK: each protein value keeps the link to its precursors/peptides

The roll-up returns a numeric matrix only. `.maxlfq.rollup` returns `as.matrix(res$estimate)` — a proteins-by-samples matrix of log2 estimates, with no precursor identifiers or values attached ([R/internal_functions.import.R#L370](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L370)). `.long.to.matrix` likewise returns a matrix with protein row names and sample column names ([R/internal_functions.import.R#L237-L245](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L237-L245)). The object built by `.finalize.import` via `load.counts2` stores the counts in the `raw.counts`/`norm.counts` slots and records the method in `normalization.method` ([R/internal_functions.import.R#L527-L536](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L527-L536)), but the DEprot class has no slot that maps each protein value back to the precursors/peptides that produced it ([R/classes.and.methods.R#L27-L45](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)). Verdict: ✗.

## 4. SUM-STD-TEST: methods tested against known results and edge cases

Correctness (G5.4): the `sum`/`median` aggregation is tested against known values — `sum = 30` for two precursors in `.long.to.matrix` ([tests/testthat/test-import.internals.R#L80-L93](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.R#L80-L93)) and `sum = 90`, `median = 20` for three values ([tests/testthat/test-import.internals.extra.R#L246-L260](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.extra.R#L246-L260)). The default `"maxlfq"` path, however, is tested only for output type/dimensions — `expect_true(is.matrix(m))`, `expect_equal(sort(rownames(m)), ...)`, `expect_equal(sort(colnames(m)), ...)` — with no assertion of the computed MaxLFQ values, and the test is skipped when `iq` is not installed ([tests/testthat/test-import.internals.R#L145-L165](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.R#L145-L165)); the same is true in `test-import.external.R` ([tests/testthat/test-import.external.R#L67-L80](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L67-L80)). The sum-vs-median ordering is checked relationally in `test-import.readers.R` ([tests/testthat/test-import.readers.R#L169-L180](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.readers.R#L169-L180)).

Edge cases (G5.8a, G5.8c): all-NA input raises an error ([tests/testthat/test-import.internals.R#L115-L123](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.R#L115-L123)); an empty counts matrix is reported ([tests/testthat/test-import.internals.R#L209-L219](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.R#L209-L219)); an empty wide table and a table left empty by the filters are reported ([tests/testthat/test-import.internals.extra.R#L216-L243](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.internals.extra.R#L216-L243)). The "single peptide" edge case named by the criterion is not covered: every protein in the test fixtures carries two precursors ([tests/testthat/helper-DEprot.R#L113-L116](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/helper-DEprot.R#L113-L116)). Because the default method lacks a known-results correctness test and the single-peptide edge case is untested, the criterion is only partly met. Verdict: ✗.

# Defects noticed

- none

# Not run

- The tool was not installed or executed; all evidence is read from source, man pages, vignettes and tests.
- The optional `iq` package was not run. The MaxLFQ correctness was assessed from the code and the test file, which assert output dimensions and class only (and are skipped when `iq` is absent), not the computed values.
- The pkgdown-rendered website under `docs/` was not inspected; the repository's source documentation (man pages and vignette `.Rmd`) was used instead.
