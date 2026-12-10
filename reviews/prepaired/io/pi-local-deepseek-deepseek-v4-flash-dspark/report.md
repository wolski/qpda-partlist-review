---
title: "prepaired — IO: AI-assisted part review"
author: "pi 1.8.0 / DeepSeek-V4-Flash-DSpark (AI-assisted)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: io
  components:
    - name: PrePAIReD
      repository: https://github.com/Ralser-lab/PrePAIReD
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "Parameter types, metadata sample/file-name uniqueness and dtype conversion are checked with diagnostic messages, but there are no length assertions on the imported data, the data-file sample-name uniqueness check is commented out, and feature identifier uniqueness is only warned. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "The output structure is documented in docstrings and the README, but there is no test suite exercising it (EA6.0), and G4.0 file-suffix auto-generation is not implemented. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "The input file path and SHA-256 checksum are recorded in the run history and the source is recorded as a coarse input_origin flag, but the source software version is not parsed or recorded with the imported data. See 3."
  features:
    - label: reads DIA-NN output
      status: "found"
      implementation: "the pipeline step 01_FILTERING_LONG via input_origin='diann' (module_filtering_long.py __main__ reads the DIA-NN columns with data_read_column and applies DIA-NN filters with select_filtering_columns); the read_input helper (L72-L99) reads a DIA-NN report.tsv; also the standalone R import_dataset (module_import.R)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1122-L1127"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L374-L378"
    - label: reads MaxQuant output
      status: "not found"
    - label: reads FragPipe output
      status: "unclear"
      note: "read_input's docstring claims it reads 'MSFragger output' (L9, L74) and MSFragger is FragPipe's engine, but there is no FragPipe/MSFragger-specific column handling; the only route would be input_origin='custom', which Parameter_Overview.tsv L12 documents as 'will be added in the future'."
    - label: reads Spectronaut output
      status: "not found"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "unclear"
      note: "An input_origin='custom' code path exists (L1126-L1127, L1212-L1214) that reads a generic tsv/parquet with user-specified columns and the GUI exposes it, but Parameter_Overview.tsv L12 and dict_flags.json L1 document custom as 'will be added in the future'."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "not found"
  new_features:
    - label: writes a wide-format table with a separate feature mapping
      implementation: "save_data (module_helper.py) writes data_NN.tsv (precursor x sample wide format) and id_mapping.tsv (feature metadata)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1302-L1322"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L663-L666"
  defects:
    - summary: "read_input's docstring claims it reads 'MSFragger output', but there is no FragPipe/MSFragger-specific reader and the only route (input_origin='custom') is documented as not yet implemented."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L74"
    - summary: "input_origin 'custom' is exposed as a parameter option and in the GUI, but the parameter documentation states only 'diann' is implemented and 'custom' will be added in the future."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L12"
  not_run:
    - "The PDF manual (docs/Manual_PrePAIReD.pdf) was not read because it is binary and outside the text-based inspection commands allowed by the skill; any documentation claims it makes about input formats or output containers were not checked."
    - "No test suite was found in the repository (no tests/ directory or test_* files), so no tests were read or run."
    - "Nothing of the tool was installed or executed; all evidence is source-traced from reading files."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: io
> Components, each to be cloned at the given version:
> - PrePAIReD: https://github.com/Ralser-lab/PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (references/partlist.md, references/report-template.md, references/standards/) at the checked-out qpda-partlist-review skill.

# Method

- Components cloned: PrePAIReD at commit `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`.
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD` → exit 0
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` → exit 0
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` → exit 0
  - `git -C src/PrePAIReD rev-parse HEAD` → `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced (read, not executed). The only commands used were `git`, `ls`, `cat`, `nl`, `sed -n`, `grep`, `rg`, `find`, `head`, `wc`.
- No files in the cloned repository were modified.

# Headline

PrePAIReD's IO part reads DIA-NN output — its only fully documented origin — through the `01_FILTERING_LONG` module (and a standalone R script), and writes wide-format TSV tables plus an `id_mapping.tsv`. There is no reader for MaxQuant, Spectronaut or AlphaDIA; no analysis-ready container is written (output is TSV only); and the "custom"/FragPipe paths exist in code but are documented as not yet implemented. All three criteria are judged ✗ because the design lacks full input validation, has no tests of output structure, and does not record the source software version.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Parameter types, metadata sample/file-name uniqueness and dtype conversion are checked with diagnostic messages, but there are no length assertions on imported data, the data-file sample-name uniqueness check is commented out, and feature identifier uniqueness is only warned. See 1. |
| IO-STD-OUTPUT | ✗ | Output structure is documented in docstrings and the README, but there is no test suite exercising it (EA6.0), and G4.0 file-suffix auto-generation is not implemented. See 2. |
| IO-PRV-SOURCE | ✗ | Input file path and SHA-256 checksum are recorded in the run history and the source is recorded as a coarse `input_origin` flag, but the source software version is not parsed or recorded with the imported data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [input_origin='diann' filtering](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1122-L1127) / [DIA-NN filter columns](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L104-L237), [read_input](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L99), [R import_dataset](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L8-L35), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L374-L378) |
| reads MaxQuant output | not found | |
| reads FragPipe output | unclear | docstring claims MSFragger, but no FragPipe-specific reader; requires `input_origin='custom'` documented as not implemented |
| reads Spectronaut output | not found | |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | unclear | `input_origin='custom'` code path exists but is documented as not yet implemented |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| writes a wide-format table with a separate feature mapping | [save_data](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1302-L1322), [README folder structure](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L663-L666) |

