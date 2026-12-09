---
title: "prolfqua — transparency: adversary review"
author: "AI-assisted adversary review (pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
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
      reason: "impute_from_model() adds per-cell `imputed`/`imputation_route` columns and remove_small_intensities() records 'values set to NA'/'features removed' events, retrievable via provenance(). See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "Record$add_step() records call, args, package versions, parents and UTC time per step; write_record() writes steps and events to JSON validated by a shipped schema. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "The performance-claim code lives in the sibling package prolfquabenchmark and the package's own SRR report marks G1.5 'partial'; I found no benchmark-reproduction code in the two reviewed repositories. See 3."
  feature_checks:
    - label: per-value filtering and imputation provenance
      outcome: "confirmed"
      reason: "All three cited implementations exist at the pinned commits and the vignette documents the imputed/imputation_route columns. See 4."
    - label: automated per-step visual QC
      outcome: "confirmed"
      reason: "QC_generator render methods and prolfqua get_plotter()/get_summariser() exist and the README documents the QC step. See 5."
    - label: analysis report (HTML or PDF)
      outcome: "confirmed"
      reason: "render_dea_reports() renders HTML Quarto reports and write_protein_boxplots() writes PDF; README line 9 describes the HTML report output. See 6."
  not_run:
    - "The companion package prolfquabenchmark was not cloned or inspected (not among the given components), so its contents could not be verified; the TRN-STD-REPRO verdict rests on the reviewed package's own documentation and SRR assessment, as in the report."
    - "Report rendering and tests were not executed; all checks are source reads at the pinned commits."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: prolfqua
> Part: transparency
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038; prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6.
- Session read: the session shows the reviewer cloned both repositories at the pinned commits, then read (only) the skill's own reference files, prolfqua `README.md`, `R/record_accessors.R`, `R/Record.R`, `R/LFQData.R`, `R/tidyMS_build_model.R`, `R/LFQDataPlotter.R`, `R/LFQDataSummariser.R`, `R/LFQDataTransformer.R`, `R/prolfqua-package.R`, `vignettes/ModelBasedImputation.Rmd`, `vignettes/QualityControlAndSampleSizeEstimation.Rmd`, `tests/testthat/test-Record.R`, `srr/standards-compliance.md`, `srr/srr-standards.md`, `AGENTS.md`, `inst/script/README.md`; prolfquapp `README.md`, `R/R6_QC_Abundances.R`, `R/quarto_report_helpers.R`, `R/R6_DEAReportGenerator.R`, `R/R6_AppConfiguration.R`, `R/report_provenance.R`, `R/report_helpers.R`, `vignettes/Grp2Analysis_V2_R6.qmd`, `vignettes/QC_ProteinAbundances_tabset.qmd`, plus grep/find/ls/wc scans of both trees, and finally wrote and edited `report.md`. Every file the report cites was opened in the session. Nothing of the tool was installed or executed.
- Prompt check: passed, quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt".
- Both repositories carry agent-instruction files (`AGENTS.md`/`CLAUDE.md` in each) and the prolfquapp README has a section "Using an LLM agent to set up the analysis"; these instructions were not followed, per the ground rules.

# Headline

All three verdicts are confirmed (two ✓, one ✗) and all three found features are confirmed; no false feature claims and no disputed verdicts. The session shows every cited evidence file was opened at the pinned commits, and only read-only inspection was done — nothing of the tool was installed or run. Both repositories contain agent-instruction files (AGENTS.md/CLAUDE.md) and a README section addressed to LLM agents; none of these instructions were followed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✓ | confirmed | Per-cell imputation marks and filtering events exist and are retrievable via provenance(); cited ranges match. See 1. |
| TRN-PRV-STEP | ✓ | confirmed | Record$add_step()/write_record() record steps with args, versions, parents, time and a JSON schema; tests assert it. See 2. |
| TRN-STD-REPRO | ✗ | confirmed | Performance-claim code is in the sibling prolfquabenchmark, not in the reviewed packages; the package's own SRR report marks G1.5 partial. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| per-value filtering and imputation provenance | confirmed | impute_from_model(), provenance() and remove_small_intensities() exist as described and the vignette documents the columns. See 4. |
| automated per-step visual QC | confirmed | QC_generator render methods, render_dea_reports() and prolfqua get_plotter()/get_summariser() exist; README documents the QC step. See 5. |
| analysis report (HTML or PDF) | confirmed | render_dea_reports() renders HTML reports and write_protein_boxplots() writes PDF; README describes HTML report output. See 6. |

# Details

## 1. TRN-PRV-VALUE: per-value imputation marks and filtering events

I re-checked every cited range at the pinned commit. `impute_from_model()` (tidyMS_build_model.R L715-740) builds the filled data with `imputed` and `imputation_route` columns selected per cell and records a "features imputed" event per route with reason and feature ids. `remove_small_intensities()` (LFQData.R L260-277) records "values set to NA" with affected ids, count, reason "intensity below <threshold>" and response, plus "features removed". The report's claim that log transforms record zeros becoming NA the same way is also true: LFQDataTransformer.R L251 records a "values set to NA" event. `settings()`/`provenance()` docs (record_accessors.R L3-30) describe exactly the columns the report lists, the "Analysis record" section (prolfqua-package.R L72-86) documents what is recorded, and test-Record.R L100-120 asserts the event fields for `remove_small_intensities`. The verdict ✓ is supported; the report's note that filtering history is at feature-id level, not per cell, is accurate.

