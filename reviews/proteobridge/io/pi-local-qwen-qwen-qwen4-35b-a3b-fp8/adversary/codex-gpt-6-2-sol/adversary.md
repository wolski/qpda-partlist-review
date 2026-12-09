---
title: "proteobridge — IO: adversary review"
author: "unattended qpda run operator (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: io
  reviewed_report:
    harness: "pi 1.8.0"
    model: "Qwen/Qwen4-35B-A3B-FP8"
  harness: "Codex (version not exposed)"
  model: "GPT-6"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "IO-STD-INPUT"
      outcome: "disputed"
      reason: "The cited dimension assertions check canonical output, leaving the asserted input-length validation unsupported. See 1."
    - criterion: "IO-STD-OUTPUT"
      outcome: "disputed"
      reason: "The reviewer saw only part of the cited writer assertions, and the cited schema rejection range stops at the test signature. See 2."
    - criterion: "IO-PRV-SOURCE"
      outcome: "disputed"
      reason: "The documented parameter-free path omits the source version, and parameter-backed version fields can be null. See 3."
  feature_checks:
    - label: "reads DIA-NN output"
      outcome: "false claim"
      reason: "The cited rule header gives the software name and rule metadata only. See 4."
    - label: "reads MaxQuant output"
      outcome: "false claim"
      reason: "The cited rule header gives the software name and rule metadata only. See 5."
    - label: "reads FragPipe output"
      outcome: "false claim"
      reason: "The cited rule header gives the software name and rule metadata only. See 6."
    - label: "reads Spectronaut output"
      outcome: "false claim"
      reason: "The cited rule header gives the software name and rule metadata only. See 7."
    - label: "reads AlphaDIA output"
      outcome: "false claim"
      reason: "The cited rule header gives the software name and rule metadata only. See 8."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      outcome: "confirmed"
      reason: "The public writer selects AnnData or MuData by suffix and the guide describes both formats. See 9."
    - label: "writes results to Parquet or DuckDB stores"
      outcome: "duplicate"
      reason: "The existing analysis-ready container row already covers stores that preserve measurements and axis metadata for downstream analysis. See 10."
    - label: "sample annotation attachment"
      outcome: "confirmed"
      reason: "The documented annotate command and AnnotationCompiler attach a sample table to a converted result. See 11."
  not_run:
    - "Runtime behavior and vendor fixture fidelity were not independently checked. The adversary review is read-only and does not execute the tool, its tests or examples."
    - "Hosted documentation, viewers and extension features outside the IO report were outside the pinned repository check."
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

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, and apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`.
- Session read:
  - The reviewer used pi `read` on the review skill, part list, template, general and EDA standards, and apb2’s public API module. Shell calls initialized, fetched, checked out and verified all three commits.
  - The reviewer used `head`, `find`, `ls`, `wc`, `nl -ba`, `sed -n` and `grep` to inspect the three READMEs, apb2 documentation, CLI conversion and annotation entry points, rule compiler and facade, packaged rule headers, parse and validation code, persistence code and the cited test files. The session includes selected test bodies, search hits and test names. Several displayed ranges are incomplete.
  - The reviewer wrote and edited `report.md`, queried pi and date information, checked checkout status and link text, and validated the report’s YAML with Python after installing PyYAML in a temporary virtual environment. The report’s command list omits the YAML tooling and other harness commands. The session shows no execution of proteoBridge or its tests.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Zero verdicts are confirmed and three are disputed. Five feature evidence claims are false because their cited ranges stop at vendor rule headers, although the pinned source implements all five readers. Two features are confirmed and one is a duplicate.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✓ | disputed | The cited dimension assertions check canonical output, leaving the asserted input-length validation unsupported. See 1. |
| IO-STD-OUTPUT | ✓ | disputed | The reviewer saw only part of the cited writer assertions, and the cited schema rejection range stops at the test signature. See 2. |
| IO-PRV-SOURCE | ✓ | disputed | The documented parameter-free path omits the source version, and parameter-backed version fields can be null. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | false claim | The cited rule header gives the software name and rule metadata only. See 4. |
| reads MaxQuant output | false claim | The cited rule header gives the software name and rule metadata only. See 5. |
| reads FragPipe output | false claim | The cited rule header gives the software name and rule metadata only. See 6. |
| reads Spectronaut output | false claim | The cited rule header gives the software name and rule metadata only. See 7. |
| reads AlphaDIA output | false claim | The cited rule header gives the software name and rule metadata only. See 8. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | The public writer selects AnnData or MuData by suffix and the guide describes both formats. See 9. |
| writes results to Parquet or DuckDB stores | duplicate | The existing analysis-ready container row already covers stores that preserve measurements and axis metadata for downstream analysis. See 10. |
| sample annotation attachment | confirmed | The documented annotate command and AnnotationCompiler attach a sample table to a converted result. See 11. |

# Details

## 1. IO-STD-INPUT: Input checks and result dimensions

The cited parser code rejects canonical key collisions and the source resolver names missing columns. Numeric parsing counts unreadable resolved cells and logs examples. These support uniqueness and type diagnostics. For G2.0 the report points to validation of a constructed `ParsedLevels` before persistence. That code requires a nonempty level collection and compares canonical layers to their canonical axes. The cited header and occupancy checks establish required fields and readable content, but do not establish the asserted input-length check with diagnostics.

- [Canonical key collision](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L459-L483)
- [Required source columns](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/source_resolution.py#L465-L476)
- [Unreadable numeric cells](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L145-L202)
- [Validation of the constructed result](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/validation.py#L27-L46)
- [Canonical layer dimensions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/validation.py#L60-L89)

## 2. IO-STD-OUTPUT: Documentation and test coverage

The format contracts and the positive, parameterized sidecar schema test support the substance of the criterion. The session eventually printed parts of the AnnData tests, despite the report describing their discovery by `grep`. The output skipped lines 761–772 and ended at 788, so it never showed the entire cited assertion block. The cited schema range ends at the rejection test’s signature on line 863. Its body is below that anchor and was also outside the reviewer’s displayed slice. The `pb_custom` test checks the exact shape and the presence of NaNs. It makes no assertion about which cells contain them.

- [Format documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L42-L79)
- [AnnData assertions cited by the report](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_writers.py#L737-L798)
- [All four sidecar formats](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_json_representation.py#L822-L839)
- [Actual schema rejection assertion](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_json_representation.py#L862-L882)
- [Shape and NaN assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_pb_custom.py#L34-L50)

## 3. IO-PRV-SOURCE: Source version and file records

The parser merges parameter and table file records into root provenance, and the cited tests assert hashes and persistence. The separate search-parameter record carries version fields when recovered. The user guide documents a parameter-free DIA-NN path as well as `pb_custom`. The compiler explicitly gives parameter-free vendor selection a `None` version. The rule dump identifies a rule and can carry a version pattern, but a matching pattern cannot establish the version of the software that produced a particular file. In the session the model citation was inspected as grep matches, which showed the field declarations and some descriptions without the full cited range. The test anchor at lines 131–134 checks the file record; the parameter equality assertion starts at line 135.

- [File provenance aggregation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L205-L227)
- [Optional version fields](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L115-L126)
- [Documented parameter-free routes](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L41-L55)
- [Compiler with no detected version](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L210-L234)
- [File and typed parameter assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_conversion.py#L128-L137)

## 4. reads DIA-NN output: Vendor rule citation

The 1.8/1.9 declaration describes a long table and includes header evidence for parameter-free selection. The catalog registers the rule, and the CLI dispatches to the packaged compiler and parses through it. The feature exists in the pinned code. The report’s evidence link stops at line 4, before the input contract, and never shows the CLI or compiler that its implementation field names. The outcome is for that evidence claim.

- [Evidence cited in the report](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v1_8/rules.json#L2-L4)
- [Input declaration](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v1_8/rules.json#L5-L17)
- [Supported software guide](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L15-L17)
- [Packaged rule registration](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/catalog.json#L8-L10)
- [Actual CLI compiler and parser path](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L175-L197)

## 5. reads MaxQuant output: Vendor rule citation

The rule binds MaxQuant evidence preparation and a long text input. The guide names the four files. The catalog registers the rule, and the CLI dispatches to the packaged compiler and parses through it. The feature exists in the pinned code. The report’s evidence link stops at line 4, before the input contract, and never shows the CLI or compiler that its implementation field names. The outcome is for that evidence claim.

- [Evidence cited in the report](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/maxquant_wide/rules.json#L2-L4)
- [Input declaration](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/maxquant_wide/rules.json#L5-L22)
- [Supported software guide](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L20)
- [Packaged rule registration](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/catalog.json#L13)
- [Actual CLI compiler and parser path](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L175-L197)

## 6. reads FragPipe output: Vendor rule citation

The rule accepts a wide TSV and declares the 22.x/23.x version pattern. The catalog registers the rule, and the CLI dispatches to the packaged compiler and parses through it. The feature exists in the pinned code. The report’s evidence link stops at line 4, before the input contract, and never shows the CLI or compiler that its implementation field names. The outcome is for that evidence claim.

- [Evidence cited in the report](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/fragpipe/rules.json#L2-L4)
- [Input declaration](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/fragpipe/rules.json#L5-L16)
- [Supported software guide](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L18)
- [Packaged rule registration](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/catalog.json#L11)
- [Actual CLI compiler and parser path](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L175-L197)

## 7. reads Spectronaut output: Vendor rule citation

The first rule declares a long TSV and a 19.x/20.x version pattern. Separate catalog entries cover 15.x and 21.x. The catalog registers the rule, and the CLI dispatches to the packaged compiler and parses through it. The feature exists in the pinned code. The report’s evidence link stops at line 4, before the input contract, and never shows the CLI or compiler that its implementation field names. The outcome is for that evidence claim.

- [Evidence cited in the report](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L2-L4)
- [Input declaration](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L5-L23)
- [Supported software guide](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L28-L30)
- [Packaged rule registration](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/catalog.json#L21-L23)
- [Actual CLI compiler and parser path](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L175-L197)

## 8. reads AlphaDIA output: Vendor rule citation

The 1.10 rule declares a wide TSV. The guide and catalog also list separate 1.12 and 2.x variants. The catalog registers the rule, and the CLI dispatches to the packaged compiler and parses through it. The feature exists in the pinned code. The report’s evidence link stops at line 4, before the input contract, and never shows the CLI or compiler that its implementation field names. The outcome is for that evidence claim.

- [Evidence cited in the report](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphadia/v1_10/rules.json#L2-L4)
- [Input declaration](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphadia/v1_10/rules.json#L5-L16)
- [Supported software guide](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L11-L13)
- [Packaged rule registration](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/catalog.json#L4-L6)
- [Actual CLI compiler and parser path](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L175-L197)

## 9. writes an analysis-ready container (e.g. SummarizedExperiment, AnnData): AnnData and MuData output

`write_parsed_levels` dispatches to the H5AD and H5MU writers. Reformat reads then calls the public writer, and conversion passes the parsed groups to it. The result guide documents observation and variable ownership, the primary matrix and the one-level limit for H5AD.

- [Public result writer](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L163)
- [HDF5 contracts](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L71-L79)
- [Reformat dispatch](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L31-L42)
- [Conversion dispatch](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L197-L214)

## 10. writes results to Parquet or DuckDB stores: Columnar result stores

The label is neutral. The evidence selects real Parquet and DuckDB writers and the guide describes their manifests. Both formats store the same analysis result with measurements and sample and feature metadata, and the public reader loads them for downstream use. They fit the existing “writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)” row.

- [Backend selection](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L45-L92)
- [Store contracts](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L60-L69)
- [Public read and write API](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/api.md#L128-L138)

## 11. sample annotation attachment: Sample annotation attachment

The CLI forwards a converted source, annotation table and target to the annotation workflow. The compiler binds a delimited or SDRF annotation source and matches it to a parsed result. The label is neutral. The IO rows cover quantification imports and result containers, with no row for joining external sample metadata.

- [Annotation command](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L157-L194)
- [Documented annotation example](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L85-L91)
- [AnnotationCompiler contract](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/compiler.py#L27-L32)

# Not run

- Runtime behavior and vendor fixture fidelity were not independently checked. The adversary review is read-only and does not execute the tool, its tests or examples.
- Hosted documentation, viewers and extension features outside the IO report were outside the pinned repository check.
