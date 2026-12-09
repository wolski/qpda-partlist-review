---
title: "deprot — Transparency: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✓"
      reason: "Per-value provenance is recorded in the `imputation.map` slot (detected/MNAR/MCAR); filtering is protein-level and traceable via the separate count matrices and `missing.class`/`testable`. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "Each step's parameters are stored in the DEprot slots (normalization/randomization/imputation method) and in `contrasts`/`differential.analyses.params`, and are carried into exported containers and the HTML report. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "The repository provides vignettes on a bundled example dataset and dataset-building scripts, but no code reproducing the results of the associated publication (Eickhoff et al. 2026); the publication itself could not be inspected. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: found
      implementation: "missingness.diagnostic() -> DEprot.missingness@imputation.map (per-value detected/MNAR/MCAR); per-protein missing.class and contrast-level testable"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L276-L279; https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L455; https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L474-L477"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L466; https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L495"
    - label: automated per-step visual QC
      status: found
      implementation: "plot() method on DEprot (per-step boxplots raw/normalized/randomized/imputed); missingness.diagnostic() diagnostic plots; export.report() QC section"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L768-L793; https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L364-L372; https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L512-L519"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L427-L430"
    - label: analysis report (HTML or PDF)
      status: found
      implementation: "export.report()"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L74-L82; https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L787-L793"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.report.Rd#L75-L90; https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2091-L2096"
  new_features: []
  defects: []
  not_run:
    - "The associated publication (Eickhoff et al., NAR Genomics and Bioinformatics 2026, doi:10.1093/nargab/lqag015) could not be accessed, so its specific performance claims and figures could not be enumerated."
    - "No tool code was executed: tests, vignettes and examples were read but not run, and the package was not installed."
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

qpda-review, from a local plugin at <repository>/skills/qpda-review (commit unknown).

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (commit verified with `git rev-parse HEAD`).
- Commands run, verbatim, with their exit status:
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/DEprot rev-parse HEAD` (exit 0, returned aadef39325590ac0bb627adf658de331054ec857)
  - `ls`, `find`, `grep -n`, `nl -ba`, `sed -n`, `wc -l` for read-only inspection (exit 0)
- Nothing of the tool was installed or executed; tests, vignettes and examples were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The transparency part of DEprot is well served: the package records each processing step and its parameters in the S4 object slots and carries them into exported containers and an auto-generated HTML report, and it provides per-value missingness/imputation provenance in the `imputation.map` of the `DEprot.missingness` object. The two provenance criteria are met. The reproducibility criterion is not met: the repository offers vignettes on a bundled example dataset and dataset-building scripts, but no code reproducing the results of the associated publication.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✓ | Per-value provenance is recorded in `imputation.map` (detected/MNAR/MCAR); filtering is protein-level and traceable via the separate count matrices and `missing.class`/`testable`. See 1. |
| TRN-PRV-STEP | ✓ | Each step's parameters are stored in DEprot slots and in `contrasts`/`differential.analyses.params`, and carried into exported containers and the report. See 2. |
| TRN-STD-REPRO | ✗ | Vignettes and dataset-building scripts are present, but no code reproduces the associated publication's results; the publication was not accessible. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | found | [missingness.diagnostic() -> imputation.map](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L455), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L495) |
| automated per-step visual QC | found | [plot() method on DEprot](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L768-L793), [missingness.diagnostic() plots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L364-L372), [export.report() QC section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L512-L519) |
| analysis report (HTML or PDF) | found | [export.report()](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L74-L82), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/export.report.Rd#L75-L90) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. TRN-PRV-VALUE: each value's history (observed, filtered, imputed)

The package records per-value provenance of the missingness/imputation strategy. `missingness.diagnostic()` classifies every cell of the counts matrix with `.missingness.cell.classes()`: a value is `detected` (observed), or, when missing, `MNAR` (missing in at least `percentage.missing`% of a group's replicates; would be randomized from the bottom of the distribution) or `MCAR` (sparse missing; would be imputed). The resulting matrix is stored in the `imputation.map` slot of the returned `DEprot.missingness` object, alongside the logical `missing.matrix` (observed vs missing) and per-protein `missing.class` (complete/MCAR/MNAR/all.missing). The contrast-level diagnostic adds a `testable` column (`FALSE` for proteins missing in both groups).

Filtering in DEprot operates at the protein/sample level (`proteins.filter`, `remove.undetected.proteins`, `samples.filter`), so there is no per-value "filtered" class; the history of what was removed is traceable from the separate count matrices (raw/normalized/randomized/imputed) and from the `missing.class`/`testable` columns. The verdict is ✓: per-value observed/imputed history is recorded in `imputation.map`. One caveat: `imputation.map` records the planned double-imputation treatment, not a per-value mask carried inside the imputed matrix itself.

- [cell-level classification](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L276-L279)
- [imputation.map stored in the result object](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/missingness.diagnostic.R#L449-L455)
- [imputation.map slot documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L474-L477)
- [heatmap / per-value classification description](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L466)
- [imputation.map row in the slot table](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L495)

## 2. TRN-PRV-STEP: each processing step and its parameters recorded with the output

The `DEprot` class stores the flags and parameter lists of each step: `log.base`, `log.transformed`, `normalized`, `normalization.method`, `randomized`, `randomization.method`, `imputed`, `imputation.method`. The `DEprot.analyses` subclass adds `contrasts` and `differential.analyses.params`. These are not only kept in the object but also propagated to outputs: `export.external()` collects them in the exported container's metadata list via `.build.export.metadata()`, and `export.report()` renders the same parameters in its "Analysis parameters" section (raw, normalization, randomization, imputation, differential analyses) and reports the R session and package versions.

- [DEprot slots recording each step's parameters](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L34-L41)
- [DEprot.analyses slots for contrasts and DE parameters](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L72-L76)
- [export metadata carrying the step parameters](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/internal_functions.export.R#L241-L254)
- [report "Analysis parameters" section](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/export.report.R#L399-L420)

## 3. TRN-STD-REPRO: code to reproduce the results claimed in the tool's publications (G1.5)

The repository cites the associated publication (Eickhoff et al., NAR Genomics and Bioinformatics 2026, doi:10.1093/nargab/lqag015) in the README and in the vignettes, and bundles example datasets plus two scripts under `inst/scripts/` (`mydataset.R`, `slim.datasets.R`) that build those bundled example data. The overview vignette reproduces the package's workflow on that example dataset and includes one in-repo performance comparison (a SAINTq benchmark against the original tool, using the bundled `rime.saintq` result). What is missing is a script dedicated to reproducing the results/figures reported in the publication: the vignettes demonstrate the package on example data rather than reproduce the publication's specific claims, and the `inst/scripts/` scripts build the package's bundled datasets rather than a publication-reproduction pipeline. Because the publication itself could not be inspected, its full set of performance claims could not be enumerated, so the documented design does not meet G1.5.

- [publication cited in the README](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/README.md#L30-L34)
- [dataset-building script (bundled example data, not publication reproduction)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/inst/scripts/mydataset.R#L1-L10)
- [SAINTq benchmark shown in the vignette](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2200-L2216)

# Defects noticed

- none

# Not run

- The associated publication (Eickhoff et al., NAR Genomics and Bioinformatics 2026, doi:10.1093/nargab/lqag015) could not be accessed, so its specific performance claims and figures could not be enumerated; TRN-STD-REPRO is judged on the absence of reproduction code in the repository.
- No tool code was executed: tests, vignettes and examples were read but not run, and the package was not installed.
