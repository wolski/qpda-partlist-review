---
title: "prolfqua — IO: adversary review"
author: "qpda run operator (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "confirmed"
      reason: "The classed type/length/presence checks and the duplicate-key stops described in the report are in the code at the pinned commit and the reviewer opened every cited file. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "Return types and artifact structures are documented and asserted by the cited tests; the G4.0 suffix-gap discussion is a design judgement but the criterion's documented-and-tested requirement is met. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "No vendor software version is recorded in either component (only the software name, the schema version and the R/prolfqua package versions); input paths are reduced to normalised base names. See 3."
  feature_checks:
    - label: reads DIA-NN output
      outcome: "confirmed"
      reason: "preprocess_DIANN (keys DIANN, DIANN_PEPTIDE) reads report.tsv / diann-output.tsv / report.parquet via diann_read_output() and read_diann_report(); every cited line verified. See 4."
    - label: reads MaxQuant output
      outcome: "confirmed"
      reason: "preprocess_MQ_peptide (keys MAXQUANT, MAXQUANT_PEPTIDE) and tidyMQ_Peptides() parse peptides.txt; cited lines verified. See 5."
    - label: reads FragPipe output
      outcome: "confirmed"
      reason: "preprocess_FP_PSM (keys FP_TMT, FP_TMT_PEPTIDE) parses psm.tsv and preprocess_MSstats_FPDIA / preprocess_MSstats cover FragPipe-DIA/LFQ MSstats exports; cited lines verified. See 6."
    - label: reads Spectronaut output
      outcome: "confirmed"
      reason: "preprocess_BGS (keys BGS, BGS_PEPTIDE) reads the Spectronaut BGS factory report via read_BGS(), and test-preprocess-reader-contracts.R L214-L248 asserts the hierarchy mapping. See 7."
    - label: reads a generic long or wide table
      outcome: "confirmed"
      reason: "build_lfqdata() + AnalysisConfiguration reads configured long tables, with wide tables pivoted to long first as shown in CreatingConfigurations.Rmd; cited lines verified. See 8."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      outcome: "confirmed"
      reason: "make_SummarizedExperiment(), write_summarized_experiment_h5ad()/write_h5ad_atomic(), preprocess_anndata_from_lfq()/LFQData_from_anndata(), write_h5mu() and lfqdata_to_summarized_experiment() all exist at the pinned commit. See 9."
    - label: "reads MSstats output"
      outcome: "confirmed"
      reason: "preprocess_MSstats() (keys MSSTATS, MSSTATS_PEPTIDE) exists; the label is neutral and no existing IO row covers MSstats. See 10."
    - label: "reads mzMine output"
      outcome: "confirmed"
      reason: "preprocess_mzMine() (keys MZMINE, MZMINEannot) exists; the label is neutral and no existing IO row covers mzMine. See 11."
    - label: "reads an apb-export AnnData file from any supported vendor"
      outcome: "confirmed"
      reason: "preprocess_APB() (keys APB, APB_PEPTIDE) reads the .h5ad via anndataR::read_h5ad(); the label is neutral and no existing IO row covers reading apb-export AnnData. See 12."
  not_run:
    - "No code of either component was installed, built, run or tested; verification was read-only (git clone, ls, nl, sed, grep, cat). Runtime fidelity of the readers and of the h5ad/AnnData round-trip on real exports therefore remains unverified, as the reviewed report itself records."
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

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 (both `git rev-parse HEAD` match the pinned commits)
- Session read: the pi JSONL session (`input/session.jsonl`, 169 messages) shows 90 tool calls. The reviewer cloned both components, read the skill references, then inspected the code and docs with `ls`, `cat`, `grep -rn`, `nl -ba`, `sed -n`, `awk`, `wc -l`. It read the full `R/tidyMS_data_setup.R`, `R/conditions.R`, `R/LFQData.R`, `R/Record.R`, `R/record_accessors.R`, the preprocess_* readers, the writer and provenance files, `man/*.Rd` via grep, the vignette, `README.md`, and the test files `test-preprocess-reader-contracts.R`, `test-input-validation.R`, `test-LFQData.R`, `test-summarized-experiment-anndata.R`, `test-anndata_roundtrip.R` (the last two via `grep -n "test_that"`, showing the test titles and line numbers). It never installed or executed the tool, and never modified the clones (`git status --porcelain` clean).
- Prompt check: passed, quoted from `input/prompt_check.txt`: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts are confirmed and all nine checked features (six found, three new) are confirmed; no verdict was disputed and no feature claim was false. The report's IO-PRV-SOURCE ✗ is the strongest finding and is well supported: neither component records a vendor software version with the imported data. The BGS/Spectronaut documentation-title defect the report flags is real.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✓ | confirmed | The classed type/length/presence checks and the duplicate-key stops described are in the code and the reviewer opened every cited file. See 1. |
| IO-STD-OUTPUT | ✓ | confirmed | Return types and artifact structures are documented and asserted by the cited tests; the G4.0 suffix-gap discussion is a design judgement but the criterion's requirement is met. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | No vendor software version is recorded in either component; input paths are reduced to normalised base names. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | preprocess_DIANN (DIANN, DIANN_PEPTIDE) reads the DIA-NN report via diann_read_output()/read_diann_report(). See 4. |
| reads MaxQuant output | confirmed | preprocess_MQ_peptide (MAXQUANT, MAXQUANT_PEPTIDE) + tidyMQ_Peptides() parse peptides.txt. See 5. |
| reads FragPipe output | confirmed | preprocess_FP_PSM (FP_TMT, FP_TMT_PEPTIDE) parses psm.tsv; preprocess_MSstats_FPDIA/preprocess_MSstats cover FragPipe-DIA/LFQ. See 6. |
| reads Spectronaut output | confirmed | preprocess_BGS (BGS, BGS_PEPTIDE) reads the BGS factory report via read_BGS(). See 7. |
| reads a generic long or wide table | confirmed | build_lfqdata() + AnalysisConfiguration; wide tables pivoted to long first. See 8. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | make_SummarizedExperiment, write_summarized_experiment_h5ad/write_h5ad_atomic, preprocess_anndata_from_lfq/LFQData_from_anndata, write_h5mu, lfqdata_to_summarized_experiment. See 9. |
| reads MSstats output | confirmed | preprocess_MSstats() (MSSTATS, MSSTATS_PEPTIDE); no existing row covers MSstats. See 10. |
| reads mzMine output | confirmed | preprocess_mzMine() (MZMINE, MZMINEannot); no existing row covers mzMine. See 11. |
| reads an apb-export AnnData file from any supported vendor | confirmed | preprocess_APB() (APB, APB_PEPTIDE) reads the .h5ad via anndataR::read_h5ad(); no existing row covers it. See 12. |

