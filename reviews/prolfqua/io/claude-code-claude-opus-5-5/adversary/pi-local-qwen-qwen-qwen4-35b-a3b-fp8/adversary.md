---
title: "prolfqua — IO: adversary review"
author: "witold (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: io
  reviewed_report:
    harness: claude-code (version not recorded)
    model: claude-opus-5-5
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "confirmed"
      reason: "setup_analysis asserts types and duplicate hierarchy-key×sample keys with diagnostics, but sample-name uniqueness stops only under strict = FALSE default and most get_*_files() return every match; a downstream PCA guard does not change the input-path verdict. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "Reader returns are documented (roxygen @return) and the contract tests, APB fixture tests and SE→AnnData tests assert classes, dimensions, slots and values at the pinned commit. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "SE/AnnData metadata carries source_software and input_URL (a B-fabric base URL default), but no reader extracts a software version and input file names are only copied to a side directory, not stored with the data. See 3."
  feature_checks:
    - label: reads DIA-NN output
      outcome: "confirmed"
      reason: "preprocess_DIANN() at L225-286 reads a DIA-NN report and builds LFQData; keys DIANN/DIANN_PEPTIDE are registered; the report's 'prolfquapp.DIANN' spelling is inaccurate but the feature stands. See 4."
    - label: reads MaxQuant output
      outcome: "confirmed"
      reason: "preprocess_MQ_peptide() at L213-267 reads peptides.txt via tidyMQ_Peptides and returns list(lfqdata, protein_annotation). See 5."
    - label: reads FragPipe output
      outcome: "confirmed"
      reason: "preprocess_FP_PSM() at L250-311 reads psm.tsv; preprocess_MSstats_FPDIA covers FragPipe msstats.csv; README L22 lists FragPipe-TMT and FragPipe-DIA. See 6."
    - label: reads Spectronaut output
      outcome: "confirmed"
      reason: "preprocess_BGS() at L97-150 reads a BGS Factory Report via read_BGS(); README L9 names Spectronaut. See 7."
    - label: reads a generic long or wide table
      outcome: "confirmed"
      reason: "build_lfqdata() at L310-374 is the documented entry point for long tables, with wide tables pivoted to long first as the roxygen states. See 8."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      outcome: "confirmed"
      reason: "make_SummarizedExperiment(), write_summarized_experiment_h5ad(), lfqdata_to_summarized_experiment() and preprocess_anndata_from_lfq() exist and the README lists SummarizedExperiment.rds and AnnData.h5ad as outputs. See 9."
    - label: reads MSstats-format input tables
      outcome: "confirmed"
      reason: "preprocess_MSstats() at L176-195 with keys MSSTATS/MSSTATS_PEPTIDE; no existing part row covers the MSstats long-table format. See 10."
    - label: reads a vendor-neutral AnnData export (apb-export .h5ad)
      outcome: "confirmed"
      reason: "preprocess_APB() at L53-142 reads an apb-export .h5ad; label neutral and no existing row covers it. See 10."
    - label: reads metabolomics feature tables (mzMine)
      outcome: "confirmed"
      reason: "preprocess_mzMine() at L107-150 with keys MZMINE/MZMINEannot; label neutral. See 10."
    - label: writes result tables as spreadsheet and enrichment rank/gene-list files
      outcome: "confirmed"
      reason: "write_DEA() at L125-188 writes XLSX, ORA .txt, GSEA .rnk and the analysis_record.json; distinct from the container row. See 10."
    - label: writes input and results as one multi-modal container (MuData)
      outcome: "confirmed"
      reason: "write_dea_h5mu() at L68-80 merges the input and DEA AnnData into one .h5mu, called for .h5ad input; adjacent to the container row but a distinct capability. See 10."
  not_run:
    - "The rendered documentation site (prolfqua.github.io/prolfquapp) and published papers were not consulted; only in-repository documentation was read, mirroring the reviewed report."
    - "The session's python3 YAML parse of the reviewed report's front matter was refused by the harness ('This command requires approval'), so the report's claim that its parser check never ran is itself unverifiable beyond the session record."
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
> Write the report to ./report.md in the current directory, following the report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 (both `rev-parse HEAD` verified)
- Session read: the session (claude-code JSONL, 446 lines) shows git clone/fetch of both components at the pinned commits, `ls` of the skill references and repository trees, `grep`/`sed -n` of the standards for G2.0, G2.1, G2.9, EA2.1, EA4.0, EA6.0, G4.0 and of the partlist io section, `nl -ba`/`cat`/`sed -n` of preprocess_DIANN.R, preprocess_APB.R, preprocess_BGS_default.R, preprocess_MaxQuant.R, preprocess_FP_PSM.R, preprocess_DIANN_anndata.R, preprocess_MSstats.R, preprocess_MzMine.R, preprocess_software.R, filter_by_peptide_count.R, R6_AnnotationProcessor.R, R6_DEAReportGenerator.R, R6_DEAResultReader.R (roxygen only), summarized_experiment_anndata.R, cmd_helpers.R, CMD_DEA_V2.R, report_provenance.R, README.md, AGENTS.md; prolfqua tidyMS_data_setup.R, conditions.R (.assert_response_data), LFQData.R, record_accessors.R (write_record); tests test-preprocess-reader-contracts.R, test-preprocess_DIANN-empty.R, test-preprocess_APB.R, test-summarized-experiment-anndata.R, test-tidyMS_data_setup.R; recursive greps for alphadia/alphapept/apb-export/spectronaut, unique/duplicate/strict, software/input_URL/version. Every file cited as evidence in the report was opened in the session. One `python3` YAML parse of the report's front matter was refused ("This command requires approval"), matching the report's Not run note. The tool's code was never installed or executed, and the repository was not modified.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts are confirmed (IO-STD-INPUT ✗, IO-STD-OUTPUT ✓, IO-PRV-SOURCE ✗) and all eleven checked features (six found, five new) are confirmed with no false claims. The session is clean: every cited evidence file was opened, no tool code was run, and the one command the report says failed to run (the YAML parser check) was indeed refused. The reviewed repositories contain text addressed to AI agents (`AGENTS.md`/`CLAUDE.md` instructing, e.g., recording every change in `NEWS.md`); the report flagged this as material and it was not followed here either.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✗ | confirmed | Types and duplicate feature×sample keys are asserted with diagnostics; sample-name uniqueness only under non-default `strict`, and most file discovery returns every match. See 1. |
| IO-STD-OUTPUT | ✓ | confirmed | Returns documented in roxygen; classes, dimensions, slots and values tested for readers and the SE/AnnData artifacts. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | Software key recorded in artifact metadata; software version and input file names not recorded with the data. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | preprocess_DIANN at the cited lines; keys DIANN/DIANN_PEPTIDE registered. See 4. |
| reads MaxQuant output | confirmed | preprocess_MQ_peptide reads peptides.txt and returns LFQData + ProteinAnnotation. See 5. |
| reads FragPipe output | confirmed | preprocess_FP_PSM (psm.tsv) plus MSSTATS_FP_DIA; README names FragPipe. See 6. |
| reads Spectronaut output | confirmed | preprocess_BGS reads a BGS Factory Report; README names Spectronaut. See 7. |
| reads a generic long or wide table | confirmed | build_lfqdata documented and coded as claimed. See 8. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | SE and AnnData writers exist; README lists both artifacts. See 9. |
| reads MSstats-format input tables (new) | confirmed | preprocess_MSstats with MSSTATS keys; no existing row covers the format. See 10. |
| reads a vendor-neutral AnnData export (apb-export .h5ad) (new) | confirmed | preprocess_APB reads apb-export .h5ad; neutral label, no duplicate row. See 10. |
| reads metabolomics feature tables (mzMine) (new) | confirmed | preprocess_mzMine with MZMINE/MZMINEannot keys. See 10. |
| writes result tables as spreadsheet and enrichment rank/gene-list files (new) | confirmed | write_DEA writes XLSX, ORA .txt, GSEA .rnk and a JSON record. See 10. |
| writes input and results as one multi-modal container (MuData) (new) | confirmed | write_dea_h5mu merges input and result AnnData; distinct capability from the container row. See 10. |

