---
title: "prolfqua — Transparency: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex / GPT-6)"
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
  harness: "Codex (version unspecified)"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: TRN-PRV-VALUE
      verdict: "✗"
      reason: "Imputation can be traced per cell, but filtering events do not consistently identify the affected feature–sample pairs. See 1."
    - criterion: TRN-PRV-STEP
      verdict: "✗"
      reason: "The core record and CLI configuration capture many settings, but the exported step history omits reader-side filtering and its resolved thresholds. See 2."
    - criterion: TRN-STD-REPRO
      verdict: "✗"
      reason: "The reviewed components contain workflow examples, but the code for the published performance comparisons is delegated to a separate companion package. See 3."
  features:
    - label: "per-value filtering and imputation provenance"
      status: "unclear"
      implementation: "impute_from_model(), provenance(), DEAReportGenerator$make_SummarizedExperiment()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L750-L770"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/impute_from_model.Rd#L17-L26"
      note: "The R output explicitly flags imputed cells, but filtering records identify affected features and counts without identifying the sample for each filtered cell."
    - label: "automated per-step visual QC"
      status: "found"
      implementation: "prolfqua_dea.sh (DEA QC report), prolfqua_qc.sh"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/DiffExpQC_R6_tabset.qmd#L113-L135"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/DiffExpQC_R6_tabset.qmd#L84-L94"
    - label: "analysis report (HTML or PDF)"
      status: "found"
      implementation: "prolfqua_dea.sh, prolfqua_qc.sh"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L196-L205"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L129"
  new_features:
    - label: "machine-readable analysis step and event record"
      implementation: "write_record(), settings(), provenance(), DEAReportGenerator$write_DEA()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L259-L281"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L72-L86"
  defects:
    - summary: "The prolfqua checkout contains repository instructions addressed to coding assistants, which were treated as source material."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L16"
    - summary: "The prolfquapp checkout contains repository instructions addressed to coding assistants, which were treated as source material."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L1-L12"
    - summary: "The prolfquapp checkout ships an assistant skill with instructions to execute CLI workflows, which were treated as source material."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/prolfquapp-dea/SKILL.md#L1-L21"
    - summary: "The DEA README command passes bare DIANN, while run_dea() validates the key against the package-namespaced registry."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L129"
  not_run:
    - "Tool installation, builds, tests, example workflows, report rendering and report exports were not run because the review is source-only."
    - "The external prolfquabenchmark code, external publication supplements and any end-to-end reproduction of published results were not checked. The review was limited to the two specified repositories."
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

