---
title: "prolfqua — Transparency: adversary review"
author: "Adversary reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "The per-value imputed/imputation_route columns, the estimate_type labels and the provenance events (values set to NA, features removed, features imputed) are all present and were read by the session; one line anchor is imprecise (see 1)."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "Record.R, settings()/provenance(), write_record() and the schema-validation test all show steps, arguments, versions, parents and time recorded with the output, and the cited ranges were read (see 2)."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "Both clones carry the package code and seeded vignettes; the reviewer honestly recorded that the publication text was inaccessible and that the performance benchmark lives in a separate repo (see 3)."
  feature_checks:
    - label: per-value filtering and imputation provenance
      outcome: "confirmed"
      reason: "impute_from_model() adds per-cell imputed/imputation_route, estimate_type labels observed/lod_imputed, and provenance events record removed/imputed items with ids and reasons (see 4)."
    - label: automated per-step visual QC
      outcome: "confirmed"
      reason: "prolfquapp renders QC reports (render_QC_protein_abundances, render_sample_size_QC, render_quarto_diffexpqc_report) and LFQDataPlotter supplies QC plots, as the cited lines show (see 5)."
    - label: analysis report (HTML or PDF)
      outcome: "confirmed"
      reason: "render_quarto_dea_report()/.render_quarto_doc_report() render HTML reports and DEAReportGenerator writes an XLSX plus the analysis-record JSON; documentation matches (see 6)."
    - label: persisted analysis record (step graph, parameters, events) attached to every result
      outcome: "confirmed"
      reason: "settings()/provenance()/write_record() persist the step graph, parameters and events as schema-versioned JSON; the label is neutral and no existing transparency row covers the step-graph/parameters aspect (see 7)."
  not_run:
    - "The publication texts (10.1021/acs.jproteome.2c00441, 10.1021/acs.jproteome.4c00911) were not accessible, so TRN-STD-REPRO could not be checked against the publications' individual claims."
    - "The prolfquabenchmark repository was not among the components, so the cross-tool performance claims referenced from prolfqua's README could not be checked."
    - "Nothing of the tool was installed or executed; tests were read, not run, and no report was rendered or opened."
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

# Method

- Components cloned: prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038`, prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`. Both `git rev-parse HEAD` returned the pinned SHA.
- Session read: the reviewer read the qpda-review skill and its references (partlist.yaml, report-template.md, standards/general.md), cloned both repos, then inspected the clones with `ls`, `grep -n`, `nl -ba`, `sed -n`, `head` only. It also ran `env | grep PI_`, `pi --version`, and python3/ruby one-liners to parse its own report YAML. No R code of the tool was installed or executed.
- Prompt check: passed — quoted from `input/prompt_check.txt`: "passed: the session's first user message equals the rendered prompt". The first user message in `session.jsonl` matches the prompt above.

# Headline

All three verdicts are supported by the code at the pinned commits, and all three found features and the one proposed new feature are real; the adversary review confirms every verdict and every feature, with no false claims and no duplicate new feature. Two items are flagged for accuracy rather than substance: the report cites `test-impute_from_model.R#L33-L62` for the "lod_refit" example, but that test is at lines 85-106 (lines 33-62 are the "fitted" route test), and TRN-STD-REPRO is confirmed only as far as the reviewer's own evidence goes, since the publication text and the `prolfquabenchmark` repository were outside the review.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✓ | confirmed | Per-cell imputed/imputation_route columns, estimate_type labels and provenance events are present and were read. See 1. |
| TRN-PRV-STEP | ✓ | confirmed | Record.R, settings()/provenance(), write_record() and the schema test show steps, arguments, versions, parents and time recorded. See 2. |
| TRN-STD-REPRO | ✓ | confirmed | Both clones hold the code and seeded vignettes; the publication-text and benchmark limits are honestly recorded. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| per-value filtering and imputation provenance | confirmed | impute_from_model() adds per-cell columns; estimate_type labels observed/lod_imputed; provenance events record removed/imputed items with ids and reasons. See 4. |
| automated per-step visual QC | confirmed | prolfquapp renders QC reports and LFQDataPlotter supplies QC plots, matching the cited lines. See 5. |
| analysis report (HTML or PDF) | confirmed | render_quarto_dea_report()/.render_quarto_doc_report() render HTML reports; DEAReportGenerator writes XLSX plus the analysis-record JSON. See 6. |
| persisted analysis record (step graph, parameters, events) attached to every result | confirmed | settings()/provenance()/write_record() persist the step graph, parameters and events as schema-versioned JSON; not covered by an existing row. See 7. |