# Details

## 1. IO-STD-INPUT: inputs are checked for length and type, with diagnostic messages, and feature or sample identifiers are checked for uniqueness

What is met. The input path does check types and raise diagnostic messages. `data_read_column` tries to cast a read column to the requested dtype and, on failure, warns and falls back to string (`###WARNING###: dtype not valid. ... was read-in as string.`). The Initialization error checker (`error_check.py`) validates that the data file has no duplicate or NaN column names, that the metadata file/sample-name column values are unique and not NaN, that the input file-name column exists and has no NaN values, and that the file names present in the data are also present in the metadata; each failure raises a `###ERROR###` diagnostic message.

- [data_read_column dtype warning](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L358-L363)
- [read_dataframe: duplicate / NaN column check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L69-L82)
- [metadata file/sample-name uniqueness and NaN check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L267-L280)

What is not met. (a) There are no length assertions on the imported data themselves; the only length helper, `check_for_length`, is used on list-type parameters (e.g. `adjust_cols`) and not on the quantification table. (b) The data-file sample-name uniqueness check for `input_filename_column` is present but commented out in `error_check.py`, so the uniqueness of the data's own file-name column is not affirmed. (c) Feature (precursor) identifier uniqueness is only warned about in `generate_id_mapping` when a non-unique precursor/column combination is found, not affirmed as a pre-processing step. Because some sub-codes (G2.1 types, G2.9 diagnostics, EA2.1 for metadata) are met and others (G2.0 lengths, EA2.1 for the data file, feature identifier uniqueness) are not, the criterion is only half met and is judged ✗.

- [check_for_length used only on parameter lists](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L185-L197)
- [data-file filename uniqueness check commented out](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L312-L341)
- [feature identifier uniqueness only warned](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L664-L665)

## 2. IO-STD-OUTPUT: the types and structure of returned or written results are documented and tested

The output structure is documented. `save_data` writes a `pandas.DataFrame` to a tab-separated file, and the docstrings describe the wide format (precursors as rows, samples as columns) and the `id_mapping.tsv`; the README's folder-structure example lists `data_01.tsv`, `id_mapping.tsv` and the mask files. The example output confirms a wide precursor × sample matrix with a separate `id_mapping.tsv`.

- [save_data writes TSV](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1302-L1322)
- [long_to_wide_format docstring (wide format)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L557-L606)
- [README folder structure](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L663-L666)

What is not met. (a) The repository contains no test suite (no `tests/` directory and no `test_*`/`*_test.py` files), so the classes, types, dimensions, column names and values of the returned/written results are not tested, contrary to EA6.0. (b) G4.0 (automatically generate appropriate file suffixes when not provided) is not implemented: `save_data` writes to the already-suffixed `outname` (`data_${counter}.tsv`) and does not parse or fix a missing suffix. Because the structure is documented but not tested, the criterion is judged ✗.

- [save_data note: "only *.tsv is supported" and no suffix parsing](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1303-L1321)

## 3. IO-PRV-SOURCE: the source software, its version and the input files are recorded with the imported data

The input files and a coarse source marker are recorded. On a successful run the workflow writes a run-history folder containing `run_info.txt`, the settings files, and `env_log.txt`, and it records the original-data path and its SHA-256 checksum, the metadata path and checksum, the pipeline git commit and the container image. The source software is recorded only as the `input_origin` parameter value (e.g. `diann`) inside the parameters that are saved to the run history.

- [run history contents (data, code version, image, SHA-256)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L211-L221)
- [SHA-256 of original data and metadata](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1793-L1799)
- [run_info lines: path, git commit, image, original data](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1803-L1817)

What is not met. The source software version is never parsed or recorded. There is no code that reads a DIA-NN (or other search engine) version from the report and stores it with the imported data; the run history records the pipeline's own git commit and the container image, not the quantification software version. Since the criterion requires source software, its version and the input files, and the version is missing, the criterion is judged ✗.

- [input_origin records only the origin label, not a version](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L12)

# Defects noticed

- `read_input`'s docstring claims it reads "DIA-NN output report.tsv or MSFragger output", but there is no FragPipe/MSFragger-specific reader and the only route to a non-DIA-NN file (`input_origin='custom'`) is documented as not yet implemented. [module_filtering_long.py L72-L74](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L74), [L9](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L9)
- `input_origin` "custom" is exposed as a parameter option (and in the GUI) yet the parameter documentation states only "diann" is implemented and "custom" will be added in the future. [Parameter_Overview.tsv L12](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L12), [dict_flags.json L1](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/dict_flags.json#L1)

# Not run

- The PDF manual (`docs/Manual_PrePAIReD.pdf`) was not read because it is binary and outside the text-based inspection commands allowed by the skill; any documentation claims it makes about input formats or output containers were not checked.
- No test suite was found in the repository (no `tests/` directory, no `test_*` or `*_test.py` files), so no tests were read or run.
- Nothing of the tool was installed or executed; all evidence is source-traced from reading files. The clone and all inspection used only `git`, `ls`, `cat`, `nl`, `sed -n`, `grep`, `rg`, `find`, `head`, `wc`.