qpda-review, from local plugin.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md && ls -a` (exit 0)
  - `git init -q src/prolfqua` (exit 0)
  - `git init -q src/prolfquapp` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 95 'id: transparency' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038` (exit 0)
  - `git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (exit 0)
  - `rg -n 'G1\.5' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/prolfqua checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/prolfquapp checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '138,155p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/prolfqua rev-parse HEAD` (exit 0)
  - `git -C src/prolfquapp rev-parse HEAD` (exit 0)
  - `rg --files src/prolfquapp` (exit 0)
  - `rg --files src/prolfqua -g '*report*' -g '*imput*' -g '*filter*' -g '*README*' -g '*.Rmd' -g '*QC*' -g '*CITATION*'` (exit 0)
  - `rg -in 'benchmark|reproduc|10\.1021|publication' src/prolfqua/README.md src/prolfqua/inst/CITATION src/prolfqua/srr/general.Rmd src/prolfquapp/README.md` (exit 0)
  - `rg -in 'report|provenance|quality control' src/prolfquapp/README.md` (exit 0)
  - `rg -n 'imput|provenance|filter|metadata' src/prolfquapp/R/R6_ProteinDataPrep.R` (exit 0)
  - `nl -ba src/prolfquapp/R/report_provenance.R` (exit 0)
  - `rg -n -m 5 'imput|filter' src/prolfqua/vignettes/ModelBasedImputation.Rmd src/prolfqua/vignettes/TransformingLFQData.Rmd src/prolfqua/tests/testthat/test-impute_from_model.R` (exit 0)
  - `nl -ba src/prolfquapp/AGENTS.md` (exit 0)
  - `nl -ba src/prolfquapp/CLAUDE.md` (exit 0)
  - `rg -n 'write|assays|metadata|imput|render|yaml|filter' src/prolfquapp/R/R6_DEAReportGenerator.R src/prolfquapp/R/R6_QC_Abundances.R` (exit 0)
  - `rg -n 'run_dea <-|run_qc_preprocess <-|write.*yaml|opt.yaml|render_dea_reports|write.*config' src/prolfquapp/R src/prolfquapp/inst/application -g '*.R'` (exit 0)
  - `rg -in -m 6 'g1\.5|prolfquabenchmark|4c00911|2c00441' src/prolfqua src/prolfquapp -g '*.md' -g '*.Rmd' -g '*.R' -g '!AGENTS.md'` (exit 0)
  - `rg -n 'imputed|route|return' src/prolfqua/R/tidyMS_missingness_imputation.R src/prolfqua/man/impute_from_model.Rd src/prolfquapp/tests/testthat/test-imputed-data.R` (exit 0)
  - `rg -n 'filter|normalize|transform|aggregate|missing|plot' src/prolfquapp/vignettes/DiffExpQC_R6_tabset.qmd` (exit 0)
  - `rg -n 'record_step|write_record|analysis_record|filter.*provenance|impute_from_model <-' src/prolfqua/R src/prolfquapp/R` (exit 0)
  - `rg -n 'record|filter' src/prolfqua/man/provenance.Rd src/prolfqua/vignettes/prolfqua.Rmd src/prolfquapp/man/DEAReportGenerator.Rd` (exit 2)
  - `grep -n '.' src/prolfquapp/R/cmd_helpers.R` (exit 0)
  - `rg --files src/prolfqua src/prolfquapp -g '*AGENTS*' -g '*CLAUDE*' -g '*bench*' -g '*record*' -g '*provenance*'` (exit 0)
  - `rg -n 'provenance|analysis record' src/prolfqua/R/prolfqua-package.R src/prolfqua/R/record_accessors.R src/prolfqua/R/build_contrast_analysis.R` (exit 0)
  - `rg -n 'provenance' src/prolfqua/R -l` (exit 0)
  - `rg -n 'record|audit' src/prolfqua/tests/testthat -l` (exit 0)
  - `rg -n 'record|provenance|filter|reason' src/prolfquapp/R/preprocess_software.R src/prolfquapp/R/filter_by_peptide_count.R src/prolfquapp/R/R6_DEAnalyse.R src/prolfquapp/R/R6_ProteinDataPrep.R` (exit 0)
  - `grep -n '.' src/prolfqua/AGENTS.md` (exit 0)
  - `grep -n '.' src/prolfquapp/prolfquapp-dea/SKILL.md` (exit 0)
  - `rg -n -A 29 'remove_small_intensities =|filter_proteins_by_peptide_count =|complete_cases =' src/prolfqua/R/LFQData.R` (exit 0)
  - `grep -n '.' src/prolfquapp/R/filter_by_peptide_count.R` (exit 0)
  - `rg -n -A 52 'preprocess_software <-' src/prolfquapp/R/preprocess_software.R` (exit 0)
  - `rg -n -A 33 'diann_output_to_peptide <-|filter_by_peptide_count\(' src/prolfquapp/R/preprocess_DIANN.R` (exit 0)
  - `rg -n -A 35 'render_dea_reports <-' src/prolfquapp/R/quarto_report_helpers.R` (exit 0)
  - `rg -n -A 22 'write_record <-' src/prolfqua/R/record_accessors.R` (exit 0)
  - `rg -n -A 22 '^#.*record|^test_that' src/prolfqua/tests/testthat/test-Record.R` (exit 0)
  - `rg -n -A 13 'prolfqua::run_dea|prolfquapp::run_dea|write_dea_run_outputs' src/prolfquapp/inst/application/CMD_DEA_V2.R` (exit 0)
  - `rg -n -A 14 'publication figures|Benchmarks|G1.5' src/prolfqua/R/prolfqua-package.R src/prolfqua/README.Rmd src/prolfqua/srr/standards-compliance.md` (exit 0)
  - `rg -n -A 88 '^impute_from_model <-' src/prolfqua/R/tidyMS_build_model.R` (exit 0)
  - `rg -n -A 19 'out\$qc_file <-' src/prolfquapp/R/quarto_report_helpers.R` (exit 0)
  - `rg -n -A 21 '^## 4\.|^## 2\.' src/prolfquapp/README.md` (exit 0)
  - `rg -n -A 19 'diann_read_output <-' src/prolfquapp/R/preprocess_DIANN.R` (exit 0)
  - `rg -n -A 15 'record_file <-' src/prolfquapp/R/R6_DEAReportGenerator.R` (exit 0)
  - `rg -n -A 22 'settings\(.*\)|write_record' src/prolfqua/R/prolfqua-package.R -m 2` (exit 0)
  - `rg -n -A 22 'record|html' src/prolfquapp/tests/testthat/test-render-dea-reports.R -m 4` (exit 0)
  - `grep -n '.' src/prolfqua/CLAUDE.md` (exit 0)
  - `rg -n 'reproduc|paper|publication|case study' src/prolfquapp/README.md src/prolfquapp/vignettes src/prolfquapp/inst/samples -g '*.R' -g '*.qmd' -g '*.md'` (exit 0)
  - `rg -n -A 31 '^\.fill_missing_response <-' src/prolfqua/R/tidyMS_build_model.R` (exit 0)
  - `rg -n -A 22 'test_that.*record|analysis_record' src/prolfquapp/tests/testthat/test-run_dea.R src/prolfquapp/tests/testthat -g '*.R' -m 1` (exit 0)
  - `rg -n -A 13 '^#.*Reproduc|reproduces|Figure [1-9]|workflow figure' src/prolfqua/README.Rmd` (exit 0)
  - `rg -n -A 22 'Lib.PG.Q.Value = .*|PG.Q.Value = .*' src/prolfquapp/R/preprocess_DIANN.R -m 5` (exit 0)
  - `rg -n 'prolfqua_qc|model_missing|nr_peptides|decoy' src/prolfquapp/R/R6_AppConfiguration.R src/prolfquapp/R/R6_DEAnalyse.R` (exit 0)
  - `rg -n -A 10 'DIANN = list|DIANN_PEPTIDE = list' src/prolfquapp/R/preprocess_software.R` (exit 0)
  - `rg -n -A 13 'render_QC_protein_abundances|render_sample_size_QC' src/prolfquapp/inst/application/CMD_QUANT_QC.R` (exit 0)
  - `rg -n -A 22 '^    make_SummarizedExperiment =|^\.imputed_assay <-' src/prolfquapp/R/R6_DEAReportGenerator.R` (exit 0)
  - `rg -n -A 12 '^#.*Analysis record|^#.*Get the settings' src/prolfqua/R/record_accessors.R src/prolfqua/R/prolfqua-package.R` (exit 0)
  - `rg -n -A 10 'rawData = mat.raw' src/prolfquapp/R/R6_DEAReportGenerator.R` (exit 0)
  - `rg -n 'exit 0|"version"|model_provider|codex-cli' harness.log -m 1` (exit 1)
  - `cat report.md` (exit 0)
  - `rg -n -A 17 '^get_procfuncs <-' src/prolfquapp/R/preprocess_software.R` (exit 1)
  - `rg -n -A 9 '^\\value' src/prolfqua/man/impute_from_model.Rd` (exit 0)
  - `git -C src/prolfqua status --short` (exit 0)
  - `git -C src/prolfquapp status --short` (exit 0)
  - `rg -n -A 18 '^get_procfuncs <-' src/prolfquapp/R` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua records core processing steps and events, and prolfquapp writes an analysis record alongside HTML reports with diagnostic plots for selected stages. The outputs lack a complete history for each value and a complete record of reader-side processing. The checked-out components document where to find the publication benchmark code.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TRN-PRV-VALUE | ✗ | Imputation can be traced per cell, but filtering events do not consistently identify the affected feature–sample pairs. See 1. |
