---
title: "prolfqua — Transparency: AI-assisted part review"
author: "AI-assisted part review (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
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
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✓"
      reason: "The output records per-value imputation provenance and event-level filtering provenance. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "settings() records every step and its parameters; write_record() writes steps and events to JSON. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "Code reproducing the publication's performance claims lives in the companion package prolfquabenchmark, not in this package; the package's own SRR compliance report marks G1.5 as partial. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: "found"
      implementation: "impute_from_model() (adds `imputed` and `imputation_route` per cell); provenance() for filtering events; remove_small_intensities() records 'values set to NA' / 'features removed'"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L714-L740"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L54-L67"
      note: ""
    - label: automated per-step visual QC
      status: "found"
      implementation: "LFQData$get_plotter() / get_summariser() in prolfqua; QC_generator (render_QC_protein_abundances, render_sample_size_QC) and render_dea_reports() in prolfquapp"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_QC_Abundances.R#L192-L235"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L83-L92"
      note: ""
    - label: analysis report (HTML or PDF)
      status: "found"
      implementation: "render_dea_reports() (Quarto HTML reports) and write_protein_boxplots() (PDF) in prolfquapp"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L172-L237"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9"
      note: ""
  new_features: []
  defects:
    - summary: "The roxygen @srrstats {G1.5} annotation presents G1.5 as addressed (with a noted limit) while the package's own SRR compliance report marks it 'partial' (code for the publication's performance claims is not included)."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-compliance.md#L141"
    - summary: "Both repositories carry agent-instruction files (AGENTS.md/CLAUDE.md) and the prolfquapp README has a section addressed to LLM agents; these were not followed."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L13-L17"
  not_run:
    - "Nothing was installed or executed; tests, vignettes and rendering were read, not run."
    - "The companion package prolfquabenchmark (cited as the code reproducing the publication's performance claims) is not among the given components and was not cloned or inspected."
    - "The rendered HTML/PDF report outputs were not produced or inspected, as rendering requires executing prolfquapp."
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