# Details

## 1. IO-STD-INPUT: input checks with diagnostics and identifier uniqueness

The report's description matches the code. `.assert_response_data()` checks the data is a data frame, `config` is an `AnalysisConfiguration`, the response is exactly one existing numeric column, and configured hierarchy/factor/sample columns are not list columns, each with a classed rlang error (`prolfqua_error_bad_argument`, `prolfqua_error_invalid_configuration`, `prolfqua_error_missing_column`) ([conditions.R L224-L251](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L224-L251)). `setup_analysis()` calls it first, aborts on missing configured columns with a listing message, and announces each conversion with `inform_prolfqua` ([tidyMS_data_setup.R L326-L374](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L326-L374)). Uniqueness is checked twice: `LFQData$new()` calls `.assert_unique_keys()` on file-name + hierarchy keys ([LFQData.R L106-L116](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L106-L116), [conditions.R L348-L366](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L348-L366)), and `setup_analysis()` counts per (file, hierarchy) and aborts with the first offending keys, returning the count table when `debug = TRUE` ([tidyMS_data_setup.R L218-L233](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L218-L233)). The DIA-NN reader stops on a missing `Run`/`File.Name` column and on an empty post-filter report ([preprocess_DIANN.R L130-L133](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L130-L133), [L243-L251](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L243-L251)). The cited tests do assert wrong input classes, missing/character/non-numeric responses, and duplicate observations ([test-input-validation.R L50-L101](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-input-validation.R#L50-L101), [test-tidyMS_data_setup.R L17-L48](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_data_setup.R#L17-L48)). The report's IO-STD-INPUT ✓ is confirmed. I found no counter-evidence: the checks are on the documented entry points (`build_lfqdata`/`LFQData$new`), not on a hidden path.

## 2. IO-STD-OUTPUT: documented and tested types and structure of results

