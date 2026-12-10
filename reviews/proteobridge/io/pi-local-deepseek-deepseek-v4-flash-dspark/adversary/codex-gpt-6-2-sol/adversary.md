---
title: "proteobridge — IO: adversary review"
author: "Codex (AI-assisted, Codex API / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: "Codex API (version unavailable)"
  model: "GPT-6 (exact model ID unavailable)"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "IO-STD-INPUT"
      outcome: "confirmed"
      reason: "The cited checks cover input diagnostics and canonical axis uniqueness. See 1."
    - criterion: "IO-STD-OUTPUT"
      outcome: "confirmed"
      reason: "The output contracts, suffix handling and test assertions support the criterion. See 2."
    - criterion: "IO-PRV-SOURCE"
      outcome: "disputed"
      reason: "Documented parameter-free imports can omit the recorded source version. See 3."
  feature_checks:
    - label: "reads DIA-NN output"
      outcome: "false claim"
      reason: "The cited range stops before the table-input declaration. See 4."
    - label: "reads MaxQuant output"
      outcome: "confirmed"
      reason: "The rule declares the MaxQuant evidence reader and the documentation lists the directory route. See 5."
    - label: "reads FragPipe output"
      outcome: "confirmed"
      reason: "The pinned rule declares wide TSV input and the compiler documents the FragPipe route. See 6."
    - label: "reads Spectronaut output"
      outcome: "confirmed"
      reason: "The cited rule declares Spectronaut long input and the docs specify TSV and settings text. See 7."
    - label: "reads AlphaDIA output"
      outcome: "confirmed"
      reason: "The AlphaDIA rule declares long Parquet input and the documented entry point selects packaged rules. See 8."
    - label: "reads a generic long or wide table"
      outcome: "confirmed"
      reason: "Explicit rules compile user-supplied long and wide quantification tables. See 9."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      outcome: "false claim"
      reason: "The cited range builds AnnData axes and metadata without writing measurements. See 10."
    - label: "reads AlphaPept output"
      outcome: "false claim"
      reason: "The cited range contains vendor metadata only. See 11."
    - label: "reads i2MassChroQ output"
      outcome: "false claim"
      reason: "The cited range contains vendor metadata only. See 12."
    - label: "reads MetaMorpheus output"
      outcome: "false claim"
      reason: "The command uses one combined path where the CLI requires two parameter arguments. See 13."
    - label: "reads MSAngel output"
      outcome: "false claim"
      reason: "The cited range contains vendor metadata only. See 14."
    - label: "reads PEAKS output"
      outcome: "false claim"
      reason: "The cited range contains vendor metadata only. See 15."
    - label: "reads ProlineStudio output"
      outcome: "false claim"
      reason: "The cited range contains vendor metadata only. See 16."
    - label: "reads quantms output"
      outcome: "false claim"
      reason: "The command uses one combined path where the CLI requires two parameter arguments. See 17."
    - label: "reads Sage output"
      outcome: "false claim"
      reason: "The cited range contains vendor metadata only. See 18."
    - label: "reads WOMBAT-P output"
      outcome: "false claim"
      reason: "The CLI software name is wombatp or wombat-p. See 19."
    - label: "reads mzTab output"
      outcome: "false claim"
      reason: "The cited range contains the module description and imports only. See 20."
  not_run:
    - "Runtime conversion, dependency installation, builds, examples and test execution were excluded by the read-only adversary-review skill."
    - "The exact active Codex harness version and model ID were unavailable in the supplied metadata."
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

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`.
- Session read: the reviewer read the skill, part list, template and general and EDA standards, then cloned and verified all three heads. They read APB2's README and conversion, supported-software, result-I/O, metadata, quickstart, API and rule-based documentation. They inspected the CLI, compiler, parameter model, parser, numeric diagnostics, validation, writers, five named vendor rules, the Custom rule and the mzTab reader. They opened the parser, observation-group, physical-input, provenance, conversion, CLI and writer tests. They searched the two downstream components and read their READMEs. The session shows a report write, post-write spot checks, interpreter and report-YAML checks, and a final Git status check. It shows a successful Ruby YAML load after the Python and Node YAML imports failed. It does not show the nine proposed vendor rule files being opened. Every file cited in the three verdicts appears in a read or inspection command with relevant output.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

Two verdicts were confirmed and one was disputed. Five features were confirmed and 12 were marked false claims as reported, including cases where the capability exists but the cited range or command fails to substantiate it. The session shows no tool installation or execution.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✓ | confirmed | The cited checks cover input diagnostics and canonical axis uniqueness. See 1. |
| IO-STD-OUTPUT | ✓ | confirmed | The output contracts, suffix handling and test assertions support the criterion. See 2. |
| IO-PRV-SOURCE | ✓ | disputed | Documented parameter-free imports can omit the recorded source version. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | false claim | The cited range stops before the table-input declaration. See 4. |
| reads MaxQuant output | confirmed | The rule declares the MaxQuant evidence reader and the documentation lists the directory route. See 5. |
| reads FragPipe output | confirmed | The pinned rule declares wide TSV input and the compiler documents the FragPipe route. See 6. |
| reads Spectronaut output | confirmed | The cited rule declares Spectronaut long input and the docs specify TSV and settings text. See 7. |
| reads AlphaDIA output | confirmed | The AlphaDIA rule declares long Parquet input and the documented entry point selects packaged rules. See 8. |
| reads a generic long or wide table | confirmed | Explicit rules compile user-supplied long and wide quantification tables. See 9. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | false claim | The cited range builds AnnData axes and metadata without writing measurements. See 10. |
| reads AlphaPept output | false claim | The cited range contains vendor metadata only. See 11. |
| reads i2MassChroQ output | false claim | The cited range contains vendor metadata only. See 12. |
| reads MetaMorpheus output | false claim | The command uses one combined path where the CLI requires two parameter arguments. See 13. |
| reads MSAngel output | false claim | The cited range contains vendor metadata only. See 14. |
| reads PEAKS output | false claim | The cited range contains vendor metadata only. See 15. |
| reads ProlineStudio output | false claim | The cited range contains vendor metadata only. See 16. |
| reads quantms output | false claim | The command uses one combined path where the CLI requires two parameter arguments. See 17. |
| reads Sage output | false claim | The cited range contains vendor metadata only. See 18. |
| reads WOMBAT-P output | false claim | The CLI software name is wombatp or wombat-p. See 19. |
| reads mzTab output | false claim | The cited range contains the module description and imports only. See 20. |

# Details

## 1. IO-STD-INPUT: The cited checks cover input diagnostics and canonical axis uniqueness

The reviewer opened all six cited files (session lines 48–82, 141, 149, 155–157 and 199). The CLI binds a typed path and optional quantification level, and the compiler rejects empty or duplicate level requests. The delimiter and numeric-token checks give diagnostics. Canonicalization rejects distinct raw keys that collide on either axis. Repeated raw identities in long tables can legitimately appear on multiple rows, so the collision test concerns the resolved axis keys. The cited tests exercise parser collisions and duplicate observation keys before alignment.

- [compile.py L447-L456](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L447-L456)
- [delimited_input.py L79-L103](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/delimited_input.py#L79-L103)
- [value_parsing.py L151-L169](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L151-L169)
- [parser.py L466-L483](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L466-L483)
- [validation.py L163-L176](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/validation.py#L163-L176)
- [test_parser.py L379-L456](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L379-L456)
- [test_observation_groups.py L83-L88](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_observation_groups.py#L83-L88)

## 2. IO-STD-OUTPUT: The output contracts, suffix handling and test assertions support the criterion

The reviewer opened each cited file (session lines 32, 60, 84, 88, 107, 113 and 195). The CLI appends the selected suffix and the public Python writer dispatches by suffix. The documentation describes the format and schema contracts, and the tests compare exact columnar round-trips and reject invalid result axes. The HDF5 contract declares a numeric/factor projection with a staged matrix write. The report's EA4.0 rationale overreaches: declaring and validating a projection does not by itself establish input/output type consistency. The IO criterion's stated requirement for documentation and tests is supported.

- [app.py L68-L84](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L68-L84)
- [formats.py L122-L163](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L163)
- [anndata_writer.py L73-L100](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/anndata_writer.py#L73-L100)
- [result_io.md L58-L79](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L58-L79)
- [test_formats.py L325-L340](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_formats.py#L325-L340)
- [test_formats.py L796-L819](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_formats.py#L796-L819)

## 3. IO-PRV-SOURCE: Documented parameter-free imports can omit the recorded source version

The reviewer opened each cited source, including the final line-number checks after the report write (session lines 199–205). Input-file records are assembled independently of search parameters. The documented from_software route returns a compiler with no parameter file and an unknown version, and compile omits typed parameter provenance for this route. The per-level rule can identify the producer and its supported version pattern, which leaves the actual source version unknown. The cited all-format test compares the parameter record for one DIA-NN import with a parameter file. The optional provenance is part of the documented design.

- [result_io.md L75](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L75)
- [metadata_specification.md L64-L73](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L64-L73)
- [model.py L118-L125](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L118-L125)
- [compile.py L78-L104](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L78-L104)
- [compile.py L210-L260](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L210-L260)
- [compile.py L371-L392](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L371-L392)
- [parser.py L220-L223](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L220-L223)
- [test_input_files.py L28-L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_input_files.py#L28-L69)
- [test_conversion.py L145-L160](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_conversion.py#L145-L160)

## 4. reads DIA-NN output: The cited range stops before the table-input declaration

The cited DIA-NN lines identify the producer, version family and sample-annotation policy. The documented import exists, but the long-table declaration and input extensions begin after the cited range. The paired Python routes are documented for compatible inputs.

- [rules.json L4-L8](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v1_8/rules.json#L4-L8)
- [supported_software.md L15-L17](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L15-L17)
- [rules.json L9-L16](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v1_8/rules.json#L9-L16)

## 5. reads MaxQuant output: The rule declares the MaxQuant evidence reader and the documentation lists the directory route

The cited rule selects maxquant_evidence for long TXT input. The conversion documentation gives the directory command with mqpar.xml, and the compiler documents MaxQuant detection.

- [rules.json L4-L11](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/maxquant_wide/rules.json#L4-L11)
- [supported_software.md L20](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L20)
- [conversion.md L70-L77](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L70-L77)

## 6. reads FragPipe output: The pinned rule declares wide TSV input and the compiler documents the FragPipe route

The cited rule selects wide TSV input for FragPipe 22.x and 23.x. The compatibility matrix names the workflow file, and the compiler gives a parameter-free FragPipe ion export example.

- [rules.json L4-L10](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/fragpipe/rules.json#L4-L10)
- [supported_software.md L18](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L18)
- [compile.py L210-L260](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L210-L260)

## 7. reads Spectronaut output: The cited rule declares Spectronaut long input and the docs specify TSV and settings text

The cited range identifies the producer and begins the long table declaration. The following line gives TSV, consistent with the matrix and the documented CLI example.

- [rules.json L4-L11](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L4-L11)
- [supported_software.md L28-L30](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L28-L30)
- [conversion.md L12-L24](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L12-L24)

## 8. reads AlphaDIA output: The AlphaDIA rule declares long Parquet input and the documented entry point selects packaged rules

The cited AlphaDIA 2 rule declares Parquet input, the matrix gives the corresponding version and run log and the conversion guide documents the AlphaDIA directory form.

- [rules.json L4-L10](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphadia/v2/rules.json#L4-L10)
- [supported_software.md L11-L13](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L11-L13)
- [conversion.md L80-L88](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L80-L88)

## 9. reads a generic long or wide table: Explicit rules compile user-supplied long and wide quantification tables

The cited compiler loads a rule and resolves the requested levels against the source. The rule guide gives long and wide configurations, and the conversion guide describes the separate packaged ProteoBench Custom route.

- [compile.py L309-L341](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L309-L341)
- [rule-based.md L55-L184](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L55-L184)
- [conversion.md L44-L55](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L44-L55)

## 10. writes an analysis-ready container (e.g. SummarizedExperiment, AnnData): The cited range builds AnnData axes and metadata without writing measurements

The cited function constructs AnnData with X=None and returns it. The next writer stage writes the actual file and matrices. The public writer and documented formats support the capability, but the cited range alone does not show the claimed measurement write.

- [anndata_writer.py L73-L100](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/anndata_writer.py#L73-L100)
- [supported_software.md L100-L110](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L100-L110)
- [anndata_writer.py L102-L133](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/anndata_writer.py#L102-L133)
- [formats.py L122-L163](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L163)

## 11. reads AlphaPept output: The cited range contains vendor metadata only

The AlphaPept long CSV declaration starts below the cited range. The documentation describes the YAML parameter file and the vendor-specific label has no existing row.

- [rules.json L4-L6](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphapept/rules.json#L4-L6)
- [supported_software.md L14](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L14)
- [rules.json L7-L10](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphapept/rules.json#L7-L10)

## 12. reads i2MassChroQ output: The cited range contains vendor metadata only

The i2MassChroQ long TSV/TXT declaration begins below the cited range. The documentation describes the TSV parameter file and the vendor-specific label has no existing row.

- [rules.json L4-L6](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/i2masschroq/rules.json#L4-L6)
- [supported_software.md L19](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L19)
- [rules.json L7-L11](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/i2masschroq/rules.json#L7-L11)

## 13. reads MetaMorpheus output: The command uses one combined path where the CLI requires two parameter arguments

The CLI requires repeated --params options for separate settings TOML and version-text files. The cited range contains only vendor metadata. The table binding and preparation hook appear below it. The vendor-specific label has no existing row.

- [rules.json L4-L6](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/metamorpheus/rules.json#L4-L6)
- [supported_software.md L21](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L21)
- [rules.json L7-L11](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/metamorpheus/rules.json#L7-L11)
- [app.py L53-L59](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L53-L59)

## 14. reads MSAngel output: The cited range contains vendor metadata only

The MSAngel workbook input and preparation hook are below the cited range. The documentation names the workbook sheets and workflow JSON, and the vendor-specific label has no existing row.

- [rules.json L4-L6](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/msangel/rules.json#L4-L6)
- [supported_software.md L22](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L22)
- [rules.json L7-L11](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/msangel/rules.json#L7-L11)

## 15. reads PEAKS output: The cited range contains vendor metadata only

The PEAKS compatibility row specifies wide CSV and a text settings report. The cited range gives the name, version pattern and hierarchy, with the input declaration further down. The vendor-specific label has no existing row.

- [rules.json L4-L6](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/peaks/rules.json#L4-L6)
- [supported_software.md L23](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L23)
- [rules.json L17-L28](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/peaks/rules.json#L17-L28)

## 16. reads ProlineStudio output: The cited range contains vendor metadata only

The ProlineStudio worksheet binding is below the cited range. The matrix lists parameter sheets inside the workbook. The vendor-specific label has no existing row.

- [rules.json L4-L6](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/prolinestudio/rules.json#L4-L6)
- [supported_software.md L25](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L25)
- [rules.json L7-L15](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/prolinestudio/rules.json#L7-L15)

## 17. reads quantms output: The command uses one combined path where the CLI requires two parameter arguments

The CLI requires repeated --params options for separate versions YAML and Nextflow params JSON files. The cited range contains only vendor metadata and the long CSV input declaration starts below it. The vendor-specific label has no existing row.

- [rules.json L4-L6](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/quantms/rules.json#L4-L6)
- [supported_software.md L26](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L26)
- [rules.json L7-L11](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/quantms/rules.json#L7-L11)
- [conversion.md L29-L35](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L29-L35)

## 18. reads Sage output: The cited range contains vendor metadata only

The wide TSV input declaration starts below the cited range. The compatibility matrix describes the JSON parameter file and the vendor-specific label has no existing row.

- [rules.json L4-L6](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/sage/rules.json#L4-L6)
- [supported_software.md L27](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L27)
- [rules.json L7-L10](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/sage/rules.json#L7-L10)

## 19. reads WOMBAT-P output: The CLI software name is wombatp or wombat-p

The parameter registry does not accept wombat, which is the rule's folder name. The selection test explicitly maps the folder to wombatp. The cited range contains only vendor metadata. The vendor-specific label has no existing row.

- [rules.json L4-L6](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/wombat/rules.json#L4-L6)
- [supported_software.md L31](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L31)
- [rules.json L7-L11](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/wombat/rules.json#L7-L11)
- [registry.py L112-L122](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_params/registry.py#L112-L122)
- [test_vendor_selection.py L120-L128](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_vendor_selection.py#L120-L128)

## 20. reads mzTab output: The cited range contains the module description and imports only

The custom-rule route is documented and the preparation registry binds it to a dedicated reader that stacks mzTab sections into long tables. The cited range does not show that implementation. The format-specific reader is distinct from the existing generic long/wide table row.

- [mztab.py L1-L20](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/mztab.py#L1-L20)
- [rule-based.md L32](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L32)
- [prepare_source.py L75-L95](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/prepare_source.py#L75-L95)

# Not run

- Runtime conversion, dependency installation, builds, examples and test execution were excluded by the read-only adversary-review skill.
- The exact active Codex harness version and model ID were unavailable in the supplied metadata.