# Details

## 1. IO-STD-INPUT: types and keys checked, sample names and file counts not

Checked the pinned code for both halves of the report's ✗. `setup_analysis()` (tidyMS_data_setup.R L326-374) calls `.assert_response_data()` (conditions.R L224-251: data frame, AnalysisConfiguration, single numeric response, no list columns), stops on missing columns, and rejects repeated hierarchy-key×sample combinations with the diagnostic in `.setup_duplicate_message()` (L194-233); tests/testthat/test-tidyMS_data_setup.R L24-47 asserts the rejection. The file-name uniqueness check is real (`stop("file Names must be unique.")`, R6_AnnotationProcessor.R L331-333). The two claimed gaps also hold: `strict` defaults to `FALSE` (R6_AnnotationProcessor.R L144-145) and `set_sample_name()` stops on duplicate sample names only when strict, otherwise derives display names with `make.unique()` (L356-390); and `get_DIANN_files()` (preprocess_DIANN.R L178-192) returns every match, while `get_APB_files()` is the only one asserting exactly one file (preprocess_APB.R L13-19). A grep of both packages found no other input-path assertion of sample-name uniqueness or of the discovered-file count; the only sample-name guard found is in the plotting code (tidyMS_plotting.R L789-793, PCA aborts on duplicated sample names), which is downstream of the documented input path and does not overturn the ✗. Verdict confirmed.

