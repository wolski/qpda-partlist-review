---
title: "deprot — Summarisation: AI-assisted part review"
author: "QPDA part review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: SUM-STD-DOC
      verdict: "✗"
      reason: "Options are described in the vignette and man pages, but no method carries a primary reference (MaxLFQ is never cited to its published paper) and no assumptions are stated. See 1."
    - criterion: SUM-UNB-LABELS
      verdict: "✓"
      reason: "The roll-up functions receive only ID, sample and quantity columns; group labels enter later, when metadata are attached after the counts are built. See 2."
    - criterion: SUM-PRV-LINK
      verdict: "✗"
      reason: "The roll-up returns only a proteins-by-samples matrix; the long precursor table is discarded and the DEprot object stores no precursor/peptide link. See 3."
    - criterion: SUM-STD-TEST
      verdict: "✗"
      reason: "All four options are exercised by tests, but none is checked against known values, and the single-precursor and all-missing edge cases are not tested. See 4."
  features:
    - label: sum or top-N
      status: "found"
      implementation: "import.external(summarization = \"sum\") for long DIA-NN and Spectronaut reports, aggregated with .long.to.matrix"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L408-L418"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2851-L2851"
    - label: median polish or Tukey's median polish
      status: "not found"
    - label: MaxLFQ
      status: "found"
      implementation: "import.external(summarization = \"maxlfq\") (default), implemented in the internal .maxlfq.rollup via the optional iq package"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L317-L373"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2849-L2860"
    - label: robust linear model per protein
      status: "not found"
    - label: peptide-level model without summarisation
      status: "not found"
  new_features:
    - label: "median roll-up"
      implementation: "import.external(summarization = \"median\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L410-L415"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2851-L2851"
    - label: "protein-level quantity from the quantification software (roll-up skipped)"
      implementation: "import.external(summarization = \"none\")"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L394-L406"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2851-L2851"
  defects: []
  not_run:
    - "Correctness of the MaxLFQ roll-up itself: it delegates to the external iq package (iq::preprocess, iq::fast_MaxLFQ), which was not reviewed and cannot be installed or run under the review rules."
    - "Whether the referenced web manual (docs/reference on GitHub Pages) documents anything beyond the man pages in the repository; only in-repository documentation was checked."
    - "Tests were read, not executed; no test outcome was observed."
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

