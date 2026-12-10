---
title: "prepaired — IO: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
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
  harness: "Codex version unavailable"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "Metadata sample and file IDs are validated, but the long reader has no explicit precursor–run uniqueness check and can coerce identifier types silently. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "The RDS list and output filenames are documented, but no tests were found asserting output types or structure. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Run records preserve input paths and hashes, but the originating quantification software and its version are not consistently recorded with imported data. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "module_import.R --diann_file; FILTERING_LONG input_origin=diann"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L8-L15"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L77-L87"
    - label: "reads MaxQuant output"
      status: "not found"
    - label: "reads FragPipe output"
      status: "unclear"
      implementation: "read_input()"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L93-L99"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L86"
      note: "The docstring names MSFragger, and the implementation is a generic TSV or Parquet reader. A specific FragPipe quantification export and its required schema were not identified."
    - label: "reads Spectronaut output"
      status: "unclear"
      implementation: "FILTERING_LONG input_origin=custom"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1089-L1106"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L193-L200"
      note: "A logging docstring names Spectronaut. No Spectronaut export schema or column mapping was identified for the custom reader."
    - label: "reads AlphaDIA output"
      status: "not found"
    - label: "reads a generic long or wide table"
      status: "found"
      implementation: "Standalone Python module -d wide TSV input; FILTERING_LONG input_origin=custom for mapped long input"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1118-L1134"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L55-L62"
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "found"
      implementation: "module_import.R --output_dir (imported_data.rds)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L222-L224"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L1-L8"
  new_features: []
  defects:
    - summary: "The parameter overview says custom input is future work, but the long-filter module implements a custom branch with configurable filters and ID mapping."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L12"
    - summary: "The read_input() docstring says an omitted filename opens a GUI, but the argument is required and the function reads the supplied path directly."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L99"
    - summary: "Several README manual links name Manual_alpha_version.pdf, while the versioned manual is Manual_PrePAIReD.pdf."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L15-L17"
  not_run:
    - "Tool execution, test execution, example runs and output round trips were excluded by the skill."
    - "The versioned PDF manual was not inspected because the skill's allowed commands do not include a PDF text extractor."
    - "The behavior and any provenance fields inside the external msdap importer were not checked because its source is outside the requested component."
    - "A standalone YAML parser was not run under the skill's command restrictions. The generated front matter, exact labels, verdicts and link formats were checked structurally."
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

qpda-review, from local plugin at an unknown commit.

# Method

