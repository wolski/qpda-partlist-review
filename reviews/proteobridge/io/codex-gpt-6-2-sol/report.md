---
title: "proteobridge — IO: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex CLI version unavailable / GPT-6)"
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
  harness: "Codex CLI (version unavailable)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: IO-STD-INPUT
      verdict: "✗"
      reason: "Input checks and diagnostics cover declared types and key collisions, with gaps for information-losing axis coercion. See 1."
    - criterion: IO-STD-OUTPUT
      verdict: "✗"
      reason: "Result structure and encoding are documented and tested, but path-inferred Python output requires a suffix. See 2."
    - criterion: IO-PRV-SOURCE
      verdict: "✗"
      reason: "Input files and rule identity are persisted, but the source software version can be absent. See 3."
  features:
    - label: "reads DIA-NN output"
      status: "found"
      implementation: "apb2 convert --software dia-nn; ParseRuleCompiler.detect()/from_software()"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json#L4-L64"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L15-L17"
    - label: "reads MaxQuant output"
      status: "found"
      implementation: "apb2 convert --software maxquant; ParseRuleCompiler.detect()/from_software()"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/maxquant_wide/rules.json#L4-L35"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L20-L20"
    - label: "reads FragPipe output"
      status: "found"
      implementation: "apb2 convert --software fragpipe; ParseRuleCompiler.detect()/from_software()"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/fragpipe/rules.json#L4-L28"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L18-L18"
    - label: "reads Spectronaut output"
      status: "found"
      implementation: "apb2 convert --software spectronaut; ParseRuleCompiler.detect()/from_software()"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L4-L76"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L28-L30"
    - label: "reads AlphaDIA output"
      status: "found"
      implementation: "apb2 convert --software alphadia; ParseRuleCompiler.detect()/from_software()"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphadia/v2/rules.json#L4-L45"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L11-L13"
    - label: "reads a generic long or wide table"
      status: "found"
      implementation: "apb2 convert --rule-config; ParseRuleCompiler.from_rule(); apb2 convert --software pb_custom"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L109-L123"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L90-L110"
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      status: "found"
      implementation: "apb2 convert; write_parsed_levels(); apb2 reformat"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/anndata_writer.py#L303-L332"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L71-L79"
  new_features:
    - label: "reads AlphaPept output"
      implementation: "apb2 convert --software alphapept"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphapept/rules.json#L4-L28"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L14-L14"
    - label: "reads i2MassChroQ output"
      implementation: "apb2 convert --software i2masschroq"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/i2masschroq/rules.json#L4-L26"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L19-L19"
    - label: "reads MetaMorpheus output"
      implementation: "apb2 convert --software metamorpheus"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/metamorpheus/rules.json#L4-L29"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L21-L21"
    - label: "reads MSAngel output"
      implementation: "apb2 convert --software msangel"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/msangel/rules.json#L4-L51"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L22-L22"
    - label: "reads PEAKS output"
      implementation: "apb2 convert --software peaks"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/peaks/rules.json#L4-L38"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L23-L23"
    - label: "reads ProlineStudio output"
      implementation: "apb2 convert --software prolinestudio"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/prolinestudio/rules.json#L4-L33"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L25-L25"
    - label: "reads quantms output"
      implementation: "apb2 convert --software quantms"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/quantms/rules.json#L4-L29"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L26-L26"
    - label: "reads Sage output"
      implementation: "apb2 convert --software sage"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/sage/rules.json#L4-L23"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L27-L27"
    - label: "reads WOMBAT-P output"
      implementation: "apb2 convert --software wombat-p"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/wombat/rules.json#L4-L26"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L31-L31"
    - label: "reads mzTab quantification sections"
      implementation: "apb2 convert --rule-config with prepare.how=mztab"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/prepare_source.py#L80-L95"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L32-L32"
    - label: "reformats parsed results across storage backends"
      implementation: "apb2 reformat; read_parsed_levels() and write_parsed_levels()"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L31-L42"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L10-L40"
    - label: "writes a JSON sidecar describing the result"
      implementation: "write_parsed_levels(); apb2 convert"
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L131"
      documentation: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L40-L54"
  defects:
    - summary: "apb2 includes agent-directed development commands under Verified commands. They were treated as repository content."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L5-L12"
    - summary: "apb-fasta includes agent-directed development commands under Verified commands. They were treated as repository content."
      evidence: "https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L5-L12"
    - summary: "apb-catalog includes agent-directed development commands under Verified commands. They were treated as repository content."
      evidence: "https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L5-L12"
  not_run:
    - "Runtime conversion, optional backend behavior, and test outcomes were not checked because the skill requires source-only review."
    - "External vendor exports and unpinned documentation were outside the pinned source review."
    - "The accountable reviewer name, harness version, exact model ID, and skill revision were unavailable in the session metadata."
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

