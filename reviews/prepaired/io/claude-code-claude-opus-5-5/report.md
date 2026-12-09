---
title: "prepaired — IO: AI-assisted part review"
author: "Requesting user (AI-assisted, claude-code unknown version / claude-opus-5-5)"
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
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "Parameters, column existence, metadata name uniqueness and data-to-metadata run matching are checked, but uniqueness of precursor x run identifiers in the quantification table is not checked. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "Output tables and folder layout are documented, but the repository contains no tests of the written results. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Input path and SHA-256 of the input file are recorded in the run history, but the source software version is not recorded and nothing travels with the imported data tables. See 3."
  features:
    - label: reads DIA-NN output
      status: "found"
      implementation: "FILTERING_LONG module (modules_python/module_filtering_long.py) with input_origin = diann; input file set as ORIGINALDATA in Config_data.txt (.tsv or .parquet)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1089-L1127"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L372-L379"
    - label: reads MaxQuant output
      status: "not found"
    - label: reads FragPipe output
      status: "not found"
    - label: reads Spectronaut output
      status: "not found"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "found"
      implementation: "FILTERING_LONG with input_origin = custom; columns named via input_filename_column, precursor_col, protein_col, input_values_column, input_ids_columns and filters via ms_filter_columns/operators/values/dtypes (long format only)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1121-L1137"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L39-L42"
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "unclear"
      implementation: "modules_R/module_import.R (saveRDS of an msdap list with peptides, proteins, samples); the documented pipeline instead writes separate TSV files (data_XX.tsv, id_mapping.tsv, mask files)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L222-L224"
      note: "module_import.R writes an RDS list combining measurements, protein and sample tables, but it is not called by nextflow.nf or any other file and no repository documentation describes it beyond its own option-parser text; the documented pipeline output is a set of plain TSV files, not a container."
  new_features:
    - label: "reads Apache Parquet quantification tables"
      implementation: "FILTERING_LONG input file with .parquet extension (data_read_column)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L333-L364"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Manual_PrePAIReD.pdf#page=33"
    - label: "per-value processing mask written alongside the quantification matrix"
      implementation: "data_XX_mask.tsv and data_XX_mask_description.tsv written by close_module in every step"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1262-L1300"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L660-L687"
  defects:
    - summary: "README links docs/Manual_alpha_version.pdf, which does not exist at this commit (the manual is docs/Manual_PrePAIReD.pdf)."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L368-L368"
    - summary: "Parameter_Overview.tsv says only input_origin 'diann' is implemented and 'custom' will be added in the future, while the manual and the code implement the custom branch."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L12-L12"
    - summary: "A failed parameter error check for a non-general module is logged as ###ERROR### but the initialisation then exits with status 0."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L175-L184"
    - summary: "data_read_column builds its log message from the module-level global data_df_fp instead of its filename argument, so the function depends on script globals although the manual states module functions can be imported and used outside the pipeline."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L352-L352"
    - summary: "read_input's docstring claims it reads MSFragger output, but its only caller sits inside a disabled string block and passes a keyword (file_columns) the function does not accept."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L99"
  not_run:
    - "Nothing of the tool was installed or executed; all evidence is source-traced."
    - "The 100+ page PDF manual was read only on pages 1-6 and 33-39 (overview and input/output/Filtering Long sections); other pages were not checked for IO statements."
    - "How pandas.DataFrame.sparse.from_spmatrix treats duplicate (precursor, run) entries in the COO matrix was not verified (library source not read, nothing executed)."
    - "The harness version could not be determined from inside the session."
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

