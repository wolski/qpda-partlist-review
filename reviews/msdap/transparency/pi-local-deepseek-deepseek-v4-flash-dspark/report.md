---
title: "msdap — Transparency: AI-assisted part review"
author: "Reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: transparency
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "The output keeps raw and filtered intensity matrices and an observed flag, but no per-value mark distinguishes filtered or imputed values, and imputed values are not flagged. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "The PDF report records each processing step and its parameters (algorithms, thresholds, filtering approach) in its narrative, plus a command-history and session-info section. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "Code to reproduce the publication's performance claims (benchmark workflow comparison, Alzheimer's analysis) is not present; only example scripts with author-specific paths and one example dataset are shipped. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: unclear
      implementation: "dataset$peptides columns (detect, intensity, intensity_*); plot_variance_explained()/normalization plugins impute"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L317-L349"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L105-L146"
      note: "The dataset retains the raw 'intensity' column and separate filtered/normalized 'intensity_*' columns, and the 'detect' flag marks observed values, so filtering state is partly recoverable by comparing columns. But there is no explicit per-value flag marking a value as filtered or imputed, and imputed values (e.g. missForest in plot_variance_explained, or normalization plugins that impute) are not marked; no documentation describes per-value provenance."
    - label: automated per-step visual QC
      status: found
      implementation: "generate_pdf_report(); analysis_quickstart(output_qc_report=TRUE); inst/rmd/report.Rmd"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L160-L223"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L311-L329"
    - label: analysis report (HTML or PDF)
      status: found
      implementation: "generate_pdf_report(); analysis_quickstart(output_qc_report=TRUE)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L148-L192"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L17-L21"
  new_features: []
  defects:
    - summary: "analysis_quickstart removes a 'peptide_and_protein_abundances.xlsx' file that is never created; the abundance tables are actually written as separate .tsv files."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L204-L207"
  not_run:
    - "The tool's code, tests, examples and build were not installed or executed; all evidence is source-traced."
    - "The bundled example report PDFs (examples/data/*.pdf) are binary; their rendered contents were not inspected, only the report.Rmd template was read."
    - "The Klaassen2018 dataset zip was listed but not extracted or analysed."
    - "Whether the publication's benchmark results are actually reproducible could not be confirmed because the reproduction scripts and full benchmark data are not in the repository."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: transparency
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from a local plugin at <repository>/skills/qpda-review (commit not recorded; references read at the working tree).

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a.
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD && git -C src/msdap rev-parse HEAD` → exit 0, `8af39053b3b0df82601ee63d75eda275b7cedf6a`
  - Read-only inspection only: `ls`, `nl -ba`, `cat`, `grep`, `rg`, `find`, `wc`, `unzip -l`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The transparency part of msdap is delivered primarily through a single PDF quality-control report: `generate_pdf_report()` renders `inst/rmd/report.Rmd` into `report.pdf` and, within it, produces extensive per-step visual QC and records the processing steps and their parameters (narrative text, an R command-history section and an R session-info section). Per-value provenance is only partial: raw and filtered intensity matrices and an observed/detect flag are retained, but no per-value flag distinguishes filtered or imputed values, and imputed values are not marked. Code to reproduce the performance claims of the tool's 2022 publication is not shipped (only example scripts with author-specific paths and one example dataset).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Keeps raw and filtered matrices and an observed flag, but no per-value mark for filtered/imputed, and imputed values are not flagged. See 1. |
| TRN-PRV-STEP | ✓ | The PDF report records each processing step and its parameters in its narrative, plus command-history and session-info sections. See 2. |
| TRN-STD-REPRO | ✗ | No reproduction script/data for the publication's benchmark and Alzheimer's performance claims. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | unclear | `dataset$peptides` columns (`detect`, `intensity`, `intensity_*`) in [filter_peptides.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L317-L349) and [dataset.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L105-L146); imputation in [plot_variance_explained.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124). Raw/filtered matrices and an observed flag are retained, but no per-value filtered/imputed mark and no imputation flag. |
| automated per-step visual QC | found | [generate_pdf_report()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L148-L192), [report.Rmd](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L160-L223), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L311-L329) |
| analysis report (HTML or PDF) | found | [generate_pdf_report()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L148-L192), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L17-L21) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| — | — |

# Details

## 1. TRN-PRV-VALUE: each value's history (observed, filtered, imputed)

The peptide tibble is required to carry `intensity`, `detect` and `isdecoy` columns, and `detect` is validated as a logical flag, so an "observed" state is recorded per value.

- [dataset.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L105-L146): required peptide columns, with `detect` and `isdecoy` checked as logical.

Filtering and normalisation add new `intensity_*` columns derived from the raw `intensity`, with values that fail a filter set to `NA`; the raw `intensity` column is kept.

- [filter_peptides.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L317-L349): `intensity_by_group` and `intensity_all_group` are copies of `intensity` with failing values masked to `NA`; the raw column is retained.

So the "filtered" state is recoverable by comparing the raw and filtered columns, but there is no explicit per-value flag that says a value was filtered, and an `NA` in a filtered column is ambiguous with a value that was never observed.

Imputed values are not marked at all. Normalisation may impute and expand the peptide tibble, and the variance-explained figure imputes with missForest; neither records which values were imputed.

- [filter_peptides.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L808-L826): comment states normalisation "can actually EXPAND the peptide tibble" via imputation and then invalidates the cache, but no imputation flag is stored.
- [plot_variance_explained.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124): NA values are imputed with `missForest` and the result replaces the matrix; the imputed cells are not identified in any output.

The exported abundance tables contain only the intensity values, not the observed/filtered/imputed state.

- [export_data_tables.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L129-L158) and [export_data_tables.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L82-L115): peptide/protein matrices are written from each `intensity*` column without a per-value provenance flag.

Because one of the three required states (imputed) is not recorded and "filtered" is only implicit, the criterion is not met.

## 2. TRN-PRV-STEP: each processing step and its parameters recorded with the output

The PDF report is the recorded output, and it documents the processing steps and their parameters both in narrative text and in dedicated sections.

- [report.Rmd](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L344): states the user-specified filtering rules were applied within each sample group and the remaining peptides were normalised with the given `norm_algorithm`.
- [report.Rmd](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L484-L502): documents the peptide-filtering approach, additional regression variables, the number of peptides/proteins remaining, the q-value threshold and the log2 foldchange threshold.
- [report.Rmd](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L660-L692): the "R command history" section shows the history commands from the pipeline script, "thereby automatically documenting the parameters/settings used", with instructions and a documented caveat that `source(...)` will not capture the code.
- [report.Rmd](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L697-L723): the "R session info" section records the platform and versioning of all R packages.
- [report.Rmd](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L1-L13): the report subtitle records the MS-DAP version.

The command-history mechanism is the documented way to capture the full numeric parameter set; the report itself documents the interactive-RStudio requirement, so this is a documented design rather than an undocumented gap. The design records each processing step and its parameters with the output, so the criterion is met.

## 3. TRN-STD-REPRO: code to reproduce the tool's publication results

G1.5 requires software to include all code necessary to reproduce results that form the basis of performance claims in associated publications. The associated publication makes performance claims.

- [README.md](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L25-L31) and [CITATION](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/CITATION#L1-L11): the publication "uncovers optimal workflows in benchmark datasets and increased sensitivity in analysis of Alzheimer's biomarker" (Koopmans et al. 2022, doi 10.1021/acs.jproteome.2c00513).

The repository ships example scripts and one example dataset, but not a reproduction of the benchmark comparison or the Alzheimer's analysis.

- [example_Klaassen2018_pmid26931375.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/examples/example_Klaassen2018_pmid26931375.R#L6-L11): the script uses author-specific absolute paths (`C:/VU/code/R/msdap/docker/temp/exampledata/...`), so it is not a portable reproduction.
- [example_OConnel2018_pmid29635916.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/examples/example_OConnel2018_pmid29635916.R#L6-L10): likewise uses author-specific paths (`E:/DATA/PXD007683/txt_mbr`).
- [intro.md](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L700-L722): the bundled full reports are for the Klaassen, O'Connel and Bader datasets; none is the publication's Alzheimer's biomarker dataset. A read-only `ls` of `examples/data/` shows only one dataset bundle (`dataset_Klaassen2018_pmid26931375.zip`) plus three report PDFs, so no full benchmark dataset set is bundled.
- [plot_benchmark.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_benchmark.R#L13-L50): provides ROC/benchmark plotting helpers (`plot_roc`, `plot_benchmark_volcano`) but not the workflow-comparison script that produced the publication's benchmark results.

No runnable script reproduces the benchmark workflow comparison or the Alzheimer's sensitivity analysis, and the example scripts are not self-contained. The criterion is not met.

# Defects noticed

- [quickstart.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L204-L207): when `output_abundance_tables=TRUE`, `analysis_quickstart` computes and removes a file named `peptide_and_protein_abundances.xlsx` that is never created; the abundance tables are instead written as separate `peptide_abundance__*.tsv` / `protein_abundance__*.tsv` files by `export_peptide_abundance_matrix` / `export_protein_abundance_matrix`. This is leftover/dead code.

# Not run

- The tool's code, tests, examples and build were not installed or executed; all evidence is source-traced (read, not run).
- The bundled example report PDFs (`examples/data/*.pdf`) are binary; their rendered contents were not inspected, only the `report.Rmd` template was read.
- The Klaassen2018 dataset zip was listed (`unzip -l`) but not extracted or analysed.
- Whether the publication's benchmark and Alzheimer's results are actually reproducible could not be confirmed, because the reproduction scripts and the full benchmark/clinical datasets are not in the repository (see 3).