# Details

## 1. TRN-PRV-VALUE: per-value history (observed, filtered, imputed)

The report's core claim is accurate. `impute_from_model()` returns a new `LFQData` whose long table carries `imputed` and `imputation_route` columns ([tidyMS_build_model.R L644-L646, L724-L726](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L644-L646)) and records "features imputed" events per route ([tidyMS_build_model.R L721-L739](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L721-L739)). The `estimate_type` column is documented as "observed, lod_imputed, or missing_fallback" ([ContrastsInterface.R L227-L247](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L227-L247)) and the backends assign only "observed"/"lod_imputed" ([Contrasts.R L256-L278](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Contrasts.R#L256-L278), [ContrastsLimma.R L1056-L1065](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsLimma.R#L1056-L1065)). `remove_small_intensities()` records "values set to NA" and "features removed" with ids and a reason, and `filter_proteins_by_peptide_count()` records removed parents ([LFQData.R L260-L316](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L316)). The event vocabulary is as reported ([Record.R L7-L18](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L7-L18)).

One accuracy flag: the report's section 1 cites `test-impute_from_model.R#L33-L62` for the example "a feature missing a whole group gets finite predictions through lod_refit". That test actually sits at [test-impute_from_model.R L85-L106](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-impute_from_model.R#L85-L106); lines 33-62 are the separate "a ~ group_ fit fills a missing cell with the group mean of the observed values" test, which asserts route `"fitted"`, not `"lod_refit"`. The reviewer did see both titles via a `grep test_that` (the session's grep output lists `test-impute_from_model.R:33`, `:63`, `:85`, ...), so the file was consulted, but the cited line range does not show the claimed example. This is a citation imprecision, not a false claim; the underlying test exists and the verdict's substance stands.

- [impute_from_model documentation and code](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L621-L657)
- [estimate_type column description](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L227-L247)
- [remove_small_intensities records values set to NA and features removed](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277)
- [Record events vocabulary](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L7-L18)
- [Vignette: missing values and provenance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L107-L118)

## 2. TRN-PRV-STEP: processing steps and parameters recorded with the output

The `Record` R6 class stores one row per factory or method call with `step_id`, `call`, `args`, `parents`, `versions` and a UTC `time`, and a new object continues from a copy of its input's record ([Record.R L20-L77](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L20-L77)). `settings()` and `provenance()` expose the steps and events of the listed result types ([record_accessors.R L3-L49](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L49)), and `write_record()` writes both tables as JSON with a `schema_version` ([record_accessors.R L240-L294](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L240-L294)); the JSON Schema file exists at `inst/schema/analysis_record.schema.json`. The schema-validation test is at [test-Record.R L431-L458](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L431-L458). prolfquapp writes `<fname>_analysis_record.json` next to the XLSX via `prolfqua::write_record()` ([R6_DEAReportGenerator.R L181-L187](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L181-L187)) and stores analysis and contrast configurations plus processing options in the SummarizedExperiment metadata ([R6_DEAReportGenerator.R L339-L371](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L339-L371)). The vignette and README describe the mechanism ([ModellingMethods.Rmd L171-L180](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L171-L180), [README.Rmd L182](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.Rmd#L182)).

The report also cites `test-Record.R L93-L120` and `L222-L268` for "filtering steps record their events" and "an analysis lists the filtered, transformed and aggregated steps in order". The reviewer never did a line-numbered read of these ranges; it only saw the test titles via `grep test_that`. I confirmed the content independently: the test at L93-120 asserts the "values set to NA"/"features removed" events, and the test at L222-246 asserts the ordered step list. The titles and the report's claim match, so this does not change the verdict.

- [Record class: steps and events](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L20-L77)
- [settings()/provenance() accessors](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L49)
- [write_record() and schema version](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L240-L294)
- [Schema-validation test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L431-L458)
- [prolfquapp writes the analysis record with the results](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L181-L187)

## 3. TRN-STD-REPRO: code to reproduce the publications' results

