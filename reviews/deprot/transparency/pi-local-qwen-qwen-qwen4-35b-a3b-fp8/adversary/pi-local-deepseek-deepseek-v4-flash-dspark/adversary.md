---
title: "deprot — Transparency: adversary review"
author: "QPDA adversary review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: deprot
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "Parallel matrices and export.external carry raw/normalized/randomized/imputed assays, but no output marks individual values and the filtering entry points drop rows without recording them; the reviewer opened every cited link. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "Normalization/randomization/imputation/batch/differential parameters are recorded and surfaced, but the filtering steps record neither their parameters nor what they removed; the reviewer opened every cited link. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "The repository cites the NAR paper and links external Zenodo examples but ships no code reproducing the paper's results (inst/scripts are data preparation only); the reviewer opened the cited links. See 3."
  feature_checks:
    - label: automated per-step visual QC
      outcome: "confirmed"
      reason: "Each preprocessing step regenerates and stores a distribution boxplot in the object and export.report assembles a QC section from them; the vignette documents boxplot.norm. See 4."
    - label: analysis report (HTML or PDF)
      outcome: "confirmed"
      reason: "export.report() renders a self-contained HTML report, the man page documents it, and tests confirm rendering and wrong-class rejection; no PDF path exists. See 5."
    - label: sample-level outlier flagging
      outcome: "confirmed"
      reason: "detect.outliers() returns a DEprot.outliers object with a per-sample metric table and a per-sample flag; the label is neutral and not covered by an existing transparency row. See 6."
  not_run:
    - "The contents of the Zenodo record 10.5281/zenodo.17472993 (whether it holds the paper's analysis code) were not checked: network access is restricted to cloning the given repository."
    - "The NAR Genomics and Bioinformatics paper (doi:10.1093/nargab/lqag015) itself was not consulted; only the repository's citations of it were read."
    - "No DEprot code was executed and the HTML report was not rendered; only the source, vignettes, man pages and tests were read."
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

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (git rev-parse HEAD returns `aadef39325590ac0bb627adf658de331054ec857`).
- Session read: the session (pi JSONL, 96 messages) shows read-only inspection only — `git init/fetch/checkout/rev-parse` for the clone, then `find`, `ls`, `cat`, `nl -ba` with `sed -n` ranges, `grep`, `wc`, and YAML-parsing via `python3`/`ruby`. The reviewer opened the skill and its `partlist.yaml`, `report-template.md` and `standards/general.md`; inspected `R/classes.and.methods.R` (1-120), `R/export.report.R` (1-120, 395-460, 700-803), `R/randomize.missing.values.R` (1-157), `R/impute.counts.R` (1-120, 600-660, 760-812, 830-850), `R/proteins.filter.R` (1-60), `R/remove.undetected.proteins.R` (75-100), `R/normalize.counts.R` (40-80, 144-150), `R/run.diff.analyses.R` (340-420, 420-445, 578-596), `R/harmonize.batches.R` (150-200), `R/export.external.R` (1-60, 100-190), `R/load.counts.R` (155-185, 225-245), `R/samples.filter.R` (1-60), `R/detect.outliers.R` (38-46, 340-365), `man/export.report.Rd` (1-40), `tests/testthat/test-export.R` (160-219), the quick-start `vignettes/DEprot.Rmd` (full read), the overview vignette (55-80, 2080-2110), `README.md` (115-125), `citation.cff` (29-42) and `NEWS.md`. It also `grep`-ed for provenance/masking/flagging across the R sources. No command installs or executes the tool; no `Rscript`, `library(` or test run appears.
- Prompt check: passed (input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt").

# Headline

The review's three verdicts (TRN-PRV-VALUE, TRN-PRV-STEP, TRN-STD-REPRO) all hold up: every cited evidence link was opened by the reviewer and, independently, the code at the pinned commit supports each verdict. Both found features and the single proposed new feature are confirmed at the pinned version; no false claim and no duplicate was found. The only imprecision I found is a minor citation-range slip in the TRN-STD-REPRO detail (the "multiple operative systems" quote is at README.md L88, not L119-L121), which does not change the outcome.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | Parallel count matrices and export.external keep the imputed/observed distinction derivable, but no output marks individual values and the filtering functions drop rows without recording them. See 1. |
| TRN-PRV-STEP | ✗ | confirmed | Parameters are recorded for normalization/randomization/imputation/batch/differential and surfaced by the report, but filtering steps record neither parameters nor removed items. See 2. |
| TRN-STD-REPRO | ✗ | confirmed | No code in the repository reproduces the results of the cited NAR paper; the repo only cites it and links external Zenodo examples. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| automated per-step visual QC | confirmed | Each preprocessing step regenerates and stores a distribution boxplot in the object, and export.report assembles the QC section from them. See 4. |
| analysis report (HTML or PDF) | confirmed | export.report() renders a self-contained HTML report, documented in the man page and exercised by tests; no PDF path. See 5. |
| sample-level outlier flagging | confirmed | detect.outliers() returns a DEprot.outliers object with a per-sample metric table and per-sample flag; neutral label, no existing transparency row covers it. See 6. |

# Details

## 1. TRN-PRV-VALUE: per-value history

The `DEprot` S4 class stores `raw.counts`, `norm.counts`, `random.counts`, `imputed.counts` plus boolean flags and method slots (R/classes.and.methods.R#L27-L45). `export.external()` documents that all count matrices become assays named raw/normalized/randomized/imputed, with missing proteins filled with `NA` (R/export.external.R#L34-L44) and parameters written into the container metadata (R/export.external.R#L42-L44). So the observed-vs-imputed status is derivable by comparing matrices. But nothing writes a per-value observed/filtered/imputed marker: a `grep` for per-value masks/indicators (`which.cells`, `na.mask`, `imputed.mask`, `is.imputed`) found only the matrix-level booleans and the sample-level `outlier` flag in `detect.outliers`. `proteins.filter()` drops the selected rows from every table and annotation without storing which proteins were removed (R/proteins.filter.R#L52-L60), and `remove.undetected.proteins()` only prints the removed identifiers in a message before delegating to `proteins.filter()` (R/remove.undetected.proteins.R#L84-L93). I re-read all these ranges at the pinned commit; they show what the report claims. The ✗ verdict is correct — the criterion asks that the output record each value's history, and the "filtered" leg is not recorded at all.

- [DEprot class slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)
- [export.external assays](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L34-L44)
- [proteins.filter drops rows without recording](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L52-L60)
- [remove.undetected.proteins message only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93)

## 2. TRN-PRV-STEP: processing steps and parameters

The recorded steps are as the report states. `normalize.counts()` stores a `normalization.method` data.frame (package, method, balanced, function, NRI/RI threshold) at R/normalize.counts.R#L65-L73; `harmonize.batches()` stores a HarmonizR method data.frame (package, batch.column, algorithm, ComBat.mode, block, cores) at R/harmonize.batches.R#L173-L177; `randomize.missing.values()` stores group.column, percentage.missing, tail.percentage, data.used and seed at R/randomize.missing.values.R#L139-L146; `impute.counts()` builds a per-method parameter list (method, max.iterations, OOBerror, seed, processing.time, data.used) at R/impute.counts.R#L596-L608 and assigns it to `@imputation.method` at R/impute.counts.R#L838-L842; `run.diff.analyses()` stores `differential.analyses.params` at R/run.diff.analyses.R#L584-L591. These are surfaced by `export.report()` (parameter block at R/export.report.R#L399-L460; session/package section at R/export.report.R#L704-L732) and by `export.external()`. The gap is filtering: `proteins.filter()`, `samples.filter()` and `remove.undetected.proteins()` record neither their parameters nor what they removed — `samples.filter()` only prints the count removed (R/samples.filter.R#L229-L231). I confirmed by re-reading these ranges; the ✗ verdict is correct.

- [normalization.method recording](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L65-L73)
- [randomization.method recording incl. seed](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L139-L146)
- [imputation.method recording](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L596-L608)
- [differential.analyses.params](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L584-L591)
- [report parameter section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L399-L460)
- [samples.filter reports removed count only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/samples.filter.R#L229-L231)

## 3. TRN-STD-REPRO: code reproducing the publication (G1.5)

G1.5 (standards/general.md#L147-L149) asks that software include all code necessary to reproduce results that form the basis of performance claims in associated publications. DEprot cites Eickhoff et al., NAR Genomics and Bioinformatics 2026, doi:10.1093/nargab/lqag015, in `citation.cff` (L29-L42) and the README. I searched the repository (README, DESCRIPTION, citation.cff, inst/, vignettes, NEWS.md, tests, .github) for a pipeline that reproduces the paper's analyses or figures: there is none. `inst/scripts/` holds only data-preparation scripts (`mydataset.R`, `slim.datasets.R`); the package ships benchmark-style functions and example datasets but no reproduction pipeline. The README (L88, L121) and the overview vignette (L68) point to an external Zenodo record (10.5281/zenodo.17472993) for R-version builds and "other examples of DEprot usage", which is not the paper's reproduction code and could not be checked. The verdict is correct. Minor note: the report quotes "multiple operative systems and R version builds" as if it were at README.md#L119-L121, but that phrase is at README.md#L88; the Zenodo pointer is at L121. This is a citation-range imprecision, not a factual error.

- [citation.cff preferred citation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/citation.cff#L29-L42)
- [README Zenodo pointer](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/README.md#L119-L121)
- G1.5 standard: `references/standards/general.md#L147-L149` (local copy of the rOpenSci statistical-software-review-book, commit `13acd72dde7d7c020c8f8e40f4f58b51c410405d`)

## 4. automated per-step visual QC (found)

The feature is real. Each preprocessing step regenerates a distribution plot and stores it in the object: `load.counts()` builds the raw boxplot (R/load.counts.R#L157-L185, assigned at L238-L243); `normalize.counts()` builds and assigns `boxplot.norm` (R/normalize.counts.R#L76-L148, assignment at L148); `harmonize.batches()` overwrites `boxplot.norm` (R/harmonize.batches.R#L184-L190); `randomize.missing.values()` stores `boxplot.random` (R/randomize.missing.values.R#L148-L153); `impute.counts()` rebuilds `boxplot.imputed` (R/impute.counts.R#L771-L842). `export.report()` collects these boxplot slots into the "Value distributions" QC section (R/export.report.R#L474-L490) and has a broader "Quality control" section. The quick-start vignette documents the `boxplot.norm` slot (vignettes/DEprot.Rmd#L67-L71). The implementation exists at the pinned commit, the evidence lines show it, and the documentation describes it.

- [normalize.counts boxplot.norm](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L76-L148)
- [DEprot.Rmd boxplot.norm documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L67-L71)

## 5. analysis report (HTML or PDF) (found)

`export.report()` is a real entry point that renders a self-contained HTML report (function signature at R/export.report.R#L74-L93, with `self.contained = TRUE` and an `output.file` default of `DEprot.report.html`). Its roxygen description lists the QC section, per-contrast results, and a session/package-versions section (R/export.report.R#L1-L11). The man page documents the signature and options (man/export.report.Rd#L6-L29), and the overview vignette shows its use (vignettes/articles/DEprot.overview.vignette.Rmd#L2091-L2101). Tests confirm an HTML report is rendered and that wrong-class input is rejected (tests/testthat/test-export.R#L173-L219). There is no PDF path (no "pdf" reference in export.report.R or its man page). The label "analysis report (HTML or PDF)" is satisfied by the HTML output.

- [export.report function](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L74-L93)
- [export.report.Rd documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.report.Rd#L6-L29)
- [export.report tests](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-export.R#L173-L219)

## 6. sample-level outlier flagging (new feature)

`detect.outliers()` returns a `DEprot.outliers` object. The metrics table built at R/detect.outliers.R#L338-L356 contains, per sample, median correlation, correlation z, Mahalanobis distance and p-value, missing rate and z, per-metric flags, `n.flags`, and the `outlier` flag (`n.flags >= min.flags.used`); the flagged samples are returned at L358-L363 and the object is built with `metrics`, `outliers`, etc. at L459-L482. The docstring `@return` documents the per-sample metric table and the flagged vector (R/detect.outliers.R#L41-L42). The implementation exists at the pinned commit and does what the label says. The label is neutral (names the method, not the function), and no existing transparency row ("per-value filtering and imputation provenance", "automated per-step visual QC", "analysis report (HTML or PDF)") covers sample-level outlier flagging, so it is not a duplicate.

- [detect.outliers metric table](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L340-L363)
- [detect.outliers @return documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L41-L42)

# Not run

- The contents of the Zenodo record 10.5281/zenodo.17472993 (whether it holds the paper's analysis code) were not checked: network access is restricted to cloning the given repository.
- The NAR Genomics and Bioinformatics paper (doi:10.1093/nargab/lqag015) itself was not consulted; only the repository's citations of it were read.
- No DEprot code was executed and the HTML report was not rendered; only the source, vignettes, man pages and tests were read.
