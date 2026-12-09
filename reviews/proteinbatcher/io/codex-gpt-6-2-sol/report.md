---
title: "proteinbatcher — IO: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unknown / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: io
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: "Codex (version unknown)"
  model: "GPT-6 (exact identifier unavailable)"
  skill: qpda-review
  verdicts:
    - criterion: "IO-STD-INPUT"
      verdict: "✗"
      reason: "The importer checks sample identifiers and some types, but lacks full scalar validation and suppresses mzTab abundance conversion warnings. See 1."
    - criterion: "IO-STD-OUTPUT"
      verdict: "✗"
      reason: "Return classes, selected dimensions and CSV suffixes are covered, but tests omit the full column names and types of written tables. See 2."
    - criterion: "IO-PRV-SOURCE"
      verdict: "✗"
      reason: "The imported container retains sample file identifiers but omits the source software, its version and the imported table paths. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "run_proteomics_pipeline(path_pgmatrix, type = \"DIA\", level = \"protein\") via readQuantTable()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L283-L304"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L103-L110"
    - label: "reads MaxQuant output"
      status: "not found"
    - label: "reads FragPipe output"
      status: "not found"
    - label: "reads Spectronaut output"
      status: "not found"
    - label: "reads AlphaDIA output"
      status: "not found"
    - label: "reads a generic long or wide table"
      status: "unclear"
      implementation: "run_proteomics_pipeline(path_pgmatrix) via readQuantTable()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L283-L304"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L138-L145"
      note: "The help describes an upstream protein-by-sample matrix generically. The TSV code requires DIA-style identifiers and a fixed wide schema. Support for user-authored TSVs is limited to that schema, and a general long-table or configurable column-mapping interface was not found."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "found"
      implementation: "run_proteomics_pipeline() returns se_raw in memory"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L474-L490"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L108-L115"
  new_features:
    - label: "reads protein mzTab assay abundances"
      implementation: "run_proteomics_pipeline(path_pgmatrix, type = \"DIA\") via .pp_read_mztab_pg_matrix()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L112-L169"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L87-L109"
    - label: "reads SDRF-Proteomics sample annotation"
      implementation: "run_proteomics_pipeline(annotation_format = \"sdrf\", sdrf_map = ...)"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L309-L353"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L87-L98"
    - label: "writes preprocessing summary CSVs"
      implementation: "run_proteomics_pipeline() via .pp_write_filtered() and .pp_write_before_after()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L268"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L293-L304"
  defects:
    - summary: "The pipeline help and vignette overstate the annotation columns required at import."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L178-L198"
    - summary: "The vignette says plots = FALSE writes no files, but the pipeline always writes preprocessing CSVs when it reaches the corresponding steps."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L287-L301"
    - summary: "The pipeline help promises disk export of effect tables, but the volcano helper writes PDFs and returns tables that the pipeline discards."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step4_Volcano.R#L194-L209"
  not_run:
    - "Installation, tool execution, examples, vignette builds and tests were excluded by the review protocol."
    - "Compatibility with genuine DIA-NN mzTab exports was unverified. The repository’s mzTab fixture is synthetic."
    - "The harness version and exact model identifier were unavailable in the review context."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: io
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Commands run, verbatim, with their exit status:

  - `` cat .agents/skills/qpda-review/SKILL.md; ls -a `` (exit 0)
  - `` git init -q src/ProteinBatcher `` (exit 0)
  - `` cat .agents/skills/qpda-review/references/report-template.md `` (exit 0)
  - `` rg -n -A 46 '^.*\(io\)|^.*`io`' .agents/skills/qpda-review/references/partlist.md `` (exit 0)
  - `` git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 `` (exit 0)
  - `` rg -n 'G2\.0|G2\.1|G2\.9|G4\.0|EA2\.1|EA4\.0|EA6\.0' .agents/skills/qpda-review/references/standards `` (exit 0)
  - `` ls -a .agents `` (exit 0)
  - `` git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD `` (exit 0)
  - `` sed -n '175,190p;280,289p;437,452p' .agents/skills/qpda-review/references/standards/general.md `` (exit 0)
  - `` sed -n '114,125p;212,224p;289,304p' .agents/skills/qpda-review/references/standards/eda.md `` (exit 0)
  - `` head -n 12 harness.log `` (exit 0)
  - `` git -C src/ProteinBatcher rev-parse HEAD `` (exit 0)
  - `` rg --files src/ProteinBatcher `` (exit 0)
  - `` head -n 10 .agents/skills/qpda-review/references/partlist.md `` (exit 0)
  - `` nl -ba src/ProteinBatcher/NAMESPACE `` (exit 0)
  - `` nl -ba src/ProteinBatcher/R/MzTab_reader.R `` (exit 0)
  - `` rg -n -i 'diann|dia-nn|maxquant|fragpipe|spectronaut|alphadia|readquanttable|write\.|write_xlsx|saveRDS|filename|provenance' src/ProteinBatcher/R src/ProteinBatcher/man src/ProteinBatcher/README.md src/ProteinBatcher/vignettes src/ProteinBatcher/tests src/ProteinBatcher/NEWS.md `` (exit 0)
  - `` nl -ba src/ProteinBatcher/R/Wrapper_Imputation_helpers.R `` (exit 0)
  - `` nl -ba src/ProteinBatcher/R/Step6_Wrapper_Workflow.R `` (exit 0)
  - `` nl -ba src/ProteinBatcher/man/run_proteomics_pipeline.Rd `` (exit 0)
  - `` nl -ba src/ProteinBatcher/vignettes/Vignette.Rmd `` (exit 0)
  - `` nl -ba src/ProteinBatcher/tests/testthat/test-readQuantTable-mzTab.R `` (exit 0)
  - `` nl -ba src/ProteinBatcher/tests/testthat/test-readQuantTable.R `` (exit 0)
  - `` nl -ba src/ProteinBatcher/tests/testthat/test-run_proteomics_pipeline.R `` (exit 0)
  - `` nl -ba src/ProteinBatcher/tests/testthat/test-wrapper_imputation_helpers.R `` (exit 0)
  - `` nl -ba src/ProteinBatcher/README.md `` (exit 0)
  - `` nl -ba src/ProteinBatcher/NEWS.md `` (exit 0)
  - `` nl -ba src/ProteinBatcher/inst/extdata/example_pg_matrix.mzTab `` (exit 0)
  - `` rg -n -i 'filtered_out|imputation_before|imputation_after|write|\.csv|se_raw|software|mztab' src/ProteinBatcher/vignettes src/ProteinBatcher/man src/ProteinBatcher/R `` (exit 0)
  - `` git -C src/ProteinBatcher status --porcelain `` (exit 0)
  - `` nl -ba src/ProteinBatcher/tests/testthat/test-optional_columns.R `` (exit 0)
  - `` rg -n -i 'codex.*version|gpt-6' harness.log `` (exit 1)
  - `` nl -ba src/ProteinBatcher/R/Step4_Volcano.R `` (exit 0)
  - `` nl -ba src/ProteinBatcher/man/dot-pp_export_volcano_tables.Rd `` (exit 0)
  - `` nl -ba src/ProteinBatcher/R/Step5_Deregulogram.R `` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher imports DIA-NN protein-group TSVs or proteomics mzTab protein abundances with sample annotation, returns an analysis-ready `SummarizedExperiment`, and writes preprocessing CSVs. The review found gaps in input validation, output schema coverage, and source provenance.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | The importer checks sample identifiers and some types, but lacks full scalar validation and suppresses mzTab abundance conversion warnings. See 1. |
| IO-STD-OUTPUT | ✗ | Return classes, selected dimensions and CSV suffixes are covered, but tests omit the full column names and types of written tables. See 2. |
| IO-PRV-SOURCE | ✗ | The imported container retains sample file identifiers but omits the source software, its version and the imported table paths. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [run_proteomics_pipeline(path_pgmatrix, type = "DIA", level = "protein") via readQuantTable()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L283-L304), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L103-L110) |
| reads MaxQuant output | not found |  |
| reads FragPipe output | not found |  |
| reads Spectronaut output | not found |  |
| reads AlphaDIA output | not found |  |
| reads a generic long or wide table | unclear | The help describes an upstream protein-by-sample matrix generically. The TSV code requires DIA-style identifiers and a fixed wide schema. Support for user-authored TSVs is limited to that schema, and a general long-table or configurable column-mapping interface was not found. [Code](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L283-L304), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L138-L145) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [run_proteomics_pipeline() returns se_raw in memory](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L474-L490), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L108-L115) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads protein mzTab assay abundances | [run_proteomics_pipeline(path_pgmatrix, type = "DIA") via .pp_read_mztab_pg_matrix()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L112-L169), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L87-L109) |
| reads SDRF-Proteomics sample annotation | [run_proteomics_pipeline(annotation_format = "sdrf", sdrf_map = ...)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L309-L353), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L87-L98) |
| writes preprocessing summary CSVs | [run_proteomics_pipeline() via .pp_write_filtered() and .pp_write_before_after()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L268), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L293-L304) |

