---
title: "deprot — Transparency: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: deprot
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "imputation.map holds a per-cell detected/MNAR/MCAR map built by .missingness.cell.classes; slot documented and session opened every cited file. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "Step parameters sit in DEprot/DEprot.analyses slots, are copied into export metadata by .build.export.metadata() and rendered in the report's Analysis parameters section. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "No reproduction code for the publication exists in the repository: inst/scripts holds only two dataset-building scripts and the vignettes demonstrate the workflow on bundled data. See 3."
  feature_checks:
    - label: per-value filtering and imputation provenance
      outcome: "confirmed"
      reason: "missingness.diagnostic() stores the per-value class matrix in imputation.map; evidence and documentation lines show it. See 1."
    - label: automated per-step visual QC
      outcome: "confirmed"
      reason: "plot() on DEprot wraps the per-step boxplot slots (filled by load/normalize/randomize/impute), missingness diagnostics plot, report QC section. See 4."
    - label: analysis report (HTML or PDF)
      outcome: "confirmed"
      reason: "export.report() renders a self-contained HTML report via rmarkdown::render; documented in the man page and vignette. See 5."
  not_run:
    - "The associated publication (Eickhoff et al., doi:10.1093/nargab/lqag015) was not accessed; its performance claims could not be enumerated, as in the reviewed report. The TRN-STD-REPRO confirmation rests on the absence of any reproduction code in the repository."
    - "No tool code was executed; verification was by read-only inspection of the clone at the pinned commit."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: transparency
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (verified with `git rev-parse HEAD`)
- Session read: the session (pi JSONL, 155 messages) shows the reviewer cloned the repo, then read R/classes.and.methods.R, R/export.report.R, R/missingness.diagnostic.R, R/impute.counts.R, R/randomize.missing.values.R, R/proteins.filter.R, R/export.analyses.R, R/export.external.R, R/internal_functions.export.R, README.md, DESCRIPTION, vignettes/DEprot.Rmd, vignettes/articles/DEprot.overview.vignette.Rmd (targeted ranges), man/export.report.Rd, inst/scripts/mydataset.R, the test files, plus `ls`/`find`/`grep -n`/`nl -ba`/`sed -n`/`wc -l` inspection and YAML self-checks of its own report. Every file behind a cited evidence link in the report was opened in the session. Nothing of the tool was installed or executed.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdict checks are confirmed and all three found features are confirmed; no false claims and no disputed verdicts were found. Every cited line range matches the code at the pinned commit, and the session shows the reviewer opened each cited file before citing it.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✓ | confirmed | Per-value detected/MNAR/MCAR map is built and stored in `imputation.map`; all cited ranges verified. See 1. |
| TRN-PRV-STEP | ✓ | confirmed | Step parameters are stored in slots, carried into export metadata and rendered in the report. See 2. |
| TRN-STD-REPRO | ✗ | confirmed | No publication-reproduction code exists in the repository; only dataset-building scripts and workflow vignettes. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| per-value filtering and imputation provenance | confirmed | `missingness.diagnostic()` -> `imputation.map` exists and does what the label says. See 1. |
| automated per-step visual QC | confirmed | `plot()` on DEprot shows per-step boxplots; diagnostic plots and report QC section exist. See 4. |
| analysis report (HTML or PDF) | confirmed | `export.report()` renders an HTML report; the label's "HTML or PDF" is satisfied by HTML. See 5. |

# Details

## 1. TRN-PRV-VALUE: per-value provenance via imputation.map

