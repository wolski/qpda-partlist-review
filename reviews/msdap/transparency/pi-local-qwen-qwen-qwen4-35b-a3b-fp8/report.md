---
title: "msdap — Transparency: AI-assisted part review"
author: "qpda review operator (AI-assisted, pi / Qwen/Qwen4-35B-A3B-FP8)"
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
  harness: pi (version not recorded in environment)
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✓"
      reason: "Raw intensities are kept and every filter result is stored as a parallel intensity column with NA marking failed values; the full dataset is always saved. Imputation is not offered (roadmap), so the imputed clause is vacuous. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "The default PDF report records the executed R code (all step parameters), the run log and the R session/package versions, and dataset.RData is always written to the output directory. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "Example scripts with bundled data cover two published example analyses, but no code reproduces the paper's benchmark comparisons, and the scripts hardcode the authors' local paths. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: found
      implementation: "filter_dataset() stores each filter outcome as an intensity_<filter> column in dataset$peptides while the raw intensity column is kept; print_available_filtering_results() lists the variants; analysis_quickstart() always saves the full dataset as dataset.RData"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L199-L221, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L88-L112, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L268-L269"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L41-L50, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L272-L274"
    - label: automated per-step visual QC
      status: found
      implementation: "generate_pdf_report(), called automatically by analysis_quickstart() when output_qc_report = TRUE (the default); the report template renders QC figures covering identification, completeness, retention time, replicate variation and PCA"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L20-L50, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L23-L33, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L284-L287"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L311-L336, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L17-L21"
    - label: analysis report (HTML or PDF)
      status: found
      implementation: "generate_pdf_report() renders inst/rmd/report.Rmd to report.pdf in the output directory (PDF; no HTML variant found)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L148-L160, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L1-L13"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L17-L21, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L254-L256"
  new_features:
    - label: "recording of the executed analysis code and software environment in the report"
      implementation: "the report's 'R command history' and 'R session info' sections, filled from the saved R history and devtools::session_info()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L130-L145, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L661-L692, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L698-L717"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L311-L321"
  defects:
    - summary: "Normalization is documented and coded to be able to impute values and expand the peptide table, but imputed values enter the intensity columns (and the exported tables) without any per-value marker; no user-facing documentation mentions this"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L808-L823"
    - summary: "doc/intro.md links the full Klaassen 2018 report to examples/data/Klaassen2018_pmid26931375_report.pdf, but the file in the repository is named dataset_Klaassen2018_pmid26931375_report.pdf (the link at intro.md line 336 uses the correct name)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L706-L708"
  not_run:
    - "No tool code, tests, examples or Docker images were installed or executed (per skill rules); report contents were verified by reading the Rmd template and the rendering code, not from a generated PDF."
    - "Whether the bundled normalization algorithms actually produce imputed values in practice was not verified by execution; the imputation remark rests on code comments and the full_join expansion logic in normalize_peptide_intensity_column()."
    - "Whether the example scripts reproduce the published results of Koopmans et al. 2022 could not be checked: the tool was not run and the publication was not downloaded (network restricted to cloning the tool's repositories)."
    - "The claim that legacy Docker containers allow re-running published analyses was read but not exercised."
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

qpda-review, from local plugin (skill directory <repository>/skills/qpda-review; commit not recorded).

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
- Commands run (all exit status 0):
  - `git init -q src/msdap` / `git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a` / `git -C src/msdap checkout -q --detach FETCH_HEAD` / `git -C src/msdap rev-parse HEAD`
  - `ls`, `wc`, `head`, `grep -rn`, `nl -ba` over src/msdap (R/, man/, doc/, inst/rmd/, tests/, examples/, README.md)
  - `unzip -l src/msdap/examples/data/dataset_Klaassen2018_pmid26931375.zip`, `file ...zip`
  - `env | grep -i "^PI_"`, `date +%Y-%m-%d`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP treats transparency as a first-class output: the pipeline never destroys data (raw intensities stay, every filter outcome becomes a parallel `intensity_*` column with NA marking failures), the whole `dataset` object is always saved, and a default PDF QC report embeds the executed R code, the run log and full session info. Both provenance criteria are met by the documented design; the one gap is standard G1.5: the repository ships example scripts and data for two published datasets but no code that reproduces the benchmark comparisons behind the tool's own publication, and the scripts hardcode the authors' local paths.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✓ | Raw values kept; each filter recorded per value as a parallel column with NA for failures; imputation not offered. See 1. |
