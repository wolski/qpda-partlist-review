---
title: "msdap — IO: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✓"
      reason: "Import entry points check parameter length/type and file existence with diagnostic log messages, and enforce uniqueness of peptide, sample and protein identifiers. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "Output tables are documented in part (roxygen for exporters, dataset object for plugin authors), but no active test asserts the types or structure of returned or written results; the test suite entry point is fully commented out. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Input file paths are logged (and reach the QC PDF report), but the upstream software and its version are never recorded, and nothing is stored with the imported data object itself. See 3."
  features:
    - label: reads DIA-NN output
      status: found
      implementation: "import_dataset_diann() (also reads .parquet reports via arrow)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L197-L240"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L469-L473"
    - label: reads MaxQuant output
      status: found
      implementation: "import_dataset_maxquant_evidencetxt(); also import_maxquant_peptides(), import_maxquant_proteingroups(), update_protein_mapping_from_maxquant()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L8-L153"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L324-L338"
    - label: reads FragPipe output
      status: found
      implementation: "import_dataset_fragpipe_ionquant(); also import_dataset_fragpipe_ionquant__legacy() and import_dataset_fragpipe_psm_file()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L28-L98"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L389-L407"
    - label: reads Spectronaut output
      status: found
      implementation: "import_dataset_spectronaut() (also reads .parquet reports via arrow)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L260-L346"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L532-L535"
    - label: reads AlphaDIA output
      status: not found
    - label: reads a generic long or wide table
      status: found
      implementation: "import_dataset_in_long_format() (filename or data.table input with an attributes_required/attributes_optional column mapping)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L427-L705"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_in_long_format.Rd#L1-L44"
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: found
      implementation: "dea(output_dir_for_eset = ...) writes peptide- and protein-level Bioconductor ExpressionSet objects to .RData; analysis_quickstart() activates this via dump_all_data"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L234-L238"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea.Rd#L27"
  new_features:
    - label: "reads Skyline output"
      implementation: "import_dataset_skyline()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L151-L183"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L356-L370"
    - label: "reads OpenSWATH output"
      implementation: "import_dataset_openswath()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L116-L136"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L475-L479"
    - label: "reads MetaMorpheus output"
      implementation: "import_dataset_metamorpheus()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L9-L57"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L340-L355"
    - label: "reads Proteome Discoverer output"
      implementation: "import_dataset_proteomediscoverer_txt()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_proteomediscoverer_txt.R#L35-L270"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L577"
    - label: "reads PEAKS output"
      implementation: "import_dataset_peaks()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_peaks.R#L8-L96"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L600"
    - label: "reads OpenMS mzTab output"
      implementation: "import_dataset_openms_mztab()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_openms.R#L22-L250"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L644"
    - label: "reads Encyclopedia output"
      implementation: "import_dataset_encyclopedia()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_encyclopedia.R#L16-L177"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L496"
    - label: "reads Bruker proteoscape output"
      implementation: "import_dataset_proteoscape()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L18-L103"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_proteoscape.Rd#L33-L38"
  defects:
    - summary: "Custom-DEA documentation tells plugin authors to read a 'condition' column from the samples table, but the code reserves column names starting with 'condition' (error) and requires a 'group' column instead"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L166-L168"
    - summary: "The test suite is disabled: tests/testthat.R, test_fragpipe_parser.R and test_filtering.R are fully commented out, so no parser or integrity-check test runs"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat.R#L1-L20"
  not_run:
    - "none; all checks were performed by reading source, documentation and test files at the pinned commit, per the skill's no-execution rule"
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