qpda-review, from local plugin (`.qpda-plugin/skills/qpda-review`) at an unknown commit.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status (all exit 0):
  - `git init -q src/PrePAIReD && git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4 && git -C src/PrePAIReD checkout -q --detach FETCH_HEAD && git -C src/PrePAIReD rev-parse HEAD`
  - `ls .qpda-plugin/skills/qpda-review/references; cat .qpda-plugin/skills/qpda-review/references/report-template.md`
  - `grep -n "^## \|^### \|io" .qpda-plugin/skills/qpda-review/references/partlist.md | head -80`
  - `sed -n 1,32p .qpda-plugin/skills/qpda-review/references/partlist.md`
  - `find src/PrePAIReD -not -path "*/.git/*" -type f`
  - `nl -ba src/PrePAIReD/README.md`
  - `nl -ba src/PrePAIReD/modules_R/module_import.R`
  - `nl -ba src/PrePAIReD/modules_R/README.md`
  - `grep -n -i "dia-nn\|diann\|maxquant\|fragpipe\|spectronaut\|alphadia\|input\|output\|format\|long\|wide\|tsv\|rds\|anndata\|summarized\|version\|import" src/PrePAIReD/README.md`
  - `sed -n 340,480p src/PrePAIReD/README.md | nl -ba -v 340`
  - `sed -n 640,760p src/PrePAIReD/README.md | nl -ba -v 640`
  - `grep -n -i "read_csv\|read_table\|def \|diann\|maxquant\|spectronaut\|fragpipe\|alphadia\|Precursor\|Run\b\|columns\|duplicat\|unique\|raise\|to_csv" src/PrePAIReD/modules_python/module_filtering_long.py`
  - `sed -n 1,103p src/PrePAIReD/modules_python/module_filtering_long.py | nl -ba`
  - `sed -n 1040,1300p src/PrePAIReD/modules_python/module_filtering_long.py | nl -ba -v 1040`
  - `sed -n 324,366p src/PrePAIReD/modules_python/module_filtering_long.py | nl -ba -v 324`
  - `sed -n 551,672p src/PrePAIReD/modules_python/module_filtering_long.py | nl -ba -v 551`
  - `sed -n 980,1040p src/PrePAIReD/modules_python/module_filtering_long.py | nl -ba -v 980`
  - `grep -rn -i "input_origin\|diann\|maxquant\|spectronaut\|fragpipe\|msfragger\|alphadia\|input_values_column\|input_filename_column\|precursor_col\b" src/PrePAIReD/Initialization/Parameter_Overview.tsv src/PrePAIReD/Initialization/dict_parameters.json src/PrePAIReD/Initialization/README.md src/PrePAIReD/modules_python/README.md src/PrePAIReD/example/README.md src/PrePAIReD/docs/Method_description.tsv`
  - `grep -n -i "input_origin\|input_values_column\|input_filename_column\|ms_filter_columns\|input_ids_columns" src/PrePAIReD/Initialization/Parameter_Overview.tsv`
  - `grep -n -i "input_origin\|custom\|duplicat\|unique\|existence\|def " src/PrePAIReD/Initialization/error_check.py`
  - `sed -n 23,104p src/PrePAIReD/Initialization/error_check.py | nl -ba -v 23`
  - `sed -n 255,350p src/PrePAIReD/Initialization/error_check.py | nl -ba -v 255`
  - `grep -rn "error_check\|sha256\|SHA-256\|checksum" src/PrePAIReD/Initialization/Initialize.py src/PrePAIReD/nextflow.nf src/PrePAIReD/run_pipeline.sh src/PrePAIReD/modules_python/module_helper.py`
  - `sed -n 205,260p src/PrePAIReD/nextflow.nf | nl -ba -v 205`
  - `sed -n 1760,1830p src/PrePAIReD/nextflow.nf | nl -ba -v 1760`
  - `grep -rn -i "diann.*version\|version.*diann\|software_version\|search_engine" src/PrePAIReD --include=*.py --include=*.R --include=*.nf --include=*.tsv --include=*.json --include=*.md`
  - `grep -n "def close_module\|def init_module\|def load_metadata\|def load_data\|to_csv\|read_csv\|def log_transform" src/PrePAIReD/modules_python/module_helper.py`
  - `sed -n 1262,1322p src/PrePAIReD/modules_python/module_helper.py | nl -ba -v 1262`
  - `sed -n 1464,1520p src/PrePAIReD/modules_python/module_helper.py | nl -ba -v 1464`
  - `grep -rn "module_import\|import_dataset\|saveRDS\|readRDS" src/PrePAIReD --include=*.nf --include=*.R --include=*.py --include=*.md --include=*.sh --include=*.json --include=*.tsv`
  - Read tool on `src/PrePAIReD/docs/Manual_PrePAIReD.pdf`, pages 1-6 and 33-39
  - `sed -n 497,640p src/PrePAIReD/Initialization/error_check.py | nl -ba -v 497 | grep -n -i "type\|isinstance\|raise\|dtype"`
  - `grep -rn "read_input(" src/PrePAIReD/modules_python`
  - `ls -a src/PrePAIReD/example; grep -rln -i "def test\|pytest\|unittest\|testthat" src/PrePAIReD`
  - `grep -n "'''" src/PrePAIReD/modules_python/module_filtering_long.py`
  - `sed -n 640,700p src/PrePAIReD/Initialization/error_check.py | nl -ba -v 640`
  - `sed -n 100,200p src/PrePAIReD/Initialization/Initialize.py | nl -ba -v 100`
  - `grep -n "ORIGINALDATA" src/PrePAIReD/nextflow.nf | head -30`
  - `grep -h -n ...` and `sed -n ...` on `references/standards/general.md` and `eda.md` to read G2.0, G2.1, G2.9, G4.0, EA2.1, EA4.0, EA6.0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD reads quantification data in a single entry module, FILTERING_LONG, which takes a long-format precursor table (`.tsv` or `.parquet`). Preset handling exists only for DIA-NN, and a documented `custom` mode accepts other long tables by naming their columns. Results are written per step as plain TSV files (matrix, ID mapping, mask). Input checks cover parameters, column existence and metadata/sample naming, but not uniqueness of precursor × run identifiers. Output structure is documented but untested. Provenance records the input path and checksum, but not the version of the source software. All three criteria are ✗.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Parameters, column existence, metadata name uniqueness and data-to-metadata run matching are checked, but uniqueness of precursor × run identifiers in the quantification table is not checked. See 1. |
