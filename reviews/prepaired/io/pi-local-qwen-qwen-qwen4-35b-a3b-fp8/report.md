---
title: "prepaired — IO: AI-assisted part review"
author: "qpda review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: "2026-12-09"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✓"
      reason: "Parameter types and lengths are checked with logged diagnostics, and data/metadata columns, NaNs and sample-name uniqueness are enforced before processing. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "Output files and returned objects are described in docstrings and the README, but the repository contains no tests, so no return value or written structure is tested. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Input file paths and SHA-256 checksums are recorded in run_history, but the version of the upstream quantification software that produced the table is recorded nowhere. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "read_input in modules_python/module_filtering_long.py (step 01_FILTERING_LONG; input file set as ORIGINALDATA in Config_data.txt); import_dataset in modules_R/module_import.R (manual R import via msdap)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L99 ; https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L1-L35"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L374-L379 ; https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L12-L12"
    - label: "reads MaxQuant output"
      status: "not found"
    - label: "reads FragPipe output"
      status: "unclear"
      implementation: "read_input in modules_python/module_filtering_long.py (format-agnostic read; the docstring claims MSFragger support)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L99"
      note: "The only mention is the read_input docstring claiming it reads \"DIA-NN output report.tsv or MSFragger output\"; there is no MSFragger- or FragPipe-specific code, no parameter option and no other documentation, and read_input itself is format-agnostic (pandas read_csv/read_parquet with user-configured columns). MSFragger tables are one form FragPipe can produce, but the claim is docstring-only."
    - label: "reads Spectronaut output"
      status: "not found"
    - label: "reads AlphaDIA output"
      status: "not found"
    - label: "reads a generic long or wide table"
      status: "unclear"
      implementation: "input_origin=custom branch of FILTERING_LONG with configurable column names (input_filename_column, precursor_col, protein_col, input_values_column) and ms_filter_* custom filters"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1121-L1127"
      note: "The input_origin parameter offers a \"custom\" option and the module code has active non-DIA-NN branches with user-configurable column names and custom filters, but the parameter documentation states only \"diann\" is implemented and \"custom\" will be added in the future. Input is long-format only; no wide-format initial table is accepted."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "not found"
  new_features:
    - label: "reads sample metadata tables"
      implementation: "load_metadata in modules_python/module_helper.py (TSV/CSV/Excel with sheet selection); metadata auto-generation from data file names in Initialization/Initialize.py"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L737-L804 ; https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L94-L102"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L383-L387"
  defects:
    - summary: "input_origin is documented as \"Up to now only 'diann' is implemented. 'custom' will be added in the future\", yet the module code contains active custom-input branches and other parameter docs apply those parameters to both origins."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1121-L1127 ; https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L12-L12"
    - summary: "read_input's docstring claims it reads \"MSFragger output\", but no MSFragger-specific handling or documentation exists anywhere else in the repository."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L99"
    - summary: "The long-format exclude_runs_not_in_metadata (lines 251-291) is dead code: it sits inside a triple-quoted string block, so only the wide-format version is defined."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L251-L294"
    - summary: "bioconductor-summarizedexperiment is a declared dependency but is never used in any R code."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/environment.yml#L51-L51"
  not_run:
    - "docs/Manual_PrePAIReD.pdf is a binary PDF and was not inspected with the permitted read-only text commands."
    - "The msdap R package (import_dataset_diann, import_fasta, import_sample_metadata) is an external dependency not in the repository; its behaviour during the R import was not verified."
    - "Nothing was installed or executed, so GUI, CLI and Nextflow behaviour was assessed from source only."
    - "example/Example_normalisation.ipynb was not examined in detail; it covers normalisation on intermediate test tables, not initial import."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at d394b7898ad5a943d4f497623a24c43342f883ce.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status (all exit 0 unless noted):
  - `git init -q src/PrePAIReD`
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4`
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD`
  - `git -C src/PrePAIReD rev-parse HEAD`
  - `ls -R src/PrePAIReD`, `wc -l ...`, `find src/PrePAIReD -iname "*test*" ...`, and numerous read-only `nl -ba`, `grep -rn`, `head`, `sed -n`, `cat` inspections of README.md, nextflow.nf, Initialization/*.py, modules_python/*.py, modules_R/*.R, docs/Method_description.tsv, environment.yml, Dockerfile, example/README.md, python_requirements.txt
  - `grep -n -i "test" src/PrePAIReD/environment.yml` (exit 1: no matches)
- Nothing of the tool was installed or executed; tests were read, not run (there are none). All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD is a Nextflow preprocessing workflow for MS-based bottom-up proteomics whose entry point is a DIA-NN quantification report (TSV/parquet, long format), read by the first filtering step, plus a manual R script that imports DIA-NN reports through the msdap package. Input checking is real and diagnostic-rich (column existence, NaN and uniqueness checks on sample identifiers, type and range checks on parameters), but the repository has no tests at all, so output structure is documented but never tested, and provenance records the input files and the pipeline's own software versions while leaving the upstream quantification-software version unrecorded. Only DIA-NN is clearly supported; a "custom" origin is documented as not yet implemented despite live code branches, and MaxQuant, AlphaDIA, FragPipe and Spectronaut support are absent.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✓ | Parameter types/lengths checked with logged diagnostics; data/metadata columns, NaNs and sample-name uniqueness enforced. See 1. |
| IO-STD-OUTPUT | ✗ | Output structure is documented in docstrings and README, but no test suite exists to test any returned or written result. See 2. |
| IO-PRV-SOURCE | ✗ | Input files (path + SHA-256) are recorded with the run, but the source quantification software and its version are not. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [read_input / FILTERING_LONG step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L99), [import_dataset (R)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L1-L35), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L374-L379) |
| reads MaxQuant output | not found | |
| reads FragPipe output | unclear | Only a docstring claim that read_input reads "MSFragger output"; no MSFragger/FragPipe-specific code or documentation (see Details 4). |
| reads Spectronaut output | not found | |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | unclear | "custom" input_origin option with live code branches, but documented as not yet implemented; long format only (see Details 4). |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads sample metadata tables | [load_metadata](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L737-L804), [auto-generated metadata](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L94-L102) |

# Details

## 1. IO-STD-INPUT: input checks and diagnostics

The initialisation step validates every parameter before processing. `Initialize.py` converts each parameter value with `ast.literal_eval` ("check for right dtype") and runs `error_check` per parameter, logging `###ERROR###` messages and exiting on failure. `error_check.py` implements type assertions (`isinstance` checks raising `TypeError` with a logged diagnostic), numeric range checks, allowed-value checks and list-length checks (`check_for_length`, used e.g. for `adjust_cols`), satisfying the type and length assertions with diagnostic messages.

For the tabular inputs, `operation_selection` checks that configured column names (`input_filename_column`, `precursor_col`, `protein_col`, `input_values_column`, `input_ids_columns`) exist in the data file's columns, that metadata column names exist in the metadata file, that metadata file/sample name columns are unique and free of NaNs ("File or sample names are not unique in metadata"), that the data file's filename column contains no NaNs, and that every filename in the data is present in the metadata ("Only in data: ..."). `read_dataframe` additionally rejects duplicated and NaN column names. At runtime, `data_read_column` falls back to string with a `###WARNING###: dtype not valid` diagnostic when a configured dtype fails (a type-conversion-with-loss message), and `load_metadata` logs and drops duplicated metadata indices with a `###WARNING###`.

Sample identifiers are therefore checked for uniqueness (metadata file/sample columns; the data-side filename uniqueness check is deliberately inactive in `error_check.py` L317-L323 because a long-format table repeats each run across precursors). Feature identifiers (precursor IDs) are not checked for uniqueness, which is consistent with the long-format design where each precursor appears once per run; downstream, precursor IDs are factorized and pivoted rather than required to be unique. The criterion's "feature or sample identifiers" is met through the sample-identifier checks.

- [error_check.py: metadata uniqueness and NaN checks](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L267-L280)
- [error_check.py: data column existence, NaN and data/metadata filename agreement](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L312-L344)
- [error_check.py: column uniqueness/NaN checks in read_dataframe](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L69-L82)
- [error_check.py: type and range assertions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/error_check.py#L85-L123)
- [Initialize.py: parameter type conversion and error check per parameter](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Initialize.py#L158-L186)
- [module_filtering_long.py: dtype fallback with warning](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L358-L364)
- [module_helper.py: load_metadata duplicate-index warning](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L799-L804)

## 2. IO-STD-OUTPUT: output structure documented but untested

The types and structure of results are partly documented. `read_input` documents its return as a `pandas.DataFrame`; `init_module`'s docstring lists every returned object and its meaning; `module_import.R` documents its return as "List object with 3 data.tables: (1) peptides ..., (2) proteins ..., (3) samples"; and the README's folder-structure example enumerates the written files per step (`data_NN.tsv`, `data_NN_mask.tsv`, `data_NN_mask_description.tsv`, `id_mapping.tsv`, reports and status files). The R import writes `imported_data.rds` and `overall_stats.xlsx`.

However, the criterion requires that these structures are also tested. The repository contains no test suite of any kind: there is no `tests/` directory, no test files (the only files matching `*test*` are two example intermediate tables `data_02__test__.tsv` and `data_03__test__.tsv`), no CI configuration, and no test framework in `python_requirements.txt` or `environment.yml` (the grep for "test" in `environment.yml` returns nothing). No assertion anywhere exercises the type, dimensions, column names or values of a returned or written result. EA6.0 is therefore unmet, and with no tests at all the criterion cannot be satisfied even though the documentation half is largely present.

- [module_filtering_long.py: read_input returns a pandas.DataFrame](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L99)
- [module_helper.py: init_module documented return values](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1360-L1388)
- [module_import.R: documented return structure](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L1-L8)
- [README.md: written output files per step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L660-L687)

## 3. IO-PRV-SOURCE: input files recorded, source software version not

The Nextflow workflow records provenance of the run and its inputs. `run_info.txt` in `run_history/` contains the ORIGINALDATA and METADATA paths plus "SHA-256 ORIGINALDATA" and "SHA-256 METADATA" checksums (and the seed-table checksum on reruns), the Nextflow version, the pipeline git commit and uncommitted-change state, the Docker image name and ID, and — via the `environment_versions` command — the package versions inside the container. The README documents this: "The history records SHA-256 checksums of the original data and metadata". So the input files are recorded with the run, and the tool's own software stack is versioned.

What is missing is the source software that produced the imported quantification table. No parameter, prompt or metadata field captures the DIA-NN version (or the version of any other quantification tool); nothing is parsed from the report file; and the R import path (`module_import.R`) writes only `imported_data.rds`, `overall_stats.xlsx` and QC files with no provenance record of the report's origin or the msdap settings beyond the parameters echoed to stdout. Since the criterion asks for the source software and its version to be recorded with the imported data, and only the input files are recorded, the criterion is not met.

- [nextflow.nf: input checksums and run info](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1791-L1817)
- [nextflow.nf: recorded software versions in the run header](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1819-L1859)
- [README.md: checksums recorded in run history](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L695-L701)
- [module_import.R: R import writes no provenance record](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L160-L223)

## 4. Feature findings: DIA-NN found; other software origins absent or unclear

**DIA-NN (found).** The pipeline's first step, `01_FILTERING_LONG`, reads the quantification table set as `ORIGINALDATA` in `Config_data.txt` (README example: `"/PATH/TO/RESEARCH_ENGINE/OUTPUT/diann.tsv"`). `read_input` loads the DIA-NN `report.tsv` or parquet with pandas, selecting only the columns needed for the configured filters; the module's header docstring states "Input: Data import from software e.g. DIA-NN" and that `read_input` reads DIA-NN output. `docs/Method_description.tsv` documents the `input_origin = diann` filter chain against the DIA-NN report columns, and the GUI's file dialog is titled "Please select your DIA-NN output report". A separate manual R entry point, `import_dataset` in `modules_R/module_import.R`, imports DIA-NN reports through msdap's `import_dataset_diann` with an option for normalized intensities, annotates proteins from FASTA, and attaches sample metadata.

**MaxQuant, AlphaDIA (not found).** Repository-wide searches for "MaxQuant" and "AlphaDIA" return no matches in documentation, code or configuration.

**Spectronaut (not found).** The only occurrence is a parenthetical example in the `create_logfile` docstring ("source data name (DIA-NN or Spectronaut output e.g.)"), which describes a log parameter rather than offering Spectronaut support; there is no Spectronaut-specific column handling, parameter option or documentation.

**FragPipe (unclear).** `read_input`'s docstring claims it "reads DIA-NN output report.tsv or MSFragger output", but no MSFragger- or FragPipe-specific code, parameter or documentation exists; the function is a generic pandas read, and the claim is unsupported elsewhere. Whether MSFragger tables (a possible FragPipe product) actually work through the generic column configuration could not be decided from the repository.

**Generic table (unclear).** The `input_origin` parameter offers options "diann" and "custom", but its documented comment says "Up to now only 'diann' is implemented. 'custom' will be added in the future" (Parameter_Overview.tsv line 12). Meanwhile the module code has live non-DIA-NN branches: when `input_origin != "diann"` the default DIA-NN filter chain is skipped (module_filtering_long.py L1122-L1127) and only user-configured `input_ids_columns` are taken (L1212-L1214), and the `ms_filter_*` parameters are documented as "full filter list if another search engine was used" (Parameter_Overview.tsv line 39). The code only partly matches the row and the documentation contradicts the code, so the status is unclear. In either case the initial input is long-format only; wide tables enter the pipeline solely as intermediate step outputs, not as user input.

**Analysis-ready container (not found).** No code constructs a SummarizedExperiment, AnnData or similar container. Outputs are TSV matrices with mask and id-mapping files (Python) or an RDS list object (R module). `bioconductor-summarizedexperiment` appears only as an installed dependency in `environment.yml`/`Dockerfile` and is never referenced in any R source.

# Defects noticed

- The `input_origin` parameter documentation states only "diann" is implemented and "custom" will be added in the future, yet active custom branches exist in `module_filtering_long.py` and other parameters document applicability to both origins: [module_filtering_long.py#L1121-L1127](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1121-L1127), [Parameter_Overview.tsv#L12-L12](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L12-L12), [Parameter_Overview.tsv#L39-L39](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L39-L39).
- `read_input`'s docstring claims MSFragger support that no other code or documentation backs: [module_filtering_long.py#L72-L99](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L72-L99).
- The long-format `exclude_runs_not_in_metadata` (L251-L291) is dead code inside a triple-quoted string; only the wide-format definition at L294 is active: [module_filtering_long.py#L251-L294](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L251-L294).
- `bioconductor-summarizedexperiment` is declared as a dependency but never used in the R code: [environment.yml#L51-L51](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/environment.yml#L51-L51).

# Not run

- `docs/Manual_PrePAIReD.pdf` (the primary manual, referenced by the README) is a binary PDF and was not inspected; input-format claims there could not be verified.
- The msdap R package (external dependency providing `import_dataset_diann`, `import_fasta`, `import_sample_metadata`) is not part of the repository; the behaviour of the R import path beyond its call sites was not verified.
- Nothing was installed or executed: GUI, CLI and Nextflow runtime behaviour were assessed from source only.
- `example/Example_normalisation.ipynb` was not examined in detail (it demonstrates normalisation on intermediate test tables, not initial import).