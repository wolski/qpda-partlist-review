---
title: "proteobridge — IO: AI-assisted part review"
author: "unattended qpda run operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: io
  components:
    - name: apb2
      repository: https://github.com/anndata-omics-bridge/apb2
      version: 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
      commit: 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
    - name: apb-fasta
      repository: https://github.com/anndata-omics-bridge/apb-fasta
      version: 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
      commit: 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
    - name: apb-catalog
      repository: https://github.com/anndata-omics-bridge/apb-catalog
      version: 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
      commit: 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✓"
      reason: "Identifier uniqueness is enforced and reported with examples, missing or wrongly typed sources fail with named diagnostics, and unreadable numeric cells are counted and reported. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✓"
      reason: "Result types and structure are documented in the repository (format contracts, metadata specification, JSON schema) and asserted by structure tests across all writers. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✓"
      reason: "Every read file is recorded with role, name, size and SHA-256, and the parameter-file record carries the software name and version; both are tested. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "`apb2 convert` CLI command; `ParseRuleCompiler.detect`/`from_software` Python API, both selecting the packaged DIA-NN rule documents (1.7, 1.8/1.9, 2.x)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v1_8/rules.json#L2-L4"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L15-L17"
    - label: "reads MaxQuant output"
      status: "found"
      implementation: "`apb2 convert` CLI command; `ParseRuleCompiler` Python API, selecting the packaged MaxQuant rule for evidence.txt, modificationSpecificPeptides.txt, peptides.txt and proteinGroups.txt"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/maxquant_wide/rules.json#L2-L4"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L20"
    - label: "reads FragPipe output"
      status: "found"
      implementation: "`apb2 convert` CLI command; `ParseRuleCompiler` Python API, selecting the packaged FragPipe rule (22.x/23.x, wide .tsv)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/fragpipe/rules.json#L2-L4"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L18"
    - label: "reads Spectronaut output"
      status: "found"
      implementation: "`apb2 convert` CLI command; `ParseRuleCompiler` Python API, selecting the packaged Spectronaut rules (15.x, 19.x/20.x, 21.x, long .tsv)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L2-L4"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L28-L30"
    - label: "reads AlphaDIA output"
      status: "found"
      implementation: "`apb2 convert` CLI command; `ParseRuleCompiler` Python API, selecting the packaged AlphaDIA rules (1.10, 1.12, 2.x)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphadia/v1_10/rules.json#L2-L4"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L11-L13"
    - label: "reads a generic long or wide table"
      status: "unclear"
      implementation: "`apb2 convert DATA LEVEL --software pb_custom` selects the packaged ProteoBench Custom rule (wide .txt/.tsv); `--rule-config` accepts a user-authored schema-0.11 rule document for any table shape"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/pb_custom/rules.json#L9-L31"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L49-L55"
      note: "The only parameter-free packaged reader, pb_custom, imports a user-supplied table but only in one fixed wide layout (Sequence, Proteins, Charge, Modified sequence, one column per run); no packaged reader takes an arbitrary long table. --rule-config lets a user author a rule for a long or wide table, which is rule authoring rather than a generic reader, so the row is only partly matched."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "found"
      implementation: "`write_parsed_levels()` (apb2.api) writing `.h5ad`/`.h5mu` AnnData/MuData; `apb2 convert --format hdf5` and `apb2 reformat` reach the same writers"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L163"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L71-L79"
  new_features:
    - label: "writes results to Parquet or DuckDB stores"
      implementation: "`write_parsed_levels()` with a `.parquet` or `.duckdb` target; `apb2 convert --format parquet|duckdb`; `apb2 reformat`"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L45-L92"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L60-L69"
    - label: "sample annotation attachment"
      implementation: "`apb2 annotate SOURCE ANNOTATION TARGET` CLI command; `AnnotationCompiler` Python API"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L157-L194"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L85-L91"
  defects: []
  not_run:
    - "Nothing was installed or executed, per the review rules; all tests were read, not run, so the claims rest on the assertions in the test files rather than on observed passes."
    - "Rule documents were inspected as declarations (software name, version pattern, required columns); the packaged test fixtures were not compared row-by-row against real vendor exports from DIA-NN, MaxQuant, FragPipe, Spectronaut or AlphaDIA."
    - "The hosted documentation site (anndata-omics-bridge.github.io) and the online viewers were not checked; only documentation inside the repositories at the pinned commits counts."
    - "apb-fasta and apb-catalog were mapped only to confirm they consume and re-emit apb2 results through the apb2 read/write API; their own feature sets were not reviewed as part of IO."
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

# Skill