| IO-STD-OUTPUT | ✗ | Output tables and folder layout are documented, but the repository contains no tests of the written results. See 2. |
| IO-PRV-SOURCE | ✗ | Input path and SHA-256 of the input file are recorded in the run history, but the source software version is not recorded and nothing travels with the imported data tables. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [FILTERING_LONG, `input_origin = diann`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1089-L1127), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L372-L379) |
| reads MaxQuant output | not found | |
| reads FragPipe output | not found | |
| reads Spectronaut output | not found | |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | found | [FILTERING_LONG, `input_origin = custom` (long format only)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1121-L1137), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L39-L42) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | unclear | [`modules_R/module_import.R`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L222-L224) saves an RDS list (peptides, proteins, samples), but nothing calls it and no repository documentation describes it. The documented pipeline writes separate TSV files instead |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads Apache Parquet quantification tables | [`data_read_column` (.parquet branch)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L333-L364), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Manual_PrePAIReD.pdf#page=33) |
| per-value processing mask written alongside the quantification matrix | [`save_mask` / `save_mask_description`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1262-L1300), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L660-L687) |

Notes on the feature rows:

- **DIA-NN.** FILTERING_LONG reads the run and precursor columns of the input file (`.tsv` or `.parquet`). With `input_origin = diann` it builds the preset DIA-NN filters (Q.Value, PG.Q.Value, Proteotypic and others), then pivots the data to a precursor × sample matrix. The manual (p. 33) states that DIA-NN 1.8.x and 2.x reports are supported.
- **Generic table.** The `custom` branch skips the DIA-NN presets (`filtering_operation_dict = {}`). It then applies user-defined filters to whatever columns are named. Only long ("sparse") format is accepted; the manual (p. 37-38) states that the only prerequisite is a long table. A wide input table is not supported.
- **FragPipe.** The docstring of `read_input` says it also reads MSFragger output. `read_input` is not called in active code, and no FragPipe-specific handling exists.
- **Spectronaut.** The manual (p. 4) names Spectronaut as an example search engine. Page 33 of the same manual states that only DIA-NN output can be processed at the moment, and the code has no Spectronaut handling. Spectronaut tables could only enter through the generic `custom` route.
- **MaxQuant and AlphaDIA.** Neither is mentioned anywhere in the code or documentation.

# Details

## 1. IO-STD-INPUT: input checks present, identifier uniqueness in the data not checked

Before any module runs, `Initialize.py` passes every parameter through `error_check.error_check`. Values are parsed with `ast.literal_eval`, and a `None` is rejected where the parameter's type does not allow it. Several data checks then follow:

- column names that a parameter refers to must exist in the data or metadata header;
- metadata file and sample names must be unique and free of NaN;
- the data's file-name column must contain no NaN;
- every run in the data must appear in the metadata.

Every failure produces an `###ERROR###` log line and an exception message. `read_dataframe` also rejects duplicated or NaN column names. When a column cannot be cast to the requested dtype, `data_read_column` falls back to string and logs a warning, which partly satisfies G2.9.

What is not checked is the uniqueness of the index of the quantification data (EA2.1): a precursor ID must occur at most once per run. The only uniqueness check on the data column is a commented-out block for file names. Precursor and run codes go straight into a COO sparse matrix (`long_to_wide_format`) without any duplicate test. `generate_id_mapping` only warns when the most frequent precursor maps to more than one protein or other ID; it does not test precursor × run uniqueness. Most of the input checking is met, but the identifier uniqueness that the criterion names explicitly is missing, so the verdict is ✗.