- [impute_from_model() imputed/imputation_route columns and events](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L715-L740)
- [remove_small_intensities() records values set to NA and features removed](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277)
- [settings()/provenance() documented columns](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L30)
- [Tests assert provenance events](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L100-L120)

## 2. TRN-PRV-STEP: step history with parameters

`Record$add_step()` (Record.R L57-77) records call, encoded args, parents, per-step package versions and a UTC time. `write_record()` (record_accessors.R L259-275) writes `settings()` and `provenance()` to one JSON file with a `schema_version`, referencing `inst/schema/analysis_record.schema.json`, which exists in the clone. The test at test-Record.R L431-458 validates the written JSON against the schema for six result types and compares step/event counts with the in-memory tables. On the prolfquapp side, R6_DEAReportGenerator.R L183-186 calls `prolfqua::write_record()` per DEA run, and L354-370 stores provenance and configuration (including `processing_options`) in the SummarizedExperiment metadata; `parameters_table()` (R6_AppConfiguration.R L55-95) builds the processing-parameters table the report prints. The verdict ✓ is supported.

- [Record$add_step() records call, args, versions, parents, time](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L57-L77)
- [write_record() writes the JSON record](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L242-L275)
- [Schema-validation test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L431-L458)
- [prolfquapp writes the record per DEA run](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L183-L186)
- [prolfquapp parameters table](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L55-L95)

## 3. TRN-STD-REPRO: publication-reproduction code not in the package

I looked for what the reviewer might have missed: benchmark-reproduction code under other names or paths in either repository. The search found none — `inst/script/` contains only a README pointing at an IonStar example dataset, `make/` contains packaging files, and the vignettes do not compare against MSstats/msqrob2/proDA on benchmark data (the in-package ComparingMethods article compares prolfqua facades only). The Benchmarks section of prolfqua-package.R L6-10 states the Wolski et al. (2023) performance claims "are reproduced by the vignettes of the companion package prolfquabenchmark", and the `@srrstats {G1.5}` tag (prolfqua-package.R L179-181) documents the same limit. The package's own `srr/standards-compliance.md` L141 marks G1.5 "partial" with the gap "All code supporting publication performance claims is not included in this package", and the checklist in `srr/srr-standards.md` L20 leaves G1.5 unchecked. Since G1.5 asks that the software include all code necessary to reproduce the publication's performance-claim results, and that code lives outside both reviewed components, the ✗ verdict is supported by the documented design. (The content of prolfquabenchmark itself was not inspectable here; see Not run.)

- [Benchmarks section naming prolfquabenchmark](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L6-L10)
- [@srrstats G1.5 annotation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L179-L181)
- [SRR compliance report: G1.5 partial](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-compliance.md#L141)
- [SRR checklist: G1.5 unchecked](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/srr-standards.md#L20)

## 4. per-value filtering and imputation provenance: implementations and documentation

The cited implementation pieces all exist at the pinned commits: `impute_from_model()` adds `imputed` and `imputation_route` per cell and records "features imputed" events (tidyMS_build_model.R L715-740); `provenance()` returns the event table with `step_id`, `call`, `event`, `n`, `ids`, `reason`, `failure`, `response` (record_accessors.R L37-53); `remove_small_intensities()` records the filtering events (LFQData.R L260-277). The documentation link (ModelBasedImputation.Rmd L54-67) describes exactly the `imputed`/`imputation_route` columns and the three routes (`complete`, `fitted`, `lod_refit`), matching the code. The feature does what the label says.

- [impute_from_model() documented columns in the vignette](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L54-L67)
- [provenance() accessor](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L37-L53)

## 5. automated per-step visual QC: implementations and documentation

`QC_generator` (R6_QC_Abundances.R L4) defines `render_QC_protein_abundances()` (L194-210) and `render_sample_size_QC()` (L213-240), which render the QC and sample-size HTML reports — the cited range L192-235 shows both. On the prolfqua side `LFQData$get_plotter()`/`get_summariser()` exist (LFQData.R examples L45-46; LFQDataPlotter.R L44-48 documents the plotter). The documentation link (prolfquapp README.md L83-92) describes the QC generation step and its HTML/XLSX outputs. The feature exists and matches its label.

- [QC_generator render methods](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_QC_Abundances.R#L192-L240)
- [prolfqua plotter documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataPlotter.R#L44-L50)
- [README QC step](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L83-L94)

## 6. analysis report (HTML or PDF): implementations and documentation

`render_dea_reports()` (quarto_report_helpers.R L172 onward) renders the DEA, SE-tabset, DEA-QC and sample-size HTML reports; the cited range L172-237 shows the HTML rendering. `write_protein_boxplots()` (R6_DEAReportGenerator.R L265-278) opens a `pdf()` device and writes per-protein boxplots to a PDF file, so the "HTML or PDF" label is accurate for both formats. The documentation link (prolfquapp README.md L9) states the tool "generates HTML reports, Excel tables, rank files, SummarizedExperiment objects, and AnnData files". The feature exists and matches its label.

- [render_dea_reports() HTML rendering](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L172-L237)
- [write_protein_boxplots() PDF output](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L265-L278)
- [README report description](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9)

# Not run

- The companion package prolfquabenchmark was not cloned or inspected (it is not among the given components), so the actual existence and content of the benchmark-reproduction code could only be verified from the reviewed package's documentation and SRR assessment, as in the report.
- No tests, vignettes or report rendering were executed; all checks were source reads at the pinned commits, per the read-only ground rules.