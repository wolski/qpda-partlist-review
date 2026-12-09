---
title: "msdap — Transparency: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: transparency
  components:
    - name: "msdap"
      repository: "https://github.com/ftwkoopmans/msdap"
      version: "8af39053b3b0df82601ee63d75eda275b7cedf6a"
      commit: "8af39053b3b0df82601ee63d75eda275b7cedf6a"
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: "TRN-PRV-VALUE"
      verdict: "✗"
      reason: "The output retains original and processed intensities but lacks a complete history of individual values. See 1."
    - criterion: "TRN-PRV-STEP"
      verdict: "✗"
      reason: "The PDF includes selected settings and session information, with no complete record of effective arguments for each step. See 2."
    - criterion: "TRN-STD-REPRO"
      verdict: "✗"
      reason: "The pinned checkout includes example analyses but does not provide a complete reproduction workflow for the cited performance claims. See 3."
  features:
    - label: "per-value filtering and imputation provenance"
      status: "unclear"
      implementation: "filter_dataset(); export_peptide_abundance_matrix()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L333-L348"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L43-L52"
      note: "Original and filtered intensities support some per-value tracing. The output lacks explicit filtering and imputation status."
    - label: "automated per-step visual QC"
      status: "found"
      implementation: "analysis_quickstart(output_qc_report = TRUE); generate_pdf_report()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L223-L232"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L311-L321"
    - label: "analysis report (HTML or PDF)"
      status: "found"
      implementation: "analysis_quickstart(output_qc_report = TRUE); generate_pdf_report()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L175-L187"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L254-L256"
  new_features:
    - label: "analysis log, command history and R session information"
      implementation: "generate_pdf_report() via analysis_quickstart()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L617-L627"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L661-L667"
  defects:
    - summary: "The all-group filter help names intensity_all_groups, but the implementation writes intensity_all_group."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L333-L339"
    - summary: "The QC overview uses the wrong filename for the Klaassen example PDF."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L331-L336"
  not_run:
    - "Package installation, execution, tests, example scripts, and PDF rendering were outside the source-only review."
    - "Bundled PDF contents, external publication supplements, and external dataset availability were not checked. The reproducibility verdict applies to the code and documentation in the pinned checkout."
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

