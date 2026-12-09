---
title: "prolfqua — IO: AI-assisted part review"
author: "witold (AI-assisted, claude-code (version not recorded) / claude-opus-5-5)"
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
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "build_lfqdata asserts table/response types and rejects duplicate feature×sample keys, and file names must be unique, but sample-name uniqueness is not asserted by default and the number of discovered input files is not asserted for most readers. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✓"
      reason: "Reader results (list of LFQData + ProteinAnnotation) and the SummarizedExperiment/AnnData artifacts are documented (roxygen, DEAResultReader) and their classes, dimensions, slots and values are tested. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "The software key is recorded in the artifacts' metadata, but the quantification software's version and the input file names are not; input files are only copied into a side directory. See 3."
  features:
    - label: reads DIA-NN output
      status: "found"
      implementation: "preprocess_DIANN() via software key prolfquapp.DIANN / DIANN_PEPTIDE (prolfqua_dea.sh -s); get_DIANN_files(), diann_read_output()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L225-L286"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L205-L224"
    - label: reads MaxQuant output
      status: "found"
      implementation: "preprocess_MQ_peptide() via software key MAXQUANT / MAXQUANT_PEPTIDE (reads peptides.txt); tidyMQ_Peptides(), tidyMQ_ProteinGroups(), tidyMQ_Evidence()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L213-L267"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L202-L212"
    - label: reads FragPipe output
      status: "found"
      implementation: "preprocess_FP_PSM() via software key FP_TMT / FP_TMT_PEPTIDE (psm.tsv); preprocess_MSstats_FPDIA() via MSSTATS_FP_DIA (FragPipe msstats.csv)"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L250-L311"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L22-L22"
    - label: reads Spectronaut output
      status: "found"
      implementation: "preprocess_BGS() via software key BGS / BGS_PEPTIDE (Spectronaut BGS Factory Report); read_BGS()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L97-L150"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9-L9"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "found"
      implementation: "prolfqua::build_lfqdata(data, config) with an AnalysisConfiguration (long table; wide tables pivoted to long first, as documented)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L310-L374"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L235-L273"
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "found"
      implementation: "prolfqua_dea.sh writes SummarizedExperiment.rds and AnnData.h5ad (DEAReportGenerator$make_SummarizedExperiment(), write_summarized_experiment_h5ad()); prolfqua::lfqdata_to_summarized_experiment(); preprocess_anndata_from_lfq()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L309-L397"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L125-L125"
  new_features:
    - label: "reads MSstats-format input tables"
      implementation: "preprocess_MSstats() via software key MSSTATS / MSSTATS_PEPTIDE; read_msstats()"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L176-L195"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L164-L174"
    - label: "reads a vendor-neutral AnnData export (apb-export .h5ad)"
      implementation: "preprocess_APB() via software key APB / APB_PEPTIDE"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L53-L142"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L22-L52"
    - label: "reads metabolomics feature tables (mzMine)"
      implementation: "preprocess_mzMine() via software key MZMINE / MZMINEannot"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MzMine.R#L107-L150"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MzMine.R#L90-L106"
    - label: "writes result tables as spreadsheet and enrichment rank/gene-list files"
      implementation: "DEAReportGenerator$write_DEA() (XLSX, ORA .txt, GSEA .rnk, analysis_record.json)"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L125-L188"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L119-L124"
    - label: "writes input and results as one multi-modal container (MuData)"
      implementation: "write_dea_h5mu(), called by the DEA run for .h5ad input"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/summarized_experiment_anndata.R#L68-L80"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/summarized_experiment_anndata.R#L53-L67"
  defects:
    - summary: "preprocess_BGS() documents and accepts q_value (default 0.01) but never uses it; no q-value filter is applied to Spectronaut input."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L75-L150"
    - summary: "diann_read_output() documentation says it filters for 2 peptides per protein; the code filters only on Lib.PG.Q.Value and PG.Q.Value."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L108-L137"
    - summary: "README states the annotation `name` column must be unique, but with the default strict = FALSE duplicated names are silently made unique with make.unique() instead of being rejected."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L356-L390"
  not_run:
    - "No code of the tool was installed, executed or tested (by skill rule); all evidence is source-traced."
    - "Whether the APB (apb-export) path can carry AlphaDIA output was not determined: no file in either repository names AlphaDIA, and apb-export itself is outside the reviewed components."
    - "The rendered documentation site (prolfqua.github.io/prolfquapp) and the published papers were not consulted; only in-repository documentation was read."
    - "Harness version not recorded; no command was run to query it."
    - "The YAML front matter was checked by reading it, not with a parser: the parser command needed approval in this unattended run."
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

