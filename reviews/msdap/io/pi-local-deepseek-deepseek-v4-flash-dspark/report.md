---
title: "msdap — IO: AI-assisted part review"
author: "QPDA reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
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
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✓"
      reason: "Length, type and uniqueness checks with diagnostic messages are implemented in the generic long-format parser and per-format wrappers. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "The dataset/return structure and written file structure are not documented with a \\value section, and no tests assert classes, dimensions, column names or types of returned/written results (EA6.0 not met). See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "The imported dataset object records only acquisition_mode; the source quantification software, its version and the input files are not recorded with the imported data. See 3."
  features:
    - label: reads DIA-NN output
      status: "found"
      implementation: "import_dataset_diann()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L197-L240"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L469-L473"
    - label: reads MaxQuant output
      status: "found"
      implementation: "import_dataset_maxquant_evidencetxt()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L8-L22"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L324-L338"
    - label: reads FragPipe output
      status: "found"
      implementation: "import_dataset_fragpipe_ionquant(), import_dataset_fragpipe_psm_file(), import_dataset_fragpipe_ionquant__legacy()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L28-L40 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L205-L219"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L372-L408"
    - label: reads Spectronaut output
      status: "found"
      implementation: "import_dataset_spectronaut()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L260-L345"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L498-L535"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "found"
      implementation: "import_dataset_in_long_format() (long format); import_expressionset() (wide Biobase ExpressionSet)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L427-L430 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_expressionset.R#L15-L18"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_in_long_format.Rd#L3-L5 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_expressionset.Rd#L3-L5"
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "unclear"
      note: "tibble_as_eset() and protein_eset_from_data() construct in-memory Biobase ExpressionSet containers, but no function writes a SummarizedExperiment or AnnData container and these helpers are not documented as an output/export feature; the documented outputs are TSV/XLSX/PDF files and a dataset.RData list object."
  new_features:
    - label: reads other vendor output formats (MetaMorpheus, Skyline, OpenSWATH, EncyclopeDIA, ProteomeDiscoverer, Peaks, OpenMS, Proteoscape)
      implementation: "import_dataset_metamorpheus(), import_dataset_skyline(), import_dataset_openswath(), import_dataset_encyclopedia(), import_dataset_proteomediscoverer_txt(), import_dataset_peaks(), import_dataset_openms_mztab(), import_dataset_proteoscape()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L9-L11 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L18-L20"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L340-L644"
  defects:
    - summary: "import_expressionset() assigns the detected modified-sequence column to sequence_plain and never sets sequence_modified, contradicting the logged intent."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_expressionset.R#L66-L70"
  not_run:
    - "Nothing of the tool was installed or executed; the R code, documentation and tests were read only. No import functions were run against real DIA-NN, MaxQuant, FragPipe, Spectronaut or other vendor files, so runtime behaviour was not verified."
    - "No AlphaDIA reader or mention of AlphaDIA was found anywhere in the repository (source, documentation, tests); searched with grep for 'alphadia'/'AlphaDIA' across the whole clone."
    - "The testthat suite could not be executed; the test files test_filtering.R and test_fragpipe_parser.R are fully commented out, and no test asserts the structure or type of import- or export-function return values."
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