qpda-review, from local plugin.

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a`.
- Commands run, verbatim, with exit status:
  - ``cat .agents/skills/qpda-review/SKILL.md; ls -la`` (exit 0)
  - ``cat .agents/skills/qpda-review/references/report-template.md`` (exit 0)
  - ``rg -n -A 58 'id: transparency' .agents/skills/qpda-review/references/partlist.yaml`` (exit 0)
  - ``git init -q src/msdap`` (exit 0)
  - ``git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a`` (exit 0)
  - ``git -C src/msdap checkout -q --detach FETCH_HEAD`` (exit 0)
  - ``git -C src/msdap rev-parse HEAD`` (exit 0)
  - ``rg --files src/msdap`` (exit 0)
  - ``rg -n 'G1\.5' .agents/skills/qpda-review/references/standards/general.md`` (exit 0)
  - ``cat harness.log`` (exit 0)
  - ``rg -n -i 'paper|reproduc|supplement|benchmark|publication' src/msdap/README.md src/msdap/vignettes`` (exit 2)
  - ``sed -n '143,155p' .agents/skills/qpda-review/references/standards/general.md`` (exit 0)
  - ``rg -n -i 'imput|provenance' src/msdap/R src/msdap/doc src/msdap/man src/msdap/tests`` (exit 0)
  - ``rg -n 'report|append_log|export_|function\(' src/msdap/R/quickstart.R`` (exit 0)
  - ``rg -n -i 'publication|10\.1021|supplement|benchmark|github.com' src/msdap/README.md src/msdap/inst/CITATION src/msdap/examples`` (exit 0)
  - ``rg -n 'plot_|log|parameter|session|pdf' src/msdap/inst/rmd/report.Rmd src/msdap/R/report_as_rmarkdown.R`` (exit 0)
  - ``rg -n -C 4 'benchmark datasets|Quality Control|code log|report.pdf|log.txt|Alzheimer|example scripts' src/msdap/README.md src/msdap/doc/userguide.md`` (exit 0)
  - ``rg -n -C 4 'intensity_(all_group|by_group)|intensity_norm|full_join|filter_.*=|cache\$' src/msdap/R/process_peptide_data.R`` (exit 1)
  - ``rg -n -C 4 'filter\(is.finite|imputation|tmp =|dataset\$peptides = ' src/msdap/R/filter_peptides.R`` (exit 0)
  - ``rg -n -C 4 'export_peptide_abundance_matrix|intensity_by_group|intensity_all_group|write_tsv' src/msdap/R/export_data_tables.R`` (exit 0)
  - ``rg -n -i 'biomarker|alzheimer|shiny|fig(ure)?[ _-]?[1-9]|hye124|PXD[0-9]+' src/msdap/examples src/msdap/tests/prepare_test_datasets.R src/msdap/doc/intro.md`` (exit 0)
  - ``rg -n -C 4 'expect_' src/msdap/tests/testthat/test_filtering.R`` (exit 1)
  - ``rg -n -C 4 'output_dir|sink|write|log_settings|match.call' src/msdap/R/quickstart.R src/msdap/R/util_log.R`` (exit 0)
  - ``rg -n -C 5 'code_|subset_relevant|rstudioapi|history' src/msdap/R/report_as_rmarkdown.R src/msdap/inst/rmd/report.Rmd`` (exit 0)
  - ``rg -n -C 5 'filtered and normalized|filtering and normalization|unnormalized|normalization|QC' src/msdap/doc/intro.md --max-count 20`` (exit 0)
  - ``rg -n -C 3 '^[^#[:space:]]|^test_that' src/msdap/tests/testthat/test_filtering.R src/msdap/examples/example_Klaassen2018_pmid26931375.R`` (exit 0)
  - ``rg -n -C 5 'dataset\$peptides|normalized|raw' src/msdap/man/filter_dataset.Rd src/msdap/man/export_peptide_abundance_matrix.Rd src/msdap/R/export_data_tables.R`` (exit 0)
  - ``rg -n -C 3 'Examples of full reports|Bader|before and after|^## Quality Control' src/msdap/doc/intro.md`` (exit 0)
  - ``rg -n -C 3 'log_|intensity_all_group|log_settings' src/msdap/R/report_as_rmarkdown.R src/msdap/R/filter_peptides.R`` (exit 0)
  - ``rg -n -i '2c00513|alzheimer|bader|reviewer|ignore previous' src/msdap -g '*.R' -g '*.md' -g '*.Rmd'`` (exit 0)
  - ``rg -n -C 4 'missForest\(|return\(' src/msdap/R/plot_variance_explained.R`` (exit 0)
  - ``rg -n -C 3 'test_that|expect_' src/msdap/tests/testthat/test_normalization_reproducibility.R`` (exit 0)
  - ``git -C src/msdap status --short`` (exit 0)
  - ``rg -n -A 28 '^## Quality Control' src/msdap/doc/intro.md`` (exit 0)
  - ``rg -n -C 5 'plot_foldchange_distribution|p_pvalue_hist|p_pca__excl_outliers|chunk_sessioninfo' src/msdap/inst/rmd/report.Rmd`` (exit 0)
  - ``rg -n -C 4 'logger.default|log_' src/msdap/R/util_log.R`` (exit 0)
  - ``ls -la src/msdap/examples`` (exit 0)
  - ``rg -n -C 3 'log|report' src/msdap/man/generate_pdf_report.Rd`` (exit 0)
  - ``rg -n -A 24 '^## Examples of full reports' src/msdap/doc/intro.md`` (exit 0)
  - ``rg -n -A 31 '^export_peptide_abundance_matrix' src/msdap/R/export_data_tables.R`` (exit 0)
  - ``rg -n -A 41 '^    dataset,$' src/msdap/R/quickstart.R --max-count 1`` (exit 0)
  - ``rg -n -A 25 '^library\(' src/msdap/examples/example_OConnel2018_pmid29635916.R`` (exit 0)
  - ``ls -la src/msdap/examples/data`` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP exports original and processed peptide intensities and generates a PDF with QC plots, selected settings, and session information. The review identified gaps in individual value histories, complete processing parameters, and reproduction code for the cited publication’s performance claims.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | The output retains original and processed intensities but lacks a complete history of individual values. See 1. |
| TRN-PRV-STEP | ✗ | The PDF includes selected settings and session information, with no complete record of effective arguments for each step. See 2. |
| TRN-STD-REPRO | ✗ | The pinned checkout includes example analyses but does not provide a complete reproduction workflow for the cited performance claims. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | unclear | [`filter_dataset(); export_peptide_abundance_matrix()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L333-L348), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L43-L52). Original and filtered intensities support some per-value tracing. The output lacks explicit filtering and imputation status. |
| automated per-step visual QC | found | [`analysis_quickstart(output_qc_report = TRUE); generate_pdf_report()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L223-L232), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L311-L321) |
| analysis report (HTML or PDF) | found | [`analysis_quickstart(output_qc_report = TRUE); generate_pdf_report()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L175-L187), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L254-L256) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| analysis log, command history and R session information | [`generate_pdf_report() via analysis_quickstart()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L617-L627), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L661-L667) |

# Details

## 1. TRN-PRV-VALUE: Per-value history

The all-group filter copies the original intensity into a separate column and masks values with `NA`. The peptide export writes one table per intensity column using finite values and blank missing cells. Comparing original and processed values by peptide and sample can reveal some removals. The output does not label the reason for a missing or removed value.

A custom normalizer can add values through a full join into the processed column. The joined data retain the original intensity where available, with no dedicated imputation status. Optional variance-explained QC uses missForest on a local protein matrix and returns plot and variance summaries without the imputed matrix or its mask.

- [All-group filtering and masking](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L333-L348)
- [Normalization results joined into the peptide table](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L800-L823)
- [Peptide export](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L129-L157)
- [Variance-explained imputation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L118-L124)
- [Variance-explained return value](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L150-L161)

## 2. TRN-PRV-STEP: Processing steps and parameters

The report uses the pipeline log, which includes active filter thresholds, normalization and rollup algorithms, and retention counts. The PDF also includes R session information and attempts to reproduce the R command history. The report documents that sourcing a script records only the source command in that history. Even when the history is available, it records calls as entered and does not resolve their defaults or variable values.

The quickstart entry point defines defaults for analysis and reporting options and writes the dataset, sample metadata and results. The output path does not serialize a resolved argument list or a complete record of each processing step. For example, the filter log deliberately omits inactive thresholds and the PDF call receives only a subset of quickstart options.

- [Quickstart defaults](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L108-L137)
- [Filter log settings](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L444-L464)
- [Output writes and report call](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L259-L292)
- [Command history collection](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L129-L145)
- [Log rendering](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L617-L627)
- [History limitations and rendering](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L661-L690)
- [Session information](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L698-L707)

## 3. TRN-STD-REPRO: Publication reproducibility

G1.5 calls for the code needed to reproduce the results behind publication performance claims. The README cites claims about optimal workflows in benchmark datasets and increased sensitivity in an Alzheimer’s biomarker analysis. The checkout includes an O’Connel spike-in example script that reads a local MaxQuant export, FASTA files and sample metadata. The documentation presents the Bader Alzheimer’s dataset through a finished example PDF, with no matching analysis script in the examples directory.

The normalization reproducibility test checks repeated calls for equal outputs. It does not reproduce the publication’s comparison of workflows or its biomarker sensitivity result. The example scripts and reports provide partial coverage, and the checkout does not identify a complete set of scripts mapped to the cited results.

- [Publication and claims](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L25-L31)
- [Example reports for the spike-in and Alzheimer’s datasets](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L710-L723)
- [Spike-in example imports and analysis call](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/examples/example_OConnel2018_pmid29635916.R#L4-L29)
- [Repeated normalization assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_normalization_reproducibility.R#L14-L23)

# Defects noticed

- The all-group filter help names intensity_all_groups, but the implementation writes intensity_all_group. [Filter help](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L43-L48), [implementation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L333-L339).
- The QC overview uses the wrong filename for the Klaassen example PDF. [QC overview link](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L331-L336), [example report link](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L702-L708).

# Not run

- Package installation, execution, tests, example scripts, and PDF rendering were outside the source-only review.
- Bundled PDF contents, external publication supplements, and external dataset availability were not checked. The reproducibility verdict applies to the code and documentation in the pinned checkout.
