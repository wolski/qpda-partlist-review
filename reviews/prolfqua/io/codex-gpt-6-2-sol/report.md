---
title: "prolfqua — IO: AI-assisted part review"
author: "Codex (AI-assisted, Codex / GPT-6)"
date: 2026-12-08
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "Checks cover measurement keys and the configured response, with gaps in reader argument validation and diagnostics for column renaming. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "Reader and container outputs have documentation and structural tests, with gaps in type assertions and suffix handling. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Software labels and input paths are retained in some outputs, but the quantification software version is missing from the traced import record. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "preprocess_DIANN(), preprocess_DIANN_anndata()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L196-L242"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L205-L224"
    - label: "reads MaxQuant output"
      status: "found"
      implementation: "preprocess_MQ_peptide(), tidyMQ_Peptides(), tidyMQ_ProteinGroups(), tidyMQ_Evidence()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L213-L239"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9-L22"
    - label: "reads FragPipe output"
      status: "found"
      implementation: "preprocess_FP_PSM(), preprocess_MSstats_FPDIA(), tidy_FragPipe_combined_protein()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L158-L182"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9-L22"
    - label: "reads Spectronaut output"
      status: "found"
      implementation: "preprocess_BGS(), read_BGS()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L97-L137"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9-L22"
    - label: "reads AlphaDIA output"
      status: "not found"
    - label: "reads a generic long or wide table"
      status: "found"
      implementation: "read_table_data(), build_lfqdata()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L23-L33"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.md#L246-L252"
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "found"
      implementation: "prolfqua_dea.sh, write_summarized_experiment_h5ad(), write_h5mu(), lfqdata_to_summarized_experiment()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L185-L194"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L122-L129"
  new_features:
    - label: "reads MSstats-format quantification CSV"
      implementation: "read_msstats(), preprocess_MSstats()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L28-L36"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L25-L27"
    - label: "reads apb-export AnnData"
      implementation: "preprocess_APB()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L53-L79"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/NEWS.md#L43-L43"
    - label: "reads MzMine feature tables"
      implementation: "tidy_mzMineFeatures(), preprocess_mzMine()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MzMine.R#L11-L27"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MzMine.R#L8-L10"
    - label: "reads Compound Discoverer ZIP export tables"
      implementation: "preprocess_CD_export()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_CompoundDisc.R#L239-L264"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/man/preprocess_CD_export.Rd#L5-L22"
    - label: "writes Excel result tables"
      implementation: "prolfqua_dea.sh"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L181-L187"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L122-L129"
    - label: "writes analysis records as JSON"
      implementation: "write_record()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L183-L187"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.md#L253-L256"
  defects:
    - summary: "The read_BGS help promises data and FASTA paths, but its return value is the selected report columns."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L1-L31"
    - summary: "The preprocess_BGS help names DIA-NN and documents q_value as a filter threshold, but the Spectronaut implementation never applies that argument."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L75-L149"
    - summary: "Both checked-out repositories contain instructions addressed to Claude Code. They were treated as reviewed material."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L8"
  not_run:
    - "Package installation, builds, examples, CLI execution, test execution, and runtime interoperability were outside the source-only review."
    - "The harness version and exact deployed model ID were unavailable. The report identifies the harness and model family."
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

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6.
- Commands run, verbatim, with their exit status
  - ``cat .agents/skills/qpda-review/SKILL.md; ls -a`` → 0
  - ``cat .agents/skills/qpda-review/references/report-template.md`` → 0
  - ``rg -A 100 '^  - id: io' .agents/skills/qpda-review/references/partlist.yaml`` → 0
  - ``rg --files --hidden -g AGENTS.md`` → 1
  - ``git init -q src/prolfqua`` → 0
  - ``git init -q src/prolfquapp`` → 0
  - ``git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038`` → 0
  - ``git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`` → 0
  - ``rg -A 5 'G2\.0|G2\.1 |G2\.9|G4\.0' .agents/skills/qpda-review/references/standards/general.md`` → 0
  - ``rg -A 5 'EA2\.1|EA4\.0|EA6\.0' .agents/skills/qpda-review/references/standards/eda.md`` → 0
  - ``head -20 harness.log`` → 0
  - ``git -C src/prolfqua checkout -q --detach FETCH_HEAD`` → 0
  - ``git -C src/prolfquapp checkout -q --detach FETCH_HEAD`` → 0
  - ``git -C src/prolfqua rev-parse HEAD`` → 0
  - ``git -C src/prolfquapp rev-parse HEAD`` → 0
  - ``rg -il 'diann|dia-nn|maxquant|fragpipe|spectronaut|alphadia|summarizedexperiment|anndata|read_tsv|write_tsv|read_delim|write_csv|read_excel|write.xlsx' src/prolfqua src/prolfquapp -g '*.R' -g '*.Rd' -g '*.md' -g '*.Rmd' -g '*.qmd'`` → 0
  - ``rg --files src/prolfquapp -g '!*.svg' -g '!*.html' -g '!*.csv' -g '!*.tsv' -g '!*.png'`` → 0
  - ``rg -n -i 'alphadia|alphapept|spectronaut|generic|MSstats|MzMine|Compound Discoverer|SIM|provenance|h5mu|h5ad|MaxQuant|FragPipe|DIA-NN' src/prolfquapp/README.md src/prolfquapp/R/preprocess_software.R src/prolfquapp/R/R6_AppConfiguration.R src/prolfqua/README.md`` → 0
  - ``rg -n 'function\(|@return|read_|anyDuplicated|is\.numeric|stop\(' src/prolfquapp/R/preprocess_{DIANN,MaxQuant,FP_PSM,BGS_default,dummy,MSstats,SIM,MzMine,CompoundDisc,APB}.R`` → 0
  - ``rg -n 'provenance|fileName|file_name|source|version|metadata|uns|input|write_' src/prolfquapp/inst/application/CMD_MAKE_DATASET.R src/prolfquapp/R/preprocess_DIANN_anndata.R src/prolfquapp/R/report_provenance.R`` → 0
  - ``rg -n -i 'alphadia|alpha.dia|generic long|generic wide' src/prolfqua src/prolfquapp -g '!*.html' -g '!*.svg' -g '!*.csv' -g '!*.tsv'`` → 1
  - ``rg -n '^' src/prolfquapp/R/preprocess_BGS_default.R`` → 0
  - ``rg -n '^' src/prolfquapp/R/preprocess_software.R`` → 0
  - ``rg -n '^' src/prolfquapp/R/summarized_experiment_anndata.R`` → 0
  - ``rg -n '^' src/prolfquapp/R/preprocess_DIANN_anndata.R`` → 0
  - ``rg -n '^' src/prolfquapp/tests/testthat/test-preprocess-reader-contracts.R`` → 0
  - ``rg -n 'build_lfqdata|check|duplicat|read_|stop\(|warning\(' src/prolfqua/R/tidyMS_data_setup.R`` → 0
  - ``rg -n 'read_table_data|read_annotation|duplicat|\.xlsx|\.csv' src/prolfquapp/R/utils.R src/prolfquapp/R/R6_AnnotationProcessor.R`` → 0
  - ``rg -n 'source_software|source_version|input_files|quant_data|saveRDS|\.h5ad|\.xlsx|files\$data|packageVersion' src/prolfquapp/R/{R6_DEAReportGenerator,cmd_helpers,write_h5ad_atomic,mudata_io}.R`` → 0
  - ``rg -n '^' src/prolfqua/AGENTS.md src/prolfquapp/AGENTS.md src/prolfquapp/CLAUDE.md -m 8`` → 0
  - ``rg -n 'expect_|test_that' src/prolfquapp/tests/testthat/{test-summarized-experiment-anndata,test-preprocess_DIANN-native2x,test-mudata-io}.R -m 35`` → 0
  - ``rg -n '^' src/prolfqua/README.md -A 18 -m 1 -e '^## Input'`` → 2
  - ``rg -n -i 'fragpipe|spectronaut|alpha|external.reader|generic' src/prolfquapp/NEWS.md src/prolfquapp/R/preprocess_FP_other_outputs.R src/prolfquapp/man/FragPipe.Rd`` → 0
  - ``rg -n -A 16 -B 2 'Data in long format' src/prolfqua/README.md`` → 0
  - ``rg -n -A 69 '^build_lfqdata <-' src/prolfqua/R/tidyMS_data_setup.R`` → 0
  - ``rg -n -A 19 '^read_table_data|^write_annotation_file|if \(any\(duplicated\(annot' src/prolfquapp/R/R6_AnnotationProcessor.R`` → 0
  - ``rg -n -A 58 '^read_diann_report' src/prolfquapp/R/preprocess_DIANN.R`` → 0
  - ``rg -n -A 27 '^preprocess_MQ_peptide|^tidyMQ_Peptides' src/prolfquapp/R/preprocess_MaxQuant.R`` → 0
  - ``rg -n -A 24 '^tidy_FragPipe_psm|^preprocess_FP_PSM' src/prolfquapp/R/preprocess_FP_PSM.R`` → 0
  - ``rg -n -A 13 'source_software =|\.xlsx"\)' src/prolfquapp/R/R6_DEAReportGenerator.R`` → 0
  - ``rg -n -A 38 'Writes AnnData.h5ad' src/prolfquapp/R/cmd_helpers.R`` → 0
  - ``rg -n -A 18 '^write_h5ad_atomic <-' src/prolfquapp/R/write_h5ad_atomic.R`` → 0
  - ``rg -n -A 22 '^\.read_MQ_txt' src/prolfquapp/R/preprocess_MaxQuant.R`` → 0
  - ``rg -n -A 17 '^read_msstats|^\.preprocess_msstats' src/prolfquapp/R/preprocess_MSstats.R`` → 0
  - ``rg -n -A 28 '^preprocess_APB <-' src/prolfquapp/R/preprocess_APB.R`` → 0
  - ``rg -n -A 32 '^preprocess_CD_export' src/prolfquapp/R/preprocess_CompoundDisc.R`` → 0
  - ``rg -n -A 15 '^tidy_mzMineFeatures' src/prolfquapp/R/preprocess_MzMine.R`` → 0
  - ``rg -n 'saveRDS|write_summarized_experiment_h5ad' src/prolfquapp/R`` → 0
  - ``rg -n 'assert_response_data|expect_.*duplicate|lfqdata_to_summarized_experiment' src/prolfqua/R src/prolfqua/tests/testthat -m 4`` → 0
  - ``rg -n '^' src/prolfquapp/man/preprocess_BGS.Rd src/prolfquapp/man/read_BGS.Rd -m 45`` → 0
  - ``rg -n -A 27 '^lfqdata_to_summarized_experiment <-' src/prolfqua/R/LFQData.R`` → 0
  - ``rg -n -A 24 '^\.assert_response_data' src/prolfqua/R/conditions.R`` → 0
  - ``rg -n -A 11 '^  if \(grepl\(' src/prolfquapp/R/preprocess_DIANN.R`` → 0
  - ``rg -n -A 25 '^  list\(lfqdata' src/prolfquapp/R/preprocess_DIANN.R`` → 0
  - ``rg -n -A 10 'source_software = as.character' src/prolfquapp/R/R6_DEAReportGenerator.R`` → 0
  - ``rg -n -A 9 -B 8 '"AnnData.h5ad"' src/prolfquapp/R/quarto_report_helpers.R`` → 0
  - ``rg -n -A 8 -B 4 'Output.*DEA_' src/prolfquapp/README.md`` → 0
  - ``rg -n -A 8 -B 2 'Read.*MSstats|Read.*MZmine|Read.*MzMine|preprocess_MaxQuant|preprocess_MQ_peptide' src/prolfquapp/R/preprocess_MSstats.R src/prolfquapp/R/preprocess_MzMine.R src/prolfquapp/R/preprocess_MaxQuant.R`` → 0
  - ``rg -n -A 16 -B 3 '^read_msstats|^tidy_mzMineFeatures' src/prolfquapp/R/preprocess_MSstats.R src/prolfquapp/R/preprocess_MzMine.R`` → 0
  - ``rg -n -A 12 -B 4 '^read_table_data' src/prolfquapp/R/R6_AnnotationProcessor.R`` → 0
  - ``rg -n -A 13 -B 4 'lfqdata_to_summarized_experiment returns' src/prolfqua/tests/testthat/test-LFQData.R`` → 0
  - ``rg -n -A 11 -B 3 'preprocess_DIANN\(|source_software' src/prolfquapp/tests/testthat/test-anndata_roundtrip.R -m 5`` → 0
  - ``rg -n '^' src/prolfquapp/man/preprocess_CD_export.Rd src/prolfquapp/man/preprocess_FP_PSM.Rd -m 35`` → 0
  - ``rg -n -A 7 'version|model' .agents/skills/qpda-review/SKILL.md -m 1`` → 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfquapp reads DIA-NN, MaxQuant, FragPipe and Spectronaut reports and writes analysis results as SummarizedExperiment and AnnData files. prolfqua accepts a configured long table, with a reshape step for wide matrices. The review found gaps in reader validation, output contracts and quantification-source provenance.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Checks cover measurement keys and the configured response, with gaps in reader argument validation and diagnostics for column renaming. See 1. |
