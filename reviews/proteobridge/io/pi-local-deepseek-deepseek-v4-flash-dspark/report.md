---
title: "proteobridge — IO: AI-assisted part review"
author: "AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✓"
      reason: "Inputs are checked for type, with diagnostic messages, and feature and sample identifiers are checked for uniqueness. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✓"
      reason: "The types and structure of written results are documented and tested, and the CLI appends output suffixes. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✓"
      reason: "Source software, its version and every input file are recorded with the imported data. See 3."
  features:
    - label: reads DIA-NN output
      status: found
      implementation: "apb2 convert DATA LEVEL --params PARAMETER_FILE (CLI); ParseRuleCompiler.detect / ParseRuleCompiler.from_software (Python)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v1_8/rules.json#L4-L8"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L15-L17"
    - label: reads MaxQuant output
      status: found
      implementation: "apb2 convert MAXQUANT-DIR --params mqpar.xml (CLI); ParseRuleCompiler.detect (Python)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/maxquant_wide/rules.json#L4-L11"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L20"
    - label: reads FragPipe output
      status: found
      implementation: "apb2 convert DATA LEVEL --params fragpipe.workflow --software fragpipe (CLI); ParseRuleCompiler.from_software (Python)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/fragpipe/rules.json#L4-L10"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L18"
    - label: reads Spectronaut output
      status: found
      implementation: "apb2 convert report.tsv LEVEL --params search-parameters.txt --software spectronaut (CLI); ParseRuleCompiler.detect (Python)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L4-L11"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L28-L30"
    - label: reads AlphaDIA output
      status: found
      implementation: "apb2 convert alphadia-results LEVEL --params parameters.txt --software alphadia (CLI); ParseRuleCompiler.detect (Python)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphadia/v2/rules.json#L4-L10"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L11-L13"
    - label: reads a generic long or wide table
      status: found
      implementation: "apb2 convert DATA LEVEL --rule-config RULES_JSON (CLI); ParseRuleCompiler.from_rule (Python); apb2 convert custom.txt peptidoform_ion --software pb_custom (CLI)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L309-L341"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L55-L184"
    - label: writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)
      status: found
      implementation: "write_parsed_levels (Python); apb2 convert --format hdf5|parquet|duckdb (CLI)"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/anndata_writer.py#L73-L100"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L100-L110"
  new_features:
    - label: reads AlphaPept output
      implementation: "apb2 convert DATA LEVEL --params params.yml --software alphapept"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphapept/rules.json#L4-L6"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L14"
    - label: reads i2MassChroQ output
      implementation: "apb2 convert DATA LEVEL --params parameters.tsv --software i2masschroq"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/i2masschroq/rules.json#L4-L6"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L19"
    - label: reads MetaMorpheus output
      implementation: "apb2 convert AllQuantifiedPeaks.tsv LEVEL --params settings.toml+version.txt --software metamorpheus"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/metamorpheus/rules.json#L4-L6"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L21"
    - label: reads MSAngel output
      implementation: "apb2 convert workbook.xlsx LEVEL --params workflow.json --software msangel"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/msangel/rules.json#L4-L6"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L22"
    - label: reads PEAKS output
      implementation: "apb2 convert data.csv LEVEL --params settings.txt --software peaks"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/peaks/rules.json#L4-L6"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L23"
    - label: reads ProlineStudio output
      implementation: "apb2 convert workbook.xlsx LEVEL --software prolinestudio"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/prolinestudio/rules.json#L4-L6"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L25"
    - label: reads quantms output
      implementation: "apb2 convert data.csv LEVEL --params versions.yml+params.json --software quantms"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/quantms/rules.json#L4-L6"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L26"
    - label: reads Sage output
      implementation: "apb2 convert data.tsv LEVEL --params params.json --software sage"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/sage/rules.json#L4-L6"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L27"
    - label: reads WOMBAT-P output
      implementation: "apb2 convert data.csv LEVEL --params params.yml --software wombat"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/wombat/rules.json#L4-L6"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L31"
    - label: reads mzTab output
      implementation: "apb2 convert DATA LEVEL --rule-config RULES_JSON with prepare how=mztab"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/mztab.py#L1-L20"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L32"
  defects: []
  not_run:
    - "No tool code was installed or executed; the vendor rules and tests were read, not run, so actual conversion of a real vendor file was not exercised."
    - "apb-fasta and apb-catalog were searched but operate downstream on an already-converted APB2 result (read_parsed_levels / write_parsed_levels, AnnData/MuData), not on vendor quantification tables; they do not provide the io features and are not otherwise reviewed for this part."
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

qpda-review, from the local plugin at `<repository>/skills/qpda-review`.

