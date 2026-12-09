---
title: "msdap — Transparency: adversary review"
author: "qpda adversary review operator (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: transparency
  reviewed_report:
    harness: pi (version not recorded in environment)
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "Raw intensities kept and every filter outcome stored as a parallel intensity_<filter> column with NA marking failures; dataset.RData always saved; imputation is not a documented feature. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "The default PDF report records the executed R history, the run log, the MS-DAP version and full session/package info, and dataset.RData is always written. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "Example scripts exist for two published analyses but both hardcode author-local paths, and no script in the repository drives the norm x DEA benchmark grid behind the paper's 'optimal workflows' claim. See 3."
  feature_checks:
    - label: per-value filtering and imputation provenance
      outcome: "confirmed"
      reason: "filter_dataset() writes parallel intensity_<filter> columns while the raw intensity column is kept; print_available_filtering_results() and the dataset.RData save are present. Imputation provenance is vacuous since imputation is not offered. See 4."
    - label: automated per-step visual QC
      outcome: "confirmed"
      reason: "generate_pdf_report() is called by analysis_quickstart() when output_qc_report = TRUE (default) and the report.Rmd QC section covers identification, completeness, retention time, replicate variation and PCA. See 5."
    - label: analysis report (HTML or PDF)
      outcome: "confirmed"
      reason: "generate_pdf_report() renders report.Rmd to report.pdf (pdf_document output; no HTML variant). The cited L148-L160 shows the render setup, with the actual rmarkdown::render to report.pdf at L175. See 6."
    - label: recording of the executed analysis code and software environment in the report
      outcome: "confirmed"
      reason: "The report's 'R command history' and 'R session info' sections exist and are filled from the saved R history and devtools::session_info(); this is not covered by an existing transparency row. See 7."
  not_run:
    - "No tool code, tests, examples or Docker images were installed or executed (per skill rules); all evidence verified by read-only inspection."
    - "Whether any bundled normalization algorithm actually produces imputed values was not verified by execution; the imputation remark rests on code comments and the full_join expansion logic in normalize_peptide_intensity_column()."
    - "Whether the example scripts reproduce the published results of Koopmans et al. 2022 could not be checked (the tool was not run and the publication was not downloaded)."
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

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
- Session read: the reviewer cloned msdap, then ran read-only `ls`, `wc`, `head`, `grep -rn`, `nl -ba`, `unzip -l` over `src/msdap` (R/, man/, doc/, inst/rmd/, tests/, examples/, README.md). It opened the filter_dataset roxygen, man/filter_dataset.Rd, dea.R print_available_filtering_results, export_data_tables.R, quickstart.R (dataset.RData save and report call), report_as_rmarkdown.R (history capture and render), report.Rmd (log, R command history, session info, QC, output format), README.md, doc/intro.md, doc/userguide.md, plot_benchmark.R, and the two example scripts. It did not install or execute the tool. The session's final message and the report's Method section agree.
- Prompt check: passed, quoted from input/prompt_check.txt.

# Headline

All three verdicts (TRN-PRV-VALUE ✓, TRN-PRV-STEP ✓, TRN-STD-REPRO ✗) are confirmed against the code at the pinned commit, and all three found features plus the one new feature are confirmed; no false feature claims. The report is therefore substantively accurate on verdicts and features. Two caveats: (a) verdict TRN-PRV-VALUE rests on the documented design while the report itself flags that normalization can impute via `normalize_peptide_intensity_column()`; and (b) the report's second "Defect noticed" is factually inverted — the Klaassen report PDF in `examples/data/` is named `Klaassen2018_pmid26931375_report.pdf` (which exists), and it is intro.md line 336, not line 706-708, that links to the non-existent `dataset_Klaassen2018_pmid26931375_report.pdf`.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✓ | confirmed | Raw `intensity` kept; each filter stored as a parallel `intensity_<filter>` column with NA for failures; dataset.RData always saved; imputation not a documented feature. See 1. |
| TRN-PRV-STEP | ✓ | confirmed | Default PDF report records executed R history, run log, version and session info; dataset.RData always written. See 2. |
| TRN-STD-REPRO | ✗ | confirmed | Two example scripts hardcode author-local paths; no script drives the benchmark comparison grid behind the paper's performance claims. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| per-value filtering and imputation provenance | confirmed | Implementation and documentation exist at the pinned commit; imputation provenance is vacuous because imputation is not offered. See 4. |
| automated per-step visual QC | confirmed | generate_pdf_report() called by default and the report.Rmd QC section covers the claimed figures. See 5. |
| analysis report (HTML or PDF) | confirmed | Renders report.Rmd to report.pdf (pdf_document; no HTML variant). See 6. |
| recording of the executed analysis code and software environment in the report | confirmed | R command history + R session info sections exist; not covered by an existing transparency row. See 7. |

# Details

## 1. TRN-PRV-VALUE: confirmed