| TRN-PRV-STEP | ✓ | Default PDF report records executed code (all parameters), run log and session/package versions; dataset.RData always saved. See 2. |
| TRN-STD-REPRO | ✗ | Example scripts + bundled data for two published analyses exist, but no code reproduces the paper's benchmark claims and the scripts hardcode local paths. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | found | [filter_dataset()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L199-L221), [print_available_filtering_results()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L88-L112), [dataset.RData save](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L268-L269), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L41-L50) |
| automated per-step visual QC | found | [generate_pdf_report()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L20-L50), [report QC section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L23-L33), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L311-L336) |
| analysis report (HTML or PDF) | found | [generate_pdf_report()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L148-L160) (PDF), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L17-L21) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| recording of the executed analysis code and software environment in the report | [report "R command history" and "R session info" sections](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L661-L717) |

# Details

## 1. TRN-PRV-VALUE: per-value history of filtering is recorded; imputation is not offered

The documented design of `filter_dataset()` is non-destructive per-value provenance: "For each of the filters (by group, all groups, by contrast) an extra column will be appended to the dataset$peptides table that contains the intensity data for all peptides that pass these filters (`name: intensity_<filter>`)", and values failing a filter "will have intensity value NA in the intensity_by_group column" (respectively all_group / by_contrast). The upstream `intensity` column with the original values is never overwritten by filtering, so each value's observed state is retained alongside its filtered state in every filter variant. `print_available_filtering_results()` labels these columns ("intensity" = "input data as-is", etc.), `export_protein_abundance_matrix()` writes one output file per `intensity*` column ("input data as-is (intensity) and filtered+normalized data"), and `analysis_quickstart()` always saves the complete dataset (all columns, all variants) to `dataset.RData` in the output directory.

Imputation is not a feature of MS-DAP: the README roadmap lists "implement various imputation approaches" as future work, and no imputation entry point exists. The "imputed" clause of the criterion is therefore vacuous for the tool's claimed design. One caveat, recorded under Defects noticed: the exported, documented `normalize_peptide_intensity_column()` contains code comments stating that normalization functions may impute and that the peptide tibble can be expanded by imputed rows; such values would enter the intensity columns without a marker. I could not verify by execution that any bundled normalization algorithm actually imputes, so this stays a code-level observation rather than part of the documented design.