qpda-review, from local plugin `<repository>` at commit `2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95`.

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a` (git rev-parse HEAD = `8af39053b3b0df82601ee63d75eda275b7cedf6a`).
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD` → exit 0
  - `git -C src/msdap rev-parse HEAD` → exit 0, printed `8af39053b3b0df82601ee63d75eda275b7cedf6a`
  - read-only inspection only: `ls`, `cat`, `nl -ba`, `grep -rn`, `grep -n` (each exited 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP's IO part reads quantification tables from many upstream tools (DIA-NN, MaxQuant, FragPipe, Spectronaut and others) through a central long-format parser with substantial length/type/uniqueness validation, and writes its results as TSV/XLSX files plus a PDF report. The part does not record the upstream source software/version/input files with the imported dataset, does not write a SummarizedExperiment/AnnData container, and its return/export structures are neither formally documented with a `\value` nor exercised by tests, so the STD-OUTPUT and PRV-SOURCE criteria are not met.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✓ | Length/type assertions, diagnostic messages and identifier-uniqueness checks are implemented in the generic parser and wrappers. See 1. |
| IO-STD-OUTPUT | ✗ | Returned dataset structure and written file structure are not documented via `\value`, and no tests assert classes, dimensions, column names or types (EA6.0 unmet). See 2. |
| IO-PRV-SOURCE | ✗ | The dataset records only acquisition_mode; source software, its version and input files are not recorded with the imported data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [import_dataset_diann()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L197-L240), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L469-L473) |
| reads MaxQuant output | found | [import_dataset_maxquant_evidencetxt()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L8-L22), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L324-L338) |
| reads FragPipe output | found | [import_dataset_fragpipe_ionquant()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L28-L40), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L372-L408) |
| reads Spectronaut output | found | [import_dataset_spectronaut()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L260-L345), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L498-L535) |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | found | [import_dataset_in_long_format()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L427-L430), [import_expressionset()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_expressionset.R#L15-L18), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_in_long_format.Rd#L3-L5) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | unclear | tibble_as_eset()/protein_eset_from_data() build in-memory Biobase ExpressionSets, but no function writes a SummarizedExperiment or AnnData container and these helpers are not documented as an output feature; documented outputs are TSV/XLSX/PDF and dataset.RData |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads other vendor output formats (MetaMorpheus, Skyline, OpenSWATH, EncyclopeDIA, ProteomeDiscoverer, Peaks, OpenMS, Proteoscape) | [import_dataset_metamorpheus()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L9-L11), [import_dataset_skyline()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L151-L153), [import_dataset_openswath()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L116-L118), [import_dataset_encyclopedia()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_encyclopedia.R#L16-L18), [import_dataset_proteomediscoverer_txt()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_proteomediscoverer_txt.R#L35-L37), [import_dataset_peaks()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_peaks.R#L8-L10), [import_dataset_openms_mztab()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_openms.R#L22-L24), [import_dataset_proteoscape()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L18-L20); documented in [userguide.md](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L340-L644) |

# Details

## 1. IO-STD-INPUT: length, type, diagnostic messages and identifier uniqueness

The central generic parser `import_dataset_in_long_format()` carries the main input validation. It checks that exactly one of `filename`/`x` is supplied (length assertion, G2.0), that `filename` is a character string of length ≥ 3 and `x` is a data.frame/tibble/data.table, that `attributes_required`/`attributes_optional` are lists and do not overlap, and that a minimal set of peptide attributes is present (type assertions, G2.1). It reads a header line first, maps the requested columns, and warns when the decimal separator is not `.` and re-parses with `,` (G2.9 diagnostic). It then coerces confidence, charge and intensity with `suppressWarnings` and raises informative `append_log` messages for missing confidence scores and for ambiguously mapped sequences.

Identifier uniqueness is affirmed: the parser raises an error on duplicate `peptide_id * sample_id` combinations, and the dataset-integrity helpers (`check_valid_tibble_proteins`, `check_valid_tibble_samples`) assert that `protein_id` and `sample_id` are unique. The per-format wrappers add their own checks, for example MaxQuant validates `collapse_peptide_by` and the existence of the `txt` directory, and FragPipe validates `acquisition_mode`, `confidence_threshold` and `collapse_peptide_by`.

- [import_dataset_in_long_format() sanity checks](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L431-L464)
- [duplicate peptide_id*sample_id check](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L594-L623)
- [decimal-separator diagnostic](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L483-L495)
- [protein_id uniqueness](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L184-L187)
- [sample_id uniqueness](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L226-L229)
- [MaxQuant input checks](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L12-L22)
- [FragPipe input checks](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L31-L46)

## 2. IO-STD-OUTPUT: types and structure of returned or written results documented and tested

The import functions return a `list` dataset object (peptides, proteins, samples/plots, acquisition_mode). None of the `import_dataset_*.Rd` man pages contains a `\value` section, so the structure of the returned object is not formally documented; the user guide and README show usage of `dataset$peptides`/`dataset$proteins`/`dataset$samples` but do not document the structure. The export functions write `differential_abundance_analysis.xlsx`, `peptide_and_protein_abundances.xlsx`, `protein_abundance__*.tsv`, `peptide_abundance__*.tsv` and `dataset.RData`; their man pages likewise lack a `\value` describing the written columns/types.

EA6.0 requires return values to be tested for classes, dimensions, column names, column types and values. The only active tests that touch the IO path (`test_pipeline-vs-msempire.R`, `test_dea_reproducibility.R`) import data and then assert on downstream DEA/normalisation results, not on the structure of the returned dataset or the written files. The IO-focused test files `test_fragpipe_parser.R` and `test_filtering.R` are entirely commented out. Therefore the criterion is judged ✗: the tool documents and provides the writing/reading entry points, but the types and structure of returned and written results are not documented with `\value` and are not tested.

- [export_statistical_results()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L11-L12)
- [export_protein_abundance_matrix()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L82-L109)
- [export_peptide_abundance_matrix()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L129-L153)
- [import_dataset_diann man page lacks \value](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_diann.Rd#L3-L31)
- [test_fragpipe_parser.R is commented out](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_fragpipe_parser.R#L1-L8)
- [test_pipeline-vs-msempire.R asserts DEA results, not import structure](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L45-L49)

## 3. IO-PRV-SOURCE: source software, version and input files recorded with the imported data

The dataset object carries `acquisition_mode` (set to "dia"/"dda" by each importer) but no field records the upstream quantification software (DIA-NN, MaxQuant, FragPipe, Spectronaut, ...), its version, or the input file path(s). The generic parser and per-format wrappers log the input filename to the console and attach it nowhere to the returned object; the only per-format metadata stored is `acquisition_mode`. The generated PDF report does record the MS-DAP version in its subtitle, the R package session via `devtools::session_info()`, and a code log of the user's R commands (which can include the import call and its file path), but this is in the report, not with the imported data, and it does not record the upstream software version. Therefore the criterion is judged ✗.

- [import_dataset_diann sets only acquisition_mode](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L238-L239)
- [import_expressionset returns only samples/proteins/peptides/acquisition_mode](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_expressionset.R#L83)
- [dataset integrity requires only peptides/proteins/samples/acquisition_mode](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L77)
- [report records MS-DAP version and package session info](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L2-L3 and https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L700-L718)
- [report code log subsets from the last import_dataset… call](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L674-L684)

# Defects noticed

- In `import_expressionset()`, the detected modified-sequence column is assigned to `tib$sequence_plain` (overwriting the plain sequence) and `sequence_modified` is never set, while the log message says it found "modified peptide sequences". This contradicts the intended assignment of plain vs modified sequences. [parse_expressionset.R#L66-L70](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_expressionset.R#L66-L70)

# Not run

- Nothing of the tool was installed or executed; the R code, documentation and tests were read only. No import functions were run against real DIA-NN, MaxQuant, FragPipe, Spectronaut or other vendor files, so runtime behaviour was not verified.
- No AlphaDIA reader or mention of AlphaDIA was found anywhere in the repository (source, documentation, tests); searched with `grep -rni "alphadia\|AlphaDIA"` across the whole clone, which returned no matches.
- The testthat suite could not be executed; the test files `test_filtering.R` and `test_fragpipe_parser.R` are fully commented out, and no test asserts the structure or type of import- or export-function return values.
