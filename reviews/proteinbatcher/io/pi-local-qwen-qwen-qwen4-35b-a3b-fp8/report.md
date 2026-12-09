---
title: "proteinbatcher — IO: AI-assisted part review"
author: "qpda-review harness operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✓"
      reason: "Input files, types, ranges, required annotation columns and sample-identifier uniqueness are checked with diagnostic stop messages. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✓"
      reason: "The return structure (named list of SummarizedExperiment objects) is documented in the man page and asserted in end-to-end tests. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Source software, its version and the input file paths are not recorded with the imported data anywhere in metadata or written outputs. See 3."
  features:
    - label: reads DIA-NN output
      status: found
      implementation: "run_proteomics_pipeline() (via .pp_import_se() -> make_se_from_files() -> readQuantTable(), DIA branch)"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L303"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L105-L107"
    - label: reads MaxQuant output
      status: not found
    - label: reads FragPipe output
      status: not found
    - label: reads Spectronaut output
      status: not found
    - label: reads AlphaDIA output
      status: not found
    - label: reads a generic long or wide table
      status: unclear
      implementation: "readQuantTable() (internal), long-to-wide reshape of DIA-NN report tables via melt/dcast"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L303"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L105-L107"
      note: "readQuantTable() handles both a wide pg_matrix layout and a long per-file DIA-NN report (melt/dcast), but it requires the DIA-NN-specific columns Protein.Group/Protein.Names/Genes, is internal (@noRd), and no documentation describes a generic long or wide import; the row only partly matches."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: found
      implementation: "run_proteomics_pipeline() returns se_raw/se_filt/se_imp; SummarizedExperiment built by make_se_customized()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L479-L491"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L108-L127"
  new_features:
    - label: "reads mzTab protein sections"
      implementation: "readQuantTable() dispatches to .pp_read_mztab_pg_matrix() for mzTab input (type = \"DIA\")"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L112-L170"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L87-L111"
  defects:
    - summary: "test-readQuantTable.R is named after the main DIA reader but asserts only that 2 * 2 == 4; the DIA pg_matrix reader has no test under that file."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-readQuantTable.R#L1-L3"
    - summary: "The man page states the annotation file requires additional columns (batch, replicate, block), contradicting .pp_validate_inputs(), which requires only file/sample/sample_name/condition, and the unit test asserting only those four are needed."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L146-L155"
    - summary: "readQuantTable() defaults to type = \"TMT\", yet every non-DIA branch stops with \"This current type is not supported.\", so the default value of the internal reader can never succeed."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L273-L304"
  not_run:
    - "Tests were read, not executed (skill policy: the tool's code is never run); actual parse behaviour of the shipped pg_matrix example against DIA-NN exports was not executed."
    - "Behaviour of the mzTab reader against a real DIA-NN-produced .pg_matrix.mzTab export could not be checked; the tool's own docstring states no confirmed example was available at implementation time."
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

qpda-review, from local plugin (skill directory `qpda-partlist-review/skills/qpda-review`); repository URL and commit not supplied.

# Method

