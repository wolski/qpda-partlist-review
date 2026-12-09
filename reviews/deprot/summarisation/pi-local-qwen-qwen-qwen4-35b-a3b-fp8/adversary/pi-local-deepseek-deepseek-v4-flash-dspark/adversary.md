---
title: "deprot — Summarisation: adversary review"
author: "QPDA adversary review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: SUM-STD-DOC
      outcome: "confirmed"
      reason: "MaxLFQ has no primary reference (only a CRAN link to iq, no citation of the MaxLFQ paper) and the roll-up assumptions are not documented; G1.0 alone suffices for ✗. See 1."
    - criterion: SUM-UNB-LABELS
      outcome: "confirmed"
      reason: "The roll-up signatures take only id/sample/quantity columns and metadata are attached afterwards in .finalize.import; no group label reaches the summarisation code. See 2."
    - criterion: SUM-PRV-LINK
      outcome: "confirmed"
      reason: "The roll-up returns a bare protein-by-sample matrix, the long precursor table is discarded, and the DEprot class has no precursor/peptide slot. See 3."
    - criterion: SUM-STD-TEST
      outcome: "confirmed"
      reason: "The import tests check only class/dimensions/flags, no rolled-up value against a known result, and the fixtures give two precursors per protein with no single-precursor or all-missing case. See 4."
  feature_checks:
    - label: sum or top-N
      outcome: "confirmed"
      reason: "The sum roll-up exists in import.external (DIA-NN and Spectronaut long reports); the report correctly notes that top-N is not a summarisation method (top.n selects proteins for plots only). See 5."
    - label: MaxLFQ
      outcome: "confirmed"
      reason: "import.external(summarization = \"maxlfq\") is the default and delegates to .maxlfq.rollup via iq; the evidence lines and documentation match. See 6."
    - label: median roll-up
      outcome: "confirmed"
      reason: "import.external(summarization = \"median\") exists, the label is neutral and it is not covered by any existing row (distinct from median polish). See 7."
    - label: protein-level quantity from the quantification software (roll-up skipped)
      outcome: "confirmed"
      reason: "import.external(summarization = \"none\") exists, the label is neutral and no existing row covers it. See 8."
  not_run:
    - "Correctness of the MaxLFQ roll-up itself: it delegates to the external iq package (iq::preprocess, iq::fast_MaxLFQ), which cannot be installed or run under the review rules."
    - "Whether the linked web manual (docs/reference on GitHub Pages) documents anything beyond the in-repository man pages; the site was not fetched."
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

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857
- Session read: the reviewer cloned the repo and, read-only, opened R/import.external.R, R/internal_functions.import.R, R/import.msstats.R, R/classes.and.methods.R, R/load.counts2.R, tests/testthat/test-import.external.R, tests/testthat/test-import.readers.R, tests/testthat/helper-DEprot.R, and grepped/nl'ed the man page (man/import.external.Rd) and the overview vignette (lines ~2849-2905, 2871) and the test fixtures. No tool code was installed or executed; the only writes were to report.md.
- Prompt check: passed (quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt")

# Headline

All four verdicts in the report are confirmed (none disputed), and both found features ("sum or top-N", "MaxLFQ") plus both proposed new features ("median roll-up", "protein-level quantity from the quantification software (roll-up skipped)") are confirmed. No false feature claims. The report is accurate and every cited evidence link was actually opened by the review session (the vignette grep with `-B2 -A8 "summariz"` surfaced lines 2849-2860 and 2871).

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | ✗ | confirmed | MaxLFQ has no primary reference and assumptions are undocumented. See 1. |
| SUM-UNB-LABELS | ✓ | confirmed | Roll-up sees no group labels; metadata attached later. See 2. |
| SUM-PRV-LINK | ✗ | confirmed | Only the protein matrix is kept; no precursor link. See 3. |
| SUM-STD-TEST | ✗ | confirmed | Options exercised but not checked against known results; no edge cases. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sum or top-N | confirmed | Sum roll-up exists; top-N is not a summarisation method. See 5. |
| MaxLFQ | confirmed | Default summarization via .maxlfq.rollup and iq. See 6. |
| median roll-up | confirmed | New feature; neutral label, no covering row. See 7. |
| protein-level quantity from the quantification software (roll-up skipped) | confirmed | New feature; neutral label, no covering row. See 8. |

# Details

## 1. SUM-STD-DOC: confirmed

The report's ✗ rests primarily on G1.0 (a primary reference). I verified that no primary reference for MaxLFQ exists: `grep -rn -i "cox|navarro|maxlfq|doi"` over DESCRIPTION, citation.cff, inst/CITATION, README and the summarisation code/man/vignette returns only a CRAN link to the `iq` package (vignette L2851 and L2871) and no citation of the MaxLFQ paper. The man page (man/import.external.Rd L50-53) and the roxygen header (R/import.external.R L23-26) document the `summarization` option but cite nothing. G1.3 (assumptions) is also unmet: the summarisation documentation does not state the assumptions of MaxLFQ or of the sum/median roll-ups. (The vignette does note at L2865 that zeros are converted to NA, but that is a general loading rule, not a per-method assumption.) The vignette does cite primary literature elsewhere (MSstats/MSstatsTMT at L2895), so the omission is specific to summarisation. ✗ is confirmed. (Small nuance, not affecting the verdict: the report says assumptions are "not stated anywhere in the summarisation documentation", which is essentially right, though the zero-to-NA handling is described in the adjacent import text.)

- [summarization parameter documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L23-L26)
- [vignette summarisation paragraph](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2849-L2871)

## 2. SUM-UNB-LABELS: confirmed

The roll-up path uses only identifier/sample/quantity columns. `.maxlfq.rollup` (internal_functions.import.R L317-329) takes `tb`, `primary.id`, `secondary.id`, `sample.col`, `quantity.col`; the sum/median branches (import.external.R L408-418, L551-562) aggregate per protein-group-by-run cell with `sum(x, na.rm=TRUE)` / `stats::median(x, na.rm=TRUE)` and nothing else. Group labels live only in the metadata, which is reconciled with the finished counts matrix afterwards in `.finalize.import` (import.external.R L209-217). No group/condition/contrast label appears in any summarisation signature or body. The ✓ is confirmed; I found no counter-evidence of a group-aware step in the summarisation code.

- [.maxlfq.rollup signature](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L317-L329)
- [roll-up before metadata attachment](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L209-L217)

## 3. SUM-PRV-LINK: confirmed

`.maxlfq.rollup` returns `as.matrix(res$estimate)` (internal_functions.import.R L370-372), a proteins-by-samples matrix; the long table it was computed from is not returned. The sum/median branches return the pivoted matrix from `.long.to.matrix` (import.external.R L415). The DEprot class (classes.and.methods.R L27-45) has slots for metadata, protein.info, raw/norm/random/imputed counts, flags and boxplots, but no precursor- or peptide-level data or mapping. The `protein.info` slot is user-supplied annotation, not a roll-up link. ✗ is confirmed.

- [roll-up output is a bare matrix](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L364-L373)
- [DEprot class slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L6-L45)

## 4. SUM-STD-TEST: confirmed

The tests for sum (test-import.external.R L21-35), "none" (L38-51), median (L54-64) and maxlfq (L67-80) assert only S4 class, dimensions and slot flags (e.g. the MaxLFQ test only checks `dpo@log.base == 2`). The only quantitative relation anywhere is the Spectronaut sum >= median check (test-import.readers.R L169-180), which constrains but does not verify either roll-up against a known result. The fixtures give every protein exactly two precursors (helper-DEprot.R L107-130, L303-323); I found no single-precursor case and no all-missing test through the roll-up path (the code does handle non-finite and all-NA rows in `.long.to.matrix` L227-231 and `load.counts2` L103-107, but no test asserts that for the summarisation methods). ✗ is confirmed.

- [sum/median/none/maxlfq import tests](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.external.R#L21-L80)
- [the only known-relation assertion](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-import.readers.R#L169-L180)
- [test fixtures: two precursors per protein](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/helper-DEprot.R#L107-L130)

## 5. "sum or top-N": confirmed

The "sum" half exists: `import.external(summarization = "sum")` aggregates long DIA-NN reports (import.external.R L408-418) and long Spectronaut reports (L551-562) through `.long.to.matrix`. The "top-N" half is not a summarisation method: `top.n` in the package selects proteins for heatmaps/volcano/enrichment plots (e.g. heatmap.counts.R, heatmap.contrasts.R, classes.and.methods.R L868-893) and is not a roll-up. The report accurately states this and marks the row found on the strength of "sum", which is a defensible reading of the "or" label. Confirmed.

- [DIA-NN sum/median branch](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L408-L418)

## 6. MaxLFQ: confirmed

`import.external` defaults to `summarization = "maxlfq"` (import.external.R L126) and dispatches to `.maxlfq.rollup` (L384-389 for DIA-NN, L526-534 for Spectronaut), which calls `iq::preprocess` and `iq::fast_MaxLFQ` with a three-step fallback (internal_functions.import.R L355-368). The evidence lines (L317-L373) and the vignette paragraph (L2851, L2849-L2860) describe it. Confirmed.

- [.maxlfq.rollup implementation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.import.R#L317-L373)

## 7. "median roll-up" (new feature): confirmed

`import.external(summarization = "median")` aggregates each protein-group-by-run cell with `stats::median(x, na.rm = TRUE)` (import.external.R L410-L415, L551-L562). The label is neutral and names the method. It is not covered by any existing row: "median polish or Tukey's median polish" is a robust two-way (Tukey) fit, not simple median aggregation, and none of the other summarisation rows (sum or top-N, MaxLFQ, robust linear model per protein, peptide-level model) covers it. Confirmed as a genuinely new row.

- [median roll-up branch](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L410-L415)

## 8. "protein-level quantity from the quantification software (roll-up skipped)" (new feature): confirmed

`import.external(summarization = "none")` takes a protein-level column already present in the report (e.g. `PG.MaxLFQ` / `PG.Quantity` for DIA-NN, `PG.Quantity` for Spectronaut) and deduplicates it (import.external.R L394-L406, L539-L549). The label is neutral and no existing row covers this option. Confirmed as a genuinely new row.

- ["none" branch](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/import.external.R#L394-L406)

# Not run

- Correctness of the MaxLFQ roll-up itself: it delegates to the external `iq` package (`iq::preprocess`, `iq::fast_MaxLFQ`), which cannot be installed or run under the review rules.
- Whether the linked web manual (https://sebastian-gregoricchio.github.io/DEprot/docs/) documents anything beyond the in-repository man pages; the site was not fetched.
- Tests were read, not executed; no test outcome was observed.