- Components cloned: PrePAIReD at `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md` (exit 0)
  - `git init -q src/PrePAIReD` (exit 0)
  - `cat input/scope.json` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n '(^#+ .*|io-)' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (exit 0)
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/PrePAIReD rev-parse HEAD` (exit 0)
  - `sed -n '1,32p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg --files src/PrePAIReD` (exit 0)
  - `nl -ba src/PrePAIReD/modules_R/module_import.R` (exit 0)
  - `rg -n -i 'dia-nn|diann|maxquant|fragpipe|spectronaut|alphadia|anndata|summarizedexperiment|import|output' src/PrePAIReD/README.md src/PrePAIReD/modules_R/README.md src/PrePAIReD/Initialization/README.md src/PrePAIReD/nextflow.nf` (exit 0)
  - `nl -ba src/PrePAIReD/Initialization/error_check.py` (exit 0)
  - `rg -n 'G2\.0|G2\.1|G2\.9|G4\.0|EA2\.1|EA4\.0|EA6\.0' .agents/skills/qpda-review/references/standards` (exit 0)
  - `rg -n -i 'fragpipe|alphadia|anndata|summarizedexperiment|assert|testthat|pytest|proteingroups|evidence.txt|speclib' src/PrePAIReD` (exit 0)
  - `rg -n -i 'maxquant|spectronaut|long format|wide format|parquet|originaldata|datafile' src/PrePAIReD/Initialization/Initialize.py src/PrePAIReD/Initialization/dict_parameters.json src/PrePAIReD/README.md src/PrePAIReD/modules_python/module_helper.py` (exit 0)
  - `rg -n -i 'sha256|original.data|metadata.*path|diann|version' src/PrePAIReD/nextflow.nf src/PrePAIReD/run_pipeline.sh` (exit 0)
  - `cat src/PrePAIReD/modules_R/README.md` (exit 0)
  - `sed -n '180,189p;284,289p;441,452p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -n -A 8 'EA2_1|EA4_0|EA6_0' .agents/skills/qpda-review/references/standards/eda.md` (exit 0)
  - `rg -n 'input_origin|read_csv|read_parquet|to_csv|to_parquet|duplicat|pivot|astype|def ' src/PrePAIReD/Initialization/Initialize.py src/PrePAIReD/modules_python/module_filtering_long.py` (exit 0)
  - `rg -n -i 'maxquant|spectronaut|input_origin|custom input|wide table|long table|manual' src/PrePAIReD -g '*.md' -g '*.py' -g '*.R'` (exit 0)
  - `nl -ba src/PrePAIReD/README.md` (exit 0)
  - `rg --files --hidden -g '!.git' -g '*test*' -g '*spec*' src/PrePAIReD` (exit 0)
  - `rg -n 'imported_data|readRDS' src/PrePAIReD/modules_R` (exit 0)
  - `grep -n -E '.*' src/PrePAIReD/modules_python/module_filtering_long.py` (exit 0)
  - `grep -n -E '.*' src/PrePAIReD/Initialization/Initialize.py` (exit 0)
  - `grep -n -E '.*' src/PrePAIReD/Initialization/gui_funcs.py` (exit 0)
  - `grep -n -E '.*' src/PrePAIReD/nextflow.nf` (exit 0)
  - `git -C src/PrePAIReD ls-files` (exit 0)
  - `rg -n --max-columns 200 -i 'maxquant|fragpipe|alphadia|spectronaut|quantification|input.origin' src/PrePAIReD -g '*.md' -g '*.R' -g '*.py' -g '*.nf' -g '*.json'` (exit 0)
  - `rg -n --max-columns 230 'input_origin|input_values_column|input_filename_column|precursor_col|protein_col' src/PrePAIReD/Initialization/Parameter_Overview.tsv` (exit 0)
  - `rg -n 'def close_module|to_csv\(' src/PrePAIReD/modules_python/module_helper.py` (exit 0)
  - `rg -n --max-columns 180 -i 'expect_|assert|unittest|pytest|testthat|stopifnot|msfragger|spectronaut|maxquant|fragpipe|alphadia' src/PrePAIReD --hidden -g '!.git'` (exit 0)
  - `sed -n '330,366p;557,607p' src/PrePAIReD/modules_python/module_filtering_long.py` (exit 0)
  - `grep -n -E '^.{0,20}input_origin|^.{0,20}input_values_column|^.{0,20}input_filename_column' src/PrePAIReD/Initialization/Parameter_Overview.tsv` (exit 1)
  - `grep -n -A 12 'def read_input\|values_arr, log_ = data_read_column' src/PrePAIReD/modules_python/module_filtering_long.py` (exit 0)
  - `grep -n -A 17 'multiple_files = metadata_df' src/PrePAIReD/Initialization/error_check.py` (exit 0)
  - `grep -n -E 'data_processed_df.to_csv|outname =|outname=' src/PrePAIReD/modules_python/module_helper.py` (exit 0)
  - `grep -n -E 'assert|test|\.tsv|columns' src/PrePAIReD/example/README.md` (exit 0)
  - `git -C src/PrePAIReD status --short` (exit 0)
  - `grep -n -o -E '.{0,50}(input_origin|input_values_column|input_filename_column|MSFragger|Spectronaut|FragPipe|MaxQuant|AlphaDIA).{0,160}' src/PrePAIReD/Initialization/Parameter_Overview.tsv` (exit 0)
  - `grep -n -E 'read_input\(' src/PrePAIReD/modules_python/module_filtering_long.py` (exit 0)
  - `grep -n -E 'Manual_PrePAIReD|Manual_alpha_version' src/PrePAIReD/README.md` (exit 0)
  - `grep -n -E 'assert|expect_|data_.*test' src/PrePAIReD/example/Example_normalisation.ipynb` (exit 0)
  - `grep -n -E 'read_csv|read_parquet|def load' src/PrePAIReD/modules_python/module_helper.py` (exit 0)
  - `grep -n -E 'def |input.*file|read_csv' src/PrePAIReD/modules_python/module_normalisation.py` (exit 0)
  - `head -n 15 src/PrePAIReD/Initialization/Parameter_Overview.tsv` (exit 0)
  - `grep -n -E 'reuse|data_.*tsv|feature|sample' src/PrePAIReD/README.md` (exit 0)
  - `cat report.md` (exit 0)
  - `cat input/scope.json` (exit 0, final verification)
