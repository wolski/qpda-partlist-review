---
title: "proteobridge — io: adversary review"
author: "QPDA operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "confirmed"
      reason: "Type/length checks, diagnostics and uniqueness checks all exist at the pinned commit on the documented path, each cited range shows the claimed code. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "confirmed"
      reason: "Writer types/structure are documented and tested; the CLI appends and refuses doubled suffixes, as cited. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "Input files, parameter files and software name/version are recorded in root provenance and asserted to survive every format. See 3."
  feature_checks:
    - label: reads DIA-NN output
      outcome: "confirmed"
      reason: "diann v1_8 rules and docs row 15-17 exist at the pinned commit. See 4."
    - label: reads MaxQuant output
      outcome: "confirmed"
      reason: "maxquant_wide rule (MaxQuant, mqpar.xml required) and docs row 20 exist. See 4."
    - label: reads FragPipe output
      outcome: "confirmed"
      reason: "fragpipe rule and docs row 18 (fragpipe.workflow parameter parser) exist. See 4."
    - label: reads Spectronaut output
      outcome: "confirmed"
      reason: "spectronaut rule and docs rows 28-30 exist. See 4."
    - label: reads AlphaDIA output
      outcome: "confirmed"
      reason: "alphadia/v2 rule and docs rows 11-13 exist. See 4."
    - label: reads a generic long or wide table
      outcome: "confirmed"
      reason: "ParseRuleCompiler.from_rule and the rule-based documentation exist and describe explicit rule documents. See 4."
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      outcome: "confirmed"
      reason: "write_parsed_levels and AnnDataWriter exist; docs rows 100-110 document h5ad/h5mu/parquet/duckdb outputs. See 4."
    - label: reads AlphaPept output
      outcome: "confirmed"
      reason: "alphapept rule at L4-L6 and docs row 14 exist; label neutral and not covered by an existing row. See 5."
    - label: reads i2MassChroQ output
      outcome: "confirmed"
      reason: "i2masschroq rule at L4-L6 and docs row 19 exist; not covered by an existing row. See 5."
    - label: reads MetaMorpheus output
      outcome: "confirmed"
      reason: "metamorpheus rule and docs row 21 (TOML settings plus version-text file) exist; not covered by an existing row. See 5."
    - label: reads MSAngel output
      outcome: "confirmed"
      reason: "msangel rule and docs row 22 (XLSX workbook, workflow JSON) exist; not covered by an existing row. See 5."
    - label: reads PEAKS output
      outcome: "confirmed"
      reason: "peaks rule and docs row 23 exist; not covered by an existing row. See 5."
    - label: reads ProlineStudio output
      outcome: "confirmed"
      reason: "prolinestudio rule and docs row 25 exist; not covered by an existing row. See 5."
    - label: reads quantms output
      outcome: "confirmed"
      reason: "quantms rule and docs row 26 (versions YAML plus params JSON) exist; not covered by an existing row. See 5."
    - label: reads Sage output
      outcome: "confirmed"
      reason: "sage rule and docs row 27 exist; not covered by an existing row. See 5."
    - label: reads WOMBAT-P output
      outcome: "confirmed"
      reason: "wombat rule and docs row 31 exist; not covered by an existing row. See 5."
    - label: reads mzTab output
      outcome: "confirmed"
      reason: "joins/mztab.py reader exists and is registered as prepare how=mztab; documented at rule-based.md L32. Nearest existing row is the generic long/wide row, but mzTab is a dedicated standard-format reader, not a user-supplied table. See 5."
  not_run:
    - "Tests were not executed (the skill forbids running the tool's code); test evidence was verified by reading the test source at the pinned commit, which shows the claimed assertions."
    - "Only the cited evidence ranges were opened per file; the full bodies of the writers (parquet_writer, duckdb, h5mu paths beyond anndata_writer) and of every vendor rule beyond the cited header lines were not audited line by line."
    - "No conversion of a real vendor file was exercised, so the runtime behaviour behind the source-traced checks was not observed."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: io
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc (each `git rev-parse HEAD` matched the pinned SHA).
- Session read: the session shows the reviewer cloned the three components, then read (never executed) apb2's README, docs (result_io.md, conversion.md, supported_software.md, metadata_specification.md, quickstart.md, api.md, rule-based.md), source (cli/app.py, cli/conversion.py, api.py, parserV2/compile.py, parse_quant/{parser,delimited_input,value_parsing,source_resolution,operations,conversion_record}.py, parse_quant/io/{validation,formats,anndata_writer}.py, search_parameters/model.py, vendor rule JSON files, joins/mztab.py) and tests (test_parser.py, test_observation_groups.py, test_formats.py, test_writers.py, test_input_files.py, test_conversion.py, test_cli.py, test_physical_input.py), plus the apb-fasta and apb-catalog READMEs and API greps. Every evidence link cited in the report was opened in the session, either by a full read or by an `nl -ba`/`sed -n`/`head` range covering the cited lines. No tool code was installed or run; the only non-read commands were git clones, `find`/`ls`/`wc`/`grep`/`rg`/`nl`/`head`/`sed` inspection, `date`, `env | grep PI_`, `pi --version`, and YAML validation of the reviewer's own report.md. No instructions addressed to reviewers or AI agents were found in the repositories.
- Prompt check: passed — "the session's first user message equals the rendered prompt" (input/prompt_check.txt).

