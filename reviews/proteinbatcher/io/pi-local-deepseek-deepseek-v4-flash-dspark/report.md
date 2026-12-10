---
title: "ProteinBatcher — IO: AI-assisted part review"
author: "QPDA reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✓"
      reason: "The IO entry point checks types, values and the annotation header, and sample identifiers are checked for uniqueness with diagnostic messages. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✓"
      reason: "Returned SummarizedExperiment types/structure are documented and tested, and written files get auto-generated suffixes. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "The imported SummarizedExperiment records only mode/level/transform flags (e.g. exp=\"DIA\"), not the source software version or the input file paths. See 3."
  features:
    - label: reads DIA-NN output
      status: "found"
      implementation: "readQuantTable(quant_table_path, type=\"DIA\") and .pp_read_mztab_pg_matrix(), reached via run_proteomics_pipeline(path_pgmatrix=..., ...)"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L273-L305"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L105-L107"
    - label: reads MaxQuant output
      status: "not found"
    - label: reads FragPipe output
      status: "not found"
    - label: reads Spectronaut output
      status: "not found"
    - label: reads AlphaDIA output
      status: "not found"
    - label: reads a generic long or wide table
      status: "unclear"
      implementation: "readQuantTable(quant_table_path, type=\"DIA\")"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L273-L305"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L138-L145"
      note: "The tool does read a user-supplied wide TSV (any sample columns) through the documented entry point, but only in the DIA-NN pg_matrix schema: it requires Protein.Group/Protein.Names/Genes, only supports type=\"DIA\" (else 'This current type is not supported.'), and has no long-format or schema-agnostic importer. So the 'generic long or wide' row is only partly matched."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: "found"
      implementation: "run_proteomics_pipeline() returning se_raw/se_filt/se_imp as SummarizedExperiment objects; make_se_customized() builds the container"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L479-L490"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L108-L128"
  new_features: []
  defects:
    - summary: "DESCRIPTION claims 'batch processing of multiple DIA-NN output files', but the code reads a single quantitative matrix file."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L14-L16"
    - summary: "The docstring/man page say the annotation's 'Additional columns are required (batch, replicate, block)', but the code requires only file/sample/sample_name/condition and treats batch/replicate/block (donor_id) as optional."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L19-L26"
  not_run:
    - "Nothing of the tool was installed or executed; tests were read, not run. Actual parsing of the shipped DIA-NN pg_matrix and the mzTab fixture was assessed by reading the code, the test assertions and the file headers, not by running the functions."
    - "The binary extdata outputs (HaCaT_Imputation_step.xlsx, the .pdf/.png figures) were not inspected; they are not IO entry points."
    - "The mzTab parser notes no confirmed example of a real DIA-NN-produced .pg_matrix.mzTab file, so the parser was judged against the HUPO-PSI spec only."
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

qpda-review, from local plugin (`<repository>/skills/qpda-review`).

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher` → 0
  - `git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35` → 0
  - `git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD` → 0
  - `git -C src/ProteinBatcher rev-parse HEAD` → `ffbf19397bf870f036fd6920889c236a320c6e35`
  - Read-only inspection only (`ls`, `nl -ba`, `grep`, `head`, `cat`).
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The IO part of ProteinBatcher is a single-entry-point importer focused on DIA-NN: `run_proteomics_pipeline()` reads one protein-level DIA-NN `pg_matrix` (or an mzTab protein section) plus a sample annotation TSV, and returns a list of `SummarizedExperiment` objects. Input validation and output structure are documented and tested (✓ for the two STD criteria), but the imported container does not record the source software version or the input file paths, so provenance of the source is not met (✗).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✓ | Entry point checks types, values and the annotation header, and sample identifiers are checked for uniqueness with diagnostic messages. See 1. |
| IO-STD-OUTPUT | ✓ | Returned SummarizedExperiment types/structure are documented and tested, and written files get auto-generated suffixes. See 2. |
| IO-PRV-SOURCE | ✗ | Imported SummarizedExperiment records only mode/level/transform flags, not the source software version or input file paths. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [readQuantTable()/mzTab reader](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L273-L305), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L105-L107) |
| reads MaxQuant output | not found | |
| reads FragPipe output | not found | |
| reads Spectronaut output | not found | |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | unclear | [readQuantTable()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L273-L305), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L138-L145) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [make_se_customized()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L479-L490), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L108-L128) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. IO-STD-INPUT: inputs checked for length/type, with diagnostics, and identifier uniqueness

The documented IO entry point `run_proteomics_pipeline()` funnels its inputs through `.pp_validate_inputs()`, which checks path existence, that `percent_missing` is numeric and in (0, 100], that `path_output` is an existing directory, and that `experiment` is a non-empty string, then reads the annotation header (tab, then comma, then semicolon) and reports missing/duplicate columns with informative `stop()` messages. `readExpDesign()` additionally asserts that `file`, `sample_name` and `sample` columns are present, coerces `sample_name` to character, and stops on duplicated `sample_name` or `sample` values. These checks are exercised by tests that assert the error messages and the accepted minimal header.

- [`.pp_validate_inputs()` — type/value checks and diagnostic `stop()`s](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L128-L223)
- [`readExpDesign()` — required columns, character coercion, uniqueness checks](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L346-L395)
- [Tests: errors on missing columns, duplicates and bad type](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-wrapper_imputation_helpers.R#L150-L185)
- [Tests: minimal 4-column header accepted, missing required column rejected](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-optional_columns.R#L12-L35)

Gaps noted (do not change the verdict): feature (Protein.Group) identifier uniqueness is not explicitly asserted — `make_unique()` deduplicates gene symbols via `make.unique()` rather than checking protein-group uniqueness; and the name/type standardizations `make.names(condition)`, `make.unique(nm)` and `colnames(temp_data) <- unique(..., "_")` happen without diagnostic messages (so G2.9 is only partly met).

## 2. IO-STD-OUTPUT: returned/written results documented and tested, suffixes auto-generated

`make_se_customized()` builds the `SummarizedExperiment` container, asserting the selected intensity columns are numeric and populating `assays$intensity`, `colData`, `rowData` and `metadata`. `run_proteomics_pipeline()` returns a named list (`se_raw`, `se_filt`, `removed`, `se_imp`, `effects`). When `plots = TRUE`, files are written with auto-generated suffixes. The returned types and structure are documented in the man page and covered by tests that assert class, dimensions, column names, column types and values.

- [`make_se_customized()` — container construction and numeric-column check](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L429-L491)
- [`.pp_write_filtered()` / `.pp_write_before_after()` — auto-generated `.csv` suffixes](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L268)
- [`run_proteomics_pipeline()` — single, consistent return list](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370)
- [Man page: documented return types and structure](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L108-L128)
- [Tests: structure, classes, dimensions, types and values of the returned object](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L56-L70)
- [Tests: effects list keyed by contrast, rowData `<stat>_<contrast>` columns, plot/CSV files written](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-pipeline_plots.R#L28-L72)

## 3. IO-PRV-SOURCE: source software, version and input files are not recorded

The imported `SummarizedExperiment` carries `metadata = list(log2transform, exp, lfq_type, exp_type, level)`, and `make_se_from_files()` adds `metadata$exp_type` and `metadata$level`. The `exp` value is the literal string `"DIA"`, which denotes the data-acquisition mode, not the producing software (DIA-NN) or its version. Neither the input file paths (`path_pgmatrix`, `path_annotation`) nor the source-software name/version are stored in the object, and no documentation describes such a provenance record.

- [`make_se_customized()` — metadata list built at import](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L479-L484)
- [`make_se_from_files()` — sets `exp = "DIA"`, adds `exp_type`/`level` metadata](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L539-L559)
- [Vignette: describes the input as produced by DIA-NN (`pg_matrix`), with no provenance record](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L105-L110)

# Defects noticed

- `DESCRIPTION` states the package "enables batch processing of multiple DIA-NN output files", but the importer reads a single quantitative matrix file (`path_pgmatrix`) and no multi-file reader exists in the code. See [DESCRIPTION L14-L16](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L14-L16).
- The docstring and generated man page say the annotation's "Additional columns are required (`batch`, `replicate`, `block`)", but `.pp_validate_inputs()` requires only `file`, `sample`, `sample_name`, `condition`, and `readExpDesign()` creates a `replicate` placeholder when absent (and the blocking variable is `donor_id`, not `block`). See [R/Step6_Wrapper_Workflow.R L19-L26](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L19-L26) and [.pp_validate_inputs() L188-L198](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L188-L198).

# Not run

- Nothing of the tool was installed or executed; tests were read, not run. The actual parsing of the shipped DIA-NN `pg_matrix` and the mzTab fixture was assessed by reading the code, the test assertions and the file headers, not by running the functions.
- The binary extdata outputs (`HaCaT_Imputation_step.xlsx`, the `.pdf`/`.png` figures) were not inspected; they are not IO entry points.
- The mzTab parser notes no confirmed example of a real DIA-NN-produced `.pg_matrix.mzTab` file, so the parser was judged against the HUPO-PSI specification only.
