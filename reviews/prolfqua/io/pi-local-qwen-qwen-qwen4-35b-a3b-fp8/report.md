---
title: "prolfqua — IO: AI-assisted part review"
author: "qpda run operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prolfqua
  part: io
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
    - criterion: IO-STD-INPUT
      verdict: "✓"
      reason: "Type, length and presence checks with classed diagnostic errors, and feature/sample key uniqueness checks, on the documented entry points; tested. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✓"
      reason: "Return types and written artifact structures are documented and covered by tests. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Source software name and input file names are recorded with the imported data, but the source software version is recorded nowhere. See 3."
  features:
    - label: reads DIA-NN output
      status: "found"
      implementation: "prolfquapp::preprocess_DIANN (software keys DIANN, DIANN_PEPTIDE); reads DIA-NN report.tsv, diann-output.tsv or report.parquet via diann_read_output() and read_diann_report()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L225-L286, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L137, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L196-L202"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_DIANN.Rd#L5-L7"
    - label: reads MaxQuant output
      status: "found"
      implementation: "prolfquapp::preprocess_MQ_peptide (software keys MAXQUANT, MAXQUANT_PEPTIDE); tidyMQ_Peptides() parses peptides.txt"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L213-L267, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L121"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_MQ_peptide.Rd#L5-L7"
    - label: reads FragPipe output
      status: "found"
      implementation: "prolfquapp::preprocess_FP_PSM (software keys FP_TMT, FP_TMT_PEPTIDE) parses psm.tsv; FragPipe-DIA/LFQ MSstats exports go through prolfquapp::preprocess_MSstats_FPDIA and preprocess_MSstats (software keys MSSTATS_FP_DIA, MSSTATS_FP_DIA_PEPTIDE, MSSTATS, MSSTATS_PEPTIDE)"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L250-L311, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L142-L161, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L34-L45"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L22, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_FP_PSM.Rd#L5-L7, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_MSstats_FPDIA.Rd#L5-L7"
    - label: reads Spectronaut output
      status: "found"
      implementation: "prolfquapp::preprocess_BGS (software keys BGS, BGS_PEPTIDE) reads the Spectronaut BGS factory report TSV via read_BGS()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L97-L150, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L5-L32, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess-reader-contracts.R#L214-L248"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "found"
      implementation: "prolfqua::build_lfqdata() with prolfqua::AnalysisConfiguration; wide tables are converted to long format first (e.g. tidyr::pivot_longer())"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L310-L313, https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L326-L372, https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L106-L126"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/CreatingConfigurations.Rmd#L36-L94, https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_lfqdata.Rd#L18-L26"
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "found"
      implementation: "prolfquapp::DEAReportGenerator$make_SummarizedExperiment(), prolfquapp::write_summarized_experiment_h5ad() (atomic h5ad via write_h5ad_atomic()), prolfquapp::preprocess_anndata_from_lfq() and LFQData_from_anndata() (AnnData round-trip), write_h5mu() (MuData); prolfqua::lfqdata_to_summarized_experiment()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L309-L397, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/summarized_experiment_anndata.R#L26-L51, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN_anndata.R#L83-L170, https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L624-L639"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/write_summarized_experiment_h5ad.Rd#L5-L11, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/DEAReportGenerator.Rd#L220-L233"
  new_features:
    - label: "reads MSstats output"
      implementation: "prolfquapp::preprocess_MSstats() (software keys MSSTATS, MSSTATS_PEPTIDE)"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L176-L195"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_MSstats.Rd#L5-L6, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L58-L69"
    - label: "reads mzMine output"
      implementation: "prolfquapp::preprocess_mzMine() (software keys MZMINE, MZMINEannot)"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MzMine.R#L107"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_mzMine.Rd#L5-L6, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L99-L108"
    - label: "reads an apb-export AnnData file from any supported vendor"
      implementation: "prolfquapp::preprocess_APB() (software keys APB, APB_PEPTIDE) reads the .h5ad file apb-export writes"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L53"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_APB.Rd#L5-L6, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L22-L33"
  defects:
    - summary: "The Spectronaut (BGS) reader's documentation title says it preprocesses DIA-NN output: the roxygen title of preprocess_BGS() and its rendered man page read \"preprocess DIANN ouput, filter by q_value and nr_peptides\""
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L75, https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_BGS.Rd#L5"
  not_run:
    - "Reader behaviour on real DIA-NN, MaxQuant, FragPipe and Spectronaut exports was not exercised; nothing was installed or run, tests were read only."
    - "The AnnData/SummarizedExperiment round-trip value-preservation tests were read, not executed, so runtime fidelity of the h5ad round-trip is unverified."
    - "The prolfquapp CLI end-to-end (shell scripts, Quarto report rendering) was not exercised."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: io
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD` — exit 0
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD` — exit 0
  - `ls`, `grep -rn`, `rg`-style searches, `nl -ba`, `sed -n`, `awk`, `wc -l` over the two checkouts and the skill references — all exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua's IO part is split across the two components: `prolfqua::build_lfqdata()` is the documented generic entry point that turns a configured long table (wide tables pivoted to long first) into an `LFQData` with checked types and unique feature/sample keys, while `prolfquapp` adds per-software readers (DIA-NN, MaxQuant, FragPipe, Spectronaut-as-BGS, plus MSstats, mzMine and apb-export AnnData) that all funnel into `build_lfqdata`, and writers for SummarizedExperiment, AnnData and MuData artifacts. Input checking and output documentation/testing are met (✓, ✓); provenance of the source software is incomplete because no vendor software version is recorded anywhere (✗). AlphaDIA output is not read by either component.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✓ | Type, length and presence checks with classed diagnostic messages, plus feature/sample key uniqueness checks, on the documented entry points; tested. See 1. |