qpda-review, from local plugin (<repository>/skills/qpda-review).

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (`git rev-parse HEAD` confirmed)
- Commands run (all exit status 0): `git init -q src/msdap`, `git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a`, `git -C src/msdap checkout -q --detach FETCH_HEAD`, `git -C src/msdap rev-parse HEAD`, and read-only inspection with `ls`, `nl -ba`, `grep`, `rg`, `wc`, `sed -n`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP's IO part is a large, well-documented set of importers for upstream quantification software (DIA-NN, MaxQuant, FragPipe, Spectronaut, plus Skyline, OpenSWATH, MetaMorpheus, Proteome Discoverer, PEAKS, OpenMS mzTab, Encyclopedia, proteoscape) and a generic long-format importer, with thorough input validation and identifier-uniqueness checks. Writing is to flat TSV/Excel files, an R `dataset` RData object, and optionally Bioconductor ExpressionSet files. Input checking (IO-STD-INPUT) is met; output structure is documented only partly and not tested at all (IO-STD-OUTPUT ✗), and provenance of the upstream software and its version is not recorded with the imported data (IO-PRV-SOURCE ✗).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✓ | Parameter length/type checks with diagnostic messages and identifier-uniqueness enforcement throughout the importers. See 1. |
| IO-STD-OUTPUT | ✗ | Types/structure of results are only partly documented and no active test checks returned or written results. See 2. |
| IO-PRV-SOURCE | ✗ | Input file paths are logged into the QC report, but the source software and its version are never recorded, and nothing is attached to the imported data object. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [import_dataset_diann()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L197-L240), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L469-L473) |
| reads MaxQuant output | found | [import_dataset_maxquant_evidencetxt()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L8-L153), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L324-L338) |
| reads FragPipe output | found | [import_dataset_fragpipe_ionquant()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L28-L98), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L389-L407) |
| reads Spectronaut output | found | [import_dataset_spectronaut()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L260-L346), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L532-L535) |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | found | [import_dataset_in_long_format()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L427-L705), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_in_long_format.Rd#L1-L44) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [dea(output_dir_for_eset = ...)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L234-L238), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea.Rd#L27) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads Skyline output | [import_dataset_skyline()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L151-L183) |
| reads OpenSWATH output | [import_dataset_openswath()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L116-L136) |
| reads MetaMorpheus output | [import_dataset_metamorpheus()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L9-L57) |
| reads Proteome Discoverer output | [import_dataset_proteomediscoverer_txt()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_proteomediscoverer_txt.R#L35-L270) |
| reads PEAKS output | [import_dataset_peaks()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_peaks.R#L8-L96) |
| reads OpenMS mzTab output | [import_dataset_openms_mztab()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_openms.R#L22-L250) |
| reads Encyclopedia output | [import_dataset_encyclopedia()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_encyclopedia.R#L16-L177) |
| reads Bruker proteoscape output | [import_dataset_proteoscape()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L18-L103) |

# Details

## 1. IO-STD-INPUT: input checks, diagnostics and identifier uniqueness

The generic importer `import_dataset_in_long_format()` asserts that exactly one of `filename`/`x` is supplied, that `filename` is a character string of sufficient length and an existing path, that `x` is a data.frame-like, and that the attribute-mapping arguments are lists without overlap, each with a diagnostic `append_log(..., type = "error")` message ([R/parse_longformat_generic.R L431-L464](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L431-L464)). The dedicated importers validate their own parameters the same way: `import_dataset_fragpipe_ionquant()` checks `path`, `acquisition_mode` against "dda"/"dia", `confidence_threshold` within [0,1] and `collapse_peptide_by` against a fixed option set ([R/parse_fragpipe.R L31-L46](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L31-L46), with `check_parameter_is_string`/`check_parameter_is_numeric` in [R/util_generic.R L294, L342](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_generic.R#L294-L342)); `import_dataset_maxquant_evidencetxt()` checks `collapse_peptide_by`, the directory and required files ([R/parse_maxquant.R L12-L22](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L12-L22)).

Identifier uniqueness is enforced: duplicate `peptide_id`×`sample_id` rows in the input table are an error (with a spectral-library rescue path and warning) ([R/parse_longformat_generic.R L594-L602](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L594-L602)); `protein_id` must be unique in the proteins tibble ([R/dataset.R L184-L187](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L184-L187)); duplicate `sample_id` entries in the sample metadata are an error ([R/sample_metadata.R L362-L366](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L362-L366)). Lossy conversions are announced with diagnostics, e.g. switching the decimal separator from '.' to ',' with a warning ([R/parse_longformat_generic.R L490-L493](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L490-L493)) and warnings against all-numeric sample identifiers ([R/sample_metadata.R L368-L372](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L368-L372)). This meets G2.0, G2.1, G2.9 and EA2.1 for the part's entry points.

## 2. IO-STD-OUTPUT: documented and tested output types and structure

Documentation is partial. The exporters' roxygen pages describe what is written (`export_protein_abundance_matrix`, `export_peptide_abundance_matrix`, `export_statistical_results` in [R/export_data_tables.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L74-L128), plus an in-file "legend" worksheet explaining the statistics table, [L39-L63](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L39-L63)), and the dataset object handed to plugin authors is described in [doc/custom_norm_dea.md L159-L190](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L159-L190). However, the importer entry points document their parameters but not the type or structure of what they return (no `@return` in the importers), and file names/suffixes are hard-coded rather than derived from user-supplied names (G4.0 is trivially satisfied, [R/export_data_tables.R L12, L109, L153](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L109-L153)).

Testing is absent for this part. The testthat runner [tests/testthat.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat.R#L1-L20) is entirely commented out, as are [tests/testthat/test_fragpipe_parser.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_fragpipe_parser.R#L108-L119) (the only file with import-error assertions) and test_filtering.R. The active tests ([test_pipeline-vs-msqrob.R L114-L117](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L114-L117), test_pipeline-vs-msempire.R, test_dea_reproducibility.R) assert DEA statistics against external references, not the classes, dimensions, column names or types of imported or written IO results required by EA6.0. EA4.0 (types consistent with input) is not contradicted by anything I read, but it is not tested either. The criterion is half met (documentation partial, testing missing), so the verdict is ✗.

## 3. IO-PRV-SOURCE: source software, version and input files recorded with the imported data

The input file path is recorded in the run log: `import_dataset_in_long_format()` logs "input file: <path>" for every file-based import ([R/parse_longformat_generic.R L442-L443](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L442-L443)), as do the DIA-NN and Spectronaut parquet branches ([L206](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L206), [L273](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L273)), and the QC PDF report renders this log ([inst/rmd/report.Rmd L617-L630](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L617-L630)) alongside the MS-DAP version ([L3](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L3)) and full R session/package version information ([L698-L712](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L698-L712)).

But the criterion is not met. The log is a global variable that each importer resets (`reset_log()` at the top of every import function, [R/parse_longformat_generic.R L198](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L198), [R/parse_maxquant.R L9](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L9), [R/parse_fragpipe.R L29](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L29)), so only the last import's log survives; it is not stored in the dataset object, and `analysis_quickstart()` saves only the dataset list to `dataset.RData` ([R/quickstart.R L268-L269](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L268-L269)). The importers return `list(peptides, proteins, plots)` with no provenance fields ([R/parse_longformat_generic.R L700-L704](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L700-L704)). Most importantly, the upstream source software and its version are never recorded: searching R/, doc/ and man/ at this commit found no code that captures a MaxQuant, DIA-NN, FragPipe or Spectronaut version with the imported data (the user guide merely advises users to back up `parameters.txt`/`mqpar.xml` themselves, [doc/userguide.md L331-L334](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L331-L334)). Input files are thus recorded only indirectly and transiently, and the source software version not at all: half met, hence ✗.

# Defects noticed

- The custom-DEA vignette instructs plugin authors that the samples table holds a `condition` column ([doc/custom_norm_dea.md L166-L168](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L166-L168)), but `import_sample_metadata()` rejects metadata column names starting with "condition" as a reserved keyword ([R/sample_metadata.R L318-L320](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L318-L320)) and `check_valid_tibble_samples()` requires a `group` column instead ([R/dataset.R L204](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L204)).
- The test suite is disabled: [tests/testthat.R L1-L20](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat.R#L1-L20), [tests/testthat/test_fragpipe_parser.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_fragpipe_parser.R#L1-L164) and test_filtering.R are fully commented out, so none of the parser/integrity assertions they contain run; the TODO comments in testthat.R acknowledge the missing unit tests.

# Not run

- none; all checks were performed by reading source, documentation and test files at the pinned commit, per the skill's no-execution rule.