- [Parameter parsing and error check call](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L158-L184)
- [None checks before operations](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L640-L649)
- [read_dataframe: duplicate or NaN column names rejected](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L29-L82)
- [Metadata name uniqueness and NaN check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L264-L280)
- [Data column existence; file-name uniqueness check commented out; runs-in-metadata check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L312-L344)
- [dtype fallback with warning](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L358-L364)
- [Long to wide pivot via COO matrix, no duplicate check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L591-L606)
- [ID mapping warning only for the most common precursor](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L639-L668)

## 2. IO-STD-OUTPUT: output documented, not tested

The written results are documented:

- the README lists the per-step folder layout: `data_01.tsv`, mask, mask description, `id_mapping.tsv`, logs, `qa_status.tsv`, `step_status.txt`;
- manual section 5.2 describes the matrix shape (rows are precursors, columns are samples), the ID mapping and the mask files.

The code that writes them matches this description. `close_module` refuses to save an empty matrix, then writes `data_XX.tsv` plus mask files. FILTERING_LONG writes `id_mapping.tsv` and stores the matrix log2-transformed. The workflow also checks at runtime that the step's seed files were published (README L549).

The repository has no test files, however: no pytest, unittest or testthat files, and no test directory. The `example/` folder holds sample outputs but no assertions. EA6.0 (return values tested for class, dimensions and column names) is therefore not met. Output is documented but not tested, so the verdict is ✗.

- [README: output folder structure](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L656-L687)
- [Manual section 5.2: input/output data handling](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Manual_PrePAIReD.pdf#page=33)
- [save_data / save_mask / save_mask_description](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1262-L1322)
- [close_module](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1464-L1513)
- [FILTERING_LONG: log2 transform and saving](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1261-L1269)

## 3. IO-PRV-SOURCE: input file recorded, source software version not

After a successful Nextflow run, `nextflow.nf` writes a run record to `run_history/<timestamp>_.../`. The record contains:

- the absolute path of `ORIGINALDATA` and of the metadata, with SHA-256 checksums of both;
- the git commit and the image ID;
- copies of `Config_data.txt` and `Parameters.txt`, which contain `input_origin`.

The input file is therefore identified, and the source software is identified indirectly through the `input_origin` parameter. The version of that software is not recorded anywhere. A repository-wide search found no field for a DIA-NN or search-engine version. The manual merely states which DIA-NN versions are supported.

The record is also written only when a run completes successfully, and only into the run-history folder. The imported data tables (`data_01.tsv`, `id_mapping.tsv`) carry no provenance of their own. Running a module by hand (parser or IDE mode) produces no run history. The input file is recorded, but the version is missing and the record is not kept with the data, so the verdict is ✗.

- [Run history description: SHA-256 of the data, written only on success](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L205-L247)
- [Checksums and original data path recorded](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1791-L1817)
- [README: run history and reproducibility](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701)
- [input_origin parameter](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L12-L12)

# Defects noticed

- The README links `docs/Manual_alpha_version.pdf`, which does not exist at this commit; the manual is `docs/Manual_PrePAIReD.pdf`. See [README L368](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L368-L368) (also L17 and L621).
- `Parameter_Overview.tsv` says only `diann` is implemented and that `custom` "will be added in the future". The manual (p. 38) and the code ([L1126-L1127](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1126-L1127)) already implement `custom`. See [Parameter_Overview.tsv L12](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L12-L12).
- When the parameter error check fails for a non-general module, `Initialize.py` logs `###ERROR###` and then calls `sys.exit(0)`, so the process exits with a success status. See [Initialize.py L175-L184](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L175-L184).
- `data_read_column` builds its log message from the module-level global `data_df_fp` rather than its `filename` argument. The function therefore depends on script globals, although the manual (p. 35) says module functions can be imported and used outside the pipeline. See [module_filtering_long.py L352](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L352-L352).
- The docstring of `read_input` claims it reads MSFragger output. Its only caller sits inside a disabled string block (L711-L825) and passes `file_columns`, a keyword the function does not accept (`file_columns_list`). See [module_filtering_long.py L72-L99](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L99).
- No text in the repository addressed reviewers or AI agents with instructions.

# Not run

- Nothing of the tool was installed or executed; all evidence is source-traced.
- The PDF manual (100+ pages) was read only on pages 1-6 and 33-39: the overview and the input/output and Filtering Long sections. Other pages were not checked for IO statements. PDF links use `#page=` anchors because a PDF has no line numbers.
- I did not verify how `pandas.DataFrame.sparse.from_spmatrix` treats duplicate (precursor, run) entries in the COO matrix: the library source was not read and nothing was executed.
- The harness version could not be determined from inside the session.