- [filter_dataset documentation (roxygen)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L199-L221)
- [filter_dataset.Rd man page](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/filter_dataset.Rd#L41-L50)
- [print_available_filtering_results()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L88-L112)
- [dataset.RData always saved](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L268-L269)
- [per-variant protein abundance export](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L82-L92)
- [README roadmap (imputation not implemented)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L272-L274)

## 2. TRN-PRV-STEP: steps and parameters recorded with the output via the default PDF report

`analysis_quickstart()` defaults to `output_qc_report = TRUE` and renders `report.pdf` into the timestamped output directory, alongside `dataset.RData`, `samples.xlsx`, `differential_abundance_analysis.xlsx` and the abundance tables. The report template (inst/rmd/report.Rmd) records, in addition to the QC figures:

- the MS-DAP version in the report subtitle;
- a "log" section printing every pipeline log message (the global `log_` list filled by `append_log()`/`logger.default()` with message, type and timestamp);
- an "R command history" section: `generate_pdf_report()` saves the R command history to a temporary `.Rhistory`, subsets it from the last `import_dataset*` call (`subset_relevant_code_snippet_for_report()`) and pretty-prints it, "thereby automatically documenting the parameters/settings used" — this captures all `analysis_quickstart()` parameters and any custom steps;
- an "R session info" section with platform and all package versions, "to facilitate, in combination with the previous section, reproducibility".

The README states the PDF "includes documentation and information needed to reproduce results", and the intro vignette lists "information needed to reproduce results" among the report's building blocks. The design has one documented limitation: the code history only contains the full script if the user runs the script line-by-line rather than via `source()`; the report detects the `source()` case and prints a warning with instructions. Parameters are recorded in the report rather than inside the `dataset` object itself, but the criterion asks that steps and parameters be recorded *with the output*, which the output directory satisfies by default.

- [generate_pdf_report() entry point](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L20-L23)
- [history capture in generate_pdf_report()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L130-L145)
- [report log section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L617-L656)
- [report "R command history" section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L661-L692)
- [report "R session info" section](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L698-L717)
- [quickstart: report call and dataset.RData save](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L268-L287)
- [README claim](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L17-L21)

## 3. TRN-STD-REPRO (G1.5): example analyses ship with code, but the publication's benchmark claims are not reproducible from the repository

The tool's associated publication is Koopmans et al. 2022 (J Proteome Res, cited in README and inst/CITATION), which claims to "uncover optimal workflows in benchmark datasets and increased sensitivity in analysis of Alzheimer's biomarker". What the repository provides toward reproducing it:

- `examples/example_Klaassen2018_pmid26931375.R`: a complete `analysis_quickstart()` script for the Klaassen 2018 (Alzheimer's biomarker-related) dataset, with the full input bundle shipped in-repo (`examples/data/dataset_Klaassen2018_pmid26931375.zip` contains the MetaMorpheus tables, sample_metadata.xlsx, both FASTA files) and the resulting report PDF (`examples/data/dataset_Klaassen2018_pmid26931375_report.pdf`);
- `examples/example_OConnel2018_pmid29635916.R`: a complete script for the O'Connell 2018 benchmark dataset, but its inputs (MaxQuant evidence files, FASTA, `oconnel_samples.xlsx`) are not in the repository and the script points at author-local paths (`E:/DATA/PXD007683/...`);
- a Bader 2020 report PDF in `examples/data/`, but no analysis script;
- benchmark plotting functions (`plot_roc()`, `plot_true_false_positive_counts()`, `plot_benchmark_volcano()` in R/plot_benchmark.R) — but nothing in the repository calls them: no script drives the norm × DEA comparison grid whose results underpin the "optimal workflows" claim.

Both example scripts also hardcode the authors' local paths (`C:/VU/...`, `C:/temp`), so they do not run as shipped. The README additionally claims that versioned Docker containers let users "repeat a previously published analysis", which supports environment reproducibility but does not supply the missing benchmark code. G1.5 asks for *all* code necessary to reproduce the results forming the basis of the publication's performance claims; what is met is the code for two published example analyses (one fully data-complete), and what is not met is any executable route to the benchmark comparisons claimed in the paper, so the criterion is not met.

- [README citation of the associated publication](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L25-L30)
- [Klaassen 2018 example script](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/examples/example_Klaassen2018_pmid26931375.R#L1-L51)
- [O'Connell 2018 example script (external, non-repo paths)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/examples/example_OConnel2018_pmid29635916.R#L1-L16)
- [bundled example data (zip listing verified read-only)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/examples/data/dataset_Klaassen2018_pmid26931375.zip)
- [benchmark plotting functions with no driver script in the repository](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_benchmark.R#L13-L33)
- [README: legacy Docker containers for published analyses](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L232-L241)

# Defects noticed

- `normalize_peptide_intensity_column()` (exported and documented) contains comments stating that normalization functions may impute values and that the peptide tibble can be expanded by such imputed rows ([R/filter_peptides.R#L808-L823](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L808-L823)); these values would appear in the intensity columns and exported tables with no per-value observed/imputed marker, and no user-facing documentation mentions imputation. Whether any bundled normalization algorithm actually imputes was not verified (not run).
- `doc/intro.md` links the full Klaassen 2018 report to `/examples/data/Klaassen2018_pmid26931375_report.pdf` ([doc/intro.md#L706-L708](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L706-L708)), but the file in the repository is `examples/data/dataset_Klaassen2018_pmid26931375_report.pdf` (the earlier link at line 336 uses the correct name).

# Not run

- No tool code, tests, examples or Docker images were installed or executed (per skill rules); report contents were verified by reading the Rmd template and the rendering code, not from a generated PDF.
- Whether the bundled normalization algorithms actually produce imputed values in practice was not verified by execution; the imputation remark rests on code comments and the full_join expansion logic in `normalize_peptide_intensity_column()`.
- Whether the example scripts reproduce the published results of Koopmans et al. 2022 could not be checked: the tool was not run and the publication was not downloaded (network restricted to cloning the tool's repositories).
- The claim that legacy Docker containers allow re-running published analyses was read but not exercised.