qpda-review, from local plugin `<repository>/skills/qpda-review`.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038; prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6.
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD` → `2e5aca0ad442a849670ff4ea53c08882c1c2f038` (exit 0)
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD` → `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (exit 0)
  - Read-only inspection only: `ls`, `grep`, `rg`, `find`, `wc`, `nl -ba`, `sed -n`. Nothing of the tool was installed or executed.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The `transparency` part covers what a user can see and trace about how their data was processed. prolfqua attaches a provenance record to every result — `settings()` lists each processing step with its arguments and package versions, and `provenance()` lists the events (values set to NA, features removed, features imputed) with the affected ids and reason — while `impute_from_model()` marks every imputed cell in the data itself. The companion `prolfquapp` turns this into automated QC and differential-expression HTML/PDF reports that also print the processing parameters and report provenance. The value-history and step-history criteria are met; the publication-reproducibility criterion is not fully met, because the code reproducing the benchmark performance claims of the published article lives in a sibling package, not in the reviewed tool.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✓ | Output records imputed cells per value and filtering events with affected ids and reason. See 1. |
| TRN-PRV-STEP | ✓ | `settings()` records every step (call, arguments, package versions, parent steps, time); `write_record()` writes it as JSON. See 2. |
| TRN-STD-REPRO | ✗ | Publication performance-claim code is in companion `prolfquabenchmark`; package's own SRR report marks G1.5 "partial". See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | found | [`impute_from_model()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L658-L740) (imputed/imputation_route per cell), [`provenance()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L37-L53) and [`remove_small_intensities()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L276); [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L54-L67) |
| automated per-step visual QC | found | [`QC_generator`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_QC_Abundances.R#L4-L235) and [`render_dea_reports()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L172-L237), plus prolfqua [`get_plotter()`/`get_summariser()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataPlotter.R#L44-L48); [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L83-L92) |
| analysis report (HTML or PDF) | found | [`render_dea_reports()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L172-L237) (HTML) and [`write_protein_boxplots()`](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L265-L278) (PDF); [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. TRN-PRV-VALUE: The output records each value's history (observed, filtered, imputed)

I looked at how imputation and filtering are recorded. `impute_from_model()` completes the data to every feature x every sample and fills each missing cell with a model prediction; it returns a new `LFQData` with two added columns, `imputed` (TRUE for a filled cell) and `imputation_route` (the route of the row's feature: `complete`, `fitted`, `lod_refit`), and records a "features imputed" event per route in the provenance. The output data therefore marks each imputed value, per cell.

Filtering is recorded as events rather than as a per-cell column: `remove_small_intensities()` records a "values set to NA" event (with the affected feature ids, the count, the reason "intensity below <threshold>", and the response) and a "features removed" event; log transforms record zero intensities becoming NA the same way. These events are retrievable via `provenance()`, which returns one row per event with `step_id`, `call`, `event`, `n`, `ids`, `reason`, `failure` and `response`. The package documentation describes this record in the "Analysis record" section. Note the granularity difference: imputation history is per-cell in the data, while filtering history is recorded at feature-id level (which feature ids, how many values, and why), not as a per-cell mark.

- [impute_from_model() builds imputed and imputation_route columns](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L714-L740)
- [remove_small_intensities() records values set to NA and features removed](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L276)
- [settings()/provenance() documentation of the record columns](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L21)
- [Analysis record documentation of what is recorded](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L72-L86)
- [Model-based imputation vignette documenting the imputed / imputation_route columns](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModelBasedImputation.Rmd#L54-L67)
- [Tests assert provenance events for remove_small_intensities](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L100-L119)

## 2. TRN-PRV-STEP: Each processing step and its parameters are recorded with the output

Every analysis result carries a `Record`; `settings()` returns a tibble with one row per step: `step_id`, `call`, `args` (the call's arguments, encoded so they can be written as JSON), `parents` (the step ids it was computed from), `versions` (R, prolfqua and any package the step depends on) and `time` (UTC). Steps form a graph, so an analysis of two models holds both models' steps. `write_record()` writes `settings()` and `provenance()` to one JSON file with a `schema_version`, documented by the JSON Schema in `inst/schema/analysis_record.schema.json`. `prolfquapp` calls `prolfqua::write_record()` for each DEA run and stores the configuration and processing options in the `SummarizedExperiment` metadata, and the report prints the processing parameters table.

- [settings()/provenance() record structure](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L21)
- [write_record() writes settings and provenance to JSON](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L244-L272)
- [Record$add_step() records call, args, package versions, parents, time](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L57-L73)
- [prolfquapp writes the analysis record per DEA run](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L183-L186)
- [prolfquapp stores configuration and processing options in SummarizedExperiment metadata](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L354-L370)
- [processing options rendered as a parameters table](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L55-L103)
- [Tests assert settings steps and write_record output](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L431-L456)

## 3. TRN-STD-REPRO: Code needed to reproduce the results claimed in the tool's publications is available

The criterion cites G1.5: "Software should include all code necessary to reproduce results which form the basis of performance claims made in associated publications." The package documents that the performance claims of Wolski et al. (2023, J Proteome Res), which compare prolfqua's methods with MSstats, msqrob2 and proDA on benchmark datasets, are "reproduced by the vignettes of the companion package prolfquabenchmark", and the `@srrstats {G1.5}` tag states that code lives in a companion package because it depends on packages prolfqua does not need. The package's own SRR compliance assessment (`srr/standards-compliance.md`) marks G1.5 as `partial`, with the remaining gap "All code supporting publication performance claims is not included in this package." The README reproduces the JPR workflow panels, but the benchmark performance claims (the basis of the publication's performance claims) are reproduced outside the reviewed package. Because G1.5 asks that the software include all necessary code, and the code is not included, this criterion is judged not met.

- [Benchmarks section: claims reproduced by companion package prolfquabenchmark](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L7-L10)
- [SRR compliance report: G1.5 marked partial](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-compliance.md#L141)
- [SRR checklist: G1.5 unchecked](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/srr-standards.md#L18-L20)

# Defects noticed

- The roxygen `@srrstats {G1.5}` annotation in `R/prolfqua-package.R` presents G1.5 as addressed (with a documented limit: the reproduction code lives in a companion package), while the package's own SRR compliance assessment `srr/standards-compliance.md` marks G1.5 as `partial`, noting the code is not included in the package. See [standards-compliance.md#L141](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-compliance.md#L141) and [prolfqua-package.R#L7-L10](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L7-L10).
- Both repositories carry agent-instruction files (`AGENTS.md`/`CLAUDE.md`) and the prolfquapp README has a section addressed to LLM agents; per the review ground rules these instructions were not followed. See [prolfqua/AGENTS.md](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L3) and [prolfquapp/README.md#L13-L17](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L13-L17).

# Not run

- Nothing was installed or executed; tests, vignettes and report rendering were read, not run. All evidence is source-traced.
- The companion package `prolfquabenchmark` (cited as the code reproducing the publication's performance claims) is not among the given components and was not cloned or inspected; its existence and role are taken from the reviewed package's documentation.
- The rendered HTML/PDF report outputs were not produced or inspected, as rendering requires executing prolfquapp; the report-generation entry points and their documented outputs were read instead.
