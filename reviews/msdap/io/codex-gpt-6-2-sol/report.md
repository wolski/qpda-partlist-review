---
title: "msdap — IO: AI-assisted part review"
author: "Codex (AI-assisted, Codex API, harness version unavailable / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: io
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: "Codex API (version unavailable)"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "The main import path validates input shape and duplicate precursor–sample keys, but some lossy conversions suppress diagnostics. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "The principal exporters describe their outputs and generate suffixed filenames, but the available I/O assertions do not cover the full output structure. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Import logs identify the parser or paths, but the returned data do not carry the source software, version and input file inventory. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "import_dataset_diann()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L205-L239"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L188-L197"
    - label: "reads MaxQuant output"
      status: "found"
      implementation: "import_dataset_maxquant_evidencetxt(), import_maxquant_peptides()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L21-L47"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L2-L7"
    - label: "reads FragPipe output"
      status: "found"
      implementation: "import_dataset_fragpipe_ionquant(), import_dataset_fragpipe_psm_file(), import_dataset_fragpipe_ionquant__legacy()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L53-L97"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L389-L408"
    - label: "reads Spectronaut output"
      status: "found"
      implementation: "import_dataset_spectronaut()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L272-L305"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_spectronaut.Rd#L35-L37"
    - label: "reads AlphaDIA output"
      status: "not found"
    - label: "reads a generic long or wide table"
      status: "found"
      implementation: "import_dataset_in_long_format()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L466-L510"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_in_long_format.Rd#L21-L27"
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "found"
      implementation: "dea(output_dir_for_eset = …), analysis_quickstart(dump_all_data = TRUE)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L210-L237"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea.Rd#L27-L27"
  new_features:
    - label: "reads Bruker ProteoScape output"
      implementation: "import_dataset_proteoscape()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L30-L57"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L4-L8"
    - label: "reads OpenSWATH output"
      implementation: "import_dataset_openswath()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L116-L136"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L108-L116"
    - label: "reads Skyline output"
      implementation: "import_dataset_skyline()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L151-L170"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L358-L370"
    - label: "reads EncyclopeDIA quantification libraries"
      implementation: "import_dataset_encyclopedia()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_encyclopedia.R#L84-L98"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_encyclopedia.R#L1-L10"
    - label: "reads OpenMS mzTab output"
      implementation: "import_dataset_openms_mztab()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_openms.R#L118-L127"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_openms.R#L3-L15"
    - label: "reads PEAKS features tables"
      implementation: "import_dataset_peaks()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_peaks.R#L29-L58"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_peaks.R#L1-L4"
    - label: "reads MetaMorpheus output"
      implementation: "import_dataset_metamorpheus()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L24-L56"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L2-L7"
    - label: "reads Proteome Discoverer PSM tables"
      implementation: "import_dataset_proteomediscoverer_txt()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_proteomediscoverer_txt.R#L57-L71"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_proteomediscoverer_txt.R#L18-L24"
    - label: "reads peptide-level ExpressionSet objects"
      implementation: "import_expressionset()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_expressionset.R#L36-L83"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_expressionset.R#L3-L11"
    - label: "writes peptide and protein abundance matrices as TSV"
      implementation: "export_peptide_abundance_matrix(), export_protein_abundance_matrix()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L129-L157"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L119-L127"
    - label: "writes differential analysis results as an Excel workbook"
      implementation: "export_statistical_results()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L11-L66"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L2-L7"
  defects:
    - summary: "The FragPipe IonQuant help lists psm.psv files among the required inputs, while the implementation looks for psm.tsv files."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L53-L78"
  not_run:
    - "Runtime import and export behavior, format compatibility and test outcomes were not checked because the skill limits the review to static inspection."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: io
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a`.
- Commands run, verbatim, with their exit status:
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/msdap` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 70 'id: io' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a` (exit 0)
  - `rg -n 'G2\.[019]|G4\.0|EA2\.1|EA4\.0|EA6\.0' .agents/skills/qpda-review/references/standards` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/msdap checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '177,190p;282,291p;439,450p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `sed -n '115,124p;215,229p;291,305p' .agents/skills/qpda-review/references/standards/eda.md` (exit 0)
  - `git -C src/msdap rev-parse HEAD` (exit 0)
  - `rg --files src/msdap/R src/msdap/tests src/msdap/vignettes` (exit 2)
  - `rg -n -i 'alphadia|summarizedexperiment|anndata|fragpipe' src/msdap/R src/msdap/README.md src/msdap/man src/msdap/vignettes` (exit 2)
  - `rg -n '^(import_|export_|dataset_).*function|^(#.*(DIA-NN|Spectronaut|ExpressionSet))|provenance|source_version' src/msdap/R` (exit 0)
  - `rg -n 'expect_|import_' src/msdap/tests/testthat` (exit 0)
  - `ls src/msdap` (exit 0)
  - `rg -n 'export\((import|export|dataset)' src/msdap/NAMESPACE` (exit 0)
  - `rg -n '^(#|[a-zA-Z_].*= function)|fwrite|saveRDS|save\(|readRDS' src/msdap/R/dataset.R src/msdap/R/export_data_tables.R src/msdap/R/quickstart.R` (exit 0)
  - `rg -n 'as.numeric|length\(|is.numeric|duplicat|return\(|fread|read_parquet|dataset' src/msdap/R/parse_longformat_generic.R` (exit 0)
  - `rg --files src/msdap/doc` (exit 0)
  - `rg -n -i 'alphadia|summarizedexperiment|anndata|saveRDS|\.rdata' src/msdap/doc src/msdap/examples src/msdap/man src/msdap/R` (exit 0)
  - `rg -n -i 'expressionSet|dataset\.RData|^#+ .* (diann|DIA-NN|Spectronaut|MaxQuant|FragPipe|Skyline|OpenSWATH|PEAKS|EncyclopeDIA|OpenMS|MetaMorpheus|Proteome Discoverer|generic)|^#+ .*output|custom.*format' src/msdap/doc/userguide.md src/msdap/doc/rpackage.md` (exit 0)
  - `rg -n '^.{0,5}(#.*|  return|  .*fread|  .*read_textfile|  .*import_dataset_in_long_format|  .*list\(peptides)' src/msdap/R/parse_{openms,peaks,encyclopedia,metamorpheus,proteomediscoverer_txt,expressionset}.R` (exit 0)
  - `rg -n '^.{0,5}(#.*|  return|  .*fread|  .*read_textfile|  .*list\(peptides)' src/msdap/R/parse_maxquant.R` (exit 0)
  - `rg -n 'duplicat|is.numeric|is.character|stop\(|list\(' src/msdap/R/dataset.R src/msdap/R/sample_metadata.R` (exit 0)
  - `rg -n 'output_dir_for_eset|ExpressionSet|dump_all_data' src/msdap/man/{analysis_quickstart,differential_abundance_analysis}.Rd src/msdap/R/dea.R src/msdap/R/quickstart.R src/msdap/doc/*.md` (exit 2)
  - `rg -n -i 'alphadia|summarizedexperiment|anndata' src/msdap/doc src/msdap/examples src/msdap/NAMESPACE` (exit 1)
  - `rg -n '^(#|import_)|read_textfile|return\(list' src/msdap/R/parse_proteomediscoverer_txt.R` (exit 0)
  - `rg -n '^[^#]*([a-zA-Z_]+ = function|fwrite|write.xlsx|saveWorkbook|return\()' src/msdap/R/export_data_tables.R` (exit 0)
  - `rg -n '^.{0,5}(validate_|filename|DT =|  DT|  if\(|  append_log|  ds\$|  return)' src/msdap/R/parse_longformat_generic.R` (exit 0)
  - `rg -n 'software|version|source|fname|filename|dataset\$' src/msdap/R/quickstart.R` (exit 0)
  - `rg -n 'dataset|xlsx|tsv' src/msdap/doc/userguide.md` (exit 0)
  - `rg -n '^(#.? |.*validate_|.*read_|.*dbGetQuery|.*attributes_|.*list\(peptides)' src/msdap/R/parse_openms.R src/msdap/R/parse_proteomediscoverer_txt.R src/msdap/R/parse_encyclopedia.R` (exit 0)
  - `git -C src/msdap status --short` (exit 0)
  - `rg -n 'output_filename|filename|\.xlsx' src/msdap/R/sample_metadata.R` (exit 0)
  - `rg -n 'file_|return\(list|as.numeric|anyDuplicated' src/msdap/R/parse_fragpipe.R src/msdap/R/parse_fragpipe_legacy.R` (exit 0)
  - `rg -n 'meta|type|dimensions|intensity' src/msdap/tests/testthat/test_pipeline-vs-msempire.R` (exit 0)
  - `rg -n 'dataset|file' src/msdap/R/export_data_tables.R` (exit 0)
  - `rg -n '^[^ ]|parquet|delimiter|tab-delimited' src/msdap/man/import_dataset_in_long_format.Rd src/msdap/man/import_dataset_spectronaut.Rd` (exit 0)
  - `rg -n 'output_dir_for_eset|export\(dea\)' src/msdap/man/dea.Rd src/msdap/NAMESPACE` (exit 0)
  - `rg -n 'major|minor|version|Version' src/msdap/DESCRIPTION` (exit 0)
  - `rg -n 'import|format' src/msdap/README.md` (exit 0)
  - `rg -n '^.{0,8}([A-Za-z_.]+ =|  [A-Za-z_.]+ =|#.*(Skyline|OpenSWATH|Proteoscape))' src/msdap/R/parse_longformat_generic.R` (exit 0)
  - `rg -n 'read_table_by_header_spec|file_prot|file_quant|mm_peaks' src/msdap/R/parse_metamorpheus.R` (exit 0)
  - `rg -n '\.tsv|\.xlsx' src/msdap/R/export_data_tables.R` (exit 0)
  - `rg -n 'output_dir|append_log|^  return' src/msdap/R/util_log.R` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP imports label-free precursor and peptide quantification through vendor-specific readers and a configurable long-table reader. It writes abundance tables, an Excel results workbook and reusable R objects. All three criteria have gaps involving conversion diagnostics, output testing and source provenance.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | The main import path validates input shape and duplicate precursor–sample keys, but some lossy conversions suppress diagnostics. See 1. |
| IO-STD-OUTPUT | ✗ | The principal exporters describe their outputs and generate suffixed filenames, but the available I/O assertions do not cover the full output structure. See 2. |
| IO-PRV-SOURCE | ✗ | Import logs identify the parser or paths, but the returned data do not carry the source software, version and input file inventory. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [import_dataset_diann()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L205-L239), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L188-L197) |
| reads MaxQuant output | found | [import_dataset_maxquant_evidencetxt(), import_maxquant_peptides()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L21-L47), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L2-L7), [peptides.txt reader](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L245-L275) |
| reads FragPipe output | found | [import_dataset_fragpipe_ionquant(), import_dataset_fragpipe_psm_file(), import_dataset_fragpipe_ionquant__legacy()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L53-L97), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L389-L408), [single PSM reader](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L205-L234), [legacy reader](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe_legacy.R#L25-L52) |
| reads Spectronaut output | found | [import_dataset_spectronaut()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L272-L305), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_spectronaut.Rd#L35-L37) |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | found | [import_dataset_in_long_format()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L466-L510), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_in_long_format.Rd#L21-L27) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [dea(output_dir_for_eset = …), analysis_quickstart(dump_all_data = TRUE)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L210-L237), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea.Rd#L27-L27), [quickstart integration](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L252-L269) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads Bruker ProteoScape output | [import_dataset_proteoscape()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L30-L57), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L4-L8) |
| reads OpenSWATH output | [import_dataset_openswath()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L116-L136), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L108-L116) |
| reads Skyline output | [import_dataset_skyline()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L151-L170), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L358-L370) |
| reads EncyclopeDIA quantification libraries | [import_dataset_encyclopedia()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_encyclopedia.R#L84-L98), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_encyclopedia.R#L1-L10) |
| reads OpenMS mzTab output | [import_dataset_openms_mztab()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_openms.R#L118-L127), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_openms.R#L3-L15) |
| reads PEAKS features tables | [import_dataset_peaks()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_peaks.R#L29-L58), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_peaks.R#L1-L4) |
| reads MetaMorpheus output | [import_dataset_metamorpheus()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L24-L56), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L2-L7) |
| reads Proteome Discoverer PSM tables | [import_dataset_proteomediscoverer_txt()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_proteomediscoverer_txt.R#L57-L71), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_proteomediscoverer_txt.R#L18-L24) |
| reads peptide-level ExpressionSet objects | [import_expressionset()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_expressionset.R#L36-L83), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_expressionset.R#L3-L11) |
| writes peptide and protein abundance matrices as TSV | [export_peptide_abundance_matrix(), export_protein_abundance_matrix()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L129-L157), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L119-L127), [protein writer](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L82-L113) |
| writes differential analysis results as an Excel workbook | [export_statistical_results()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L11-L66), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L2-L7) |

# Details

## 1. IO-STD-INPUT: Input validation

The generic long-table reader checks the choice of filename or in-memory data, the expected types of the data and mapping lists, and the required headers. It checks the modified-sequence-plus-charge precursor key within samples for retained target rows, with special handling when matches span spectral libraries. The sample metadata reader diagnoses duplicate sample IDs.

For G2.9, the generic parser suppresses warnings when converting confidence and charge. Charge conversion failures become zero and non-finite confidence values fail the detection comparison. This leaves a gap in diagnostics even though the reader provides explicit shape and key checks.

- [Input and mapping validation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L432-L477)
- [Confidence and charge conversion](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L541-L567)
- [Precursor–sample key validation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L592-L621)
- [Sample metadata uniqueness check](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L247-L249)

## 2. IO-STD-OUTPUT: Output structure and tests

The generic import constructs a named list containing peptide and protein tibbles and QC plots. Its help describes the input mapping and acquisition-mode handoff, with no full return schema. The exporters describe abundance tables and the results workbook. They generate `.tsv` and `.xlsx` names under the output directory. The sample metadata template adds `.xlsx` when the filename lacks it, and the contrast-level containers use `.RData` names.

The ExpressionSet integration test compares imported intensity values, while its dimensions assertion concerns downstream differential results. The FragPipe file contains commented examples and error assertions. The inspected tests did not establish comprehensive coverage of importer return classes, table dimensions and column names and types, or the written result schemas required by the criterion.

- [Generic importer help](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_in_long_format.Rd#L20-L44)
- [Generic importer return](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L695-L704)
- [Workbook output](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L2-L66)
- [Abundance output](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L107-L157)
- [Sample template suffix](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L55-L64)
- [ExpressionSet output](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L219-L237)
- [ExpressionSet intensity assertion and downstream dimensions assertion](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L46-L86)
- [Commented FragPipe cases](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_fragpipe_parser.R#L111-L131)

## 3. IO-PRV-SOURCE: Source metadata

The DIA-NN entry point logs the parser and the Parquet input path. The shared reader logs the path for text inputs. DIA-NN maps sample IDs from the report and sets the acquisition mode on the result. The shared result contains the standardized tables and plots. Likewise, the FragPipe reader locates and reads multiple quantification and identification files, then returns standardized tables, plots and acquisition mode.

Sample identifiers identify observations within the dataset. The returned structures provide no fields for the upstream software and version or the inventory of source files consumed by the importer.

- [DIA-NN parser, path log and returned dataset](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L197-L239)
- [Generic reader input path log](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L437-L443)
- [Shared return structure](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L695-L704)
- [FragPipe input files](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L53-L97)
- [FragPipe return structure](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L571-L572)

# Defects noticed

- The FragPipe IonQuant help lists psm.psv files among the required inputs, while the implementation looks for psm.tsv files. [Help](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_fragpipe_ionquant.Rd#L24-L28), [File discovery and parsing](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L65-L78)

# Not run

- Runtime import and export behavior, format compatibility and test outcomes were not checked because the skill limits the review to static inspection.