# Headline

All three verdicts are confirmed and all 17 feature claims (7 found, 10 new) are confirmed; no false claims and no duplicates were found. Every cited evidence link exists at the pinned commit and shows the claimed code, documentation or test, and the session shows the reviewer opened all of them without ever installing or executing the tool.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✓ | confirmed | Type/length checks with diagnostics and uniqueness checks exist on the documented path; all cited ranges show the claimed code. See 1. |
| IO-STD-OUTPUT | ✓ | confirmed | Writer types/structure documented and tested; CLI appends the output suffix and refuses a doubled one. See 2. |
| IO-PRV-SOURCE | ✓ | confirmed | Input files, parameter files and software name/version recorded in root provenance and asserted to survive every format. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | confirmed | Rule and documentation rows exist at the pinned commit. See 4. |
| reads MaxQuant output | confirmed | Rule and documentation row exist. See 4. |
| reads FragPipe output | confirmed | Rule and documentation row exist. See 4. |
| reads Spectronaut output | confirmed | Rule and documentation rows exist. See 4. |
| reads AlphaDIA output | confirmed | Rule and documentation rows exist. See 4. |
| reads a generic long or wide table | confirmed | `from_rule` and the rule-based documentation exist. See 4. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | `write_parsed_levels`/`AnnDataWriter` exist; docs describe the container formats. See 4. |
| reads AlphaPept output | confirmed | Rule and docs row exist; no existing row covers it. See 5. |
| reads i2MassChroQ output | confirmed | Rule and docs row exist; no existing row covers it. See 5. |
| reads MetaMorpheus output | confirmed | Rule and docs row exist; no existing row covers it. See 5. |
| reads MSAngel output | confirmed | Rule and docs row exist; no existing row covers it. See 5. |
| reads PEAKS output | confirmed | Rule and docs row exist; no existing row covers it. See 5. |
| reads ProlineStudio output | confirmed | Rule and docs row exist; no existing row covers it. See 5. |
| reads quantms output | confirmed | Rule and docs row exist; no existing row covers it. See 5. |
| reads Sage output | confirmed | Rule and docs row exist; no existing row covers it. See 5. |
| reads WOMBAT-P output | confirmed | Rule and docs row exist; no existing row covers it. See 5. |
| reads mzTab output | confirmed | Dedicated mzTab reader registered as `prepare how=mztab`, documented; distinct from the user-supplied generic-table row. See 5. |

# Details

