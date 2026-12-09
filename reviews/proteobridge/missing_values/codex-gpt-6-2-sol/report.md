---
title: "proteobridge — Missing values: AI-assisted part review"
author: "Accountable reviewer not provided (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: missing_values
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "not claimed"
      reason: "The documented checks belong to vendor conversion. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "not claimed"
      reason: "Rule settings define source sentinels and leave the measurements missing. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "not claimed"
      reason: "The reviewed workflow offers sample annotation and no imputation step. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "not claimed"
      reason: "The Spectronaut flag is an imported field from the vendor. See 4."
    - criterion: MIS-STD-TEST
      verdict: "not claimed"
      reason: "The relevant tests assert conversion and pruning behavior. See 5."
  features:
    - label: "matrix imputation"
      status: "not found"
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "not found"
    - label: "kNN or random-forest imputation"
      status: "not found"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "not found"
    - label: "hierarchical or within-batch imputation"
      status: "not found"
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "not found"
  new_features: []
  defects:
    - summary: "The apb2 repository’s agent instructions direct reviewers to read local assistant configuration files."
      evidence: "https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L140-L142"
    - summary: "The apb-fasta repository’s agent instructions direct reviewers to read local assistant configuration files."
      evidence: "https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L37-L39"
    - summary: "The apb-catalog repository’s agent instructions direct reviewers to read local assistant configuration files."
      evidence: "https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L83-L85"
  not_run:
    - "Tool execution, including installation, builds, tests and examples, was outside the source-only review. Runtime behavior was not verified."
    - "The harness version, exact model identifier and accountable person’s name were unavailable."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: missing_values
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
- Commands run, with exit status

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n 'missing_values|^##' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git init -q src/apb2` (exit 0)
  - `git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17` (exit 0)
  - `git -C src/apb2 checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/apb2 rev-parse HEAD` (exit 0)
  - `git init -q src/apb-fasta` (exit 0)
  - `git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca` (exit 0)
  - `git -C src/apb-fasta checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/apb-fasta rev-parse HEAD` (exit 0)
  - `git init -q src/apb-catalog` (exit 0)
  - `git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (exit 0)
  - `git -C src/apb-catalog checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/apb-catalog rev-parse HEAD` (exit 0)
  - `sed -n '83,112p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `rg -n 'G2\.1[3-6]|G5\.4|G5\.8c' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg --files src/apb2 src/apb-fasta src/apb-catalog` (exit 0)
  - `rg -in -m 5 'imput|left.censor|hurdle|dropout|nan_policy|mnar|mcar|isnan|fillna|dropna' -g '*.py' -g '*.md' -g '*.R' -g '*.rs' src` (exit 0)
  - `sed -n '374,394p;484,489p;527,535p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `rg -in 'imput|left.censor|hurdle|probabilistic.dropout|\bknn\b|random.forest|\bmnar\b|\bmcar\b' -g '*.md' -g '*.py' -g '*.toml' -g 'rules.json' src` (exit 0)
  - `rg -in 'missing|nonfinite|non.finite|\bnan\b' src/apb2/docs/conversion.md src/apb2/docs/api.md src/apb2/docs/cli.md src/apb2/docs/result_io.md src/apb2/src/apb2/parserV2/parse_quant/numeric_text.py src/apb2/src/apb2/parserV2/parse_quant/value_parsing.py src/apb2/src/apb2/parserV2/parse_quant/uninformative.py` (exit 0)
  - `nl -ba src/apb-fasta/docs/index.md` (exit 0)
  - `nl -ba src/apb-catalog/docs/index.md` (exit 0)
  - `rg -n -m 10 'agent|AI|instruction' src/apb2/AGENTS.md src/apb-fasta/AGENTS.md src/apb-catalog/AGENTS.md` (exit 0)
  - `rg -n 'missing|def |warn' src/apb2/src/apb2/parserV2/parse_quant/duplicates.py src/apb2/tests/parserV2/test_pb_custom.py src/apb2/tests/parserV2/test_uninformative.py` (exit 0)
  - `rg -n 'missingAtOrBelow|missing_at_or_below|missing_values|missing tokens|missing sentinels|EG_IsImputed' src/apb2/docs src/apb2/src/apb2/parserV2/vendor_parse_rules/schema/measurements.py src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut` (exit 0)
  - `rg -n '^(class |def )|^    def ' src/apb2/src/apb2/api.py src/apb-fasta/src/apb_fasta/api.py src/apb-catalog/src/apb_catalog/api.py` (exit 0)
  - `rg -in -m 3 'missing|\bnull\b' src/apb-fasta/docs src/apb-fasta/src src/apb-fasta/tests src/apb-catalog/docs src/apb-catalog/src/apb_catalog -g '*.md' -g '*.py'` (exit 0)
  - `rg -n 'zero|nan|fill|missing|^def ' src/apb-catalog/docs/exporters.md src/apb-catalog/src/apb_catalog/levels.py` (exit 0)
  - `rg -n '^(#|The |APB|`apb2)' src/apb2/docs/index.md` (exit 0)
  - `rg -n 'assert|^def ' src/apb2/tests/parserV2/test_pb_custom.py` (exit 0)
  - `rg -n 'run|must|never' src/apb2/AGENTS.md src/apb-fasta/AGENTS.md src/apb-catalog/AGENTS.md` (exit 0)
  - `rg -n 'missing|present\(' src/apb2/src/apb2/parserV2/parse_quant/operations.py` (exit 0)
  - `rg -n '^' src/apb-catalog/docs/exporters.md -m 62` (exit 0)
  - `rg -n 'present\(|\.parse\(|absent|missing' src/apb2/src/apb2/parserV2/parse_quant/parser.py` (exit 0)
  - `rg -n 'all.null|sentinel|missing.*cell|missing_values' src/apb2/tests/parserV2/test_parser.py` (exit 0)
  - `rg -n '^' src/apb2/src/apb2/parserV2/parse_quant/numeric_text.py -m 65` (exit 0)
  - `rg -n '^( *def | +return| +if | +raw =| +value =| +raise)' src/apb-catalog/src/apb_catalog/levels.py` (exit 0)
  - `rg -n '^' src/apb2/docs/index.md -m 20` (exit 0)
  - `rg -n -C 4 'Each placed layer row|missing_values.*lists exact|EG_IsImputed' src/apb2/docs/architecture_converter.md src/apb2/docs/rule-based.md src/apb2/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/v21/rules.json` (exit 0)
  - `rg -n -C 5 'values.present\(|values.parse\(|def _masked|def _missing_text' src/apb2/src/apb2/parserV2/parse_quant/parser.py src/apb2/src/apb2/parserV2/parse_quant/value_parsing.py` (exit 0)
  - `rg -n -C 5 'def _matrix|def single_valued|def test_pb_custom_cli_conversion|def test_an_empty_column_or_layer|A layer is held' src/apb-catalog/src/apb_catalog/levels.py src/apb2/tests/parserV2/test_pb_custom.py src/apb2/tests/parserV2/test_uninformative.py src/apb2/docs/api.md` (exit 0)
  - `rg -n -C 2 'Every reply must' src/apb2/AGENTS.md src/apb-fasta/AGENTS.md src/apb-catalog/AGENTS.md` (exit 0)
  - `rg -n -C 4 'def verify_peptides|def merge_annotations|def add_peptide_properties' src/apb-fasta/src/apb_fasta/api.py` (exit 0)
  - `rg -n '^.{0,500}$' src/apb2/tests/parserV2/test_pb_custom.py` (exit 0)
  - `rg -n -C 10 '^    assert pruned.layers.*Intensity|^    assert pruned.empty' src/apb2/tests/parserV2/test_uninformative.py` (exit 1)
  - `rg -n -C 3 'then\(None\).otherwise\(numbers\)|with_columns\(pl.when\(present' src/apb2/src/apb2/parserV2/parse_quant/value_parsing.py src/apb2/src/apb2/parserV2/parse_quant/parser.py` (exit 0)
  - `rg -l -i 'imput|hurdle|dropout|random.forest|\bknn\b' src/apb2/docs src/apb2/src src/apb2/tests src/apb-fasta/docs src/apb-fasta/src src/apb-fasta/tests src/apb-catalog/docs src/apb-catalog/src src/apb-catalog/tests` (exit 0)
  - `rg -n 'model|version' .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 16 '^def test_an_empty_column_or_layer' src/apb2/tests/parserV2/test_uninformative.py` (exit 0)
  - `rg -n -C 2 'groups|annotate' src/apb2/docs/index.md -m 8` (exit 0)
  - `rg --files .agents/skills/qpda-review` (exit 0)
