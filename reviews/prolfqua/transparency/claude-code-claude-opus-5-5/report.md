---
title: "prolfqua — Transparency: AI-assisted part review"
author: "person accountable not recorded (AI-assisted, claude-code version not recorded / claude-opus-5-5)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prolfqua
  part: transparency
  components:
    - name: prolfqua
      repository: https://github.com/fgcz/prolfqua
      version: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
      commit: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
    - name: prolfquapp
      repository: https://github.com/prolfqua/prolfquapp
      version: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
      commit: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "Imputed cells are flagged per value by impute_from_model(), but filtering is recorded only as feature ids and counts, and the prolfquapp outputs keep imputation only as a per-feature summary and a filled matrix, not a per-value flag. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "Every prolfqua result carries a step record (call, arguments, parent steps, package versions, time) that prolfquapp writes as <name>_analysis_record.json next to the results, plus configurations in the SummarizedExperiment metadata and minimal.yaml. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "Code reproducing the JPR 2023 performance claims is not in either component; the package only points to the separate prolfquabenchmark package, and its own compliance report rates G1.5 partial. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: "unclear"
      implementation: "prolfqua::impute_from_model() (per-value `imputed` column and `imputation_route`); prolfqua::provenance() events \"values set to NA\", \"features removed\", \"features imputed\"; prolfquapp SummarizedExperiment assay imputedData and rowData block imputation"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L750-L771"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L621-L657"
      note: "Imputation is flagged per value (impute_from_model() adds a logical `imputed` column per cell), but removal is recorded per feature: remove_small_intensities() records the feature ids and the number of values set to NA, not which sample cells. The prolfquapp output keeps only a per-feature imputation summary. The code partly matches the row."
    - label: automated per-step visual QC
      status: "found"
      implementation: "prolfquapp DEA run (prolfqua_dea.sh → render_dea_reports()) renders Grp2Analysis_V2_R6.html (raw vs normalized intensity densities, missing-value heatmap, CV), DiffExpQC_R6_tabset.html (missingness, variance before/after normalization, fold-change and p-value diagnostics) and QCandSSE_tabset.html; LFQDataAggregator$write_plots() for aggregation plots"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L172-L248"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/DiffExpQC_R6_tabset.qmd#L88-L189"
    - label: analysis report (HTML or PDF)
      status: "found"
      implementation: "prolfqua_dea.sh / prolfqua_qc.sh CLI; render_dea_reports() renders Quarto HTML reports"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L22-L66"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L83-L131"
  new_features:
    - label: "machine-readable processing record (steps, parameters, versions, dropped items) as JSON"
      implementation: "prolfqua::settings(), prolfqua::provenance(), prolfqua::write_record(); written by prolfquapp DEAReportGenerator$write_DEA()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L259-L290"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L30"
  defects:
    - summary: "The package's own standards documents disagree on G1.5: standards-assessment.tsv rates it met, standards-compliance.md rates it partial."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-compliance.md#L141"
  not_run:
    - "Nothing was executed: reports, analysis_record.json and SummarizedExperiment contents were traced from code, vignettes and tests, not generated."
    - "The companion repository prolfquabenchmark (named as the code reproducing the publication claims) was not a listed component and was not cloned or inspected."
    - "The JSON schema inst/schema/analysis_record.schema.json was not read in full."
    - "Harness version could not be determined without running non-inspection commands."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: transparency
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (qpda-partlist-review) at an unknown commit.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run (all exit status 0):
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD` (the same for prolfquapp; chained with `&&` rather than run as separate commands)
  - `ls` of the repository roots, `R/`, `vignettes/`, `tests/testthat/`, `inst/`
  - `nl -ba` of `src/prolfquapp/R/report_provenance.R`, `src/prolfqua/R/record_accessors.R`, `src/prolfquapp/R/quarto_report_helpers.R`; `nl -ba … | sed -n` ranges of `src/prolfqua/R/LFQData.R`, `R/Record.R`, `R/tidyMS_build_model.R`, `R/LFQDataAggregator.R`, `README.md`, `tests/testthat/test-Record.R`, `src/prolfquapp/R/R6_DEAReportGenerator.R`, `R/R6_ProteinDataPrep.R`, `R/cmd_helpers.R`, `README.md`, `vignettes/Grp2Analysis_V2_R6.qmd`
  - `grep -n` / `grep -rn` for `provenance`, `imputed`, `write_record`, `record`, `benchmark`, `G1.5`, `sessionInfo`, report headings, in both repositories
  - `cat src/prolfqua/inst/script/README.md`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua builds transparency into its data model: every result carries a record of the steps that produced it (call, arguments, package versions) and of events (values set to NA, features removed or imputed, failed fits). prolfquapp writes that record as JSON next to the results and renders HTML reports with QC plots, a parameters table and session info. Step-level provenance is met. Per-value history is not: imputed cells are flagged per value only within prolfqua's `impute_from_model()`, and filtering is recorded per feature. Code reproducing the publication claims sits outside both components.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Imputed cells are flagged per value by `impute_from_model()`. Filtering is recorded only as feature ids and counts, and the app output keeps only a per-feature imputation summary. See 1. |
| TRN-PRV-STEP | ✓ | Step record (call, args, parents, versions, time) is written as `_analysis_record.json` with the results, plus configurations in SE metadata and `minimal.yaml`. See 2. |
| TRN-STD-REPRO | ✗ | Publication-reproduction code is not in either component, only a pointer to prolfquabenchmark; the package's own compliance report rates G1.5 partial. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | unclear | [`impute_from_model()` per-cell `imputed` flag](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L750-L771), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L621-L657). Imputation is per value, but [`remove_small_intensities()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277) records only feature ids and a count of values set to NA, so the row is only partly matched |
| automated per-step visual QC | found | [`render_dea_reports()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L172-L248), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/DiffExpQC_R6_tabset.qmd#L88-L189) |
| analysis report (HTML or PDF) | found | [`.render_quarto_doc_report()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L22-L66), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L83-L131) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| machine-readable processing record (steps, parameters, versions, dropped items) as JSON | [`settings()` / `provenance()` / `write_record()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L259-L290), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L30) |

# Details

## 1. TRN-PRV-VALUE: per-value history only for model-based imputation

`impute_from_model()` returns an LFQData with one row per feature × sample, a logical `imputed` column that is TRUE for a filled cell, and the feature's `imputation_route`. `.fill_missing_response()` sets `rows$imputed <- missing & !is.na(response)` per cell, and the record gets a "features imputed" event per route. This is per-value imputation provenance, documented in the roxygen and covered by `test-impute_from_model.R`.

Filtering is not recorded per value. `remove_small_intensities()` records a "values set to NA" event whose `ids` are the feature keys (`.key_ids(before[small, ], features)`) with `n` = number of cells, so the record does not say which sample cells were removed. Other filters (`.remove_rows`, `filter_proteins_by_peptide_count`) record removed feature ids. The `Record$record()` event schema stores `ids` and a count, with no sample dimension. In the prolfquapp output, `.imputed_assay()` stores the filled matrix (`imputedData`) and a per-feature summary (`n_observed`, `n_imputed`, `route`) and drops the per-cell `imputed` flag. The contrast table marks LOD imputation per feature × contrast (`estimate_type`). The observed-vs-imputed status of a cell can be derived by comparing `transformedData` with `imputedData`, but it is not recorded, and filtered values have no per-value trace. The criterion is met for imputation within prolfqua and not met for filtering or for the app outputs.

- [`.fill_missing_response()` per-cell flag](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L750-L771)
- [`impute_from_model()` docs and output columns](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L621-L741)
- [`remove_small_intensities()` records feature ids and count](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277)
- [`Record$record()` event fields](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L82-L112)
- [`.key_ids()` joins only key columns](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L212-L229)
- [prolfquapp `.imputed_assay()`: per-feature summary only](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L423-L443)
- [report documents `estimate_type` per estimate](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L412-L430)

## 2. TRN-PRV-STEP: step record travels with the output

`Record` keeps one row per step with `step_id`, `call`, `args`, `parents`, `versions` (R, prolfqua and given packages) and `time`. Every LFQData-changing method continues the input's record and adds a step (`.derive()`), and the aggregator, transformer and model functions do the same. `settings()` and `provenance()` expose the record, and `write_record()` writes it as versioned JSON. A test checks that every result type writes schema-valid JSON whose step and event counts match `settings()` and `provenance()`. In prolfquapp, `DEAReportGenerator$write_DEA()` writes `<fname>_analysis_record.json` next to the XLSX. `make_SummarizedExperiment()` stores the raw and transformed analysis configurations, the contrast configuration, the processing options, the formula and contrasts in the metadata. `write_dea_run_outputs()` writes the full run configuration as `minimal.yaml` and copies the inputs. The HTML report shows a processing-parameters table, a provenance table (inputs, software, model, prolfquapp version) and `sessionInfo()`.

- [`Record` documentation and `add_step()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L20-L80)
- [`.step_versions()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L181-L191)
- [`LFQData` `.derive()` continues the record](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L61-L75)
- [`settings()` / `provenance()` / `write_record()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L290)
- [test: write_record validates against schema](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L431-L458)
- [prolfquapp writes `_analysis_record.json`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L119-L188)
- [SE metadata with configurations](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L339-L371)
- [`minimal.yaml` and copied inputs](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L420-L427)
- [report parameters table](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L80-L94)
- [report provenance fields](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_provenance.R#L79-L113)

## 3. TRN-STD-REPRO: publication-reproduction code is external

G1.5 asks the software to include all code needed to reproduce the results behind performance claims in associated publications. The prolfqua package documentation ("Benchmarks" section, `@srrstats {G1.5}`) says that the Wolski et al. (2023, J Proteome Res) performance claims are reproduced by the vignettes of the companion package prolfquabenchmark, which is neither of the reviewed components. The package's own `srr/standards-compliance.md` rates G1.5 "partial": "All code supporting publication performance claims is not included in this package". No benchmark or publication-reproduction scripts were found in either component (`inst/script` holds only a data README). The design meets the standard only by reference, so the verdict is ✗.

- [`?prolfqua` Benchmarks section](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L6-L10)
- [`@srrstats {G1.5}` note](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L179-L182)
- [compliance report: G1.5 partial](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-compliance.md#L49)
- [compliance table row G1.5](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-compliance.md#L141)
- [README points to prolfquabenchmark](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.md#L273-L277)

# Defects noticed

- The package's standards documents disagree on G1.5: [`srr/standards-assessment.tsv`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-assessment.tsv#L8) rates it "met", [`srr/standards-compliance.md`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-compliance.md#L141) rates it "partial".
- Not a defect but noted per the review rules: both repositories contain `AGENTS.md`/`CLAUDE.md` files with instructions addressed to AI coding agents (development conventions such as updating NEWS.md). They were treated as material, not followed.

# Not run

- Nothing was executed: reports, `analysis_record.json` and SummarizedExperiment contents were traced from code, vignettes and tests, not generated.
- The companion repository prolfquabenchmark, named as the code reproducing the publication claims, was not a listed component and was not cloned or inspected.
- The JSON schema `inst/schema/analysis_record.schema.json` was not read in full.
- The harness version could not be determined without running non-inspection commands.