# Method

- Components cloned (each at its pinned commit, `git rev-parse HEAD`):
  - apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`
  - apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`
  - apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`
- Commands run, verbatim, all with exit status 0:
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD`
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD && git -C src/apb-fasta rev-parse HEAD`
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD && git -C src/apb-catalog rev-parse HEAD`
  - read-only inspection: `find`, `ls`, `rg`, `grep`, `nl -ba`, `head`, `sed -n` over the cloned sources, documentation and tests.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The IO part is served almost entirely by the `apb2` component, which reads quantification tables from many proteomics tools (DIA-NN, MaxQuant, FragPipe, Spectronaut, AlphaDIA among others, plus a generic long/wide route) through a rules-driven parser and writes them as AnnData or MuData containers with a JSON sidecar. All three IO criteria are met: inputs are type-checked and identifiers are checked for uniqueness with diagnostic messages, the written results' structure is documented and tested, and source software, version and input files are recorded as provenance. `apb-fasta` and `apb-catalog` operate downstream on an already-converted result and contribute nothing to this part.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✓ | Inputs are checked for type and length, with diagnostic messages, and feature and sample identifiers are checked for uniqueness. See 1. |
| IO-STD-OUTPUT | ✓ | The types and structure of returned or written results are documented and tested; the CLI appends the output suffix. See 2. |
| IO-PRV-SOURCE | ✓ | Source software, its version and every input file are recorded with the imported data. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [apb2 convert / ParseRuleCompiler](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v1_8/rules.json#L4-L8), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L15-L17) |
| reads MaxQuant output | found | [apb2 convert / ParseRuleCompiler](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/maxquant_wide/rules.json#L4-L11), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L20) |
| reads FragPipe output | found | [apb2 convert / ParseRuleCompiler.from_software](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/fragpipe/rules.json#L4-L10), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L18) |
| reads Spectronaut output | found | [apb2 convert / ParseRuleCompiler](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L4-L11), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L28-L30) |
| reads AlphaDIA output | found | [apb2 convert / ParseRuleCompiler](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphadia/v2/rules.json#L4-L10), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L11-L13) |
| reads a generic long or wide table | found | [apb2 convert --rule-config / ParseRuleCompiler.from_rule](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L309-L341), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L55-L184) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [write_parsed_levels / apb2 convert](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/anndata_writer.py#L73-L100), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L100-L110) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads AlphaPept output | [alphapept rule](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphapept/rules.json#L4-L6) |
| reads i2MassChroQ output | [i2masschroq rule](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/i2masschroq/rules.json#L4-L6) |
| reads MetaMorpheus output | [metamorpheus rule](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/metamorpheus/rules.json#L4-L6) |
| reads MSAngel output | [msangel rule](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/msangel/rules.json#L4-L6) |
| reads PEAKS output | [peaks rule](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/peaks/rules.json#L4-L6) |
| reads ProlineStudio output | [prolinestudio rule](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/prolinestudio/rules.json#L4-L6) |
| reads quantms output | [quantms rule](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/quantms/rules.json#L4-L6) |
| reads Sage output | [sage rule](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/sage/rules.json#L4-L6) |
| reads WOMBAT-P output | [wombat rule](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/wombat/rules.json#L4-L6) |
| reads mzTab output | [mztab reader](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/mztab.py#L1-L20) |

# Details

## 1. IO-STD-INPUT: inputs checked for length and type, with diagnostic messages, and identifiers checked for uniqueness

The IO entry points are the CLI `apb2 convert` and the Python `ParseRuleCompiler` (`detect`, `from_software`, `from_rule`). Construction binds the source, chooses the parameter parser, parses typed parameters and detects compatible rules before parsing.

Type and length checks are pervasive. The requested-level set is validated for length and duplication in `compile.py` (`_validated_levels`). For the table itself, the delimited reader resolves the dialect (delimiter, encoding, number format) against the rule's declared header and refuses an unusable header or an ambiguous one with a diagnostic rather than guessing (`delimited_input.detected_evidence`). Each projected column's dtype is decided before the read so a lexical token such as `01` cannot collapse, and a native numeric layer reads its declared missing tokens as null while rejecting undeclared text. The result validator enforces that quantitative layers are numeric, integer layers contain only integers, categorical layers are integer-coded, and role columns are `String`. Diagnostic messages accompany type conversion where information would be lost: `NumericTokenDiagnostics.collect` issues a warning naming the unreadable numeric tokens that became missing, and uninformative fields are recorded in the level's parse record rather than silently dropped.

Feature and sample identifiers are checked for uniqueness. `ParseStrategy._require_injective_keys` runs on both axes and raises `CanonicalKeyCollisionError` when two distinct raw identities collapse into one valid final key, reporting the offending final keys and their raw evidence. The result validator also rejects a duplicate or incomplete key on the `obs` or `var` axis before writing (`_validate_axis_keys`). The observation-grouping step rejects duplicate observation keys before alignment.

- [delimited_input.py: _detected_header raises on no/ambiguous header](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/delimited_input.py#L79-L101)
- [value_parsing.py: unreadable numeric tokens warned and recorded](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L151-L169)
- [parser.py: _require_injective_keys raises on key collision](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L466-L483)
- [io/validation.py: _validate_axis_keys rejects duplicate or incomplete keys](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/validation.py#L163-L176)
- [test_parser.py: canonical collision reported under every duplicate policy](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L379-L456)
- [test_observation_groups.py: duplicate observation keys rejected](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_observation_groups.py#L83-L88)

## 2. IO-STD-OUTPUT: types and structure of returned or written results are documented and tested

The result writers are `write_parsed_levels` (Python) and the `apb2 convert` command with `--format hdf5|parquet|duckdb`. `write_parsed_levels` infers the format from the target suffix, validates the storage-neutral value, writes the physical artifact and publishes the compact `.apb.json` sidecar. The CLI appends the selected suffix to the `--output` basename and refuses a basename that already carries it, so a caller never has to name the suffix.

The output structure is documented (metadata specification, result-I/O page, supported-software matrix, quickstart) and tested. `io/validation.py` enforces the invariants every writer must satisfy: at least one level, shared observation axis, key columns present and unique, layer shapes consistent with the var and obs axes, numeric or integer-coded layer values, and aligned/pairwise slot dimensions. The format tests cover classes and types, dimensions, column names and column types, and values, including exact round-trips for Parquet and DuckDB and the declared numeric/factor matrix projection for h5ad/h5mu; writers reject a duplicate obs key, an incomplete var key and a level whose layer var keys do not match. `EA4.0` is met because the projection and the physical types are declared and validated rather than left to inference.

- [cli/app.py: CLI appends the output suffix and refuses a doubled one](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L68-L84)
- [io/formats.py: write_parsed_levels infers format and writes sidecar](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L163)
- [anndata_writer.py: AnnDataWriter builds the analysis-ready container](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/anndata_writer.py#L73-L100)
- [result_io.md: format contracts and persistence](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L58-L79)
- [test_formats.py: exact round-trip and structure rejection tests](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_formats.py#L325-L340)
- [test_formats.py: duplicate obs key and incomplete var key rejected before writing](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_formats.py#L796-L819)

## 3. IO-PRV-SOURCE: source software, its version and the input files are recorded with the imported data

The conversion records provenance at the root and per level. The root `parse` record holds `provenance.input_files` (one record per input file, including each parameter file) with `role`, `file_name` (basename), `size_bytes`, `sha256` of the on-disk bytes, `compression`, `format`, and for tables `nrows`, `ncols` and `columns`; it also holds `provenance.search_parameters.parameters`, the typed parameter record whose `Parameters` model carries `software_name`, `software_version`, `quantification_software` and `quantification_software_version`. Each level's `parse.provenance` records the `rule_json` (the rule document used) and `plan_json` (the resolved plan). The detected software and version are available on the compiler and logged by the CLI. These records survive every result format and are asserted by tests.

- [parser.py: input_files assembled into the root provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L220-L223)
- [compile.py: ParameterFile.read records each parameter file](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L78-L104)
- [search_parameters/model.py: software name and version fields](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L118-L125)
- [metadata_specification.md: conversion provenance records](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L64-L73)
- [result_io.md: provenance fields and per-level rule/plan records](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L75)
- [test_input_files.py: input_files recorded once and surviving every format](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_input_files.py#L28-L69)
- [test_conversion.py: search-parameter record and version survive every format](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_conversion.py#L118-L160)

# Defects noticed

none

# Not run

- No tool code was installed or executed; the vendor rules, source and tests were read, not run, so actual conversion of a real vendor file (including the packaged DIA-NN, MaxQuant, FragPipe, Spectronaut and AlphaDIA fixtures) was not exercised. The reported behaviour is source-traced from code, documentation and tests.
- `apb-fasta` and `apb-catalog` were searched but operate downstream on an already-converted APB2 result (`read_parsed_levels` / `write_parsed_levels`, AnnData/MuData), not on vendor quantification tables; they do not provide the IO features and were not otherwise reviewed for this part.
- The rule-document authoring schema and the parameter-parser internals were read only insofar as they bear on reading vendor tables and writing results; no attempt was made to run the rule schema or a parameter parser.