qpda-review, from local plugin (`.qpda-plugin/skills/qpda-review`), commit unknown.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run (all exit status 0 unless stated):
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD`
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD`
  - `ls` of the skill references, `src/prolfqua/R`, `src/prolfquapp`, `src/prolfquapp/R`, `vignettes`, `inst`, `inst/application`, `inst/application/bin`, `tests/testthat`, `tests/testthat/testdata`, `altdoc`
  - `grep -n -A60 "id: io" .../references/partlist.yaml`; reads of `report-template.md`; `grep`/`sed -n` of the standards files for G2.0, G2.1, G2.9, EA2.1, EA4.0, EA6.0, G4.0
  - `cat src/prolfquapp/R/preprocess_software.R`, `cat src/prolfquapp/README.md`
  - `nl -ba` of `preprocess_DIANN.R`, `preprocess_APB.R`, `preprocess_BGS_default.R`, `preprocess_MaxQuant.R`, `preprocess_FP_PSM.R` (150–330), `preprocess_DIANN_anndata.R`, `preprocess_MSstats.R` (1–52, 136–200), `preprocess_MzMine.R` (88–150), `filter_by_peptide_count.R`, `R6_AnnotationProcessor.R` (120–215, 320–500), `R6_DEAReportGenerator.R` (116–190, 292–420), `summarized_experiment_anndata.R` (1–80), `report_provenance.R`, `cmd_helpers.R` (240–470), `CMD_DEA_V2.R` (1–60); prolfqua `tidyMS_data_setup.R` (1–383), `LFQData.R` (595–660)
  - `nl -ba` of tests: `test-preprocess-reader-contracts.R`, `test-preprocess_DIANN-empty.R`, `test-summarized-experiment-anndata.R` (1–95), `test-preprocess_APB.R` (30–80)
  - `grep -rniI -l -e alphadia -e alphapept -e apb-export -e spectronaut src/prolfquapp src/prolfqua` and follow-up `grep -n` on the hits; the first variant of this search with `--include=*.R` failed with exit status 1 (zsh: no matches found) and was rerun without `--include`
  - various `grep -n`/`grep -rn` for `software`, `input_URL`, `version`, `unique`, `duplicat`, `stopifnot`, `rawData`, `transformedData`, `schema_version`, `assay`, `rowData`, `#'` (DEAResultReader), `write_record`, `.assert_response_data`, `more than one observation`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

