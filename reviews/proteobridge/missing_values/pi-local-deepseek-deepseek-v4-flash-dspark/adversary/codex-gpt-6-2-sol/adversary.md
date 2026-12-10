---
title: "proteobridge — Missing values: adversary review"
author: "wolski (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "disputed"
      reason: "The cited unreadable-token test asserts null conversion only, and the cited checks do not establish user options for handling undefined values under G2.16. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "Conversion exposes missing-sentinel declarations and layer-level strictness, but no per-cell error, warning, or imputation policy selector. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "The pinned components do not implement an imputation step that could use group labels. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "disputed"
      reason: "The packaged Spectronaut rules carry an upstream per-cell imputation flag, which the reviewer did not examine. See 4."
    - criterion: MIS-STD-TEST
      outcome: "disputed"
      reason: "The cited unreadable-token test range asserts missing output but no diagnostic, even though the absence of an imputation algorithm supports the verdict itself. See 5."
  feature_checks: []
  not_run:
    - "Neither session ran the tool, tests, scripts, examples, or build. Runtime behavior and fixture outputs were assessed from source, documentation, and assertions."
    - "The Codex harness version and exact model ID were unavailable in the audit context."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteobridge
> Part: missing_values
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, and apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`. Verified each detached HEAD with `git rev-parse HEAD`.
- Session read: The pi reviewer opened its skill, part list, report template and general standards, plus `report.md` after writing and editing it. Git initialization, shallow fetch, detached checkout and hash verification are logged for all three repositories. The reviewer used `ls`, `find`, `head`, `grep`, `sort`, `nl` and `sed` for listings, searches and numbered excerpts. Repository reads included all three READMEs, APB2's `docs/{conversion,rule-based,result_io,cli}.md`, `parse_quant/{numeric_text,layer_validation,operations,value_parsing}.py`, `parse_quant/io/layer_representation.py`, and excerpts of `tests/parserV2/{test_layer_blocks,test_parser,io/test_writers}.py`. The session also records harness metadata checks via `env`, `cat` and `which`, report validation attempts via Python and a successful Ruby YAML parse, and final link and line-count checks via `grep`, `tr`, `sort`, `ls` and `wc`. All cited files were opened. The original report's repository-wide no-hit description overstates the logged extension-filtered searches, and its method omits the report-validation commands. The session shows no tool installation or execution.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts were confirmed and three were disputed. There were zero false feature claims and zero eligible feature entries because all six rows were marked `not found` and no new features were proposed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | disputed | The cited unreadable-token test asserts null conversion only, and the cited checks do not establish user options for handling undefined values under G2.16. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | Conversion exposes missing-sentinel declarations and layer-level strictness, but no per-cell error, warning, or imputation policy selector. See 2. |
| MIS-UNB-LABELS | not claimed | confirmed | The pinned components do not implement an imputation step that could use group labels. See 3. |
| MIS-PRV-MARK | not claimed | disputed | The packaged Spectronaut rules carry an upstream per-cell imputation flag, which the reviewer did not examine. See 4. |
| MIS-STD-TEST | not claimed | disputed | The cited unreadable-token test range asserts missing output but no diagnostic, even though the absence of an imputation algorithm supports the verdict itself. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. MIS-STD-CHECKS: Missing and undefined value checks

The numeric parser recognizes blanks and declared tokens for diagnostics, masks configured numeric sentinels, and checks integer layers for fractional and infinite values. Occupancy excludes null and NaN, and the representation counts infinities separately. The cited statistics range ends before the actual moment calculations on lines 232–237. The NaN-versus-blank and empty-primary-layer tests assert the stated behavior. The unreadable-token test at lines 353–365 asserts the resulting nulls only. Its name, docstring and unused `caplog` parameter do not establish a reporting assertion. The adjacent diagnostic test asserts the returned counts and examples. Under G2.16, counting nonfinite values and applying integer validation establish fixed behavior. The cited ranges do not establish user-selectable handling of undefined values generally, and the `number` branch returns its inputs before integer validation.

- [Null and NaN detection](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/numeric_text.py#L53-L62)
- [Numeric parser entry point](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L34-L66)
- [Numeric diagnostics and final layer](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L172-L202)
- [Missing masks and numeric type validation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L205-L260)
- [Layer occupancy](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/layer_validation.py#L67-L71)
- [Nonfinite counts and finite moments](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/layer_representation.py#L222-L237)
- [Rule documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L358-L373)
- [NaN and blank test](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L1055-L1072)
- [Unreadable tokens and adjacent diagnostic assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_writers.py#L353-L385)
- [Empty primary layer test](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_writers.py#L566-L573)

## 2. MIS-STD-OPTIONS: User-selectable handling

The CLI documents the explicit rule option and `--strict`. The rule config lets users choose which inputs become missing, and the layer contract controls whether effectively empty layers trigger a conversion error. Output fidelity documents what happens to missing entries. Together these support the negative verdict under G2.14 and G2.14a–c. The two companion components document FASTA annotation or catalog lookup, respectively, and the cross-component source search found no alternative per-cell policy selector.

- [Conversion CLI](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L24-L31)
- [Empty and effectively empty layers](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L114-L129)
- [Layer validation policy](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/layer_validation.py#L26-L59)
- [Output fidelity](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L99-L114)
- [Converter scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [FASTA component scope](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L6-L16)
- [Catalog component scope](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L6-L13)

## 3. MIS-UNB-LABELS: Group labels in imputation

The session shows empty results for its Python and Markdown searches. A broader search returned vendor rules and fixtures. These include the imported Spectronaut flag and an AlphaPept fixture whose random forest is under `score`. The matches establish vendor data and settings. They do not establish an APB imputation algorithm or a route for group labels to influence one. The report's verdict therefore holds despite the incomplete search description.

- [Converter scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [Imported Spectronaut flag](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L99-L107)
- [AlphaPept scoring fixture](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/vendor_params/params/alphapept_0.4.9.yaml#L108-L115)

## 4. MIS-PRV-MARK: Observed versus imputed provenance

The report's citations establish storage of missing cells and aggregate counts, leaving per-value provenance unaddressed. The shipped Spectronaut rule maps `EG.IsImputed` into the `EG_IsImputed` measurement layer, and the expected-output fixture lists it beside the quantity layer. The original session shows no inspection of that rule or fixture. This establishes a route for carrying vendor-supplied, cell-aligned imputation provenance and disputes the report's categorical dismissal. The rule does not establish that every value across vendors and levels has such a marker.

- [Result fidelity](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L99-L114)
- [Aggregate nonfinite counts](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/layer_representation.py#L222-L230)
- [Spectronaut measurement declarations](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/rules.json#L66-L107)
- [Expected Spectronaut output layers](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/data/spectronaut/expected.json#L10-L29)

## 5. MIS-STD-TEST: Imputation correctness and edge cases

G5.4 concerns correctness against expected values, and G5.8c covers all-NA or identical fields or columns. The cited all-null test asserts preservation of categorical axis metadata, and the cited parser test distinguishes NaN from a blank. The cited unreadable-token excerpt does not assert reporting. The adjacent diagnostic test has that assertion but is outside the report's cited range. This disputes the evidence as cited. The source search still supports the report's conclusion that APB implements no imputation method to test.

- [All-null axis metadata assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_writers.py#L961-L999)
- [NaN and blank preservation assertions](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L1055-L1072)
- [Unreadable-token test and separate diagnostics test](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/io/test_writers.py#L353-L385)

# Not run

- Neither session ran the tool, tests, scripts, examples, or build. Runtime behavior and fixture outputs were assessed from source, documentation, and assertions.
- The Codex harness version and exact model ID were unavailable in the audit context.
