---
title: "prolfqua — Transparency: AI-assisted part review"
author: "qpda harness operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✓"
      reason: "Imputed cells are flagged per value, estimates are labelled observed/lod_imputed, and filtered or removed values and features are recorded as provenance events with ids and reasons. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✓"
      reason: "Every processing step is recorded with its call, arguments, package versions, parent steps and time, and is exported via settings()/provenance()/write_record(). See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✓"
      reason: "The repositories contain the package code plus seeded vignettes that reproduce the analyses the tool documents; publication text itself was not accessible. See 3."
  features:
    - label: per-value filtering and imputation provenance
      status: found
      implementation: "impute_from_model() adds per-cell `imputed` and `imputation_route` columns; contrast results carry an `estimate_type` column (observed, lod_imputed); provenance() lists values set to NA, features removed and features imputed with ids and reasons"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L621-L657 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L227-L247 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L255-L277"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L107-L118 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/settings.Rd#L17-L33"
    - label: automated per-step visual QC
      status: found
      implementation: "prolfquapp renders QC reports automatically (render_QC_protein_abundances, render_sample_size_QC, render_quarto_diffexpqc_report); prolfqua's LFQDataPlotter (LFQData$get_plotter()) supplies the QC plots per analysis stage"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_QC_Abundances.R#L192-L242 ; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L122-L126 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataPlotter.R#L46-L75"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L83-L94 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/QualityControlAndSampleSizeEstimation.Rmd#L46-L60"
    - label: analysis report (HTML or PDF)
      status: found
      implementation: "Quarto HTML reports rendered by .render_quarto_doc_report() / render_quarto_dea_report() (Grp2Analysis_V2_R6.html) and the QC reports; DEAReportGenerator also writes an XLSX result workbook and the analysis-record JSON"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L22-L55 ; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L119-L127"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131 ; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L671-L687"
  new_features:
    - label: "persisted analysis record (step graph, parameters, events) attached to every result"
      implementation: "settings(), provenance() and write_record() (JSON with schema analysis_record.schema.json) on LFQData, models, contrast analyses and comparison results"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L240-L294"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L171-L180"
  defects:
    - summary: "The `estimate_type` column is documented to take the value \"missing_fallback\", but no code in prolfqua's R/ assigns that value; only \"observed\" and \"lod_imputed\" are produced."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L227-L247 vs https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L256-L278"
  not_run:
    - "The text of the associated publications (prolfqua 10.1021/acs.jproteome.2c00441, prolfquapp 10.1021/acs.jproteome.4c00911) was not accessible because network use is limited to cloning the given repositories, so the publications' individual claims could not be enumerated; the TRN-STD-REPRO verdict rests on the repositories' own code and vignettes."
    - "The cross-tool performance benchmark code referenced from prolfqua's README (prolfquabenchmark, a separate repository) was not among the components and was not reviewed."
    - "Nothing was installed or executed, per the skill's rules; tests were read, not run, and rendered HTML report output was not inspected, only the report sources and rendering code."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Clone commands, verbatim, all exit 0:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD`
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD`
- Further inspection used only `ls`, `grep -n`, `nl -ba`, `sed -n`, `head` on the two clones and the skill's references, all exit 0. Every cited line range was taken from a line-numbered read.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua makes transparency a first-class feature of its data model: every result carries a `Record` of the steps that produced it (call, arguments, package versions, parent steps) and of what went wrong on the way (values set to NA, features removed, fits failed or imputed), exported through `settings()`, `provenance()` and `write_record()`, while prolfquapp renders this into Quarto HTML analysis and QC reports with a parameters table, an `estimate_type` column labelling imputed estimates, and a report-provenance section. All three criteria are met; the one defect noticed is a documented `estimate_type` value ("missing_fallback") that no code path produces.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✓ | Imputed cells are flagged per value (`imputed`, `imputation_route`), estimates are labelled observed/lod_imputed (`estimate_type`), and filtered/removed items are recorded as provenance events with ids and reasons. See 1. |
| TRN-PRV-STEP | ✓ | Every step is recorded with call, arguments, package versions, parents and time; `settings()`/`provenance()`/`write_record()` expose and persist it. See 2. |
| TRN-STD-REPRO | ✓ | The repositories contain the package code plus seeded vignettes reproducing the documented analyses; publication text was not accessible. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | found | [impute_from_model()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L621-L657), [estimate_type column](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L227-L247), [provenance events](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L255-L277), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L107-L118) |
| automated per-step visual QC | found | [QC report rendering](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_QC_Abundances.R#L192-L242), [LFQDataPlotter](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataPlotter.R#L46-L75), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L83-L94) |
| analysis report (HTML or PDF) | found | [render_quarto_dea_report()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L94-L98), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| persisted analysis record (step graph, parameters, events) attached to every result | [settings()/provenance()/write_record()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L240-L294) |

# Details

## 1. TRN-PRV-VALUE: per-value history (observed, filtered, imputed)

The tool records the history of its values in the outputs themselves, at three levels of granularity:

- **Imputed values, per cell.** `impute_from_model()` returns a new `LFQData` "holding every feature x sample row with missing responses filled, and two added columns: `imputed`, TRUE for a filled cell, and `imputation_route`, the route of the row's feature", and records "features imputed" events per route in the record ([tidyMS_build_model.R L644-L646, L721-L739](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L644-L646)). The behaviour is tested in `test-impute_from_model.R` (e.g. "a feature missing a whole group gets finite predictions through lod_refit").
- **Estimates, per result row.** Contrast results carry an `estimate_type` column described as "how the estimate was produced: observed, lod_imputed, or missing_fallback" ([ContrastsInterface.R L227-L247](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L227-L247)); the `lm`/`rfit` backends assign "observed" or "lod_imputed" from the model's imputed flag ([Contrasts.R L256-L278](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L256-L278)), the limma backends likewise ([ContrastsLimma.R L1056-L1065](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L1056-L1065)). prolfquapp's DEA report explains this column to the report reader ([Grp2Analysis_V2_R6.qmd L412-L413](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L412-L413)).
- **Filtered and removed values and features, as events.** `remove_small_intensities()` records "values set to NA" and "features removed" with the affected ids and the reason "intensity below <threshold>" ([LFQData.R L260-L277](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277)); `filter_proteins_by_peptide_count()` records the removed parents ([LFQData.R L287-L316](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L287-L316)); the event vocabulary includes "values set to NA", "features removed", "features imputed" and "features not tested" ([Record.R L7-L18](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L7-L18)). The vignette states the design: "`provenance()` of the analysis lists the values set to `NA`, removed rows, failed or singular fits, missing responses dropped per fit, and the proteins absent from a contrast with the reason" ([ModellingMethods.Rmd L118](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L118)).

Note on granularity: imputation provenance is per cell; filtering provenance is per feature id with a count and a reason (the individual filtered cells are no longer present in the data). The documented design records the history of every value category the tool produces (observed, imputed, filtered, removed, not tested), which is what this criterion asks.

- [impute_from_model documentation and code](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L621-L657)
- [estimate_type column description](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L227-L247)
- [remove_small_intensities records values set to NA and features removed](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277)
- [Record events vocabulary](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L7-L18)
- [Vignette: missing values and provenance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L107-L118)
- [Tests of impute_from_model](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-impute_from_model.R#L33-L62)

## 2. TRN-PRV-STEP: processing steps and parameters recorded with the output

The `Record` R6 class stores one row per factory or method call with `step_id`, `call`, `args`, `parents` (the steps it was computed from), `versions` (package versions) and a UTC timestamp; steps form a graph, and a new object continues from a copy of its input's record ([Record.R L20-L77](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L20-L77)). The exported accessors `settings()` and `provenance()` expose the steps and events of an `LFQData`, a model, a `build_contrast_analysis()` result, a `ContrastsComparison`, a contrast table or the result of `nested_model_test()`, `summarize_variance_explained()` or `null_split_check()` ([record_accessors.R L3-L49](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L49), man page [settings.Rd](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/settings.Rd#L17-L33)). `write_record()` writes both tables as JSON with a `schema_version`, in the format described by `inst/schema/analysis_record.schema.json` ([record_accessors.R L240-L294](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L240-L294)); a test validates the written JSON against the schema for every result type ([test-Record.R L431-L458](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L431-L458)), and further tests assert that filtering steps record their events and that an analysis lists the filtered, transformed and aggregated steps in order ([test-Record.R L93-L120, L222-L268](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L93-L120)). The vignette documents the mechanism ("`settings()` lists the steps, one row per call from the data object on, with the arguments and package versions") ([ModellingMethods.Rmd L171-L180](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L171-L180)) and the README repeats it ([README.Rmd L182](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.Rmd#L182)).

prolfquapp consumes the same mechanism in its user-facing output: `DEAReportGenerator$write_DEA()` writes `<fname>_analysis_record.json` next to the XLSX via `prolfqua::write_record()` ([R6_DEAReportGenerator.R L119-L127, L181-L187](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L181-L187), [man page L97-L100](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/DEAReportGenerator.Rd#L97-L100)), the DEA report carries a table of "every processing parameter this analysis was run with" ([Grp2Analysis_V2_R6.qmd L80-L94](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L80-L94)), and the SummarizedExperiment artifact stores the analysis and contrast configurations and processing options as metadata ([R6_DEAReportGenerator.R L339-L371](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L339-L371)).

- [Record class: steps and events](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L20-L77)
- [settings()/provenance() accessors](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L49)
- [write_record() and schema version](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L240-L294)
- [Schema-validation test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L431-L458)
- [prolfquapp writes the analysis record with the results](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L181-L187)

## 3. TRN-STD-REPRO: code to reproduce the publications' results

Both components cite associated publications: prolfqua links the Journal of Proteome Research article 10.1021/acs.jproteome.2c00441 and a Zenodo archive in its README ([README.Rmd L22-L23, L174](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.Rmd#L22-L23)), and prolfquapp cites 10.1021/acs.jproteome.4c00911 ([README.md L7](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L7)). The code that produces the analyses these packages document is in the repositories at the checked-out commits, and the reproducing code is seeded: the `ComparingMethods` article fits every modelling method to one simulated experiment with `sim_lfq_data(..., seed = 42)` and compares the results with `ContrastsComparison` ([ComparingMethods.Rmd L23-L38](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/articles/ComparingMethods.Rmd#L23-L38)), the `ModellingMethods` vignette reproduces the method comparison and the record/provenance output on simulated data, and the QC and sample-size vignette walks the QC pipeline end to end ([QualityControlAndSampleSizeEstimation.Rmd L20-L37](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/QualityControlAndSampleSizeEstimation.Rmd#L20-L37)). prolfquapp's report sources render from a serialized example analysis (`example_deanalyse()`), so the documented report content is reproducible from the package itself ([Grp2Analysis_V2_R6.qmd L30-L36](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L30-L36)). The repository also keeps its standards-verification material under `srr/` (e.g. `srr/verification.md`).

Two limits are recorded rather than resolved here: the publication texts were not accessible under this review's network restriction, so their individual claims could not be enumerated; and the cross-tool performance comparison the article refers to is maintained in the separate `prolfquabenchmark` repository, referenced from the README ([README.Rmd L190](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.Rmd#L190)) but not among the components reviewed. Within the reviewed repositories, the code and seeded vignettes needed to reproduce the tool's documented results are present.

- [README: publication links](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.Rmd#L22-L23)
- [ComparingMethods article, seeded reproduction](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/articles/ComparingMethods.Rmd#L23-L38)
- [QC vignette, end-to-end walk-through](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/QualityControlAndSampleSizeEstimation.Rmd#L20-L37)
- [prolfquapp report renders from the example analysis](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L30-L36)

# Defects noticed

- The `estimate_type` column description in `ContrastsInterface.R` documents three possible values, "observed, lod_imputed, or missing_fallback" ([ContrastsInterface.R L227-L230](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L227-L230)), and the estimate-type colour map includes "missing_fallback" ([utilities.R L118-L125](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/utilities.R#L118-L125)), but no code in `prolfqua/R/` assigns "missing_fallback" to `estimate_type`: the backends assign only "observed" or "lod_imputed" ([Contrasts.R L256-L278](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L256-L278), [ContrastsLimma.R L1056-L1065](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L1056-L1065)); the value appears only in a fabricated test fixture ([test-ContrastsPlotter.R L115](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-ContrastsPlotter.R#L115)). The documentation therefore names a state no documented entry point produces.

# Not run

- The text of the associated publications (10.1021/acs.jproteome.2c00441, 10.1021/acs.jproteome.4c00911) was not accessible, because network use is limited to cloning the given repositories; the publications' individual claims could not be enumerated, and TRN-STD-REPRO was judged on the repositories' own code and vignettes.
- The `prolfquabenchmark` repository (cross-tool performance comparison referenced from prolfqua's README) was not among the components and was not reviewed.
- Nothing was installed or executed, per the skill's rules: tests were read, not run, and no report was rendered or opened; rendered HTML output was assessed only through the report sources and the rendering code.