| IO-STD-OUTPUT | ✗ | Reader and container outputs have documentation and structural tests, with gaps in type assertions and suffix handling. See 2. |
| IO-PRV-SOURCE | ✗ | Software labels and input paths are retained in some outputs, but the quantification software version is missing from the traced import record. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [preprocess_DIANN(), preprocess_DIANN_anndata()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L196-L242), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L205-L224) |
| reads MaxQuant output | found | [preprocess_MQ_peptide(), tidyMQ_Peptides(), tidyMQ_ProteinGroups(), tidyMQ_Evidence()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L213-L239), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9-L22) |
| reads FragPipe output | found | [preprocess_FP_PSM(), preprocess_MSstats_FPDIA(), tidy_FragPipe_combined_protein()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L158-L182), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9-L22) |
| reads Spectronaut output | found | [preprocess_BGS(), read_BGS()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L97-L137), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9-L22) |
| reads AlphaDIA output | not found |  |
| reads a generic long or wide table | found | [read_table_data(), build_lfqdata()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L23-L33), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/README.md#L246-L252) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [prolfqua_dea.sh, write_summarized_experiment_h5ad(), write_h5mu(), lfqdata_to_summarized_experiment()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/quarto_report_helpers.R#L185-L194), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L122-L129) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads MSstats-format quantification CSV | [read_msstats(), preprocess_MSstats()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L28-L36) |
| reads apb-export AnnData | [preprocess_APB()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L53-L79) |
| reads MzMine feature tables | [tidy_mzMineFeatures(), preprocess_mzMine()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MzMine.R#L11-L27) |
| reads Compound Discoverer ZIP export tables | [preprocess_CD_export()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_CompoundDisc.R#L239-L264) |
| writes Excel result tables | [prolfqua_dea.sh](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L181-L187) |
| writes analysis records as JSON | [write_record()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L183-L187) |

# Details

## 1. IO-STD-INPUT: Input checks and diagnostics

The core long-table constructor checks the data and configuration types, requires a single numeric response column, and rejects duplicate feature–sample measurement keys. It reports dropped columns and inserted feature–sample combinations. The app annotation reader also rejects duplicate file identifiers.

Reader checks vary by entry point. For example, the DIA-NN dispatch uses the report path in a scalar condition without an explicit length or type check. The MaxQuant helper lowercases column names without reporting the rename. These gaps leave G2.0, G2.1 and G2.9 incompletely covered even though the core constructor checks the composite measurement key under EA2.1.

- [Core input assertions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L224-L248)
- [Duplicate measurement handling and setup diagnostics](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L326-L371)
- [Duplicate annotation-file check](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L331-L339)
- [DIA-NN report reader](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L196-L202)
- [MaxQuant parser and column renaming](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L11-L29)

## 2. IO-STD-OUTPUT: Return contracts and file suffixes

The DIA-NN and Spectronaut preprocessors document a list containing LFQ data and protein annotation. Reader contract tests check classes, hierarchy depth and a nonempty long table. The core SummarizedExperiment test checks class and sample count, and the DEA AnnData tests check dimensions, axis names and round-trip values. The reader contract assertions leave per-column types and the full table structure untested under EA6.0.

The CLI supplies standard artifact suffixes. The public H5AD writer accepts the caller's destination path and renames the validated temporary file to that path without adding a missing suffix. The annotation writer also requires a recognized suffix to select the writer. This leaves G4.0 unmet for caller-supplied destinations.

- [Documented DIA-NN result](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L205-L224)
- [Reader return assertions](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess-reader-contracts.R#L24-L35)
- [Core SummarizedExperiment class and dimension assertions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L363-L368)
- [DEA AnnData structure and file round-trip assertions](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-summarized-experiment-anndata.R#L1-L77)
- [H5AD destination path handling](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/write_h5ad_atomic.R#L15-L33)
- [Annotation writer suffix dispatch](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L35-L54)

## 3. IO-PRV-SOURCE: Source software, version and input files

The software dispatcher returns discovered quantification and FASTA paths alongside the reader result. The DEA workflow copies the quantification, FASTA, YAML and annotation inputs into its input directory. The plain DIA-NN reader returns LFQ data and protein annotation, and its AnnData wrapper adds a source software label. AnnData stores that label with an artifact schema version and a configuration field that identifies the sample filename column. The wrapper does not carry the quantification report and FASTA paths or the vendor software version into that object.

DEA output metadata records a software label, and report provenance includes the prolfquapp package version. The traced paths therefore preserve parts of the required provenance, with no quantification software version recorded alongside the import.

- [Discovered files alongside the reader result](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L154-L178)
- [DEA input file snapshot](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L420-L426)
- [DIA-NN reader return](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L285-L286)
- [DIA-NN AnnData wrapper](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN_anndata.R#L26-L48)
- [AnnData import metadata](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN_anndata.R#L139-L171)
- [DEA artifact software label](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L347-L357)
- [Report provenance fields](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/report_provenance.R#L79-L93)

# Defects noticed

- The read_BGS help promises data and FASTA paths, but its return value is the selected report columns. [Reader docstring and return](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L1-L31)
- The preprocess_BGS help names DIA-NN and documents q_value as a filter threshold, but the Spectronaut implementation never applies that argument. [BGS docstring and implementation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L75-L149)
- Both checked-out repositories contain instructions addressed to Claude Code. They were treated as reviewed material. [prolfqua repository guidance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L8), [prolfquapp repository guidance](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L1-L8).

# Not run

- Package installation, builds, examples, CLI execution, test execution, and runtime interoperability were outside the source-only review.
- The harness version and exact deployed model ID were unavailable. The report identifies the harness and model family.