# Details

## 1. IO-STD-INPUT: Length, type and identifier checks

The wrapper documents scalar file paths and checks that the files exist and the annotation header has the required, distinct columns. It supplies no explicit scalar length and type assertions for the two input paths. The design reader rejects duplicate `sample_name` and `sample`, and the container builder checks that selected measurements are numeric and that annotation labels match assay columns. TSV parsing aggregates repeated protein group, protein name and gene combinations by maximum. The container builder assigns protein IDs as row names, relying on R's row-name constraints for duplicate IDs.

Some conversions are silent. The design reader coerces sample names and normalizes conditions without a diagnostic. The mzTab parser pads or truncates rows to match the header and suppresses warnings when converting abundances to numeric, so malformed values can become missing without a message. This falls short of G2.0, G2.1 and G2.9 even with the sample and row identifier safeguards relevant to EA2.1.

- [Documented scalar paths](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L30-L43)
- [File checks and annotation header checks](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L128-L198)
- [Sample uniqueness checks and annotation conversions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L346-L390)
- [TSV reshaping and aggregation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L283-L304)
- [Numeric checks, feature row names and sample matching](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L429-L478)
- [mzTab shape handling and numeric conversion](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L116-L158)

## 2. IO-STD-OUTPUT: Output structure and tests

The return documentation describes the named list and its object classes. The constructor uses a numeric `intensity` matrix with feature and sample metadata. Tests assert the container class, assay name, dimensions and selected feature and sample fields. CSV paths automatically receive `.csv` suffixes, and tests check file existence, names and selected fields of the files read back.