qpda-review, from local plugin at commit 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857
- Commands run (all exit status 0):
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD && git -C src/DEprot rev-parse HEAD`
  - `ls -la src/DEprot`, `ls src/DEprot/R src/DEprot/man src/DEprot/vignettes src/DEprot/tests src/DEprot/inst`
  - `grep -rn -i -l "summaris\|summariz\|maxlfq\|topn\|top.n\|median polish\|medianpolish" src/DEprot/R src/DEprot/man src/DEprot/vignettes src/DEprot/README.md`
  - `grep -rn "summarization" src/DEprot/R/*.R`
  - `grep -rn -i "top.n\|topn\|top n" src/DEprot/R src/DEprot/man src/DEprot/vignettes src/DEprot/README.md`
  - `grep -rn -i "summariz" src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd`, `grep -n -i "summariz\|maxlfq\|roll" src/DEprot/README.md src/DEprot/NEWS.md`
  - `grep -rn -i "navarro" src/DEprot` (no match), `grep -n -i "reference\|doi\|et al" src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd`
  - `nl`/`grep -n` reads of: R/import.external.R, R/internal_functions.import.R, R/import.msstats.R, R/classes.and.methods.R, R/load.counts2.R, man/protein.summary.Rd, man/import.external.Rd, tests/testthat/test-import.external.R, tests/testthat/test-import.readers.R, tests/testthat/helper-DEprot.R
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot performs precursor/peptide-to-protein summarisation at import time through a single user-facing choice, the `summarization` argument of `import.external` (`"maxlfq"` via the external `iq` package, `"sum"`, `"median"`, or `"none"` to keep the quantification software's own protein-level column); there is no median polish, no top-N, no robust per-protein model and no peptide-level analysis. The roll-up is soundly group-blind, but the protein values are stored without any link back to the precursors that produced them, the methods carry no primary references, and the tests exercise the options without checking any result against known values or the single-precursor and all-missing edge cases.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| SUM-STD-DOC | ✗ | Options are described, but no method has a primary reference or stated assumptions. See 1. |
| SUM-UNB-LABELS | ✓ | Roll-up functions see no group labels; metadata are attached after the counts are built. See 2. |
| SUM-PRV-LINK | ✗ | Only the protein-by-sample matrix is kept; the precursor table is discarded. See 3. |
| SUM-STD-TEST | ✗ | Options are exercised but not checked against known results; single-peptide and all-missing edge cases are untested. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| sum or top-N | found | [`import.external(summarization = "sum")`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L408-L418), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2851-L2851). Sum is offered; no top-N roll-up exists (`top.n` in the package only selects proteins for heatmaps/volcano plots, not a summarisation method). |
| median polish or Tukey's median polish | not found | |
| MaxLFQ | found | [`import.external(summarization = "maxlfq")`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L317-L373) via `iq`, [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2849-L2860) |
| robust linear model per protein | not found | |
| peptide-level model without summarisation | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| median roll-up | [`import.external(summarization = "median")`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L410-L415) |
| protein-level quantity from the quantification software (roll-up skipped) | [`import.external(summarization = "none")`](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L394-L406) |

# Details

## 1. SUM-STD-DOC: methods described, but without primary references or assumptions

The criterion asks that each summarisation method be documented with a primary reference (G1.0) and its assumptions (G1.3). What DEprot offers is one option — the `summarization` argument of `import.external` — documented in the roxygen header ([import.external.R L23-26](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L23-L26)), in the rendered man page ([import.external.Rd L50](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/import.external.Rd#L50-L50)) and in the overview vignette ([DEprot.overview.vignette.Rmd L2851](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2849-L2860)): "The default, `"maxlfq"`, applies the MaxLFQ algorithm to the precursor intensities through the `iq` package; `"sum"` and `"median"` collapse the precursors of each protein group; `"none"` takes the protein-level column already present in the report". This describes what the options do, but none of the methods is tied to published literature: the MaxLFQ algorithm is not cited to its primary paper (a `grep -rn -i "navarro" src/DEprot` over the whole repository returns nothing; only the CRAN page of the `iq` package is linked, [L2871](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2871-L2871)), and no assumptions of the roll-ups (e.g. that precursors of a protein group share the sample-level behaviour MaxLFQ assumes, or how zeros/missing precursors are treated) are stated anywhere in the summarisation documentation. Notably, the vignette does cite primary literature for other parts of the package (e.g. MSstats and MSstatsTMT at [L2895](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2894-L2895)), so the omission is specific to the summarisation methods. The tool claims this part, and the design does not meet G1.0/G1.3 for it.

- [summarization parameter documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L23-L26)
- [vignette summarisation paragraph](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2849-L2871)

## 2. SUM-UNB-LABELS: roll-up never sees group labels

The criterion asks that summarisation not use group labels. In DEprot, summarisation happens inside the source-specific readers of `import.external`, before the metadata are attached. `.maxlfq.rollup` takes only the long table, the protein-group column, the precursor-defining columns, the run column and the intensity column ([internal_functions.import.R L317-329](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L317-L329)); the sum/median branches likewise aggregate with `sum(x, na.rm = TRUE)` / `stats::median(x, na.rm = TRUE)` per protein-group-by-run cell and nothing else ([import.external.R L408-418](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L408-L418), [L551-562](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L551-L562)). The metadata table (which carries the group labels) is only reconciled with the finished counts matrix afterwards, in `.finalize.import` ([import.external.R L209-217](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L209-L217)). No group, condition or contrast label appears in any summarisation signature or body I read. (`import.msstats` likewise imports data already summarised upstream by MSstats; DEprot performs no group-aware step there.)

- [.maxlfq.rollup signature](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L317-L329)
- [roll-up before metadata attachment](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L209-L217)

## 3. SUM-PRV-LINK: protein values are not linked back to their precursors

The criterion asks that each protein value keep the link to the precursors or peptides that produced it. It does not. `.maxlfq.rollup` returns `as.matrix(res$estimate)`, a proteins-by-samples matrix of log2 estimates, and the long-format table it was computed from is local to the reader and discarded ([internal_functions.import.R L355-373](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L355-L373)); the sum/median branches return the pivoted matrix from `.long.to.matrix` in the same way ([import.external.R L415](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L415-L415)). The `DEprot` object that is built has slots for the counts matrices (rows: proteins, columns: samples), flags and plots, but no slot for precursor- or peptide-level data or mappings ([classes.and.methods.R L6-45](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L6-L45)). The `protein.info` slot can carry a user-supplied peptide count via `add.protein.info`, but that is an external annotation, not a link produced by the roll-up. Downstream, all differential analyses work on the protein-level matrix.

- [roll-up output is a bare matrix](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L364-L373)
- [DEprot class slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L6-L45)

## 4. SUM-STD-TEST: options exercised, but no known-result checks and no edge cases

The criterion (G5.4 correctness, G5.8a zero-length, G5.8c all-NA) asks that methods be tested against known results and edge cases such as a single peptide or all-missing data. Tests exist for every option: sum ([test-import.external.R L21-35](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L21-L35)), "none" ([L38-51](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L38-L51)), median ([L54-64](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L54-L64)) and maxlfq, skipped when `iq` is absent ([L67-80](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L67-L80)). But the assertions check only object class, dimensions and slot flags — not rolled-up values against any known result; the MaxLFQ test asserts only that the result is a `DEprot` with `log.base == 2`. The one quantitative relation checked anywhere is on a Spectronaut fixture: "the sum of two precursors is above their median" ([test-import.readers.R L169-180](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.readers.R#L169-L180)), which constrains but does not verify either roll-up. The fixtures give every protein exactly two precursors ([helper-DEprot.R L107-130](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/helper-DEprot.R#L107-L130), [L303-323](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/helper-DEprot.R#L303-L323)); I found no test with a single-precursor protein and no test of a protein whose values are all missing through the roll-up path (the code does handle such cases — non-finite rows are dropped in `.long.to.matrix` ([internal_functions.import.R L226-231](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L226-L231)) and all-NA rows are removed later in `load.counts2` ([load.counts2.R L103-107](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts2.R#L103-L107)) — but no test asserts that behaviour for the summarisation methods).

- [sum/median/none/maxlfq import tests](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L21-L80)
- [the only known-relation assertion](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.readers.R#L169-L180)
- [test fixtures: two precursors per protein](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/helper-DEprot.R#L107-L130)

# Defects noticed

- none

# Not run

- Correctness of the MaxLFQ roll-up itself: it delegates to the external `iq` package (`iq::preprocess`, `iq::fast_MaxLFQ` with a three-step fallback), which was not reviewed and, under the review rules, cannot be installed or run.
- Whether the linked web manual (https://sebastian-gregoricchio.github.io/DEprot/docs/) documents anything beyond the man pages contained in the repository; only in-repository documentation counts as evidence and the site was not fetched.
- Tests were read, not executed; no test outcome was observed.