In prolfqua, IO is split: the core package `prolfqua` reads a generic long table through `build_lfqdata()` (with type, column and duplicate-key checks), and the CLI package `prolfquapp` adds a plugin table of readers for DIA-NN, MaxQuant, FragPipe (PSM and MSstats-format), Spectronaut (BGS report), MSstats, apb-export AnnData and mzMine. Each DEA run writes a SummarizedExperiment and an AnnData (plus XLSX, rank files and a JSON analysis record). Output structure is documented and tested (✓). Input checking covers types and feature×sample uniqueness but not sample-name uniqueness by default or the number of discovered input files (✗). Provenance records the software key and project IDs but not the quantification software's version or the input file names (✗).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Types and feature×sample key uniqueness are asserted with diagnostics, and file names must be unique; sample-name uniqueness is not asserted by default and the number of discovered input files is not asserted for most readers. See 1. |
| IO-STD-OUTPUT | ✓ | Reader results and the SummarizedExperiment/AnnData artifacts are documented and their classes, dimensions, slots and values are tested. See 2. |
| IO-PRV-SOURCE | ✗ | The software key is recorded; the quantification software's version and the input file names are not recorded with the data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [preprocess_DIANN (DIANN, DIANN_PEPTIDE)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L225-L286), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L205-L224) |
| reads MaxQuant output | found | [preprocess_MQ_peptide (MAXQUANT, peptides.txt)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L213-L267), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MaxQuant.R#L202-L212) |
| reads FragPipe output | found | [preprocess_FP_PSM (FP_TMT, psm.tsv)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_FP_PSM.R#L250-L311), [preprocess_MSstats_FPDIA](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L136-L161), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L22-L22) |
| reads Spectronaut output | found | [preprocess_BGS (BGS Factory Report)](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L97-L150), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L9-L9) |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | found | [prolfqua::build_lfqdata](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L310-L374), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L235-L273) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [make_SummarizedExperiment](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L309-L397), [write_summarized_experiment_h5ad](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/summarized_experiment_anndata.R#L36-L51), [lfqdata_to_summarized_experiment](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQData.R#L603-L639), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L125-L125) |

The reader keys are registered in [prolfqua_preprocess_functions](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L9-L9) and selected with `-s` on `prolfqua_dea.sh`. "reads AlphaDIA output": no file in either repository mentions AlphaDIA. The apb-export reader (APB) is documented as accepting output "of any vendor APB supports (DIA-NN, Spectronaut, FragPipe, MaxQuant, ...)", with no mention of AlphaDIA, so this row is not found.

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads MSstats-format input tables | [preprocess_MSstats](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MSstats.R#L176-L195) |
| reads a vendor-neutral AnnData export (apb-export .h5ad) | [preprocess_APB](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L53-L142) |
| reads metabolomics feature tables (mzMine) | [preprocess_mzMine](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_MzMine.R#L107-L150) |
| writes result tables as spreadsheet and enrichment rank/gene-list files | [DEAReportGenerator$write_DEA](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L125-L188) |
| writes input and results as one multi-modal container (MuData) | [write_dea_h5mu](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/summarized_experiment_anndata.R#L68-L80) |

# Details

## 1. IO-STD-INPUT: types and keys checked; sample names and input-file count not

All readers end in `prolfqua::build_lfqdata()`, which calls `setup_analysis()`. That function checks the following, each with a typed, informative error. The input must be a data frame. The config must be an `AnalysisConfiguration`. The response column must exist, be single-valued and be numeric. Key columns must not be list columns (G2.1). The file-name, hierarchy and factor columns must be present. A hierarchy-key × sample combination may occur only once: a repeat stops with an error that names the offending keys (EA2.1). Conversions are announced (G2.9): united key columns, factor-to-character conversion, inserted default columns, dropped unconfigured columns and added NA rows. Tests check the duplicate-key rejection. In prolfquapp, the annotation reader stops on duplicated file names. `run_dea()` checks that the annotation file exists and that the software key is known, and `nr_peptides` is validated as a single whole number of at least 1 (G2.0). Readers stop when no quantified file is annotated, and the DIA-NN reader stops with a clear message when no rows pass its filter (tested).

Gaps against G2.0 / EA2.1:

- Sample names are not asserted to be unique by default. `set_sample_name()` stops on duplicates only when `strict` is TRUE, and `strict` defaults to FALSE. Otherwise duplicates are made unique with `make.unique()` and only an info line is logged.
- The number of discovered input files is not asserted for most readers. `get_DIANN_files()`, `get_BGS_files()`, `get_MQ_peptide_files()` and `get_FP_PSM_files()` return every match and pass it to a reader that expects one path (DIA-NN, BGS, MaxQuant) or loops over several (FragPipe). `get_APB_files()` asserts exactly one file, while `get_MSstats_files()` warns and takes the first.

Because both the standard's sample-index uniqueness and its length assertions are only partly met, the verdict is ✗.

- [setup_analysis: type, column and duplicate checks with messages](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L326-L374)
- [duplicate-key error message](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L194-L233)
- [.assert_response_data: type assertions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L224-L249)
- [test: duplicate observations rejected](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-tidyMS_data_setup.R#L25-L47)
- [file names must be unique](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L327-L333)
- [sample names: stop only when strict, else make.unique](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L356-L390)
- [strict defaults to FALSE](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L144-L145)
- [run_dea: dataset existence and software key checks](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L293-L325)
- [nr_peptides validation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/filter_by_peptide_count.R#L56-L71)
- [get_DIANN_files returns all matches](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L178-L192)
- [get_APB_files asserts exactly one file](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_APB.R#L13-L19)
- [test: empty DIA-NN report gives a clear error](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess_DIANN-empty.R#L1-L39)

## 2. IO-STD-OUTPUT: outputs documented and tested

Each reader documents its return value as a list holding an `LFQData` and a `ProteinAnnotation`. A shared contract test checks, for the MaxQuant, FragPipe, MSstats, BGS and mzMine readers, the classes of both elements, the configured hierarchy depth and a non-empty table (EA6.0a). The parsers of those readers are mocked in that test. The APB reader is tested on a real `.h5ad` fixture for hierarchy keys, counts, response name and annotation columns.

The DEA artifact is described in two places. The roxygen of `make_SummarizedExperiment()` covers the optional assays. `DEAResultReader` documents what the artifact holds: the raw, transformed and imputed LFQData, the feature and sample annotation, the contrast table keyed by `feature_keys`, and the formula. The README lists the written files. Tests check the following for the SummarizedExperiment → AnnData mapping (EA6.0b–e):

- dimensions, row and column names, layer and varm keys
- X equals `transformedData`, and the `rawData` layer is checked
- contrast frame columns and values
- metadata `artifact_type`, `schema_version` and `source_software`
- round-trip through the file, and the error on a missing assay

`write_summarized_experiment_h5ad()` does not append a suffix to a bare path. The CLI writes fixed names (`AnnData.h5ad`, `SummarizedExperiment.rds`, `<name>.xlsx`), so G4.0 does not apply to the user-facing entry point.

- [reader contract tests](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess-reader-contracts.R#L24-L35)
- [APB reader tests](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-preprocess_APB.R#L38-L77)
- [make_SummarizedExperiment documentation and code](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L294-L397)
- [DEAResultReader documentation of artifact content](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAResultReader.R#L13-L36)
- [SE → AnnData tests](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-summarized-experiment-anndata.R#L1-L89)
- [README: output files](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L125-L125)
- [build_lfqdata return documented](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_data_setup.R#L265-L271)

## 3. IO-PRV-SOURCE: software key recorded; version and input files not

The SummarizedExperiment metadata, which the AnnData also carries, records:

- `source_software`, the reader key such as `DIANN`
- a provenance list with B-fabric project, order and workunit IDs, `input_URL`, software and model
- the analysis configurations and processing options

`input_URL` is a project-spec field that defaults to the B-fabric base URL. It is not the paths of the files that were read. The LFQData AnnData built by `preprocess_anndata_from_lfq()` records `source_software` and the configuration only. The JSON analysis record written by `prolfqua::write_record()` holds steps and R package `versions`, not the quantification software or its input files. No reader extracts a software version from its input.

The DEA run copies the quantification and FASTA files, the YAML and the annotation into a separate input directory next to the results. Their names are logged, and `preprocess_software()` returns them in `files`. They are not stored in the SummarizedExperiment or AnnData. The software is recorded but its version and the input files are not recorded with the imported data, so the verdict is ✗.

- [SE metadata: source_software and provenance list](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L340-L370)
- [input_URL default](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L143-L144)
- [LFQData AnnData uns: source_software only](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN_anndata.R#L138-L170)
- [input files copied to a side directory](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/cmd_helpers.R#L420-L427)
- [files logged and returned by preprocess_software](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_software.R#L154-L177)
- [write_record content](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/record_accessors.R#L259-L289)

# Defects noticed

- `preprocess_BGS()` documents a `q_value` argument ("q-value threshold for filtering", default 0.01), but the function body never uses it. Spectronaut input is not q-value filtered by this reader. [preprocess_BGS_default.R#L75-L150](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_BGS_default.R#L75-L150)
- The `diann_read_output()` documentation says "filter for 2 peptides per protein", but the code filters only on `Lib.PG.Q.Value` and `PG.Q.Value`. [preprocess_DIANN.R#L108-L137](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/preprocess_DIANN.R#L108-L137)
- The README says the annotation `name` column "must be unique" ([README.md#L76](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L76-L76)). With the default `strict = FALSE`, duplicated names are made unique with `make.unique()` instead of being rejected. [R6_AnnotationProcessor.R#L356-L390](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L356-L390)
- Note, not a design defect and not in the `defects:` list: prolfquapp ships text addressed to AI agents (`CLAUDE.md` → `AGENTS.md`, and `prolfquapp-dea/SKILL.md`). It contains instructions such as recording every change in `NEWS.md`. It was treated as material to assess and not followed. [AGENTS.md#L1-L14](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L1-L14)

# Not run

- No code of the tool was installed, executed or tested (by skill rule); all evidence is source-traced.
- Whether the APB (apb-export) path can carry AlphaDIA output was not determined: no file in either repository names AlphaDIA, and apb-export itself is outside the reviewed components.
- The rendered documentation site (prolfqua.github.io/prolfquapp) and the published papers were not consulted; only in-repository documentation was read.
- Harness version not recorded; no command was run to query it.
- The YAML front matter was checked by reading it, not with a parser: the parser command needed approval in this unattended run.