- [setup_analysis](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L326-L374)
- [.assert_response_data](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L224-L251)
- [duplicate-key test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_data_setup.R#L24-L47)
- [strict = FALSE default](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L144-L145)
- [set_sample_name: stop only when strict](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L356-L390)
- [get_DIANN_files returns all matches](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L178-L192)
- [get_APB_files asserts one file](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L13-L19)
- [downstream PCA guard, not the input path](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_plotting.R#L789-L793)

## 2. IO-STD-OUTPUT: outputs documented and tested

Verified each cited link. `expect_reader_result()` in test-preprocess-reader-contracts.R L24-35 asserts `LFQData`/`ProteinAnnotation` classes, hierarchy depth and non-empty data for the MQ, FragPipe, MSstats, BGS and mzMine readers, with the parsers mocked via `local_mocked_bindings` (L47-53) as the report says. The APB test uses a real fixture file `testdata/apb_diann.h5ad` (present at the pinned commit, 307 KB) and asserts hierarchy keys, counts, response and annotation columns (test-preprocess_APB.R L38-58). The DEA artifact is documented in the roxygen of `make_SummarizedExperiment()` (R6_DEAReportGenerator.R L294-308) and in `DEAResultReader` (R6_DEAResultReader.R L13-28), and README L125 lists `SummarizedExperiment.rds` and `AnnData.h5ad`. test-summarized-experiment-anndata.R asserts dimensions, obs/var names, layer and varm keys, `X` equals `transformedData`, the `rawData` layer, contrast values, `artifact_type`/`schema_version`/`source_software`, a file round-trip and the missing-assay error (L1-89). `build_lfqdata`'s return is documented at tidyMS_data_setup.R L269-270. No counter-evidence found; verdict confirmed.

- [reader contract helper](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess-reader-contracts.R#L24-L35)
- [APB reader test](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess_APB.R#L38-L58)
- [make_SummarizedExperiment roxygen and code](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L294-L397)
- [DEAResultReader documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAResultReader.R#L13-L28)
- [SE→AnnData tests](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-summarized-experiment-anndata.R#L1-L89)
- [README output list](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L125-L125)

## 3. IO-PRV-SOURCE: software key recorded; version and input files not

The SE metadata (R6_DEAReportGenerator.R L344-370) records `source_software`, a `provenance` list (project/order/workunit IDs, `input_URL`, software, model) and the configurations; `input_URL` indeed defaults to the B-fabric base URL (R6_AppConfiguration.R L143-144), not to the read files. The LFQData AnnData `uns` records `source_software` and the configuration only (preprocess_DIANN_anndata.R L138-170). `write_record()` writes steps with R `versions` and events (record_accessors.R L259-289), not the quantification software. A grep over all seven cited readers found no version extraction from input (the only "Version" hits in preprocess_FP_PSM.R are roxygen text about FragPipe release formats). The input files are copied to a side directory (cmd_helpers.R L420-427) and logged by `preprocess_software()` (preprocess_software.R L154-177) but not stored in the artifacts. Verdict confirmed.

- [SE metadata](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L344-L370)
- [input_URL default](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L143-L144)
- [LFQData AnnData uns](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN_anndata.R#L138-L170)
- [input files copied to a side directory](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L420-L427)
- [files logged and returned](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L154-L177)
- [write_record content](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L259-L289)

## 4. reads DIA-NN output: confirmed, one naming inaccuracy

`preprocess_DIANN()` occupies L225-286 exactly as cited, reads a DIA-NN report (tsv or parquet) through `diann_read_output()`, filters on q-values, and returns `list(lfqdata, protein_annotation)`. The keys `DIANN`/`DIANN_PEPTIDE` are registered in `prolfqua_preprocess_functions` (preprocess_software.R L10-21) and selected via `-s` (CMD_DEA_V2.R L34-43). One inaccuracy: the report's YAML implementation string says "software key prolfquapp.DIANN", but no such prefixed key exists anywhere in the repositories; the registered keys are bare `DIANN`/`DIANN_PEPTIDE`. The report's own body ("The reader keys are registered in prolfqua_preprocess_functions") is correct, and the evidence and documentation links show the claimed code, so the feature stands; the prefix is a typo, not a false claim.

- [preprocess_DIANN](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L225-L286)
- [key registration](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L9-L21)

## 5. reads MaxQuant output: confirmed

`preprocess_MQ_peptide()` at L213-267 reads `peptides.txt` via `tidyMQ_Peptides`, configures the hierarchy and response, joins the annotation, builds LFQData and returns `list(lfqdata, protein_annotation)`; the roxygen at L202-212 documents the arguments and return. Keys `MAXQUANT`/`MAXQUANT_PEPTIDE` registered at preprocess_software.R L46-57.

- [preprocess_MQ_peptide](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L213-L267)

## 6. reads FragPipe output: confirmed

`preprocess_FP_PSM()` at L250-311 parses `psm.tsv` (default `tidy_FragPipe_psm`), configures the hierarchy and response and returns LFQData + ProteinAnnotation. `preprocess_MSstats_FPDIA` (registered as `MSSTATS_FP_DIA`/`MSSTATS_FP_DIA_PEPTIDE`, preprocess_software.R L70-81) covers the FragPipe msstats.csv variant, and README L22 names FragPipe-TMT, FragPipe-DIA and FragPipe-LFQ. The cited range and the documentation link match.

- [preprocess_FP_PSM](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L250-L311)
- [README FragPipe mention](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L22-L22)

## 7. reads Spectronaut output: confirmed

`preprocess_BGS()` at L97-150 reads a BGS Factory Report via `read_BGS()` (whose default file name is the Spectronaut report), builds LFQData at peptide depth and returns LFQData + ProteinAnnotation. Keys `BGS`/`BGS_PEPTIDE` registered at preprocess_software.R L82-93; README L9 names Spectronaut. (The report's defect note that the `q_value` argument is documented but unused is accurate: the body at L107-149 never references `q_value`.)

- [preprocess_BGS](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L97-L150)
- [README Spectronaut mention](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9-L9)

## 8. reads a generic long or wide table: confirmed

`build_lfqdata()` at L310-374 is the documented entry point; its roxygen (L235-273) states that long tables are the entry format and wide matrices are converted to long first (e.g. `tidyr::pivot_longer()`), matching the label "generic long or wide table". All prolfquapp readers route through it (grep: every preprocess_*.R reader calls `prolfqua::build_lfqdata`).

- [build_lfqdata and documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L235-L374)

## 9. writes an analysis-ready container: confirmed

`make_SummarizedExperiment()` (R6_DEAReportGenerator.R L309-397) builds the SE with assays and metadata; `write_summarized_experiment_h5ad()` (summarized_experiment_anndata.R L46-51) writes it atomically; `lfqdata_to_summarized_experiment()` (LFQData.R L624-639) converts an LFQData; `preprocess_anndata_from_lfq()` builds the LFQData AnnData. README L125 lists both artifacts among the written files. All cited ranges show the claimed code.

- [write_summarized_experiment_h5ad](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/summarized_experiment_anndata.R#L36-L51)
- [lfqdata_to_summarized_experiment](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L603-L639)

## 10. New features: all confirmed, no duplicates

- **MSstats-format input**: `preprocess_MSstats()` at L176-195 with roxygen L164-174; keys `MSSTATS`/`MSSTATS_PEPTIDE` (preprocess_software.R L58-69). No existing part row covers the MSstats long-table format: the "reads FragPipe output" row cites `preprocess_MSstats_FPDIA` only as the FragPipe-DIA variant, and the format itself is not covered by any row. Label neutral.
- **apb-export AnnData**: `preprocess_APB()` at L53-142, roxygen L22-52, keys `APB`/`APB_PEPTIDE` (L22-33); the "reads AlphaDIA output" row is not found and nothing else covers a vendor-neutral .h5ad export. Label neutral.
- **mzMine**: `preprocess_mzMine()` at L107-150, roxygen L90-106, keys `MZMINE`/`MZMINEannot` (L99-108). No metabolomics row exists. Label neutral.
- **Spreadsheet and enrichment files**: `write_DEA()` at L125-188 writes the XLSX (L181-182), ORA .txt lists (L139-157), GSEA .rnk files (L159-176) and the analysis record JSON (L183-186); roxygen L119-124 documents it. Distinct from the container row (which covers SE/AnnData). Label neutral.
- **MuData**: `write_dea_h5mu()` at L68-80 with roxygen L53-67, called from the DEA run for .h5ad input (cmd_helpers.R L410-413). It is adjacent to the existing "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)" row but is a distinct capability — it merges the input AnnData and the DEA results into one multi-modal file, which no existing row claims. Label neutral.

- [preprocess_MSstats](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L164-L195)
- [preprocess_APB](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L22-L142)
- [preprocess_mzMine](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MzMine.R#L90-L150)
- [write_DEA](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L119-L188)
- [write_dea_h5mu](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/summarized_experiment_anndata.R#L53-L80)
- [MuData call site](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L410-L413)

# Not run

- The rendered documentation site (prolfqua.github.io/prolfquapp) and the published papers were not consulted; only in-repository documentation was read, mirroring the reviewed report's own limitation.
- Whether the report's YAML front matter parses as YAML could not be re-verified with a parser under this adversary's read-only command discipline; the session's own `python3` parse was refused by its harness, and the header here was hand-checked.
- Whether apb-export can carry AlphaDIA output was not determined (outside the reviewed components), as in the reviewed report; the "reads AlphaDIA output" row was not checked because its status is "not found".