The report's evidence is accurate and was read by the session. prolfqua's README links the JPR article and a Zenodo archive ([README.Rmd L22-L23, L174](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.Rmd#L22-L23)) and prolfquapp cites its article ([README.md L7](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L7)). The seeded reproduction is real: `ComparingMethods.Rmd` fits every method to one simulated experiment with `sim_lfq_data(..., seed = 42)` ([ComparingMethods.Rmd L23-L38](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/articles/ComparingMethods.Rmd#L23-L38)), and the prolfquapp report renders from `example_deanalyse()` when no input file is given ([Grp2Analysis_V2_R6.qmd L29-L36](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L29-L36)).

The verdict is confirmed, but only to the extent the reviewer's own evidence reaches. The reviewer could not read the publication texts, so it did not enumerate the individual claims G1.5 asks to reproduce; and the cross-tool performance comparison the publication refers to is in the separate `prolfquabenchmark` repository, referenced from the README ([README.Rmd L190](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.Rmd#L190)) but not among the components. Both limits are recorded in the report's Not run, so the ✓ is honest rather than overstated: it asserts that code and seeded vignettes for the tool's documented analyses are present, which is true.

- [README: publication links](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.Rmd#L22-L23)
- [ComparingMethods article, seeded reproduction](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/articles/ComparingMethods.Rmd#L23-L38)
- [prolfquapp report renders from the example analysis](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L29-L36)

## 4. per-value filtering and imputation provenance

Confirmed. The method, the `estimate_type` labelling and the provenance events all exist at the pinned commit and do what the label says. `impute_from_model()` adds `imputed`/`imputation_route` per cell ([tidyMS_build_model.R L724-L726](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L724-L726)); the `estimate_type` column is documented and stamped by the backends ([ContrastsInterface.R L227-L247](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsInterface.R#L227-L247)); and `provenance()` lists values set to NA, features removed and features imputed with ids and reasons ([LFQData.R L260-L277](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L277)). The documentation links ([ModellingMethods.Rmd L107-L118](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L107-L118), [man/settings.Rd L17-L33](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/settings.Rd#L17-L33)) describe it.

## 5. automated per-step visual QC

Confirmed. prolfquapp renders QC reports automatically: `render_QC_protein_abundances` and `render_sample_size_QC` ([R6_QC_Abundances.R L192-L242](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_QC_Abundances.R#L192-L242)) and `render_quarto_diffexpqc_report` ([quarto_report_helpers.R L122-L126](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L122-L126)). prolfqua's `LFQDataPlotter` (obtained via `LFQData$get_plotter()`) supplies the QC plots ([LFQDataPlotter.R L44-L80](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataPlotter.R#L44-L80)). The documentation links ([prolfquapp README L83-L94](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L83-L94), [QualityControlAndSampleSizeEstimation.Rmd L46-L60](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/QualityControlAndSampleSizeEstimation.Rmd#L46-L60)) describe it.

## 6. analysis report (HTML or PDF)

Confirmed. `.render_quarto_doc_report()` and `render_quarto_dea_report()` render the Quarto HTML report `Grp2Analysis_V2_R6.html` ([quarto_report_helpers.R L22-L55, L94-L98](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L94-L98)); the DEAReportGenerator writes the XLSX workbook and the analysis-record JSON ([R6_DEAReportGenerator.R L119-L127, L181-L187](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L119-L187)). The documentation ([prolfquapp README L120-L131](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L131), [Grp2Analysis_V2_R6.qmd L671-L687](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L671-L687)) matches.

## 7. persisted analysis record (step graph, parameters, events) attached to every result

Confirmed. `settings()`, `provenance()` and `write_record()` persist the step graph, parameters and events as schema-versioned JSON, attached to LFQData, models, contrast analyses and comparison results ([record_accessors.R L240-L294](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L240-L294)); the vignette documents it ([ModellingMethods.Rmd L171-L180](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/ModellingMethods.Rmd#L171-L180)). The label is neutral. It is not a duplicate of an existing transparency row: "per-value filtering and imputation provenance" covers the per-value events, but the proposed row's step-graph/parameters aspect (the `settings()`/`write_record()` side) is not covered by any existing row of the part.

# Not run

- The publication texts (10.1021/acs.jproteome.2c00441, 10.1021/acs.jproteome.4c00911) were not accessible, so TRN-STD-REPRO could not be checked against the publications' individual claims.
- The prolfquabenchmark repository was not among the components, so the cross-tool performance claims referenced from prolfqua's README could not be checked.
- Nothing of the tool was installed or executed; tests were read, not run, and no report was rendered or opened.
