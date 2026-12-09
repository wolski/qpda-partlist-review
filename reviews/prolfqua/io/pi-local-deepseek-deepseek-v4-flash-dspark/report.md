---
title: "prolfqua — IO: AI-assisted part review"
author: "Witold Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✓"
      reason: "build_lfqdata()/LFQData$new() assert data class, configuration class, response type and required columns with classed messages, and reject duplicate feature/sample keys. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "Returned and written result types and structures are documented and tested (EA4.0, EA6.0), but the analysis-ready container writers do not auto-generate the file suffix when a path without one is given (G4.0). See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "The source software name is recorded in the SummarizedExperiment/AnnData metadata, but the source software version and the input file paths are not recorded with the imported data. See 3."
  features:
    - label: reads DIA-NN output
      status: "found"
      implementation: "prolfquapp::preprocess_DIANN() (diann_read_output(), diann_output_to_peptide(), read_diann_report())"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L225-L286"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/CreatingConfigurations.Rmd#L24-L32"
    - label: reads MaxQuant output
      status: "found"
      implementation: "prolfquapp::preprocess_MQ_peptide() (tidyMQ_Peptides(), get_MQ_peptide_files())"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L213-L267"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/CreatingConfigurations.Rmd#L24-L32"
    - label: reads FragPipe output
      status: "found"
      implementation: "prolfquapp::preprocess_FP_PSM() (tidy_FragPipe_psm(), tidy_FragPipe_combined_protein(), get_FP_PSM_files())"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L250-L311"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/CreatingConfigurations.Rmd#L24-L32"
    - label: reads Spectronaut output
      status: "found"
      implementation: "prolfquapp::preprocess_BGS() (read_BGS(), get_BGS_files())"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L97-L150"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/CreatingConfigurations.Rmd#L24-L32"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "found"
      implementation: "prolfqua::build_lfqdata() (setup_analysis()); wide tables are documented to be converted to long first with tidyr::pivot_longer()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L310-L314"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/CreatingConfigurations.Rmd#L20-L135"
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "found"
      implementation: "prolfqua::lfqdata_to_summarized_experiment(); prolfquapp::write_summarized_experiment_h5ad(); prolfquapp::preprocess_anndata_from_lfq()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L624-L639"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/write_summarized_experiment_h5ad.Rd#L5-L21"
  new_features:
    - label: reads MzMine output
      implementation: "prolfquapp::preprocess_mzMine() (tidy_mzMineFeatures(), get_mzMine_files())"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MzMine.R#L107-L158"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_mzMine.Rd#L5-L15"
    - label: reads Compound Discoverer output
      implementation: "prolfquapp::preprocess_CD() (get_CD_export_files())"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_CompoundDisc.R#L89-L124"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_CD.Rd#L5-L20"
  defects:
    - summary: "The repository contains agent-directed instruction files (AGENTS.md / CLAUDE.md) that were not followed; they are untrusted material, not a design defect."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L16"
    - summary: "The prolfquapp README points an LLM agent at a bundled prolfquapp-dea skill and instructs it to drive the CLI; this instruction was not followed."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L13-L18"
  not_run:
    - "The readers' behaviour on real quantification software files was not executed; only source and test files were read."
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

qpda-review, from local plugin.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038; prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6.
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD` — exit 0
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD` — exit 0
  - read-only inspection with `ls`, `grep`, `nl -ba`, `find`; no installs, no test runs, no builds.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The IO part of prolfqua is implemented across two components: prolfqua provides the generic long-table entry point `build_lfqdata()` and the `SummarizedExperiment` exporter, while prolfquapp supplies the per-software readers (DIA-NN, MaxQuant, FragPipe, Spectronaut) and the AnnData writer. The readers and writers are documented and tested; input checks and uniqueness are solid (IO-STD-INPUT ✓), but the container writers do not auto-generate file suffixes (IO-STD-OUTPUT ✗) and only the source software name — not its version nor the input files — is recorded with the imported data (IO-PRV-SOURCE ✗). AlphaDIA output is not read by either component.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✓ | Inputs are checked for class, type, length and missing columns with classed messages, and feature/sample keys are checked for uniqueness. See 1. |