The report's claims hold. `build_lfqdata()` documents its return and its duplicate-key stop ([tidyMS_data_setup.R L235-L314](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L235-L314)); the readers document `list(lfqdata, protein_annotation)`; `lfqdata_to_summarized_experiment()` documents the assay/rowData/colData layout ([LFQData.R L603-L639](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L603-L639)); `make_SummarizedExperiment()` documents the assays and metadata block ([R6_DEAReportGenerator.R L294-L397](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L294-L397)). The reader-contract helper asserts `LFQData`/`ProteinAnnotation`, hierarchy depth and a non-empty table for each reader ([test-preprocess-reader-contracts.R L24-L75](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess-reader-contracts.R#L24-L75)). The SummarizedExperiment→AnnData tests assert typed slots, dimensions, axes/values round-trip equality and schema keys ([test-summarized-experiment-anndata.R L1-L52](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-summarized-experiment-anndata.R#L1-L52), [L201](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-summarized-experiment-anndata.R#L201)); the AnnData round-trip tests cover data preservation, NA handling and rejection of artifacts without the `prolfquapp` uns namespace ([test-anndata_roundtrip.R L101-L146](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-anndata_roundtrip.R#L101-L146)). On G4.0, the report is honest that the writers do not parse user-supplied names, and the CLI builds the output paths itself with fixed suffixes ([quarto_report_helpers.R L185-L194](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L185-L194)). This is a design judgement (an exported `write_summarized_experiment_h5ad(se, path)` does take a user path), but the criterion's core requirement — documented and tested types/structure — is met, so the ✓ stands. Confirmed.

## 3. IO-PRV-SOURCE: source software, version and input files with the imported data

The report's ✗ is supported. The AnnData `uns[["prolfquapp"]]` block carries `source_software` (a name), `schema_version` and the analysis configuration, but no vendor version ([preprocess_DIANN_anndata.R L123-L170](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN_anndata.R#L123-L170)); `validate_prolfquapp_anndata()` requires only those keys ([anndata_to_lfqdata.R L84-L106](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/anndata_to_lfqdata.R#L84-L106)). The SummarizedExperiment metadata carries `source_software` and a `provenance` list with `input_URL`, `software` and `model` ([R6_DEAReportGenerator.R L344-L370](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L344-L370)); the report provenance records software, input URL, user and `prolfquapp_version` ([report_provenance.R L79-L93](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_provenance.R#L79-L93)). `Record` records R/prolfqua package versions per step, not a vendor version ([Record.R L57-L77](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/Record.R#L57-L77)). My own searches for any vendor-version capture (`software_version`, `diann.*version`, `maxquant.*version`, etc.) in both repos found only parsing-version comments in the FragPipe readers and the `schema_version`/`prolfquapp_version` fields. The per-row file-name column stores normalised base names, not the imported paths ([preprocess_DIANN.R L134](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L134)). So the criterion (software, version and input files recorded together) is not met. Confirmed.

## 4. reads DIA-NN output

`preprocess_DIANN()` ([preprocess_DIANN.R L225-L286](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L225-L286)) is wired to keys `DIANN` and `DIANN_PEPTIDE` ([preprocess_software.R L10-L21](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L10-L21)). `get_DIANN_files()` looks for `report.parquet`, `report.tsv` or `diann-output.tsv` ([L178-L192](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L178-L192)); `read_diann_report()` reads parquet or tsv ([L196-L202](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L196-L202)); `diann_read_output()` filters and normalises ([L123-L137](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L123-L137)). Documentation at README.md#L9 and man/preprocess_DIANN.Rd#L5-L7. Confirmed.

## 5. reads MaxQuant output

`preprocess_MQ_peptide()` ([preprocess_MaxQuant.R L213-L267](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L213-L267)) is wired to keys `MAXQUANT`/`MAXQUANT_PEPTIDE` ([preprocess_software.R L46-L57](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L46-L57)); `tidyMQ_Peptides()` parses `peptides.txt` ([L121](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L121)), and `get_MQ_peptide_files()` requires `peptides.txt`. Documentation at README.md#L9, man/preprocess_MQ_peptide.Rd#L5-L7. Confirmed.

## 6. reads FragPipe output

`preprocess_FP_PSM()` ([preprocess_FP_PSM.R L250-L311](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L250-L311)) is wired to keys `FP_TMT`/`FP_TMT_PEPTIDE` ([preprocess_software.R L34-L45](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L34-L45)); `get_FP_PSM_files()` requires `psm.tsv` ([L233-L235](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L233-L235)). FragPipe-DIA/LFQ MSstats exports go through `preprocess_MSstats_FPDIA()` ([preprocess_MSstats.R L142-L161](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L142-L161)) and `preprocess_MSstats()` ([L176-L195](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L176-L195)). Documentation at README.md#L22, man/preprocess_FP_PSM.Rd#L5-L7, man/preprocess_MSstats_FPDIA.Rd#L5-L7. Confirmed.