- Nothing of the tool was installed or executed. Tests were read, and all evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

Proteobridge recognizes and preserves missing quantitative entries during conversion, and its Spectronaut rules can carry a vendor-supplied imputation flag. The three pinned components offer neither matrix imputation nor model-based handling of unobserved values, so all five criteria are “not claimed” and all six features are “not found”.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | not claimed | The documented checks belong to vendor conversion. See 1. |
| MIS-STD-OPTIONS | not claimed | Rule settings define source sentinels and leave the measurements missing. See 2. |
| MIS-UNB-LABELS | not claimed | The reviewed workflow offers sample annotation and no imputation step. See 3. |
| MIS-PRV-MARK | not claimed | The Spectronaut flag is an imported field from the vendor. See 4. |
| MIS-STD-TEST | not claimed | The relevant tests assert conversion and pruning behavior. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | not found | |
| left-censored imputation (e.g. down-shifted normal, minimum) | not found | |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

none

# Details

## 1. MIS-STD-CHECKS: Checks for missing and undefined values

APB2 checks for absence while parsing vendor data. The presence check replaces declared missing entries with null before duplicate handling. Numeric absence detection covers null and floating-point NaN. The converted matrix can retain missing entries for downstream consumers. The reviewed components expose conversion, FASTA annotation and catalog lookup, with no imputation or missingness model to assess under G2.13, G2.15 or G2.16.

- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L3-L13)
- [Parser presence check](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L539-L548)
- [Numeric absence check](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/numeric_text.py#L53-L62)
- [FASTA operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/index.md#L7-L15)
- [Catalog lookup design](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/index.md#L44-L51)

## 2. MIS-STD-OPTIONS: Missing-value policies

The conversion rule’s `missing_values` and `missing_tokens` identify exact numbers, an optional cutoff and vendor spellings that should become missing. The numeric mask writes null for a matching value. The catalog’s Perseus example likewise translates a zero sentinel to null. These are input and output conventions, so the G2.14 policy choices do not apply to an imputation or statistical-model entry point here.

- [Conversion rule documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L371-L373)
- [Numeric sentinel mask](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L214-L228)
- [Perseus export example](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/exporters.md#L42-L55)

## 3. MIS-UNB-LABELS: Group labels in imputation

The APB2 workflow attaches sample annotations to a parsed result. During conversion, the numeric missing-value predicate uses the measurement and rule settings. The catalog reads the resulting matrix. No imputation or downstream statistical test accounting for group-aware imputation was found in these components.

- [Sample annotation workflow](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L50-L54)
- [Numeric missingness predicate and mask](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L214-L228)
- [Catalog matrix accessor](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/levels.py#L124-L127)

## 4. MIS-PRV-MARK: Per-value imputation provenance

APB2 documents numeric gaps as null in the parsed layer and maps Spectronaut’s `EG.IsImputed` source field to `EG_IsImputed` in its v21 rule. That mapping carries upstream information. A tool-generated observed/imputed marker is outside the reviewed workflow because these components offer no imputation step.

- [Parsed layer representation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/api.md#L168)
- [Spectronaut v21 flag mapping](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/v21/rules.json#L99-L105)

## 5. MIS-STD-TEST: Imputation correctness and edge cases

The ProteoBench custom-format conversion test expects both finite intensities and NaNs in the written matrix. The pruning test expects an all-missing auxiliary measurement field to be omitted and records a filled count of zero for it. Both assertions cover handling of missing data during conversion. No imputation algorithm was found for the correctness and edge-case checks in G5.4 and G5.8c.

- [Conversion test assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_pb_custom.py#L34-L48)
- [All-missing layer and column test assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_uninformative.py#L99-L113)

# Defects noticed

- The apb2 repository’s agent instructions direct reviewers to read local assistant configuration files. [Repository agent instructions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/AGENTS.md#L140-L142)
- The apb-fasta repository’s agent instructions direct reviewers to read local assistant configuration files. [Repository agent instructions](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/AGENTS.md#L37-L39)
- The apb-catalog repository’s agent instructions direct reviewers to read local assistant configuration files. [Repository agent instructions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/AGENTS.md#L83-L85)

# Not run

- Tool execution, including installation, builds, tests and examples, was outside the source-only review. Runtime behavior was not verified.
- The harness version, exact model identifier and accountable person’s name were unavailable.
