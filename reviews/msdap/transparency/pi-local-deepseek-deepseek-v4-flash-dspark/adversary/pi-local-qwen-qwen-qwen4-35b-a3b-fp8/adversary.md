---
title: "msdap — Transparency: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msdap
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
      reason: "All cited ranges match at the pinned commit; no per-value filtered/imputed flag exists anywhere in the output and imputation is unmarked. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "The cited report.Rmd sections record filtering approach, normalization algorithm, thresholds, command history, session info and version with the output. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "The publication makes performance claims and the repository ships only example scripts with author-specific absolute paths plus one dataset; no reproduction code. See 3."
  feature_checks:
    - label: automated per-step visual QC
      outcome: "confirmed"
      reason: "report.Rmd renders automated QC plot sections per processing stage and intro.md documents the QC report. See 4."
    - label: analysis report (HTML or PDF)
      outcome: "confirmed"
      reason: "generate_pdf_report() produces the analysis report documented in the README; only a PDF format exists (no HTML output), which still satisfies the label's disjunction. See 5."
  not_run:
    - "The feature 'per-value filtering and imputation provenance' has status 'unclear' in the report and was not checked, per the skill (only found and new features are checked)."
    - "The bundled example report PDFs (examples/data/*.pdf) are binary; their rendered contents were not inspected."
    - "The Klaassen2018 dataset zip (examples/data/dataset_Klaassen2018_pmid26931375.zip) was not extracted or analysed."
    - "The associated publication (doi 10.1021/acs.jproteome.2c00513) was not fetched; the existence of performance claims rests on the README.md and inst/CITATION text in the repository."
    - "The tool's code, tests and build were not installed or executed, per the adversary ground rules; all checks are read-only source inspection."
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
- Session read: the reviewer read the qpda-review skill references (partlist.yaml, report-template.md, criteria.md, features.md, standards/general.md), cloned msdap, and read DESCRIPTION, README.md, R/report_as_rmarkdown.R, inst/rmd/report.Rmd (several ranges), R/export_data_tables.R, R/filter_peptides.R (ranges 1–120, 260–300, 790–840, plus 200–360), R/util_normalization.R, R/quickstart.R (ranges 1–200, 200–320), R/dataset.R (100–165), R/plot_variance_explained.R, doc/intro.md (ranges 290–330, 330–420, 700–722), doc/userguide.md (130–170, 240–300), the testthat tests, both example scripts, man pages, inst/CITATION, R/plot_benchmark.R (1–50), R/util_generic.R, R/util_log.R, R/util_rmarkdown.R; ran `unzip -l` on the example dataset zip, `find`/`grep` searches for benchmark/imputation/provenance code, `env | grep PI_` and `pi --version`; validated its own report YAML with python3/ruby; wrote and edited report.md. Nothing of msdap was installed or executed; no instructions to reviewers or AI agents were found in the repository text.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts are confirmed (2 disputed would-be refutations found no counter-evidence) and no false feature claims were found among the two found features; the report has no new features. Every cited evidence link was opened by the review session, the cited line ranges match the code at the pinned commit, and the session ran only read-only inspection commands — it never installed or executed the tool. One caveat noted in See 5: the "analysis report (HTML or PDF)" feature exists only as a PDF; the reviewer's own grep for HTML support returned nothing, but the disjunctive label is still satisfied by the PDF report.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | All cited ranges match; no per-value filtered/imputed flag exists and imputation is unmarked. See 1. |
| TRN-PRV-STEP | ✓ | confirmed | The cited report.Rmd sections record steps, parameters, command history and session info with the output. See 2. |
| TRN-STD-REPRO | ✗ | confirmed | Performance claims exist in README/CITATION; only author-path example scripts and one dataset ship, no reproduction code. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| automated per-step visual QC | confirmed | Automated QC plot sections exist in report.Rmd per processing stage and are documented in intro.md. See 4. |
| analysis report (HTML or PDF) | confirmed | The analysis report exists via generate_pdf_report() and is documented; PDF-only, which satisfies the label's disjunction. See 5. |

# Details

## 1. TRN-PRV-VALUE: no per-value filtered/imputed provenance

I re-opened every cited range at the pinned commit. `check_valid_tibble_peptides` requires `intensity`, `detect` and `isdecoy` and validates `detect` as logical (dataset.R L105–146), so an observed state is recorded. The by-group filter copies `intensity` into `intensity_by_group_*` and masks failing values to `NA` while keeping the raw column (filter_peptides.R L317–349); the all-group filter does the same for `intensity_all_group` (L333–346). The comment at filter_peptides.R L808–809 confirms normalisation "can actually EXPAND the peptide tibble" via imputation, and L820–823 only invalidates the cache — no imputation flag is stored. `plot_variance_explained.R` L117–124 replaces the whole protein matrix with `missForest::missForest(...)$ximp` without identifying imputed cells. Both export functions write only the intensity columns to TSV (export_data_tables.R L82–115, L129–158). My adversarial searches (`grep -rn -i` for imputed/provenance/filtered-flag terms across R/) found no per-value flag anywhere. The ✗ verdict stands: the imputed state is not recorded and the filtered state is only implicit.