qpda-review, from local plugin at <repository>/skills/qpda-review (commit unknown).

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc.
- Commands run, verbatim, with their exit status (all exit 0):
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD`
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD && git -C src/apb-fasta rev-parse HEAD`
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD && git -C src/apb-catalog rev-parse HEAD`
  - Read-only inspection of the three checkouts with `ls`, `find`, `wc`, `head`, `nl -ba` and `grep -n` over the README files, `docs/`, `src/apb2/src/apb2/**` (notably `cli/app.py`, `cli/conversion.py`, `api.py`, `parserV2/parse_quant/**`, `parserV2/compile.py`, `parserV2/parse_rule_facade.py`, `parserV2/search_parameters/model.py`, the `vendor_parse_rules/documents/**/rules.json` files) and `tests/parserV2/**`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The IO part of proteoBridge is apb2: a rules-driven converter that reads vendor quantification tables (DIA-NN, MaxQuant, FragPipe, Spectronaut, AlphaDIA and more) into one AnnData/MuData/Parquet/DuckDB result with a versioned sidecar, plus a parameter-free route for user-supplied wide custom tables. All three criteria are met: identifier uniqueness and input typing are enforced with diagnostic messages, output types and structure are documented in-repo and asserted by structural tests, and every read file plus the parameter-file software record is persisted with the result. apb-fasta and apb-catalog consume and re-emit these results through the same read/write API and add no separate IO entry points.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✓ | Key uniqueness is rejected with examples, missing sources and bad types fail with named diagnostics, unreadable cells are counted and reported. See 1. |
| IO-STD-OUTPUT | ✓ | Result types and structure are documented (format contracts, metadata spec, JSON schema) and asserted by structural tests in every writer. See 2. |
| IO-PRV-SOURCE | ✓ | Every input file is recorded with role, name, size and SHA-256; the parameter record carries software name and version; tested across formats. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [`apb2 convert` / `ParseRuleCompiler.detect`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v1_8/rules.json#L2-L4), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L15-L17) |
| reads MaxQuant output | found | [`apb2 convert` / `ParseRuleCompiler.detect`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/maxquant_wide/rules.json#L2-L4), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L20) |
| reads FragPipe output | found | [`apb2 convert` / `ParseRuleCompiler.detect`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/fragpipe/rules.json#L2-L4), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L18) |
| reads Spectronaut output | found | [`apb2 convert` / `ParseRuleCompiler.detect`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L2-L4), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L28-L30) |
| reads AlphaDIA output | found | [`apb2 convert` / `ParseRuleCompiler.detect`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphadia/v1_10/rules.json#L2-L4), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L11-L13) |
| reads a generic long or wide table | unclear | `--software pb_custom` imports a user-supplied wide `.txt`/`.tsv` in the fixed ProteoBench Custom layout; no packaged generic long reader exists, and `--rule-config` requires the user to author a rule document |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [`write_parsed_levels()`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L163), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L71-L79) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| writes results to Parquet or DuckDB stores | [`write_parsed_levels()` with `.parquet`/`.duckdb` targets](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L45-L92) |
| sample annotation attachment | [`apb2 annotate`](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L157-L194) |

# Details

## 1. IO-STD-INPUT: input checked for length and type, identifiers checked for uniqueness

The converter enforces identifier uniqueness at two places. During parsing, two distinct raw identities that canonicalize into one final key are rejected: `_require_injective_keys` collects the duplicated final keys and raises `CanonicalKeyCollisionError` naming the colliding keys and up to five raw-key examples ([parser.py L459-L483](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L459-L483)), and rows with an incomplete key never enter an axis ([parser.py L370-L405](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L370-L405)). Before any writer persists a result, `validate_parsed_levels` re-checks that observation and variable keys exist, are complete and are unique, and that layer heights and observation-column counts match the axes, each with a message naming the level and the violation ([validation.py L163-L176](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/validation.py#L163-L176), [validation.py L50-L103](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/validation.py#L50-L103)). This meets EA2.1 (unique index affirmed as pre-processing) and the uniqueness half of the criterion.

Type and length checks carry diagnostic messages. A source that lacks a column its rule requires fails with `IncompatibleSourceError` naming the missing columns ([source_resolution.py L332-L341](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/source_resolution.py#L332-L341), [source_resolution.py L465-L476](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/source_resolution.py#L465-L476)); an ambiguous or unusable file dialect fails explicitly ([delimited_input.py L94-L104](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/delimited_input.py#L94-L104)); values the declared type rejects fail with examples, e.g. fractional values in an integer layer ([value_parsing.py L231-L260](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L231-L260)) and non-numeric values entering a summed layer ([duplicates.py L118-L133](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/duplicates.py#L118-L133)). For G2.9-style transparency, numeric cells whose text cannot be read are counted, warned about with bounded examples, and recorded in the parse record as `unreadable_numeric` ([value_parsing.py L145-L202](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L145-L202), [conversion_record.py L28-L76](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/conversion_record.py#L28-L76)), and a layer that turns out effectively empty while a sibling is populated errors or warns with its occupancy ratio ([layer_validation.py L26-L64](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/layer_validation.py#L26-L64)). Shape assertions cover the written result: at least one level, layers aligned to the axes ([validation.py L27-L46](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/validation.py#L27-L46)). Together this meets G2.0, G2.1, G2.9 and EA2.1.

## 2. IO-STD-OUTPUT: types and structure of results documented and tested

Documentation: `docs/result_io.md` specifies each format contract — Parquet result directories with a manifest, DuckDB with a versioned manifest, and the h5ad/h5mu layout with `uns["apb"]` namespaces, the primary layer only in `X`, and gzip level 4 ([result_io.md L58-L95](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L58-L95)) — and the sidecar's published JSON Schema is enforced before writing ([result_io.md L42-L56](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L42-L56)). `docs/metadata_specification.md` is the normative contract for record placement and versions, and `docs/api.md` documents what `write_parsed_levels` and `read_parsed_levels` return and raise ([api.md L128-L138](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/api.md#L128-L138)). The writer itself documents its return type and errors in the docstring ([formats.py L122-L163](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L163)). For G4.0, the CLI parses output parameters and appends the format's suffix, refusing a name that already carries it ([app.py L68-L84](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L68-L84)); the API infers the format from the suffix and rejects unknown ones ([formats.py L84-L92](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L84-L92)).

Tests assert the documented structure: every packaged rule's committed vendor sample converts to an h5mu whose per-level observation counts, variable counts and layer names equal a recorded `expected.json`, with var columns restricted to those the stored rule declares ([test_committed_samples.py L33-L72](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_committed_samples.py#L33-L72)); the written AnnData is observations-by-variables with the primary layer as `X` and the namespaces owned as documented ([test_writers.py L737-L798](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_writers.py#L737-L798), read via `grep -n` for the test names at lines 737 and 773); a pb_custom conversion asserts the exact AnnData shape (6, 8493) and NaN placement ([test_pb_custom.py L34-L50](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_pb_custom.py#L34-L50)); and written sidecars are checked against the published schema, with an out-of-schema document refused ([test_json_representation.py L816-L863](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_json_representation.py#L816-L863), test names located with `grep -n`). Columnar round-trips preserve dtypes and values exactly ([test_formats.py L325-L343](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_formats.py#L325-L343), test name at line 325 per `grep -n`). This meets EA4.0, EA6.0 and G4.0.

## 3. IO-PRV-SOURCE: source software, version and input files recorded

Every file a conversion reads is recorded once in the root provenance: `InputFile.record()` stores role, base file name, size in bytes, SHA-256 of the file's bytes, compression and format, and a table record adds `nrows`, `ncols` and the full header ([source.py L91-L128](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parameters/source.py#L91-L128)); `ParserCollection.parse_with_timings` merges the parameter-file records and the read tables into `uns["provenance"]["input_files"]` ([parser.py L205-L227](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L205-L227)). The software itself is recorded twice: the selected rule document is stored verbatim as `rule_json` in the parse provenance, including its `software_name` ([parse_rule_facade.py L626-L635](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_rule_facade.py#L626-L635)), and the parameter file yields a typed `search_parameters.parameters` record with `software_name`, `software_version`, `quantification_software` and `quantification_software_version` ([compile.py L85-L93](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L85-L93), [model.py L115-L126](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L115-L126), lines located with `grep -n`). This is documented in `docs/result_io.md` (the root record at `provenance.input_files`, with every field, and `provenance.search_parameters.parameters` readable back through the `Parameters` model) ([result_io.md L71-L79](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L71-L79)) and demonstrated in the quickstart, where the sidecar carries "the parsed search parameters, and the size and SHA-256 of every input file" ([quickstart.md L77](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/quickstart.md#L77)).

The behaviour is tested: the `input_files` records are compared against independently computed hashes and Polars-read row/column counts for a gzipped TSV and a Parquet table, and the records survive every result format ([test_input_files.py L16-L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_input_files.py#L16-L69)); a conversion test asserts the recorded parameter file's SHA-256 against the file on disk ([test_conversion.py L131-L134](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_conversion.py#L131-L134), lines located with `grep -n`). The one limit is inherent to parameter-free inputs: a `pb_custom` conversion has no parameter file, so no software version is recorded — the rule declares itself version-free — while the input files are still all recorded.

# Defects noticed

- none

# Not run

- Nothing was installed or executed, per the review rules; all tests were read, not run, so the claims rest on the assertions in the test files rather than on observed passes.
- Rule documents were inspected as declarations (software name, version pattern, required columns); the packaged test fixtures were not compared row-by-row against real vendor exports from DIA-NN, MaxQuant, FragPipe, Spectronaut or AlphaDIA.
- The hosted documentation site (anndata-omics-bridge.github.io) and the online viewers were not checked; only documentation inside the repositories at the pinned commits counts.
- apb-fasta and apb-catalog were mapped only to confirm they consume and re-emit apb2 results through the apb2 read/write API; their own feature sets were not reviewed as part of IO.