## 7. reads Spectronaut output

`preprocess_BGS()` ([preprocess_BGS_default.R L97-L150](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L97-L150)) is wired to keys `BGS`/`BGS_PEPTIDE` ([preprocess_software.R L82-L93](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L82-L93)); `read_BGS()` reads the Spectronaut "BGS Factory Report (Normal).tsv" ([L5-L32](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L5-L32)). The contract test asserts the Spectronaut hierarchy mapping ([test-preprocess-reader-contracts.R L214-L248](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess-reader-contracts.R#L214-L248)). Documentation at README.md#L9. Confirmed.

## 8. reads a generic long or wide table

`build_lfqdata()` is the documented entry point, using `AnalysisConfiguration` ([tidyMS_data_setup.R L310-L313](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L310-L313)); `setup_analysis()` prepares the long table ([L326-L374](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L326-L374)); `LFQData$new()` checks keys ([LFQData.R L106-L126](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L106-L126)). The vignette shows the wide→long pivot via `tidyr::pivot_longer()` before `build_lfqdata()` ([CreatingConfigurations.Rmd L36-L94](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/CreatingConfigurations.Rmd#L36-L94)), and the man page documents the return ([man/build_lfqdata.Rd#L18-L26](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_lfqdata.Rd#L18-L26)). Confirmed.

## 9. writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)

All the named writers exist: `make_SummarizedExperiment()` ([R6_DEAReportGenerator.R L309-L397](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L309-L397)); `write_summarized_experiment_h5ad()` using the atomic `write_h5ad_atomic()` ([summarized_experiment_anndata.R L26-L51](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/summarized_experiment_anndata.R#L26-L51), [write_h5ad_atomic.R L15](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/write_h5ad_atomic.R#L15)); `preprocess_anndata_from_lfq()` ([preprocess_DIANN_anndata.R L83-L170](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN_anndata.R#L83-L170)); `LFQData_from_anndata()` ([anndata_to_lfqdata.R L18](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/anndata_to_lfqdata.R#L18)); `write_h5mu()` ([mudata_io.R L13](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/mudata_io.R#L13)); and `lfqdata_to_summarized_experiment()` ([LFQData.R L624-L639](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L624-L639)). Documentation at README.md#L9, man/write_summarized_experiment_h5ad.Rd#L5-L11, man/DEAReportGenerator.Rd#L220-L233. Confirmed.

## 10. reads MSstats output

`preprocess_MSstats()` exists ([preprocess_MSstats.R L176-L195](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L176-L195)) and is wired to keys `MSSTATS`/`MSSTATS_PEPTIDE` ([preprocess_software.R L58-L69](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L58-L69)). The label is neutral, and no existing IO row covers MSstats (the FragPipe row covers FragPipe-specific exports via `preprocess_MSstats_FPDIA`, which is a distinct path). Confirmed.

## 11. reads mzMine output

`preprocess_mzMine()` exists ([preprocess_MzMine.R L107](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MzMine.R#L107)) and is wired to keys `MZMINE`/`MZMINEannot` ([preprocess_software.R L99-L108](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L99-L108)). The label is neutral and no existing IO row covers mzMine. Confirmed.

## 12. reads an apb-export AnnData file from any supported vendor

`preprocess_APB()` exists ([preprocess_APB.R L53](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L53)) and is wired to keys `APB`/`APB_PEPTIDE` ([preprocess_software.R L22-L33](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L22-L33)). `get_APB_files()` requires exactly one `.h5ad` file ([preprocess_APB.R L13-L19](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L13-L19)), and `preprocess_APB()` reads it with `anndataR::read_h5ad()` ([L63](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L63)). The label is neutral; no existing IO row covers reading apb-export AnnData. Confirmed.

# Not run

- No code of either component was installed, built, run or tested; verification was read-only. Runtime fidelity of the readers on real DIA-NN, MaxQuant, FragPipe and Spectronaut exports, and of the h5ad/AnnData and SummarizedExperiment round-trips, remains unverified (the reviewed report records the same).
- The prolfquapp CLI end-to-end (shell scripts, Quarto report rendering) was not exercised.