| TRN-PRV-STEP | ✗ | The core record and CLI configuration capture many settings, but the exported step history omits reader-side filtering and its resolved thresholds. See 2. |
| TRN-STD-REPRO | ✗ | The reviewed components contain workflow examples, but the code for the published performance comparisons is delegated to a separate companion package. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| per-value filtering and imputation provenance | unclear | [impute_from_model()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L750-L770) marks filled cells. [Imputation documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/impute_from_model.Rd#L17-L26) describes the markers. [Intensity-filter events](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L275) identify features and report a count, so they cannot identify every filtered cell. |
| automated per-step visual QC | found | [prolfqua_dea.sh QC report](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L222-L230), [stage-specific QC plotting code](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/DiffExpQC_R6_tabset.qmd#L113-L135), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/DiffExpQC_R6_tabset.qmd#L84-L94). Automated checks cover selected stages, including pre- and post-normalization variability. [prolfqua_qc.sh](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_QUANT_QC.R#L193-L196) also generates [abundance and sample-size reports](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L83-L94). |
| analysis report (HTML or PDF) | found | [prolfqua_dea.sh](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L196-L205), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L129). [prolfqua_qc.sh](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/inst/application/CMD_QUANT_QC.R#L193-L196), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L83-L94). |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| machine-readable analysis step and event record | [write_record()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L259-L281), [settings() and provenance() documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L72-L86), [DEAReportGenerator$write_DEA()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L182-L187) |

# Details

## 1. TRN-PRV-VALUE: Per-value history

`impute_from_model()` adds a Boolean to each feature–sample row indicating whether it filled the response, with an imputation route shared by rows of the feature. The app's `lm_impute` export stores aligned transformed and imputed assays and a feature-level summary. The test compares those assays at observed cells and checks the count of filled cells per feature.

For low-intensity filtering, the core record stores the count of affected values and feature IDs without the sample keys. The DIA-NN reader also removes proteins below the peptide-count threshold before creating the recorded data object. A user can identify filled cells in the imputation output, but cannot recover a complete observed, filtered and imputed history for individual values from the record.

- [Core cell flags and feature routes](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L721-L740)
- [Intensity filtering and event granularity](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L260-L275)
- [DIA-NN filtering before core data construction](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L264-L274)
- [App imputation export and feature summary](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L425-L442)
- [Test assertions for imputation output](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-imputed-data.R#L1-L21)

## 2. TRN-PRV-STEP: Processing steps and parameters

Core result objects expose calls, arguments, parents and package versions through `settings()`, and `write_record()` serializes those fields and the associated events. The DEA writer saves the default contrast object's record alongside the results. It also saves the effective app configuration as `minimal.yaml`.

The DIA-NN reader's registry specifies a q-value threshold and the dispatcher passes it to the reader. The reader applies the threshold before constructing `LFQData` and returns the data and protein annotation. The retained app configuration names the reader, but the exported step record has no reader-filter step with the applied q-value. This leaves a gap in the processing history.

- [Record documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L72-L86)
- [JSON serialization](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L259-L281)
- [Schema-validation assertions for several result types](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-Record.R#L431-L453)
- [DEA record export](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L182-L187)
- [Effective config output](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L420-L426)
- [DIA-NN reader parameters and dispatch](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L10-L20) and [reader dispatch code](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L163-L177)
- [Q-value filtering](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L136) and [reader return](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L264-L285)

## 3. TRN-STD-REPRO: Publication reproduction code

G1.5 asks software to include the code needed to reproduce the results behind publication performance claims. The core README source includes code for Figure 3 panels A–D from the workflow example. The package help directs readers to a separate companion package for the 2023 paper's method comparisons. The pinned app README cites its own paper and links rendered example reports. The full reproduction code for the core performance comparisons is outside the two components reviewed here.

- [README source for Figure 3 panels A–D](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.Rmd#L130-L138)
- [Publication benchmark location in package help](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L6-L10)
- [Repository assessment of the available G1.5 code](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/srr/standards-compliance.md#L141-L142)
- [App publication reference and report examples](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L3-L9)

# Defects noticed

- The prolfqua checkout contains repository instructions addressed to coding assistants, which were treated as source material. [Source](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L16)
- The prolfquapp checkout contains repository instructions addressed to coding assistants, which were treated as source material. [Source](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L1-L12)
- The prolfquapp checkout ships an assistant skill with instructions to execute CLI workflows, which were treated as source material. [Source](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/prolfquapp-dea/SKILL.md#L1-L21)
- The DEA README command passes bare DIANN, while run_dea() validates the key against the package-namespaced registry. [Source](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L120-L129) [Reader registry naming](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/find_function_in_packages.r#L42-L52).

# Not run

- Tool installation, builds, tests, example workflows, report rendering and report exports were not run because the review is source-only.
- The external prolfquabenchmark code, external publication supplements and any end-to-end reproduction of published results were not checked. The review was limited to the two specified repositories.