- Components cloned: ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35 (verified with `git -C src/ProteinBatcher rev-parse HEAD`).
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD` — exit 0, printed `ffbf19397bf870f036fd6920889c236a320c6e35`
  - `find`, `ls`, `grep -rn`, `nl -ba`, `wc` over the cloned tree — all exit 0 (read-only inspection)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher's IO part is a single documented entry point, `run_proteomics_pipeline()`, that imports DIA-NN `pg_matrix` tables (wide TSV or mzTab protein sections) plus a sample-annotation TSV/SDRF into a `SummarizedExperiment`, and returns/exports filter, imputation and results objects as SummarizedExperiment containers. Input checking is thorough with diagnostic messages and sample-identifier uniqueness is enforced, and the output structure is documented and tested. What is missing is provenance: neither the source quantification software, its version, nor the input file paths are recorded with the imported data.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✓ | File existence, ranges, types, required columns and sample-name uniqueness checked with diagnostic messages. See 1. |
| IO-STD-OUTPUT | ✓ | Return structure documented in the man page `@return` and asserted in end-to-end tests. See 2. |
| IO-PRV-SOURCE | ✗ | Source software, version and input files are not recorded with the imported data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [run_proteomics_pipeline() → readQuantTable() DIA branch](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L303), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L105-L107) |
| reads MaxQuant output | not found | |
| reads FragPipe output | not found | |
| reads Spectronaut output | not found | |
| reads AlphaDIA output | not found | |
| reads a generic long or wide table | unclear | readQuantTable() reshapes long DIA-NN reports and accepts wide pg_matrix ([code](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L288-L303)), but requires DIA-NN-specific columns, is internal, and no documentation claims a generic import |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [make_se_customized() builds the SummarizedExperiment](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L479-L491), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L108-L127) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads mzTab protein sections | [readQuantTable() dispatch → .pp_read_mztab_pg_matrix()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L112-L170) |

# Details

## 1. IO-STD-INPUT: input checks and identifier uniqueness

The documented entry point `run_proteomics_pipeline()` first calls `.pp_validate_inputs()`, which checks that both input paths exist, that `percent_missing` is numeric and in (0, 100], that the output directory exists, that `experiment` is a non-empty string, that the annotation header is readable (with tab/comma/semicolon fallbacks), that the annotation has no duplicate column names, and that the required columns (`file`, `sample`, `sample_name`, `condition`, or the SDRF equivalents) are present — each with a specific `stop()` message. `readExpDesign()` then checks the presence of `file`, `sample_name` and `sample` columns and explicitly errors on duplicated `sample_name` or `sample` values, i.e. sample identifiers are checked for uniqueness with diagnostic messages. `make_se_customized()` checks that `name`/`ID` and `label`/`condition` columns exist and that the intensity columns are numeric; `make_unique()` checks that the gene-name and identifier columns exist and reports NAs in both. Feature identifiers: gene names are made unique via `make.unique()`, and `Protein.Group` values are used as SummarizedExperiment row names, which enforces uniqueness (duplicate identifiers error out through the row-name assignment rather than through a tool-specific message). The mzTab reader stops with specific messages when the protein section, `accession` column or per-assay abundance columns are missing. Tests demonstrate the missing-column error (`.pp_validate_inputs still rejects annotation missing a required column`) and the mzTab error paths. This meets the cited codes G2.0/G2.1 (length and type assertions on the tunable inputs), G2.9 (renaming of annotation columns is at least detectable; duplicate quant-table column names are silently de-duplicated in `readQuantTable()`, a minor gap noted under Defects-adjacent behaviour but not a criterion failure) and EA2.1 (sample-identifier uniqueness affirmed as pre-processing).

- [.pp_validate_inputs()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L128-L223)
- [readExpDesign() with duplicate sample checks](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L346-L395)
- [make_unique() and make_se_customized() checks](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L399-L476)
- [mzTab reader error paths](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/MzTab_reader.R#L112-L149)
- [test-optional_columns.R: missing-column rejection](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-optional_columns.R#L27-L39)
- [test-readQuantTable-mzTab.R: error tests](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-readQuantTable-mzTab.R#L73-L86)

## 2. IO-STD-OUTPUT: documented and tested output structure

The `@return` section of `run_proteomics_pipeline()` (rendered in `man/run_proteomics_pipeline.Rd`) documents the returned named list exactly: `se_raw`, `se_filt`, `removed` (data.frame), `se_imp` and `effects` (list of three SummarizedExperiment objects per contrast with `<stat>_<contrast>` rowData naming). The end-to-end test `test-run_proteomics_pipeline.R` asserts the list structure, the presence of the four documented names, the S4 class of all three SummarizedExperiment objects, that filtering does not increase row count, that `removed` is a data.frame, that the imputed assay is numeric with no NAs, and that the imputation metadata and `imputed` rowData column exist — covering EA6.0a (classes/types), EA6.0b (dimensions) and value-level checks. The return types are consistent with the inputs (numeric intensity assay in, numeric assay out; EA4.0). Written outputs (`<experiment>_filtered_out_proteins.csv`, `<experiment>_Imputation_before.csv`, `<experiment>_Imputation_after.csv`) are constructed by the tool itself with fixed `.csv` suffixes, so G4.0's suffix concern is met by construction; the tool never accepts a user-supplied output file path. The vignette also documents the returned structure and its access pattern.

- [run_proteomics_pipeline() roxygen @return](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L189-L206)
- [man/run_proteomics_pipeline.Rd \value section](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L108-L127)
- [test-run_proteomics_pipeline.R structure assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L56-L81)
- [.pp_write_filtered() / .pp_write_before_after()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L244-L269)

## 3. IO-PRV-SOURCE: source software, version and input files not recorded

The criterion asks that the source software, its version and the input files be recorded with the imported data. The SummarizedExperiment built by `make_se_customized()` carries only `log2transform`, `exp`, `lfq_type`, `exp_type` and `level` in its metadata, plus `imputation_map` and the `imputed` flag added later by `impute_se()`; `make_se_from_files()` adds nothing about provenance. The input file paths (`path_pgmatrix`, `path_annotation`) are passed through the wrapper and discarded after import — they appear in no metadata slot and in none of the written CSV outputs (which contain only gene column plus intensities, or the removed-feature table). A repository-wide search for `sessionInfo`/`packageVersion`/recorded version strings found nothing that ties the imported data to the quantification software (DIA-NN, per the documentation) or to any version. No documentation claims this recording. The criterion is therefore not met: from a returned or written object alone, one cannot trace which file from which software version produced it.

- [make_se_customized() metadata contents](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L479-L491)
- [make_se_from_files(): no provenance recorded](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L495-L561)
- [run_proteomics_pipeline() return value: no provenance slot](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L370)

# Defects noticed

- `tests/testthat/test-readQuantTable.R` is named after the main DIA reader but contains only a placeholder asserting `2 * 2 == 4`, so the DIA `pg_matrix` parsing branch has no test under that file: [test-readQuantTable.R#L1-L3](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-readQuantTable.R#L1-L3).
- The man page's "Input files" section says the annotation file's additional columns "are required (`batch`, `replicate`, `block`)" ([man/run_proteomics_pipeline.Rd#L146-L155](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/run_proteomics_pipeline.Rd#L146-L155)), contradicting `.pp_validate_inputs()`, which requires only `file`, `sample`, `sample_name`, `condition` ([Wrapper_Imputation_helpers.R#L188-L198](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L188-L198)) and the test asserting that a four-column annotation is accepted ([test-optional_columns.R#L8-L25](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-optional_columns.R#L8-L25)); the vignette likewise lists `replicate`, `batch` and `donor_id` among the required columns ([Vignette.Rmd#L144-L163](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L163)).
- `readQuantTable()` defaults to `type = "TMT"`, yet its only successful branch is `type == "DIA"`; every other value hits `stop("This current type is not supported.")`, and `make_se_from_files()` likewise only handles `"DIA"` ([Wrapper_Imputation_helpers.R#L273-L304](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L273-L304)).

# Not run

- Tests were read, not executed (skill policy: the tool's code is never run); actual parse behaviour on the shipped `pg_matrix` example and on the mzTab fixture was not executed.
- Behaviour of the mzTab reader against a real DIA-NN-produced `.pg_matrix.mzTab` export could not be checked; the reader's own docstring states no confirmed example was available at implementation time.
- Whether the long-format branch of `readQuantTable()` (melt/dcast) matches the exact column layout of real DIA-NN `report.pg_matrix.tsv` exports was not verified against an external file; only the shipped wide example and the code were inspected.