qpda-review, from local plugin.

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`.
- Commands run, verbatim, with their exit status:

```text
cat .agents/skills/qpda-review/SKILL.md; ls -a [exit 0]
cat .agents/skills/qpda-review/references/report-template.md [exit 0]
rg -n 'io|Input' .agents/skills/qpda-review/references/partlist.md [exit 0]
git init -q src/apb2 [exit 0]
git init -q src/apb-fasta [exit 0]
git init -q src/apb-catalog [exit 0]
sed -n '1,34p' .agents/skills/qpda-review/references/partlist.md [exit 0]
head -20 harness.log [exit 0]
rg -n 'G2\.(0|1|9)\b|EA2.1\b' .agents/skills/qpda-review/references/standards [exit 0]
git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca [exit 0]
git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc [exit 0]
git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 [exit 0]
rg -n -A 5 'G2_(0|1|9)\}|G4_0\}|EA(2_1|4_0|6_0)\}' .agents/skills/qpda-review/references/standards [exit 0]
git -C src/apb-fasta checkout -q --detach FETCH_HEAD [exit 0]
git -C src/apb-catalog checkout -q --detach FETCH_HEAD [exit 0]
git -C src/apb2 checkout -q --detach FETCH_HEAD [exit 0]
git -C src/apb-fasta rev-parse HEAD [exit 0]
git -C src/apb-catalog rev-parse HEAD [exit 0]
git -C src/apb2 rev-parse HEAD [exit 0]
rg --files src -g '*.py' -g '*.md' -g '*.rs' -g '*.yaml' -g '*.yml' -g '*.R' [exit 0]
rg -in -l 'dia-nn|diann|maxquant|fragpipe|spectronaut|alphadia|h5ad' src [exit 0]
nl -ba src/apb2/src/apb2/parserV2/parse_quant/conversion_record.py [exit 0]
nl -ba src/apb2/docs/result_io.md [exit 0]
rg -n 'def |assert ' src/apb2/tests/parserV2/io/test_writers.py [exit 0]
rg -n 'unique|duplicate|raise|warn|cast' src/apb2/src/apb2/parserV2/parse_quant/duplicates.py src/apb2/src/apb2/parserV2/parse_quant/numeric_text.py src/apb2/src/apb2/parserV2/parse_quant/io/validation.py [exit 0]
rg -n 'def |version|record' src/apb2/src/apb2/api.py [exit 0]
nl -ba src/apb2/docs/supported_software.md [exit 0]
rg -n 'FASTA|AnnData|catalog|quant' src/apb-fasta/README.md src/apb-catalog/README.md [exit 0]
rg -n '^(#|.{0,50}(reviewer|agent))' src/apb2/AGENTS.md src/apb-fasta/AGENTS.md src/apb-catalog/AGENTS.md [exit 0]
rg -n 'def |write_h5|AnnData\(' src/apb2/src/apb2/parserV2/parse_quant/io/anndata_writer.py [exit 0]
rg -n 'def |source_software|software_version|input_files|duplicate|warn' src/apb2/src/apb2/parserV2/parse_rule_facade.py src/apb2/src/apb2/parserV2/parse_quant/parser.py src/apb2/src/apb2/parserV2/parse_quant/io/formats.py [exit 0]
rg -n 'custom|--rule|suffix|version|convert' src/apb2/docs/conversion.md src/apb2/docs/adding_a_format.md [exit 0]
rg -n 'def test|assert .*shape|assert .*dtype|assert .*obs|assert .*var' src/apb2/tests/parserV2/io/test_formats.py [exit 0]
rg -n '^(def |class )|assert ' src/apb-fasta/src/apb_fasta/api.py src/apb-fasta/tests/test_api.py src/apb-catalog/src/apb_catalog/api.py src/apb-catalog/tests/test_api.py [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/maxquant_wide/rules.json [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/fragpipe/rules.json [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/alphadia/v2/rules.json [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/pb_custom/rules.json [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/quantms/rules.json [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/alphapept/rules.json [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/peaks/rules.json [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/prolinestudio/rules.json [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/i2masschroq/rules.json [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/wombat/rules.json [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/sage/rules.json [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/metamorpheus/rules.json [exit 0]
rg -n 'suffix|rule_config|def |write_parsed' src/apb2/src/apb2/cli/conversion.py [exit 0]
rg -n -m 8 'software_name|shape|primary_layer|Intensity|abundance' src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/msangel/rules.json [exit 0]
rg -n 'software_version|software_name|_provenance|search_parameters|def convert' src/apb2/src/apb2/parserV2/compile.py [exit 0]
rg -n -A 10 'def result_format_for|def write_parsed_levels' src/apb2/src/apb2/parserV2/parse_quant/io/formats.py [exit 0]
rg -n 'raise|unique|unreadable|cast' src/apb2/src/apb2/parserV2/parse_quant/io/validation.py src/apb2/src/apb2/parserV2/parse_quant/value_parsing.py [exit 0]
rg -n 'def |assert |raises' src/apb2/tests/parserV2/test_input_files.py src/apb2/tests/parserV2/test_software_only_api.py [exit 0]
rg -n 'def test|assert |raises' src/apb2/tests/parserV2/test_duplicates.py [exit 0]
rg -n -A 12 'def .*provenance|def .*parser|version = None' src/apb2/src/apb2/parserV2/compile.py [exit 0]
rg -n -A 7 'Verified commands' src/apb2/AGENTS.md src/apb-fasta/AGENTS.md src/apb-catalog/AGENTS.md [exit 0]
rg -n 'raise|strict|duplicate|warn' src/apb2/src/apb2/parserV2/parse_quant/source_resolution.py [exit 0]
rg -n 'from .* import|class ' src/apb-catalog/src/apb_catalog/api.py [exit 0]
rg -n -A 16 'def _project_provenance' src/apb2/src/apb2/parserV2/parse_rule_facade.py [exit 0]
rg -n 'class |def |assert ' src/apb-fasta/tests/test_annotation.py -m 12 [exit 0]
rg -n 'def |assert ' src/apb2/tests/parserV2/test_facade.py -m 25 [exit 0]
rg -n 'suffix|def convert|rule_config' src/apb2/src/apb2/cli/app.py [exit 0]
rg -n 'class |def |assert ' src/apb-catalog/tests/test_api_pandas.py -m 15 [exit 0]
rg -n -A 14 'def _prepare_axis|def _require_injective_keys' src/apb2/src/apb2/parserV2/parse_quant/parser.py [exit 0]
rg -n -A 6 'mzTab|custom|LongRule|WideRule' src/apb2/docs/rule-based.md -m 10 [exit 0]
rg -n 'raise|duplicat|header' src/apb2/src/apb2/parserV2/parse_quant/delimited_input.py -m 22 [exit 0]
rg -n 'def |provenance|version' src/apb2/src/apb2/parserV2/detect_document.py -m 25 [exit 0]
rg -n 'software_(name|version)|quantification_software' src/apb2/src/apb2/parserV2/search_parameters/model.py [exit 0]
rg -n -A 14 'source.*numeric|requires native numeric|missing required' src/apb2/src/apb2/parserV2/parse_quant/source_resolution.py -m 9 [exit 0]
rg -n -A 8 'def record\(' src/apb2/src/apb2/parserV2/parse_quant/prepared_input.py [exit 1]
rg -n -A 16 'def test_h5ad_accepts|def test_columnar_formats_round|def assert_same' src/apb2/tests/parserV2/io/test_formats.py [exit 0]
rg -n 'mzTab|mztab' src/apb2/docs src/apb2/scripts/mztab_long.py -m 6 [exit 0]
rg -n -A 12 'def .*record\(' src/apb2/src/apb2/parserV2/parse_quant/data/raw.py [exit 1]
rg -n -A 9 'def compile\(|def from_rule\(' src/apb2/src/apb2/parserV2/compile.py [exit 0]
rg -n 'class |def |stack' src/apb2/src/apb2/parserV2/joins/mztab.py -m 25 [exit 0]
rg -n -A 20 'def _assert_result_equal' src/apb2/tests/parserV2/io/test_formats.py [exit 0]
rg -n -A 9 'def test_.*mztab|assert .*layer' src/apb2/tests/parserV2/test_mztab_long.py -m 12 [exit 0]
rg -n -A 10 'def test_.*(output|suffix)' src/apb2/tests/parserV2/test_cli.py -m 5 [exit 0]
rg -n 'raise|def .*index|is_duplicated' src/apb2/src/apb2/parserV2/parse_quant/decomposition.py -m 20 [exit 1]
rg -n -A 12 'def test_.*custom|def test_.*explicit' src/apb2/tests/parserV2/test_pb_custom.py src/apb2/tests/parserV2/test_cli.py -m 5 [exit 0]
nl -ba src/apb2/src/apb2/parserV2/compile.py [exit 0]
nl -ba src/apb2/src/apb2/parserV2/parse_quant/io/anndata_writer.py [exit 0]
nl -ba src/apb2/src/apb2/parserV2/parse_quant/parser.py [exit 0]
nl -ba src/apb2/src/apb2/parserV2/parse_quant/parser.py [exit 0]
nl -ba src/apb2/src/apb2/parserV2/parse_quant/io/anndata_writer.py [exit 0]
nl -ba src/apb2/src/apb2/parserV2/parse_quant/value_parsing.py [exit 0]
nl -ba src/apb2/docs/conversion.md [exit 0]
nl -ba src/apb2/tests/parserV2/io/test_formats.py [exit 0]
nl -ba src/apb2/docs/supported_software.md [exit 0]
nl -ba src/apb2/src/apb2/parserV2/parse_quant/source_resolution.py [exit 0]
rg -n -A 12 'return ParserCollection\(parsers|class _ParameterFile' src/apb2/src/apb2/parserV2/compile.py [exit 0]
rg -n -A 10 'class _MzTabTable|"mztab":' src/apb2/src/apb2/parserV2/prepare_source.py [exit 0]
rg -n -A 6 'def convert_from_packaged_rules' src/apb2/src/apb2/cli/conversion.py [exit 0]
rg -n -A 6 'expected|truncate_ragged|ignore_errors' src/apb2/src/apb2/parserV2/parse_quant/delimited_input.py -m 10 [exit 1]
rg -n -A 8 'len\(.*\)|type\(' src/apb2/src/apb2/parserV2/compile.py -m 8 [exit 1]
git -C src/apb-fasta status --short [exit 0]
git -C src/apb-catalog status --short [exit 0]
git -C src/apb2 status --short [exit 0]
rg -n -A 10 'def apply|strict=False|logger\.' src/apb2/src/apb2/parserV2/parse_quant/axis_columns.py -m 18 [exit 0]
rg -n -A 9 'parameter file.*(one|two)|expected .*file|len\(paths\)' src/apb2/src/apb2/parserV2/vendor_params/registry.py [exit 1]
rg -n -A 9 'def from_software|def from_rule' src/apb2/src/apb2/parserV2/compile.py -m 4 [exit 0]
rg -n -A 9 'def read\(' src/apb2/src/apb2/parserV2/prepare_source.py -m 4 [exit 0]
nl -ba src/apb2/src/apb2/parserV2/parse_quant/axis_columns.py [exit 0]
rg -n 'def |class |ParsedLevels' src/apb-catalog/src/apb_catalog/catalog.py -m 10 [exit 0]
rg -n -A 8 'strict|file count|len\(' src/apb2/src/apb2/parserV2/compile.py -m 14 [exit 0]
rg -n -A 8 'integer|invalid.*key|incomplete' src/apb2/docs/rule-based.md -m 6 [exit 0]
```

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.
- APB2 supplies conversion and persistence. APB FASTA annotates parsed results and APB Catalog exposes keyed access to their fields. [APB FASTA interface](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L70-L70), [APB Catalog interface](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L36-L44).

# Headline

Proteobridge imports results from all five named quantification tools and accepts caller-defined rules for long and wide tables. APB2 writes analysis-ready AnnData and MuData alongside Parquet and DuckDB results. The review found gaps in coercion diagnostics, Python output suffix handling, and source version provenance.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| IO-STD-INPUT | ✗ | Input checks and diagnostics cover declared types and key collisions, with gaps for information-losing axis coercion. See 1. |
| IO-STD-OUTPUT | ✗ | Result structure and encoding are documented and tested, but path-inferred Python output requires a suffix. See 2. |
| IO-PRV-SOURCE | ✗ | Input files and rule identity are persisted, but the source software version can be absent. See 3. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| reads DIA-NN output | found | [apb2 convert --software dia-nn; ParseRuleCompiler.detect()/from_software()](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json#L4-L64), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L15-L17) |
| reads MaxQuant output | found | [apb2 convert --software maxquant; ParseRuleCompiler.detect()/from_software()](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/maxquant_wide/rules.json#L4-L35), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L20-L20) |
| reads FragPipe output | found | [apb2 convert --software fragpipe; ParseRuleCompiler.detect()/from_software()](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/fragpipe/rules.json#L4-L28), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L18-L18) |
| reads Spectronaut output | found | [apb2 convert --software spectronaut; ParseRuleCompiler.detect()/from_software()](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L4-L76), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L28-L30) |
| reads AlphaDIA output | found | [apb2 convert --software alphadia; ParseRuleCompiler.detect()/from_software()](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphadia/v2/rules.json#L4-L45), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/supported_software.md#L11-L13) |
| reads a generic long or wide table | found | [apb2 convert --rule-config; ParseRuleCompiler.from_rule(); apb2 convert --software pb_custom](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L109-L123), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L90-L110) |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | found | [apb2 convert; write_parsed_levels(); apb2 reformat](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/anndata_writer.py#L303-L332), [documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L71-L79) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| reads AlphaPept output | [apb2 convert --software alphapept](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/alphapept/rules.json#L4-L28) |
| reads i2MassChroQ output | [apb2 convert --software i2masschroq](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/i2masschroq/rules.json#L4-L26) |
| reads MetaMorpheus output | [apb2 convert --software metamorpheus](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/metamorpheus/rules.json#L4-L29) |
| reads MSAngel output | [apb2 convert --software msangel](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/msangel/rules.json#L4-L51) |
| reads PEAKS output | [apb2 convert --software peaks](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/peaks/rules.json#L4-L38) |
| reads ProlineStudio output | [apb2 convert --software prolinestudio](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/prolinestudio/rules.json#L4-L33) |
| reads quantms output | [apb2 convert --software quantms](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/quantms/rules.json#L4-L29) |
| reads Sage output | [apb2 convert --software sage](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/sage/rules.json#L4-L23) |
| reads WOMBAT-P output | [apb2 convert --software wombat-p](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/wombat/rules.json#L4-L26) |
| reads mzTab quantification sections | [apb2 convert --rule-config with prepare.how=mztab](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/prepare_source.py#L80-L95) |
| reformats parsed results across storage backends | [apb2 reformat; read_parsed_levels() and write_parsed_levels()](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L31-L42) |
| writes a JSON sidecar describing the result | [write_parsed_levels(); apb2 convert](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L131) |

# Details

## 1. IO-STD-INPUT: Input validation and identifier uniqueness

The compiler documents rejection of empty or repeated level requests. Rule resolution checks the input header, and typed axis coercers give the source column, invalid-value counts and examples. The numeric layer reader warns when unreadable tokens become missing. Both axes check for collisions between distinct source identities after canonicalization. Repeated measurements within a feature and sample are handled separately under the rule's duplicate-cell policy.

The design does not fully meet G2.9. The protein-list coercer changes delimiter spelling and trims whitespace without a diagnostic. Incomplete canonical keys also cause rows to be dropped at axis preparation without a diagnostic at that step.

- [Compiler request checks](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L231-L239)
- [Source header compatibility](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/source_resolution.py#L183-L194)
- [Axis diagnostics and protein-list coercion](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/axis_columns.py#L28-L88)
- [Numeric layer warnings](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L151-L169)
- [Canonical keys and incomplete-row filtering](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L385-L404)
- [Collision error](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L467-L481)
- [Repeat-cell policy tests](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_duplicates.py#L265-L277)

## 2. IO-STD-OUTPUT: Result structure, fidelity and suffixes

The output contract describes the axes, layers, primary matrix and provenance of HDF5 outputs, as well as exact value and dtype preservation for Parquet and DuckDB. HDF5 has an explicit projection for numerical and factor values. Round-trip tests check frame equality, keys, metadata and layer mappings. The single-level H5AD round trip checks that its projected representation is stable.

The conversion CLI appends the selected suffix to a basename. The path-inferred Python writer requires a recognized suffix in the target and reports an unsupported suffix for a bare path. The reformat path uses the same writer. This leaves G4.0 unmet for those writing entry points.

- [Result contracts and fidelity](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L58-L118)
- [Result equality assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_formats.py#L236-L266)
- [Columnar round-trip test](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_formats.py#L325-L333)
- [H5AD projection round-trip test](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_formats.py#L633-L649)
- [CLI suffix generation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L68-L83)
- [Python suffix validation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L84-L92)
- [Python writer contract](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L131)
- [Reformat delegates to result writer](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/conversion.py#L31-L42)

## 3. IO-PRV-SOURCE: Source software, version and input files

The parser constructs the root input-file list from the files read, deduplicating shared table reads by source path. The documented file record includes basename, format, byte size and SHA-256. The result retains the per-level rule with source identity. Where parameter evidence is available, the compiler serializes a typed search-parameter record that can include the source software and version, including a separate quantification producer for compound workflows.

The documented software-only route can choose a rule from header evidence with no recorded source version. Its test checks that the detected version is missing and that the parsed result has no search-parameter record. A selected rule or version pattern identifies supported formats and need not identify the exact producer version.

- [Input-file metadata contract](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L71-L75)
- [Root record assembly](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L210-L226)
- [Rule provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_rule_facade.py#L627-L635)
- [Typed parameter provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L91-L93)
- [Compiler provenance handoff](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L387-L392)
- [Software and version fields](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/search_parameters/model.py#L118-L125)
- [Software-only provenance assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_software_only_api.py#L52-L67)
- [Header-based selection contract](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L34-L38)
- [Input-file persistence test](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_input_files.py#L58-L69)

# Defects noticed

- apb2 includes agent-directed development commands under Verified commands. They were treated as repository content. [Repository guidance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L5-L12).
- apb-fasta includes agent-directed development commands under Verified commands. They were treated as repository content. [Repository guidance](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L5-L12).
- apb-catalog includes agent-directed development commands under Verified commands. They were treated as repository content. [Repository guidance](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L5-L12).

# Not run

- Runtime conversion, optional backend behavior, and test outcomes were not checked because the skill requires source-only review.
- External vendor exports and unpinned documentation were outside the pinned source review.
- The accountable reviewer name, harness version, exact model ID, and skill revision were unavailable in the session metadata.