| IO-STD-OUTPUT | ✓ | Return types and written artifact structures are documented and covered by tests. See 2. |
| IO-PRV-SOURCE | ✗ | Source software name and input file names are recorded with the imported data, but the source software version is recorded nowhere. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [preprocess_DIANN](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L225-L286) (keys DIANN, DIANN_PEPTIDE; tsv and parquet via [read_diann_report](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L196-L202)), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9) |
| reads MaxQuant output | found | [preprocess_MQ_peptide](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L213-L267) (keys MAXQUANT, MAXQUANT_PEPTIDE), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_MQ_peptide.Rd#L5-L7) |
| reads FragPipe output | found | [preprocess_FP_PSM](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L250-L311) (FP_TMT) and [preprocess_MSstats_FPDIA](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L142-L161) (FragPipe-DIA/LFQ MSstats exports), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L22) |
| reads Spectronaut output | found | [preprocess_BGS](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L97-L150) reads the Spectronaut BGS factory report (keys BGS, BGS_PEPTIDE), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9) |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | found | [build_lfqdata](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L310-L313) + AnalysisConfiguration; wide tables pivoted to long first, [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/CreatingConfigurations.Rmd#L36-L94) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [make_SummarizedExperiment](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L309-L397), [write_summarized_experiment_h5ad](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/summarized_experiment_anndata.R#L36-L51), [lfqdata_to_summarized_experiment](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L624-L639), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads MSstats output | [preprocess_MSstats](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L176-L195) |
| reads mzMine output | [preprocess_mzMine](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MzMine.R#L107) |
| reads an apb-export AnnData file from any supported vendor | [preprocess_APB](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L53) |

# Details

## 1. IO-STD-INPUT: input checks with diagnostics and identifier uniqueness

The documented generic entry point `prolfqua::build_lfqdata()` runs `setup_analysis()`, which first calls `.assert_response_data()`: the input must be a data frame, the config an `AnalysisConfiguration`, the configured response must be exactly one existing column and numeric, and list columns in configured hierarchy/factor/sample positions are rejected — each with a classed rlang error (`prolfqua_error_bad_argument`, `prolfqua_error_invalid_configuration`, `prolfqua_error_missing_column`) and a diagnostic message naming the offending argument or column (G2.0, G2.1, G2.9). Missing configured columns abort with a message listing them; every setup transformation that changes types or inserts defaults (factor conversion, united keys, default qValue/nr_children, dropped unconfigured columns) is announced by a `prolfqua_message` or warning, and the help documents each one (G2.9).

Identifier uniqueness is checked twice: `LFQData$new()` requires the file-name and hierarchy key columns to be present and to identify each row (`.assert_unique_keys()`, error class `prolfqua_error_duplicate_keys`), and `setup_analysis()` counts observations per (file, hierarchy key) and aborts with the first offending keys when a feature is observed more than once per sample; `debug = TRUE` returns the count table instead. All prolfquapp readers (DIA-NN, MaxQuant, FragPipe, BGS/Spectronaut, MSstats) funnel their joined table through `prolfqua::build_lfqdata()`, so they inherit these checks; the DIA-NN reader additionally stops when the report has neither a `Run` nor a `File.Name` column and when filtering empties the report. Tests cover wrong input classes, missing/character/non-numeric responses, duplicate observations (including two isotope labels) and the announced setup messages (G5.8, EA2.1).

- [`.assert_response_data()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L224-L251)
- [Typed error helpers](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L15-L54)
- [`setup_analysis()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L326-L372)
- [Duplicate handling](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L194-L236)
- [`LFQData$new()` key checks](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L106-L126), [`.assert_unique_keys()`](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L348-L366)
- [build_lfqdata help documenting every announced conversion](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L245-L309)
- [Reader funnelled through build_lfqdata (DIA-NN)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L238-L273), [Run/File.Name and empty-report checks](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L137)
- [Input-validation tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-input-validation.R#L50-L101), [duplicate-observation tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_data_setup.R#L17-L48), [setup-message tests](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-setup-messages.R#L36-L67)

## 2. IO-STD-OUTPUT: documented and tested types and structure of results

Every IO entry point documents its return type and structure. `build_lfqdata()` documents that it returns an `LFQData` keeping the configured analysis columns and stopping on duplicate keys; the readers document `list(lfqdata, protein_annotation)`; `lfqdata_to_summarized_experiment()` documents the assay/rowData/colData layout; `make_SummarizedExperiment()` documents the assays (rawData, transformedData, nr_children, imputedData, ibaq) and the metadata block. The tests cover the documented behaviour: a shared reader-contract helper asserts the returned classes (`LFQData`, `ProteinAnnotation`), the configured hierarchy depth and a non-empty table for every reader (MaxQuant, FragPipe, MSstats, BGS/Spectronaut, mzMine); prolfqua tests assert the data.frame-class contract, missing/invalid responses and the duplicate stop; the SummarizedExperiment writer is tested for typed slots, dimensions and h5ad round-trip equality of axes and values; the AnnData round-trip tests assert data preservation, NA handling and rejection of artifacts without the `prolfquapp` uns namespace (EA4.0, EA6.0).

On G4.0 (file suffixes): the writers do not parse user-supplied file names to append missing suffixes, but the tool never exposes a bare file-name parameter to end users — the CLI constructs the output paths itself with fixed, correct suffixes (`SummarizedExperiment.rds`, `AnnData.h5ad`, `DEAnalyse.rds`, IBAQ `.xlsx`), and `write_h5ad_atomic()` validates the written file by reading it back before renaming. The suffix gap therefore has no user-facing surface in the documented design.

- [build_lfqdata return documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L302-L313), [man page](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_lfqdata.Rd#L18-L26)
- [Reader result contract test helper](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess-reader-contracts.R#L24-L35) and [per-reader tests](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess-reader-contracts.R#L37-L75)
- [make_SummarizedExperiment documentation and structure](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L294-L341)
- [SummarizedExperiment→AnnData conversion tests](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-summarized-experiment-anndata.R#L1-L52), [round-trip value equality](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-summarized-experiment-anndata.R#L201), [AnnData round-trip and schema tests](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-anndata_roundtrip.R#L101-L146)
- [lfqdata_to_summarized_experiment documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L603-L639) and [test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L363-L368)
- [Atomic h5ad writer](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/write_h5ad_atomic.R#L15-L34), [CLI output paths with fixed suffixes](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L185-L194)

## 3. IO-PRV-SOURCE: source software, version and input files with the imported data

What is recorded: the prolfquapp AnnData artifacts carry a `prolfquapp` uns namespace with `source_software` (the software name, e.g. "DIANN"), a `schema_version` and the full analysis configuration, and `validate_prolfquapp_anndata()` requires those keys; the SummarizedExperiment metadata carries `source_software` and a `provenance` list with `input_URL`, `software` and the model; the HTML report provenance records software, input URL, user and prolfquapp version; prolfqua's `Record` records the `build_lfqdata` step with its configuration arguments and the R/prolfqua package versions of every step. Input file identity is partially retained: readers normalise the source file names into a data column (`raw.file` / the configured `file_name`), so each measurement row keeps the name of the file it came from.

What is missing: the version of the source quantification software is not recorded anywhere in either component — searches for any vendor-version capture (e.g. DIA-NN or MaxQuant version) in `R/`, `man/` and the writers' metadata found none; `source_software` holds only a name. And the input file paths are not recorded with the imported data: the `file_name` configuration entry names a column, not a path, the `Record` arguments hold the configuration but no input path, and the per-row file-name column stores normalised base names, not the paths of the imported tables. The criterion asks for software, its version and the input files recorded together; only the software name is, so the criterion is not met.

- [AnnData uns with source_software and analysis_configuration](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN_anndata.R#L138-L170), [required keys](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/anndata_to_lfqdata.R#L84-L106)
- [SummarizedExperiment metadata provenance](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L344-L370)
- [Report provenance fields (report, not imported data)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_provenance.R#L79-L93)
- [Record step arguments and package versions](https://github.com/prolfqua/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L57-L77), [settings()/provenance() documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L3-L20)
- [Input file names kept per row (DIA-NN)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L129-L136)

# Defects noticed

- The Spectronaut (BGS) reader's documentation title contradicts what the function reads: the roxygen title of `preprocess_BGS()` and its rendered man page say "preprocess DIANN ouput, filter by q_value and nr_peptides", a copy of the DIA-NN reader's title, while the function reads the Spectronaut BGS factory report ([R/preprocess_BGS_default.R L75](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L75), [man/preprocess_BGS.Rd L5](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_BGS.Rd#L5)). This does not change the IO-STD-INPUT verdict, whose evidence is the code path through `build_lfqdata()`, but it is a documentation error reported to the authors.

# Not run

- Reader behaviour on real DIA-NN, MaxQuant, FragPipe and Spectronaut exports was not exercised; nothing was installed or run, tests were read only.
- The AnnData/SummarizedExperiment round-trip value-preservation tests were read, not executed, so runtime fidelity of the h5ad round-trip is unverified.
- The prolfquapp CLI end-to-end (shell scripts, Quarto report rendering) was not exercised.