The documented design is non-destructive per-value provenance. `filter_dataset()` roxygen (R/filter_peptides.R#L199-L221) and the man page (man/filter_dataset.Rd#L41-L50) state that for each filter an extra `intensity_<filter>` column is appended and failing values are set to NA. The implementation appends `intensity_by_group_*`, `intensity_all_group`, `intensity_all_group_withexclude` and `intensity_<contrast>` columns while the raw `intensity` column is left intact (R/filter_peptides.R#L320-L345, #L386-L389). `print_available_filtering_results()` (R/dea.R#L88-L112) labels the variants, `export_protein_abundance_matrix()` writes one file per `intensity*` column (R/export_data_tables.R#L82-L92), and `analysis_quickstart()` always saves `dataset.RData` (R/quickstart.R#L268-L269). The README roadmap lists imputation as future work (README.md#L272-L274), so imputation is not a user-facing feature.

Counter-evidence check: the report itself notes that `normalize_peptide_intensity_column()` (R/filter_peptides.R#L808-L823) contains comments stating normalization may impute and can expand the peptide tibble; those values would enter the intensity columns without a marker. This is a genuine caveat but the report places it in the Defects list and could not confirm by execution that any bundled algorithm actually imputes. Given the verdict judges the documented design, the ✓ is supported. Confirmed, with the imputation caveat recorded.

## 2. TRN-PRV-STEP: confirmed

`analysis_quickstart()` defaults to `output_qc_report = TRUE` (R/quickstart.R#L134) and calls `generate_pdf_report()` (R/quickstart.R#L286). `generate_pdf_report()` saves the R command history to a temporary `.Rhistory` (R/report_as_rmarkdown.R#L130-L145), and the report template renders a "log" section (inst/rmd/report.Rmd#L617-L656), an "R command history" section (inst/rmd/report.Rmd#L661-L692), and an "R session info" section built from `devtools::session_info()` (inst/rmd/report.Rmd#L698-L717), with the MS-DAP version in the subtitle (report.Rmd#L3). The README states the PDF "includes documentation and information needed to reproduce results" (README.md#L17-L21). The `source()` limitation the report describes is present (report.Rmd#L689-L691). Confirmed.

## 3. TRN-STD-REPRO: confirmed

The paper (Koopmans et al. 2022) is cited in README.md#L25-L30 and claims to "uncover optimal workflows in benchmark datasets". The repository provides `examples/example_Klaassen2018_pmid26931375.R` (hardcoded `C:/VU/...`/`C:/temp` paths), `examples/example_OConnel2018_pmid29635916.R` (hardcoded `E:/DATA/PXD007683/...` paths), bundled Klaassen data in `examples/data/dataset_Klaassen2018_pmid26931375.zip` (verified: MetaMorpheus tables, sample_metadata.xlsx, both FASTA files), and a Bader 2020 report PDF with no script. `R/plot_benchmark.R` defines `plot_roc()` and `plot_benchmark_volcano()` but a grep across all `.R`/`.Rmd`/`.md` files shows no script calls them; there is no norm × DEA comparison-grid driver. The README Docker claim (README.md#L232-L241) addresses environment reproducibility, not the missing benchmark code. The ✗ for G1.5 is therefore supported. Note the report's section-3 text names the bundled Klaassen report as `dataset_Klaassen2018_pmid26931375_report.pdf`, which is the wrong filename (see defect note below); this does not change the verdict.

## 4. per-value filtering and imputation provenance: confirmed

The implementation and documentation cited all exist at the pinned commit and do what the label says for the filtering half. The label bundles "imputation provenance"; since the tool does not impute as a documented feature, that half is vacuous, which the report states. Confirmed.

## 5. automated per-step visual QC: confirmed

`generate_pdf_report()` (R/report_as_rmarkdown.R#L20-L50) is called by `analysis_quickstart()` when `output_qc_report = TRUE` (the default), and the QC section of report.Rmd (inst/rmd/report.Rmd#L23-L33) lists number of peptides/proteins, completeness, retention time, replicate reproducibility and PCA. Documentation is present (doc/intro.md#L311-L336, README.md#L17-L21). Confirmed.

## 6. analysis report (HTML or PDF): confirmed

`generate_pdf_report()` renders `inst/rmd/report.Rmd`; the report YAML specifies `pdf_document` (inst/rmd/report.Rmd#L1-L13) and `rmarkdown::render(..., output_file = "report.pdf", ...)` produces `report.pdf` in the output directory. The cited R/report_as_rmarkdown.R#L148-L160 shows the render setup; the actual render call is at L175. No HTML variant is found. Confirmed; the citation range is slightly imprecise but the feature exists.

## 7. recording of the executed analysis code and software environment in the report: confirmed

The report template has "R command history" (inst/rmd/report.Rmd#L661-L692) and "R session info" (inst/rmd/report.Rmd#L698-L717) sections, filled from the saved R history and `devtools::session_info()`. Documentation is present (doc/intro.md#L311-L321). This capability is not covered by the existing transparency rows (per-value filtering/imputation provenance, automated per-step visual QC, analysis report), so it is a legitimate new feature, not a duplicate. The label is neutral. Confirmed.

# Not run

- No tool code, tests, examples or Docker images were installed or executed (per skill rules); all evidence verified by read-only inspection.
- Whether any bundled normalization algorithm actually produces imputed values was not verified by execution; the imputation remark rests on code comments and the full_join expansion logic in `normalize_peptide_intensity_column()`.
- Whether the example scripts reproduce the published results of Koopmans et al. 2022 could not be checked (the tool was not run and the publication was not downloaded).

# Note on a defect claim in the reviewed report

The report's second "Defect noticed" is factually inverted. The report states that `doc/intro.md` links the Klaassen report to `/examples/data/Klaassen2018_pmid26931375_report.pdf` but "the file in the repository is named `dataset_Klaassen2018_pmid26931375_report.pdf` (the link at intro.md line 336 uses the correct name)". Verified reality: `examples/data/` contains `Klaassen2018_pmid26931375_report.pdf` (exists) and `dataset_Klaassen2018_pmid26931375.zip`; there is no `dataset_Klaassen2018_pmid26931375_report.pdf`. Line 708 links to `Klaassen2018_pmid26931375_report.pdf` (correct), while line 336 links to the non-existent `dataset_Klaassen2018_pmid26931375_report.pdf` (broken). The defect, if any, is the reverse of what the report states. This is a defect-claim error, not a verdict or feature outcome, so it does not alter the checks above; it is recorded for accuracy.