- [filter_peptides.R L317-L349](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L317-L349)
- [dataset.R L105-L146](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L105-L146)
- [plot_variance_explained.R L117-L124](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L117-L124)

## 2. TRN-PRV-STEP: steps and parameters recorded with the output

I re-opened all cited ranges of inst/rmd/report.Rmd. L1–13: the YAML header records the MS-DAP version via `msdap::msdap_version()` in the subtitle. L344: the narrative states the user-specified filtering rules were applied per sample group and the remaining peptides normalised with `norm_algorithm`. L484–502: per contrast, the report prints the peptide filtering approach, additional regression variables, the number of peptides/proteins remaining, the q-value threshold and the log2 foldchange threshold. L660–692: the "R command history" section includes the pipeline script's history commands ("automatically documenting the parameters/settings used"), with a documented caveat that `source(...)` defeats it. L697–723: the "R session info" section prints platform and package versioning. The reviewer opened every one of these ranges (session calls 18, 20, 21). I found no counter-evidence; the ✓ verdict stands. The report's own caveat about interactive RStudio use is a documented design limitation, not an undocumented gap, so the scope rule does not apply.

- [report.Rmd L660-L692](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L660-L692)
- [report.Rmd L484-L502](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L484-L502)
- [report.Rmd L1-L13](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L1-L13)

## 3. TRN-STD-REPRO: no reproduction code for the publication's claims

G1.5 requires the software to include all code necessary to reproduce results forming the basis of performance claims in associated publications. README.md L25–31 and inst/CITATION both tie the tool to Koopmans et al. 2022, whose title claims "optimal workflows in benchmark datasets and increased sensitivity in analysis of Alzheimer's biomarker" — performance claims. I re-opened the cited ranges: both example scripts hard-code author-specific absolute paths (`C:/VU/code/R/msdap/docker/temp/...` in example_Klaassen2018 L6–11; `E:/DATA/PXD007683/...` in example_OConnel2018 L6–13), so they are not portable reproductions. `ls examples/data/` confirms only one dataset zip plus three report PDFs. intro.md L700–722 offers full-report PDFs for Klaassen, O'Connel and Bader datasets — none is the publication's Alzheimer's biomarker dataset. plot_benchmark.R L13–50 contains only plotting helpers (`plot_roc`, `plot_benchmark_volcano`). My own `find` for benchmark-related files returned nothing beyond these helpers and their man page. The ✗ verdict stands.

- [README.md L25-L31](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L25-L31)
- [example_Klaassen2018_pmid26931375.R L6-L11](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/examples/example_Klaassen2018_pmid26931375.R#L6-L11)
- [plot_benchmark.R L13-L50](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_benchmark.R#L13-L50)

## 4. automated per-step visual QC: exists and is documented

The evidence range inst/rmd/report.Rmd L160–223 shows automated QC visualisation sections — abundance distributions, retention-time distributions and per-sample effects, and variation among replicates (including 'input' vs 'normalized' panels that compare data before and after normalisation, L223) — generated programmatically from the dataset. The documentation link doc/intro.md L311–329 describes the QC report and its building blocks. The wiring exists: `analysis_quickstart` defaults `output_qc_report = TRUE` (quickstart.R L134) and calls `generate_pdf_report()` when set (L285–286). The session shows the reviewer read all of these (calls 16, 27–29, 37, 61, 74). The feature is confirmed.

- [report.Rmd L160-L223](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L160-L223)
- [intro.md L311-L329](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L311-L329)

## 5. analysis report (HTML or PDF): PDF only, but the label's disjunction is met

The evidence range R/report_as_rmarkdown.R L148–192 shows `generate_pdf_report()` copying inst/rmd/report.Rmd to a temp dir and rendering `report.pdf` via `rmarkdown::render`; the documentation link README.md L17–21 describes the comprehensive QC/analysis report. The template's only output is `pdf_document` (report.Rmd L4–10) and `inst/rmd/` contains a single template, so no HTML report exists — the reviewer's own `grep -i "html"` over report_as_rmarkdown.R and report.Rmd returned nothing (session call 54). Since the label is disjunctive ("HTML or PDF") and an analysis report in PDF exists and is documented, I mark the feature confirmed, but the HTML alternative is unimplemented and a reader could take the label as claiming both formats.

- [report_as_rmarkdown.R L148-L192](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/report_as_rmarkdown.R#L148-L192)
- [README.md L17-L21](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/README.md#L17-L21)

# Not run

- The feature "per-value filtering and imputation provenance" has status "unclear" in the report and was not checked, per the skill (only found and new features are checked).
- The bundled example report PDFs (examples/data/*.pdf) are binary; their rendered contents were not inspected.
- The Klaassen2018 dataset zip was not extracted or analysed.
- The associated publication (doi 10.1021/acs.jproteome.2c00513) was not fetched; the existence of performance claims rests on the README.md and inst/CITATION text in the repository.
- The tool's code, tests and build were not installed or executed, per the adversary ground rules; all checks are read-only source inspection.