Verified at the pinned commit. `missingness.diagnostic()` calls `.missingness.cell.classes()` at R/missingness.diagnostic.R L276-L279; the helper (L491-L518) initialises every cell as `"detected"` and rewrites missing cells to `"MNAR"` (missing in at least `percentage.missing`% of a group's replicates) or `"MCAR"` (sparse missing), using the same group-wise threshold rule as `randomize.missing.values()`. The resulting matrix is stored in the `imputation.map` slot of the returned `DEprot.missingness` object (L449-L455, `imputation.map = cell.class`), alongside the logical `missing.matrix`. The slot is documented at R/classes.and.methods.R L474-L477 and in the vignette's slot table (L495) and heatmap description (L466), both matching the report's claims. The report's own caveat — that `imputation.map` records the planned double-imputation treatment rather than a mask inside the imputed matrix — is accurate and does not undercut the verdict, since the criterion asks that the output record each value's history and the diagnostic output does. All cited files were opened by the review session.

- [cell-level classification call](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L276-L279)
- [cell classifier body](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L491-L518)
- [imputation.map stored in the result object](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L455)
- [imputation.map slot documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L474-L477)

## 2. TRN-PRV-STEP: step parameters in slots, exports and report

Verified. The `DEprot` class defines slots `log.base`, `log.transformed`, `randomized`, `randomization.method`, `normalized`, `normalization.method`, `imputed`, `imputation.method` (R/classes.and.methods.R L34-L41); `DEprot.analyses` adds `contrasts` and `differential.analyses.params` (L72-L76). `.build.export.metadata()` (R/internal_functions.export.R L241-L254) copies all of these plus the DEprot version and export date into the exported container's metadata list. `export.report()` renders them in its "Analysis parameters" section (R/export.report.R L399-L420, raw/normalization blocks shown; the randomization/imputation blocks follow the same pattern). All cited ranges match the code and were opened by the session.

- [DEprot slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L34-L41)
- [DEprot.analyses slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L72-L76)
- [export metadata](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.export.R#L241-L254)
- [report Analysis parameters section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L399-L420)

## 3. TRN-STD-REPRO: no publication-reproduction code

Verified independently. The repository tree at the pinned commit contains no reproduction directory or script for the publication: `inst/` holds only `CITATION` and `inst/scripts/` with exactly two scripts, `mydataset.R` and `slim.datasets.R`, and `mydataset.R` L1-L12 reads the bundled example data (unimputed/imputed counts, corum tables, sample config) to build package datasets — not publication results. The overview vignette demonstrates the package workflow on the bundled example dataset and includes one in-repo comparison against the original SAINTq tool using the bundled `rime.saintq` result (L2200-L2216); that is a workflow demonstration, not a reproduction of the paper's claims. `grep -rni` over the whole tree for reproduction/publication/figure terms finds only the citation block (README L30-L34, citation.cff) and incidental uses of the word "reproducibility" in documentation. Since no code reproduces the publication's results, the ✗ is supported; the report correctly records that the publication itself was inaccessible.

- [publication cited in the README](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/README.md#L30-L34)
- [dataset-building script](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/inst/scripts/mydataset.R#L1-L12)
- [SAINTq benchmark in the vignette](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2200-L2216)

## 4. Feature: automated per-step visual QC

Verified. The `plot()` method on `DEprot` (R/classes.and.methods.R L768-L793) assembles the `boxplot.raw`, `boxplot.norm`, `boxplot.random` and `boxplot.imputed` slots with `patchwork::wrap_plots()`; those slots are populated by the processing steps themselves (grep shows they are written in `load.counts.R`, `normalize.counts.R`, `randomize.missing.values.R`, `impute.counts.R` and others), so the plot is per-step QC. `missingness.diagnostic()` builds its diagnostic plots via `.missingness.plots()` (R/missingness.diagnostic.R L364-L372), and `export.report()` includes a "Quality control" section computing PCA (R/export.report.R L512-L519). The vignette documents the diagnostic-plot reading at L427-L430. The label "automated per-step visual QC" is what the code does.

- [plot() method on DEprot](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L768-L793)
- [missingness diagnostic plots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L364-L372)
- [report QC section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L512-L519)

## 5. Feature: analysis report (HTML or PDF)

Verified. `export.report()` is defined at R/export.report.R L74-L82 (default output `DEprot.report.html`) and renders a parameterised R Markdown document with `rmarkdown::render()` at L787-L793. The man page (man/export.report.Rd L75-L90) describes a self-contained HTML report with QC and results sections; the overview vignette shows the call at L2091-L2096. No PDF output option was found in `export.report.R` or its man page, but the row label "HTML or PDF" is satisfied by the HTML report that exists, so this is not a false claim.

- [export.report() definition](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L74-L82)
- [rmarkdown::render call](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L787-L793)
- [man page description](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.report.Rd#L75-L90)

# Not run

- The associated publication (Eickhoff et al., NAR Genomics and Bioinformatics 2026, doi:10.1093/nargab/lqag015) was not accessed, so its specific performance claims could not be enumerated; the TRN-STD-REPRO confirmation rests on the absence of any reproduction code in the repository, as in the reviewed report.
- No tool code was executed: verification was by read-only inspection of the clone at the pinned commit; tests, vignettes and examples were read, not run.