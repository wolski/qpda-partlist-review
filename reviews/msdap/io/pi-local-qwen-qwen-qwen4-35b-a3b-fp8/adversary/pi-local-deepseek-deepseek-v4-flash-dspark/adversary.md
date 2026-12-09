---
title: "msdap — IO: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "confirmed"
      reason: "The cited length/type/existence checks and identifier-uniqueness enforcement are present in the opened source at the pinned commit. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "Exporters are roxygen-documented but importers have no @return, and no active test asserts imported/written result structure; the test suite entry point and the only import-assertion file are commented out. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "Input paths are logged and reach the QC report, but the upstream software version is never captured and nothing is stored on the imported data object. See 3."
  feature_checks:
    - label: reads DIA-NN output
      outcome: "confirmed"
      reason: "import_dataset_diann() reads report.tsv/.parquet (arrow) and the user guide names it. See 4."
    - label: reads MaxQuant output
      outcome: "confirmed"
      reason: "import_dataset_maxquant_evidencetxt() plus import_maxquant_peptides(), import_maxquant_proteingroups() and update_protein_mapping_from_maxquant() exist; user guide names the entry point. See 5."
    - label: reads FragPipe output
      outcome: "confirmed"
      reason: "import_dataset_fragpipe_ionquant() plus the __legacy and psm_file variants exist; user guide documents them. See 6."
    - label: reads Spectronaut output
      outcome: "confirmed"
      reason: "import_dataset_spectronaut() reads report.xls/.parquet; user guide names it. See 7."
    - label: reads a generic long or wide table
      outcome: "confirmed"
      reason: "import_dataset_in_long_format() reads a generic long-format table with column mapping; note there is no generic wide-format importer (wide input is handled only by format-specific readers such as import_maxquant_peptides and import_expressionset). See 8."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      outcome: "confirmed"
      reason: "dea(output_dir_for_eset=...) writes peptide- and protein-level Bioconductor ExpressionSet .RData files, enabled by analysis_quickstart() via dump_all_data. See 9."
    - label: reads Skyline output
      outcome: "confirmed"
      reason: "import_dataset_skyline() exists and the user guide names it; not covered by an existing row. See 10."
    - label: reads OpenSWATH output
      outcome: "confirmed"
      reason: "import_dataset_openswath() exists and the user guide names it; not covered by an existing row. See 11."
    - label: reads MetaMorpheus output
      outcome: "confirmed"
      reason: "import_dataset_metamorpheus() exists and the user guide names it; not covered by an existing row. See 12."
    - label: reads Proteome Discoverer output
      outcome: "confirmed"
      reason: "import_dataset_proteomediscoverer_txt() exists and the user guide names it; not covered by an existing row. See 13."
    - label: reads PEAKS output
      outcome: "confirmed"
      reason: "import_dataset_peaks() exists and the user guide names it; not covered by an existing row. See 14."
    - label: reads OpenMS mzTab output
      outcome: "confirmed"
      reason: "import_dataset_openms_mztab() exists and the user guide names it; not covered by an existing row. See 15."
    - label: reads Encyclopedia output
      outcome: "confirmed"
      reason: "import_dataset_encyclopedia() exists and the user guide names it; not covered by an existing row. See 16."
    - label: reads Bruker proteoscape output
      outcome: "confirmed"
      reason: "import_dataset_proteoscape() reads peptide/protein parquet and the man page documents it; not covered by an existing row. See 17."
  not_run:
    - "None. The clone was fetched at 8af39053b3b0df82601ee63d75eda275b7cedf6a and every verdict and feature evidence link was opened in the local clone; no execution of the tool was needed or performed."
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

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (`git rev-parse HEAD` returned 8af39053b3b0df82601ee63d75eda275b7cedf6a)
- Session read: the review session (`input/session.jsonl`) shows the reviewer read the qpda-review SKILL, the report template and the partlist/standards references, then cloned the repo and inspected source, documentation and test files with `ls`, `nl -ba`, `grep`, `rg`, `sed`, `wc`. No R code was executed; the only install was `pip3 install --user pyyaml` for the YAML self-check, which is not a dependency of the reviewed tool.
- Prompt check: passed (quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt")

# Headline

All three verdicts (IO-STD-INPUT ✓, IO-STD-OUTPUT ✗, IO-PRV-SOURCE ✗) are confirmed against the pinned commit: the importers do validate inputs and enforce identifier uniqueness, output structure is only partly documented and not tested for the IO entry points, and the upstream software version is never recorded with the imported data. Every "found" feature and every proposed new feature was verified to exist at the pinned commit and to do what its label says; no false claims were found. One nuance: the "reads a generic long or wide table" row is implemented only for long format (no generic wide-format importer exists).

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✓ | confirmed | Length/type/existence checks with diagnostic `append_log` errors and uniqueness checks for peptide×sample, protein_id and sample_id are present in the opened code. |
| IO-STD-OUTPUT | ✗ | confirmed | Exporters are documented but importers have no `@return`; the testthat runner and the only import-assertion test file are commented out, and the active tests assert DEA/normalisation statistics, not IO result structure. |
| IO-PRV-SOURCE | ✗ | confirmed | Input paths are logged and rendered in the QC report, but the upstream software version is never captured and nothing provenance-related is stored on the imported data object. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | `import_dataset_diann()` exists, reads report.tsv/.parquet, user guide names it. |
| reads MaxQuant output | confirmed | `import_dataset_maxquant_evidencetxt()` plus the listed helpers exist; user guide names it. |
| reads FragPipe output | confirmed | `import_dataset_fragpipe_ionquant()` plus `__legacy` and `psm_file` exist; user guide documents them. |
| reads Spectronaut output | confirmed | `import_dataset_spectronaut()` exists, reads report.xls/.parquet; user guide names it. |
| reads a generic long or wide table | confirmed | `import_dataset_in_long_format()` reads a generic long-format table; no generic wide importer exists (wide handled only by format-specific readers). |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | `dea(output_dir_for_eset=...)` writes peptide/protein ExpressionSet .RData; `analysis_quickstart()` activates it via `dump_all_data`. |
| reads Skyline output | confirmed | `import_dataset_skyline()` exists, user guide names it, not covered by an existing row. |
| reads OpenSWATH output | confirmed | `import_dataset_openswath()` exists, user guide names it, not covered by an existing row. |
| reads MetaMorpheus output | confirmed | `import_dataset_metamorpheus()` exists, user guide names it, not covered by an existing row. |
| reads Proteome Discoverer output | confirmed | `import_dataset_proteomediscoverer_txt()` exists, user guide names it, not covered by an existing row. |
| reads PEAKS output | confirmed | `import_dataset_peaks()` exists, user guide names it, not covered by an existing row. |
| reads OpenMS mzTab output | confirmed | `import_dataset_openms_mztab()` exists, user guide names it, not covered by an existing row. |
| reads Encyclopedia output | confirmed | `import_dataset_encyclopedia()` exists, user guide names it, not covered by an existing row. |
| reads Bruker proteoscape output | confirmed | `import_dataset_proteoscape()` reads peptide/protein parquet, man page documents it, not covered by an existing row. |

# Details

## 1. IO-STD-INPUT: input checks, diagnostics and identifier uniqueness

The verdict is supported. `import_dataset_in_long_format()` asserts that exactly one of `filename`/`x` is supplied, that `filename` is a character string of length ≥ 3, that `x` is data.frame-like, that the attribute lists are lists with no overlap, and that the minimal attribute set is present, each erroring via `append_log(..., type = "error")` ([R/parse_longformat_generic.R L431-L464](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L431-L464)). `import_dataset_fragpipe_ionquant()` validates `path`, `acquisition_mode` in {"dda","dia"}, `confidence_threshold` in [0,1] and `collapse_peptide_by` ([R/parse_fragpipe.R L31-L46](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L31-L46)), backed by `check_parameter_is_numeric`/`check_parameter_is_string` ([R/util_generic.R L294, L342](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_generic.R#L294-L342)); `import_dataset_maxquant_evidencetxt()` checks `collapse_peptide_by`, the directory and the evidence file ([R/parse_maxquant.R L12-L22](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L12-L22)). Uniqueness is enforced for peptide×sample pairs (with a spectral-library rescue path and warning, [R/parse_longformat_generic.R L594-L602](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L594-L602)), for `protein_id` ([R/dataset.R L184-L187](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dataset.R#L184-L187)) and for `sample_id` ([R/sample_metadata.R L362-L366](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L362-L366)); lossy conversions are announced (decimal separator warning, [R/parse_longformat_generic.R L490-L493](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L490-L493); all-numeric sample_id warning, [R/sample_metadata.R L368-L372](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L368-L372)). The reviewer opened all of these ranges; the `util_generic.R` citation was located by grep but its body not fully read, though its behaviour is corroborated by the opened FragPipe parameter checks. Verdict confirmed.

## 2. IO-STD-OUTPUT: documented and tested output types and structure

The verdict is supported. The exporters' roxygen describes what is written ([R/export_data_tables.R L74-L128](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L74-L128), plus the in-file "legend" worksheet, [L39-L63](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L39-L63)) and the plugin-author dataset object is described in [doc/custom_norm_dea.md L159-L190](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_norm_dea.md#L159-L190), but the importer entry points carry no `@return` (a repo-wide grep for `@return` in the parse files returns nothing), and file names/suffixes are hard-coded ([R/export_data_tables.R L12, L109, L153](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L109-L153)). The testthat runner is fully commented out ([tests/testthat.R L1-L20](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat.R#L1-L20)), and the only file with import-error assertions is also fully commented ([tests/testthat/test_fragpipe_parser.R L108-L119](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_fragpipe_parser.R#L108-L119)). The active tests ([test_pipeline-vs-msqrob.R L114-L117](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L114-L117), test_pipeline-vs-msempire.R, test_dea_reproducibility.R) assert DEA/normalisation statistics against external references and reproducibility, not the classes, dimensions, column names or column types of the IO import/export results that EA6.0 asks to be tested. The report's statement that the test suite entry point is commented out slightly overstates matters (a `devtools::test()` could still source the individual test files), but the substantive claim that no active test covers IO result structure holds because the only IO-structure test file is itself commented. Verdict confirmed.

## 3. IO-PRV-SOURCE: source software, version and input files recorded with the imported data

The verdict is supported. The input file path is logged in the run log ([R/parse_longformat_generic.R L442-L443](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L442-L443)) and in the DIA-NN/Spectronaut parquet branches ([L206](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L206), [L273](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L273)), and the QC PDF renders the log ([inst/rmd/report.Rmd L617-L630](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L617-L630)) alongside the MS-DAP version ([L3](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L3)) and full session/package info ([L698-L712](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/inst/rmd/report.Rmd#L698-L712)). But the log is a global reset by each importer ([R/parse_longformat_generic.R L198](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L198), [R/parse_maxquant.R L9](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L9), [R/parse_fragpipe.R L29](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L29)), is not stored on the data object, and `analysis_quickstart()` saves only the dataset list ([R/quickstart.R L268-L269](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L268-L269)); the importers return `list(peptides, proteins, plots)` with no provenance fields ([R/parse_longformat_generic.R L700-L704](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L700-L704)). A repo-wide search confirms no code captures an upstream MaxQuant/DIA-NN/FragPipe/Spectronaut version with the imported data (the only `mqpar.xml` mention is in an error message); the user guide merely advises users to back up `parameters.txt`/`mqpar.xml` themselves ([doc/userguide.md L331-L334](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L331-L334)). Verdict confirmed.

## 4. reads DIA-NN output

`import_dataset_diann()` at [R/parse_longformat_generic.R L197-L240](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L197-L240) reads a DIA-NN `report.tsv` or, when the filename ends in `.parquet`, the `report.parquet` via `arrow::read_parquet`; it maps DIA-NN columns and delegates to the generic importer. The user guide names `msdap::import_dataset_diann()` ([doc/userguide.md L469-L473](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L469-L473)). Confirmed.

## 5. reads MaxQuant output

`import_dataset_maxquant_evidencetxt()` at [R/parse_maxquant.R L8-L153](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_maxquant.R#L8-L153) reads the MaxQuant `txt` folder, and the report's additional helpers exist: `import_maxquant_proteingroups()` (L162), `import_maxquant_peptides()` (L255) and `update_protein_mapping_from_maxquant()` ([R/parse_longformat_generic.R L358](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L358)). The user guide names the entry point ([doc/userguide.md L324-L338](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L324-L338)). Confirmed.

## 6. reads FragPipe output

`import_dataset_fragpipe_ionquant()` at [R/parse_fragpipe.R L28-L98](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L28-L98) merges FragPipe output files; `import_dataset_fragpipe_ionquant__legacy()` ([R/parse_fragpipe_legacy.R L19](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe_legacy.R#L19)) and `import_dataset_fragpipe_psm_file()` ([R/parse_fragpipe.R L205](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_fragpipe.R#L205)) exist. The user guide documents all three ([doc/userguide.md L389-L407](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L389-L407)). Confirmed.

## 7. reads Spectronaut output

`import_dataset_spectronaut()` at [R/parse_longformat_generic.R L260-L346](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L260-L346) reads a Spectronaut report (`.xls` or `.parquet` via arrow) and maps its columns. The user guide names `msdap::import_dataset_spectronaut()` ([doc/userguide.md L532-L535](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L532-L535)). Confirmed.

## 8. reads a generic long or wide table

`import_dataset_in_long_format()` at [R/parse_longformat_generic.R L427-L705](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L427-L705) accepts either a filename or an in-memory data.frame/tibble/data.table and maps arbitrary columns through `attributes_required`/`attributes_optional`, and its `.Rd` describes it as "A generic function for importing data in long-format" ([man/import_dataset_in_long_format.Rd L1-L44](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_in_long_format.Rd#L1-L44)). This confirms the "long" branch of the label. The caveat: there is no generic wide-format importer in the codebase; wide inputs are handled only by format-specific readers (`import_maxquant_peptides` for MaxQuant peptides.txt, `import_expressionset` for a Bioconductor ExpressionSet). Because the label uses "or" and the generic long-format path is implemented, the feature is confirmed, with the wide-format gap noted.

## 9. writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)

`dea()` saves peptide- and protein-level `ExpressionSet` objects to `.RData` when `output_dir_for_eset` is set ([R/dea.R L234-L238](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L234-L238)), documented at [man/dea.Rd L27](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea.Rd#L27). `analysis_quickstart()` passes `output_dir_for_eset = ifelse(dump_all_data, output_dir, "")` ([R/quickstart.R L252](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/quickstart.R#L252)), confirming the "activated via dump_all_data" claim. ExpressionSet is a Bioconductor analysis-ready container, so the label's "e.g." examples are satisfied. Confirmed.

## 10-17. New-format importers

Each proposed new feature was verified: `import_dataset_skyline()` ([R/parse_longformat_generic.R L151-L183](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L151-L183), user guide [L356-L370](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L356-L370)); `import_dataset_openswath()` ([R/parse_longformat_generic.R L116-L136](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L116-L136), user guide [L475-L479](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L475-L479)); `import_dataset_metamorpheus()` ([R/parse_metamorpheus.R L9-L57](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_metamorpheus.R#L9-L57), user guide [L340-L355](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L340-L355)); `import_dataset_proteomediscoverer_txt()` ([R/parse_proteomediscoverer_txt.R L35-L270](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_proteomediscoverer_txt.R#L35-L270), user guide [L577](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L577)); `import_dataset_peaks()` ([R/parse_peaks.R L8-L96](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_peaks.R#L8-L96), user guide [L600](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L600)); `import_dataset_openms_mztab()` ([R/parse_openms.R L22-L250](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_openms.R#L22-L250), user guide [L644](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L644)); `import_dataset_encyclopedia()` ([R/parse_encyclopedia.R L16-L177](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_encyclopedia.R#L16-L177), user guide [L496](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L496)); and `import_dataset_proteoscape()` ([R/parse_longformat_generic.R L18-L103](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/parse_longformat_generic.R#L18-L103), man [L33-L38](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/import_dataset_proteoscape.Rd#L33-L38)). Each evidence range matches the function's actual boundaries and each documentation link names the corresponding import function. Each label is neutral, and none is covered by an existing IO row. Confirmed.

# Not run

- None. The clone was fetched at 8af39053b3b0df82601ee63d75eda275b7cedf6a and every verdict and feature evidence link was opened in the local clone; no execution of the tool was needed or performed.