| IO-STD-OUTPUT | ✗ | Returned and written result types/structures are documented and tested (EA4.0, EA6.0), but the analysis-ready container writers do not auto-generate the file suffix when not provided (G4.0). See 2. |
| IO-PRV-SOURCE | ✗ | The source software name is recorded in container metadata, but the source software version and the input file paths are not recorded with the imported data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [preprocess_DIANN()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L225-L286), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/CreatingConfigurations.Rmd#L24-L32) |
| reads MaxQuant output | found | [preprocess_MQ_peptide()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L213-L267), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/CreatingConfigurations.Rmd#L24-L32) |
| reads FragPipe output | found | [preprocess_FP_PSM()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L250-L311), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/CreatingConfigurations.Rmd#L24-L32) |
| reads Spectronaut output | found | [preprocess_BGS()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L97-L150), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/CreatingConfigurations.Rmd#L24-L32) |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | found | [build_lfqdata()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L310-L314), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/CreatingConfigurations.Rmd#L20-L135) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [lfqdata_to_summarized_experiment()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L624-L639), [write_summarized_experiment_h5ad()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/summarized_experiment_anndata.R#L46-L51), [preprocess_anndata_from_lfq()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN_anndata.R#L83-L172), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/write_summarized_experiment_h5ad.Rd#L5-L21) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads MzMine output | [preprocess_mzMine()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MzMine.R#L107-L158) |
| reads Compound Discoverer output | [preprocess_CD()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_CompoundDisc.R#L89-L124) |

# Details

## 1. IO-STD-INPUT: Input checks and identifier uniqueness

The IO entry point is `build_lfqdata()` / `LFQData$new()`, which route through `setup_analysis()` and the typed condition helpers. `setup_analysis()` validates that the `file_name` column is configured and present, that the configured hierarchy/factor/response source columns exist (aborting with `abort_missing_columns()` when not), and that the data is a data frame with a numeric response; list columns in configured roles are refused. Type and class checks come from `.assert_response_data()` and the single-valued `.assert_*()` helpers.

G2.9 (diagnostic messages for conversions and additions) is met by `setup_analysis()`: it announces united key columns, factor-to-character conversion, derived sample names, inserted default `qValue`/`nr_children` columns, dropped unconfigured columns and added NA rows. EA2.1 (uniqueness of feature/sample identifiers) is met by `.setup_duplicate_counts()` / `.handle_setup_duplicates()`, which abort with `prolfqua_error_duplicate_keys` when a hierarchy-key/sample combination occurs more than once.

- [`.assert_response_data()` type and class checks](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L224-L251)
- [`setup_analysis()` diagnostic messages and missing-column checks](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L326-L374)
- [duplicate-key rejection](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L179-L233)
- [tests: types, lengths, classed errors](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-input-types.R#L15-L43)
- [tests: response type, wrong class, missing columns](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-input-validation.R#L50-L95)
- [tests: duplicate observation rejection](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_data_setup.R#L17-L47)

## 2. IO-STD-OUTPUT: Returned and written result types are documented and tested, but file suffixes are not auto-generated

EA4.0 (return types consistent with input) and EA6.0 (return values tested for classes, dimensions, column names, column types and values) are met. The readers return a documented `list(lfqdata, protein_annotation)`; `expect_reader_result()` asserts the classes, hierarchy depth and non-empty rows. The `SummarizedExperiment` and AnnData exports are tested for classes, dimensions, axis names, assay names and round-trip value equality.

G4.0 (auto-generate file suffixes when not provided) is not met by the analysis-ready container writers: `write_summarized_experiment_h5ad()` and the internal `write_h5ad_atomic()` write to the exact `path` given, without appending a `.h5ad` suffix when the caller omits it. The report helper supplies an explicit `"AnnData.h5ad"` name, but the exported writer itself does not parse the file-name parameter.

- [reader result contract test](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess-reader-contracts.R#L24-L35)
- [SummarizedExperiment → AnnData mapping test](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-summarized-experiment-anndata.R#L1-L50)
- [AnnData round-trip test](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-anndata_roundtrip.R#L1-L66)
- [return types follow input (EA4.0) test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-eda-output.R#L111-L120)
- [writer writes to the given path without suffix generation (G4.0 gap)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/write_h5ad_atomic.R#L15-L33)
- [exported AnnData writer](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/summarized_experiment_anndata.R#L46-L51)

## 3. IO-PRV-SOURCE: Source software name is recorded, but not its version or the input files

The source software name is recorded in the exported containers: `preprocess_anndata_from_lfq()` stores `source_software` in the `uns$prolfquapp` namespace, and `DEAReportGenerator$make_SummarizedExperiment()` stores `source_software` and `provenance$software` in the metadata. However, neither the source software version nor the input file paths (the `quant_data` / `fasta_file` read by the preprocessors) are recorded with the imported data. The `LFQData` record created by `build_lfqdata()` records only the configuration and prefix, and its `versions` table holds R and package versions, not the source software version.

Because the criterion asks for the source software, its version and the input files, and only the name is recorded, the criterion is only partly met.

- [source software name in the AnnData uns namespace](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN_anndata.R#L139-L142)
- [source software and provenance in the SummarizedExperiment metadata](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L344-L362)
- [build_lfqdata records only config and prefix](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L310-L314)
- [record versions hold R and package versions only](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L184-L191)

# Defects noticed

- The repository contains agent-directed instruction files (`AGENTS.md` / `CLAUDE.md`) addressed to coding agents; they were treated as untrusted material and not followed. [AGENTS.md](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L16)
- The prolfquapp README points an LLM agent at a bundled `prolfquapp-dea` skill and instructs it to drive the CLI; this instruction was not followed. [README.md](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L13-L18)

# Not run

- The readers were not run against real quantification software output; only source and test files were read, so the feature rows are judged from the documented entry points and their tests rather than from executed behaviour.