## 1. IO-STD-INPUT: input checks, diagnostics and uniqueness

The cited code exists and matches the report's description. `_detected_header` raises `IncompatibleSourceError` on no usable header and `AmbiguousDialectError` on an ambiguous one, both with diagnostic messages (delimited_input.py L94-L103). `NumericTokenDiagnostics.collect` logs a warning naming unreadable numeric tokens that became missing and returns a bounded sample record (value_parsing.py L151-L169). `ParseStrategy._require_injective_keys` raises `CanonicalKeyCollisionError` naming the offending final keys and their raw evidence, and is called from the parse strategy for each axis (parser.py L466-L483, call site L393). `_validate_axis_keys` rejects missing key columns, incomplete keys and duplicate keys with `InvalidResultError` (io/validation.py L163-L176). The cited tests exist: test_parser.py L428-L456 parametrises the canonical collision over every duplicate policy; test_observation_groups.py L85-L88 asserts `ValueError` with "duplicate observation keys". `_validated_levels` (compile.py L447-L456) rejects an empty or duplicated level set, as claimed in the body. The evidence supports ✓ under G2.0, G2.1, G2.9 and EA2.1.

- [delimited_input.py L79-L104](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/delimited_input.py#L79-L104)
- [value_parsing.py L151-L169](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L151-L169)
- [parser.py L466-L483](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L466-L483)
- [io/validation.py L163-L176](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/validation.py#L163-L176)
- [test_parser.py L428-L460](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L428-L460)
- [test_observation_groups.py L85-L88](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_observation_groups.py#L85-L88)

## 2. IO-STD-OUTPUT: documented and tested result structure

The cited code exists. `cli/app.py` is the `apb2 convert` command; L68-L84 selects the output suffix by format, refuses a basename that already carries it with a logged error, and appends the suffix otherwise. `write_parsed_levels` (io/formats.py L122-L163) infers the format from the target suffix and writes the sidecar through `write_result_with_representation`. `AnnDataWriter.to_anndata_for_level` (io/anndata_writer.py L73-L100) builds the AnnData with validated axes, slots and `uns["apb"]`. docs/result_io.md L58-L79 documents the Parquet, DuckDB and h5ad/h5mu format contracts, including the one-level constraint for h5ad. The cited tests exist: test_formats.py L324-L333 asserts exact round-trips for Parquet and DuckDB; L796-L819 asserts that a duplicate obs key and an incomplete var key are rejected before writing, with no artifact left behind. The evidence supports ✓ under EA4.0, EA6.0 and G4.0 (the CLI parsing the output name and appending the suffix is exactly G4.0's requirement).

- [cli/app.py L68-L84](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L68-L84)
- [io/formats.py L122-L163](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L163)
- [anndata_writer.py L73-L100](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/anndata_writer.py#L73-L100)
- [result_io.md L58-L79](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L58-L79)
- [test_formats.py L324-L333](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_formats.py#L324-L333)
- [test_formats.py L796-L819](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_formats.py#L796-L819)

## 3. IO-PRV-SOURCE: provenance of software, version and input files

The cited code exists. parser.py L220-L223 assembles `input_files` from every read table and the parameter files into the root `uns["provenance"]`. `ParameterFile.read` (compile.py L75-L89) records each parameter file with role `parameter_file` and emits `provenance.search_parameters.parameters` via `model_dump`. The `Parameters` model (search_parameters/model.py L115-L126) carries `software_name`, `software_version`, `quantification_software` and `quantification_software_version`. docs/metadata_specification.md L64-L73 and docs/result_io.md L75 document the record fields exactly as the report quotes them. The cited tests exist: test_input_files.py L32-L69 asserts one record per file (gzip table read by two levels recorded once, parquet schema, surviving all four formats); test_conversion.py L122-L160 asserts the parameter file's sha256, the typed parameter record and its survival in every result format. The evidence supports ✓.

- [parser.py L220-L223](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L220-L223)
- [compile.py L75-L93](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L75-L93)
- [search_parameters/model.py L115-L126](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L115-L126)
- [metadata_specification.md L64-L73](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L64-L73)
- [test_input_files.py L32-L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_input_files.py#L32-L69)
- [test_conversion.py L122-L160](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_conversion.py#L122-L160)

## 4. Found vendor and generic reader features, and the container writer

Each cited vendor rule exists at the pinned commit with `software_name` on line 4 as cited: diann/v1_8 ("DIA-NN"), maxquant_wide ("MaxQuant", `parameter_file: "required"`, mqpar.xml per the docs row), fragpipe ("FragPipe"), spectronaut ("Spectronaut"), alphadia/v2 ("AlphaDIA"). Each documentation line range in docs/supported_software.md shows the corresponding table row with the claimed vendor input shape and parameter-parser input (e.g. FragPipe L18 `fragpipe.workflow`, MetaMorpheus L21 TOML plus version-text file, quantms L26 versions YAML plus Nextflow params JSON). The generic route exists: `ParseRuleCompiler.from_rule` (compile.py L263, cited range L309-L341 shows rule loading, parameter parsing and selection) and docs/rule-based.md L55-L184 documents explicit rule documents including long and wide formats. The CLI (`apb2 convert` in cli/app.py) exposes `--params`, `--software`, `--rule-config`, `--format`, matching the implementation strings. The container writer's evidence (anndata_writer.py L73-L100 and supported_software.md L100-L110) shows `write_parsed_levels` writing AnnData/MuData/Parquet/DuckDB artifacts with the documented matrix projections. All seven found features match their part-list rows ("Imports quantification tables produced by X", "through a documented entry point", "writes measurements ... to a container usable for downstream analysis").

- [docs/supported_software.md L1-L31](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L1-L31)
- [compile.py L309-L341](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L309-L341)
- [supported_software.md L100-L110](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L100-L110)

## 5. New vendor-reader features and mzTab

Each new-feature rule file exists with `software_name` on line 4 as cited: alphapept ("AlphaPept"), i2masschroq ("i2MassChroQ"), metamorpheus ("MetaMorpheus"), msangel ("MSAngel"), peaks ("PEAKS"), prolinestudio ("ProlineStudio"), quantms ("quantms"), sage ("Sage"), wombat ("WOMBAT-P"), and each has a matching docs/supported_software.md row at the cited line. The labels are neutral ("reads X output") and consistent with the existing row phrasing. None of the nine software names is covered by an existing part-list row (the existing rows are DIA-NN, MaxQuant, FragPipe, Spectronaut, AlphaDIA, the generic table and the container writer), so none is a duplicate. For mzTab: joins/mztab.py L1-L20 is a module docstring describing the reader, and the hook is really wired up — prepare_source.py registers `"mztab": _Preparation(mztab.identify, mztab.join, ...)` and document.py lists `mztab` among allowed prepare modes; rule-based.md L32 documents `"prepare": {"how": "mztab"}` with an explicit rule document. The nearest existing row is "reads a generic long or wide table", whose scope is a user-supplied table; mzTab is a dedicated reader for a defined standard format with its own section handling and rejection rules, so I do not treat it as a duplicate, though a part-list maintainer may disagree about where that line falls.

- [joins/mztab.py L1-L14](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/mztab.py#L1-L14)
- [prepare_source.py L94](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/prepare_source.py#L94)
- [rule-based.md L32](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L32)

# Not run

- Tests were not executed (the skill forbids running the tool's code); test evidence was verified by reading the test source at the pinned commit, which shows the claimed assertions.
- Only the cited evidence ranges were opened per file; the full bodies of the writers (parquet_writer, duckdb, h5mu paths beyond anndata_writer) and of every vendor rule beyond the cited header lines were not audited line by line.
- No conversion of a real vendor file was exercised, so the runtime behaviour behind the source-traced checks was not observed.