- Nothing of the tool was installed or executed. Examples were read and no IO test assertions were identified. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD imports DIA-NN reports, accepts tabular input for preprocessing modules and can write an RDS dataset with peptide intensities, protein annotations and sample metadata. It checks metadata identifiers and logs input paths and hashes. The review found gaps in precursor–run validation, tests of written output structure, and recording the upstream quantification software version.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Metadata sample and file IDs are validated, but the long reader has no explicit precursor–run uniqueness check and can coerce identifier types silently. See 1. |
| IO-STD-OUTPUT | ✗ | The RDS list and output filenames are documented, but no tests were found asserting output types or structure. See 2. |
| IO-PRV-SOURCE | ✗ | Run records preserve input paths and hashes, but the originating quantification software and its version are not consistently recorded with imported data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [module_import.R --diann_file; FILTERING_LONG input_origin=diann](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L8-L15), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L77-L87) |
| reads MaxQuant output | not found |  |
| reads FragPipe output | unclear | [read_input()](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L93-L99), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L86). The docstring names MSFragger, and the implementation is a generic TSV or Parquet reader. A specific FragPipe quantification export and its required schema were not identified. |
| reads Spectronaut output | unclear | [FILTERING_LONG input_origin=custom](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1089-L1106), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L193-L200). A logging docstring names Spectronaut. No Spectronaut export schema or column mapping was identified for the custom reader. |
| reads AlphaDIA output | not found |  |
| reads a generic long or wide table | found | [Standalone Python module -d wide TSV input; FILTERING_LONG input_origin=custom for mapped long input](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1118-L1134), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L55-L62) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [module_import.R --output_dir (imported_data.rds)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L222-L224), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L1-L8) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. IO-STD-INPUT: Input validation

Initialization rejects duplicate or missing sample and file IDs in metadata with diagnostic messages. The reader requests character identifiers, reports failed casts where its log is propagated, and uses the factorized precursor and run coordinates to construct the matrix without an explicit assertion of uniqueness for those pairs. Repeated precursor IDs across different runs are expected. The standalone R importer declares character and logical CLI arguments and delegates DIA-NN import to msdap.

- [Metadata identifier diagnostics](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L269-L280)
- [Column conversion](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L333-L364)
- [Precursor and run encoding](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1089-L1106)
- [Matrix construction](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L591-L603)
- [R CLI types and delegated import](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L77-L99)
- [DIA-NN import call](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L8-L15)

## 2. IO-STD-OUTPUT: Output structure and tests

The R importer documents a list containing peptide intensities, protein annotations and sample metadata. It writes a fixed RDS filename and an XLSX statistics table. The Python workflow writes a TSV matrix and separate feature and mask files with defined filenames. The example notebook reads example TSVs for normalization and inspection. The reviewed checkout has no identified IO assertions for output classes, dimensions, column names or types.

- [Documented R list](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L1-L8)
- [RDS filename](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L163-L169)
- [RDS and XLSX writers](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L222-L224)
- [Python output layout](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L664-L677)
- [Python TSV writer](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1321)
- [Example purpose](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1)
- [Notebook reads the example tables](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L305-L306)

## 3. IO-PRV-SOURCE: Source provenance

The Nextflow history records the original quantification and metadata paths and their SHA-256 checksums. It records the pipeline commit and container image, and the applicable long-filter parameter distinguishes DIA-NN from custom input. The history fields provide no upstream quantification software version and the custom value does not name an upstream engine. The R wrapper prints its input paths and serializes the dataset returned by the external importer with sample metadata attached. The pinned wrapper does not add a source version.

- [History checksum and path fields](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1791-L1817)
- [Input origin choices](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L12)
- [R import and metadata attachment](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L8-L34)
- [R path logging and import](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L155-L170)
- [R serialization](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L222-L224)

# Defects noticed

- The parameter overview says custom input is future work, but the long-filter module implements a custom branch with configurable filters and ID mapping. [Source](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L12), [Custom filter branch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1121-L1136), [Custom ID mapping](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1203-L1221)
- The read_input() docstring says an omitted filename opens a GUI, but the argument is required and the function reads the supplied path directly. [Source](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L99)
- Several README manual links name Manual_alpha_version.pdf, while the versioned manual is Manual_PrePAIReD.pdf. [Source](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L15-L17), [Link to the versioned manual](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L6)

# Not run

- Tool execution, test execution, example runs and output round trips were excluded by the skill.
- The versioned PDF manual was not inspected because the skill's allowed commands do not include a PDF text extractor.
- The behavior and any provenance fields inside the external msdap importer were not checked because its source is outside the requested component.
- A standalone YAML parser was not run under the skill's command restrictions. The generated front matter, exact labels, verdicts and link formats were checked structurally.
