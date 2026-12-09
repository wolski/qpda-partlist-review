---
title: "deprot — Transparency: AI-assisted part review"
author: "QPDA automated review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: deprot
  part: transparency
  components:
    - name: DEprot
      repository: https://github.com/sebastian-gregoricchio/DEprot
      version: aadef39325590ac0bb627adf658de331054ec857
      commit: aadef39325590ac0bb627adf658de331054ec857
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "Parallel raw/normalized/randomized/imputed matrices are kept and exported as named assays, so observed-vs-imputed is derivable, but no output marks individual values and filtering records no removed items. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✗"
      reason: "Normalization, randomization, imputation, batch-correction and differential-analysis parameters (incl. seed) are stored in object slots and emitted by the report and export.external, but the filtering steps store neither their parameters nor what they removed. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "The repository contains no analysis code reproducing the results of the cited NAR Genomics and Bioinformatics paper; only links to external Zenodo examples, whose contents could not be checked. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: "unclear"
      implementation: "DEprot S4 object keeps raw.counts, norm.counts, random.counts and imputed.counts as parallel matrices; export.external() carries them all as named assays into SummarizedExperiment/QFeatures/MSnSet containers"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L34-L44"
      note: "The retained parallel matrices make a value's observed/imputed status derivable by comparison, and export.external documents this. But no function marks individual values as observed, filtered or imputed, and the filtering functions (proteins.filter, remove.undetected.proteins) drop rows without recording them, so the row only partly matches."
    - label: automated per-step visual QC
      status: "found"
      implementation: "each preprocessing step regenerates a distribution boxplot/violin plot and stores it in the object (load.counts -> boxplot.raw; normalize.counts and harmonize.batches -> boxplot.norm; randomize.missing.values -> boxplot.random; impute.counts -> boxplot.imputed); export.report assembles a QC section from the object"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L76-L148"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L67-L71"
    - label: analysis report (HTML or PDF)
      status: "found"
      implementation: "export.report() renders a self-contained HTML report (QC section, analysis parameters, per-contrast results, session and package versions); no PDF output"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L74-L93"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.report.Rd#L6-L29"
  new_features:
    - label: "sample-level outlier flagging"
      implementation: "detect.outliers() returns a DEprot.outliers object with a per-sample metric table (correlation, Mahalanobis distance, missingness) and a flag per sample"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L340-L363"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L41-L42"
  defects:
    - summary: "impute.counts() documents that the imputation parameter list is added to an 'imputation' slot, but the class defines no such slot; the code assigns to imputation.method"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L23"
  not_run:
    - "The contents of the Zenodo record 10.5281/zenodo.17472993, referenced from the README and overview vignette as 'other examples of DEprot usage', were not checked: network access is restricted to cloning the given repository."
    - "The NAR Genomics and Bioinformatics paper (doi:10.1093/nargab/lqag015) itself was not consulted; only the repository's citations of it were read."
    - "The HTML report was not rendered and no DEprot code was executed; export.report tests were read, not run."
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

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857
- Commands run, verbatim, with their exit status (all exit 0):
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD && git -C src/DEprot rev-parse HEAD`
  - `find src/DEprot -type f | head -100`
  - `ls src/DEprot/R src/DEprot/vignettes src/DEprot/inst src/DEprot/tests`
  - `cat src/DEprot/README.md`
  - `grep -rn -i -l "report" src/DEprot/R | head`
  - `grep -rn -i -E "provenance|imputed|observed|filtered" src/DEprot/R/*.R | grep -v -i "plot\|#" | head -40`
  - `wc -l src/DEprot/R/export.report.R src/DEprot/R/randomize.missing.values.R src/DEprot/R/reapply.thresholds.R src/DEprot/R/classes.and.methods.R src/DEprot/R/export.analyses.R src/DEprot/R/compare.imp.methods.R src/DEprot/R/detect.outliers.R src/DEprot/R/missingness.diagnostic.R src/DEprot/R/check.normality.R`
  - `nl -ba src/DEprot/R/export.report.R | sed -n '1,120p'`
  - `nl -ba src/DEprot/R/classes.and.methods.R | sed -n '1,120p'`
  - `nl -ba src/DEprot/R/randomize.missing.values.R | sed -n '1,157p'`
  - `grep -n "boxplot\|@normalized\|@imputed\|@normalization.method\|@imputation.method" src/DEprot/R/normalize.counts.R src/DEprot/R/impute.counts.R src/DEprot/R/load.counts.R src/DEprot/R/load.counts2.R | head -40`
  - `nl -ba src/DEprot/R/reapply.thresholds.R | sed -n '1,80p'`
  - `nl -ba src/DEprot/R/impute.counts.R | sed -n '1,120p'`
  - `nl -ba src/DEprot/R/proteins.filter.R | sed -n '1,60p'`
  - `grep -rn "export.report" src/DEprot --include="*.Rmd" --include="*.R" --include="*.Rd" --include="*.md" -l`
  - `grep -rn -i "qc\|quality\|boxplot\|report" src/DEprot/vignettes/DEprot.Rmd | head -30`
  - `read vignettes/DEprot.Rmd` (full file)
  - `grep -n -i "export.report\|report\|qc\|quality control" src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd | head -30`
  - `nl -ba src/DEprot/vignettes/articles/DEprot.overview.vignette.Rmd | sed -n '2080,2110p'`
  - `grep -n "export.report" src/DEprot/NEWS.md`
  - `nl -ba src/DEprot/R/impute.counts.R | sed -n '600,660p'`
  - `grep -n "slot\|method\|@batch" src/DEprot/R/harmonize.batches.R | head -20`
  - `nl -ba src/DEprot/R/harmonize.batches.R | sed -n '150,200p'`
  - `grep -rn "removed\|excluded\|dropped" src/DEprot/R/proteins.filter.R src/DEprot/R/samples.filter.R src/DEprot/R/remove.undetected.proteins.R | head`
  - `nl -ba src/DEprot/R/export.external.R | sed -n '1,60p'` and `nl -ba src/DEprot/R/export.external.R | sed -n '100,190p'`
  - `nl -ba src/DEprot/R/impute.counts.R | sed -n '830,850p'`; `nl -ba src/DEprot/R/remove.undetected.proteins.R | sed -n '75,100p'`; `nl -ba src/DEprot/R/detect.outliers.R | sed -n '340,365p'`
  - `nl -ba src/DEprot/R/load.counts.R | sed -n '155,185p'` and `nl -ba src/DEprot/R/load.counts.R | sed -n '225,245p'`
  - `nl -ba src/DEprot/R/run.diff.analyses.R | sed -n '578,596p'`
  - `nl -ba src/DEprot/README.md | sed -n '115,125p'`; `nl -ba src/DEprot/NEWS.md | sed -n '140,144p'`; `nl -ba src/DEprot/vignettes/DEprot.Rmd | sed -n '63,72p'`
  - `nl -ba src/DEprot/man/export.report.Rd | sed -n '1,40p'`; `nl -ba src/DEprot/R/detect.outliers.R | sed -n '38,46p'`; `nl -ba src/DEprot/R/normalize.counts.R | sed -n '144,150p'`
  - `grep -n -A6 "G1\.5" .../references/standards/general.md`
  - `env | grep -i '^PI_' ; pi --version`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot's transparency design is built around the S4 `DEprot` object: every preprocessing step keeps its own counts matrix (raw, normalized, randomized, imputed) alongside a flag and a parameter list, and `export.report()` assembles an HTML QC report from those slots, including session and package versions. The gaps are at the per-value and per-filtering-step level: no output marks individual values as observed/filtered/imputed, the filtering functions record neither their parameters nor what they removed, and the repository ships no code reproducing the results of the tool's own publication.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Matrices are kept in parallel so imputed status is derivable, but no per-value marking and no record of filtered items. See 1. |
| TRN-PRV-STEP | ✗ | Method/parameter slots cover normalization, randomization, imputation, batch and differential steps, but filtering steps are not recorded. See 2. |
| TRN-STD-REPRO | ✗ | No reproduction code for the cited paper in the repository; only unverifiable external Zenodo links. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | unclear | Parallel count matrices plus [export.external()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L34-L44) preserve every matrix, but no function marks individual values and filtering records nothing removed |
| automated per-step visual QC | found | [boxplot slots regenerated at each preprocessing step](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L76-L148), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L67-L71) |
| analysis report (HTML or PDF) | found | [export.report()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L74-L93), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.report.Rd#L6-L29) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| sample-level outlier flagging | [detect.outliers()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/detect.outliers.R#L340-L363) |

# Details

## 1. TRN-PRV-VALUE: per-value history (observed, filtered, imputed)

The `DEprot` class stores four parallel count matrices — `raw.counts`, `norm.counts`, `random.counts`, `imputed.counts` — plus boolean flags and method slots ([R/classes.and.methods.R#L27-L45](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)). `export.external()` documents that "all the count matrices available in the object become assays" named raw/normalized/randomized/imputed, with missing proteins filled with `NA` ([R/export.external.R#L34-L44](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L34-L44)). From these, a user can derive per-value status: a cell that is `NA` in the pre-imputation matrix and filled in `imputed.counts` was imputed.

However, nothing in the design records this history explicitly. No function writes a per-value observed/filtered/imputed marker into any output (I searched the R sources for flagging of individual cells; the only flags found are matrix-level booleans and the sample-level `outlier` flag of `detect.outliers`). Filtering is worse: `proteins.filter()` drops the selected rows from every table and annotation without storing which proteins were removed ([R/proteins.filter.R#L52-L60](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L52-L60)), and `remove.undetected.proteins()` only prints the removed identifiers in a message before delegating to `proteins.filter()` ([R/remove.undetected.proteins.R#L84-L93](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93)). Since the criterion asks that the output record each value's history and the filtering history is not recorded at all, the verdict is ✗ (what is met — derivable imputation provenance via retained matrices — is noted here).

- [DEprot class slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)
- [export.external details](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L34-L44)
- [proteins.filter removes rows without recording](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/proteins.filter.R#L52-L60)
- [remove.undetected.proteins message only](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/remove.undetected.proteins.R#L84-L93)

## 2. TRN-PRV-STEP: processing steps and parameters recorded with the output

For the main preprocessing steps the design does record parameters with the object:

- `normalize.counts()` stores a `normalization.method` data.frame with package, method, balancing function and NRI/RI threshold ([R/normalize.counts.R#L65-L73](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L65-L73)); `harmonize.batches()` likewise stores the HarmonizR algorithm, batch column and ComBat settings ([R/harmonize.batches.R#L173-L177](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L173-L177)).
- `randomize.missing.values()` stores group column, missing percentage, tail percentage, data used and the random seed ([R/randomize.missing.values.R#L139-L146](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L139-L146)).
- `impute.counts()` stores a per-method parameter list including method, data used, seed and processing time ([R/impute.counts.R#L596-L608](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L596-L608)), assigned to the slots at [R/impute.counts.R#L838-L842](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L838-L842).
- `run.diff.analyses()` stores `differential.analyses.params` (thresholds, padj method, counts used, test, paired) ([R/run.diff.analyses.R#L584-L591](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L584-L591)).

These are surfaced to the user: the HTML report prints the normalization, randomization, imputation and differential-analysis parameter blocks in processing order ([R/export.report.R#L399-L460](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L399-L460)) and a packages/session-info section ([R/export.report.R#L704-L732](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L704-L732)); `export.external()` writes the parameters into the metadata list of the exported container "so that nothing is silently lost" ([R/export.external.R#L42-L44](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L42-L44)).

The gap: filtering is a processing step the tool offers, and its steps are not recorded with the output. `proteins.filter()` does not store the filter parameters or the removed proteins anywhere in the returned object (see 1); `remove.undetected.proteins()` keeps only a console message; `samples.filter()` reports the number removed in a message but the returned object contains only retained samples. Since "each processing step" is not met — the filtering steps record neither parameters nor removed items — the verdict is ✗, with the normalization/randomization/imputation/batch/differential recording noted as what is met.

- [normalization.method recording](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L65-L73)
- [randomization.method recording incl. seed](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L139-L146)
- [imputation.method recording](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L596-L608)
- [differential.analyses.params](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L584-L591)
- [report parameter section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L399-L460)
- [export.external parameter preservation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L42-L44)

## 3. TRN-STD-REPRO: code reproducing the publication's results (G1.5)

G1.5 asks that the software include all code necessary to reproduce the results forming the basis of performance claims in associated publications. DEprot cites Eickhoff et al., "DEprot: a comprehensive R-package for the analyses of label-free quantitation mass-spectrometry data", NAR Genomics and Bioinformatics 2026, doi:10.1093/nargab/lqag015, in `citation.cff` and the README. I searched the repository (README, DESCRIPTION, citation.cff, inst/, vignettes, NEWS.md) for analysis or reproduction scripts tied to that paper: none exist. The package ships benchmark-style functions (`compare.imp.methods`, `estimate.power`) and example datasets, but no pipeline that reproduces the paper's analyses or figures.

The README and overview vignette point to an external Zenodo record (10.5281/zenodo.17472993) for "multiple operative systems and R version builds" and "other examples of DEprot usage" ([README.md#L119-L121](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/README.md#L119-L121), [overview vignette#L68](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L66-L68)). Whether that record contains the paper's analysis code could not be checked (network restricted to cloning the given repository), and in any case the code is not included with the software as G1.5 requires. Verdict: ✗.

- [citation.cff preferred citation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/citation.cff#L29-L42)
- [README Zenodo pointer](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/README.md#L119-L121)

## Feature rows (evidence detail)

**per-value filtering and imputation provenance — unclear.** The building blocks exist and are documented: the object keeps raw/normalized/randomized/imputed matrices side by side ([classes.and.methods.R#L27-L45](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L27-L45)) and `export.external()` documents carrying all of them as named assays with parameters in the container metadata ([export.external.R#L34-L44](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.external.R#L34-L44)). But the row asks for per-value provenance: no entry point marks individual values, and the filtering entry points record nothing about removed items (see 1). The code only partly matches the row, hence "unclear".

**automated per-step visual QC — found.** Each preprocessing step automatically regenerates a distribution plot and stores it in the object: `load.counts()` builds and stores `boxplot.raw` ([load.counts.R#L157-L185](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts.R#L157-L185), assignment at [L238-L243](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/load.counts.R#L238-L243)); `normalize.counts()` builds and assigns `boxplot.norm` ([normalize.counts.R#L76-L148](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/normalize.counts.R#L76-L148)); `harmonize.batches()` overwrites it with the batch-corrected distribution ([harmonize.batches.R#L184-L190](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/harmonize.batches.R#L184-L190)); `randomize.missing.values()` stores `boxplot.random` ([randomize.missing.values.R#L148-L153](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/randomize.missing.values.R#L148-L153)); `impute.counts()` rebuilds and stores `boxplot.imputed` ([impute.counts.R#L771-L842](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L771-L842)). The quick-start vignette documents the `boxplot.norm` slot ([DEprot.Rmd#L67-L71](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/DEprot.Rmd#L67-L71)), and `export.report()` collects the QC section from the object.

**analysis report (HTML or PDF) — found.** `export.report()` renders a self-contained HTML report: QC section (parameters, distributions, PCA, correlation heatmaps), per-contrast results with volcano/MA plots and top proteins, and a session/package-versions section ([export.report.R#L1-L41](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L1-L41), [L704-L732](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L704-L732)). The man page documents the signature and options ([export.report.Rd#L6-L29](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.report.Rd#L6-L29)) and the overview vignette shows its use ([DEprot.overview.vignette.Rmd#L2091-L2101](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2091-L2101)). Tests confirm rendering from both object classes and rejection of wrong-class input ([test-export.R#L173-L219](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-export.R#L173-L219)). Output is HTML only; no PDF path exists.

# Defects noticed

- `impute.counts()`'s `@return` says the parameter list "is added as well in the `imputation` slot" ([R/impute.counts.R#L23](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L23)), but the class defines no `imputation` slot ([R/classes.and.methods.R#L40-L41](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L40-L41)) and the code assigns to `@imputation.method` ([R/impute.counts.R#L838-L842](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/impute.counts.R#L838-L842)). Documentation-only contradiction; does not change a verdict.

# Not run

- The contents of the Zenodo record 10.5281/zenodo.17472993, referenced from the README and overview vignette as examples of DEprot usage, were not checked: network access is restricted to cloning the given repository.
- The NAR Genomics and Bioinformatics paper (doi:10.1093/nargab/lqag015) itself was not consulted; only the repository's citations of it were read.
- The HTML report was not rendered and no DEprot code was executed; the export.report tests were read, not run.