The CSV documentation describes the content of the exports, while their tests check selected column names and row counts rather than verifying the complete names and types of the emitted fields. The suffix handling meets G4.0, and the assay preserves numeric measurements in line with EA4.0. The partial schema assertions leave EA6.0 unmet.

- [Documented return structure](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L108-L126)
- [Documented CSV summaries](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L293-L304)
- [Container assembly](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L474-L490)
- [CSV writers and automatic suffixes](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L268)
- [CSV assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L100-L127)
- [Container dimensions and assay assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L303-L315)
- [Sample metadata assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-optional_columns.R#L97-L126)
- [Pipeline return class assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L56-L74)

## 3. IO-PRV-SOURCE: Source software, version and imported files

The import path receives the quantification and annotation file paths, but the resulting object metadata contains transformation and experiment fields such as `log2transform`, `exp` and `level`. The sample annotation's `file` column survives in `colData` as per-sample identifiers. The two imported table paths, the source quantification software and its version are absent from the returned import metadata.

The mzTab parser reads the metadata section and uses run locations to derive assay column names. Its returned table contains protein annotations and numeric abundances and drops the parsed metadata section.

- [File paths passed to both readers](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L495-L516)
- [Annotation file identifier mapped to a sample label](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L346-L390)
- [Imported container metadata](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L474-L490)
- [Final metadata assignments](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L539-L560)
- [mzTab run location used as a sample name](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L49-L61)
- [mzTab parser output fields](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L151-L169)

# Defects noticed

- The help lists additional columns as required and the vignette marks `replicate`, `batch` and `donor_id` as mandatory. Standard annotation import requires only `file`, `sample`, `sample_name` and `condition`. [Help](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L146-L154), [vignette](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L162), [validation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L178-L198), [minimal annotation test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-optional_columns.R#L8-L25).
- The vignette says the pipeline writes no files with `plots = FALSE`. The preprocessing CSV writes occur before the optional plotting branch. [Vignette](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L238-L241), [wrapper](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L287-L324).
- The pipeline help describes volcano tables as exported to disk. The helper writes the PDF and returns tables in memory, and the wrapper does not retain those return values. [Help](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L185-L188), [helper](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step4_Volcano.R#L194-L209), [wrapper](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L322-L347).

# Not run

- Installation, tool execution, examples, vignette builds and tests were excluded by the review protocol.
- Compatibility with genuine DIA-NN mzTab exports was unverified. The repository’s mzTab fixture is synthetic. [Fixture](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/inst/extdata/example_pg_matrix.mzTab#L1-L8).
- The harness version and exact model identifier were unavailable in the review context.
