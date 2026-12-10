---
title: "proteobridge — Transparency: adversary review"
author: "Witold E. Wolski (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "disputed"
      reason: "Numeric parsing masks individual cells and retains aggregate diagnostics, undermining the report’s basis for treating value history as inapplicable. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "disputed"
      reason: "Result metadata records conversion configuration and inputs, while the named stages are logged separately. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "disputed"
      reason: "The cited ranges support the ProteoBench attribution and contain no WOMBAT-P paper citation. See 3."
  feature_checks:
    - label: per-step provenance recording
      outcome: "false claim"
      reason: "The cited parser range assembles root input-file provenance and contains no record of individual processing stages. See 4."
    - label: machine-readable result summary
      outcome: "confirmed"
      reason: "The public writer publishes a versioned JSON summary adjacent to the result. See 5."
  not_run:
    - "Runtime behavior of the tool, tests, examples and benchmarks was outside the skill’s source-only scope."
    - "External publication contents and publications beyond those identified in the pinned checkouts were not independently checked."
    - "The exact Codex harness version and backend model identifier were unavailable."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteobridge
> Part: transparency
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
- Session read: pi’s tool calls and outputs show clone and HEAD checks, skill and reference reads, file inventories, source searches, numbered excerpts, environment and version checks, report write and reread, and clean Git status checks. Direct apb2 reads covered `README.md`, `CITATION.cff`, `docs/{cli,conversion,metadata_specification,result_io}.md`, `conversion_record.py`, `step_log.py`, `value_parsing.py`, `parser.py`, `compile.py`, `parse_rule_facade.py`, `source_resolution.py`, `prepare_source.py`, `parameters/source.py`, `io/{formats,json_representation,representation_schema}.py`, `tests/parserV2/test_conversion_record.py`, `tests/parserV2/io/test_records.py`, the benchmark README, and two benchmark script excerpts. The reviewer opened the apb-fasta and apb-catalog READMEs and apb-fasta’s `calculation/results.py` and `integration.py`, and searched the apb-catalog CLI. Every verdict citation was opened. The report-only Python YAML check failed because PyYAML was absent. The subsequent Node check tested a few strings and printed a hard-coded success for key presence.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Zero verdicts were confirmed and three were disputed, including one for a citation error. One feature claim was false and one was confirmed. The session shows no installation or execution of the reviewed tool, and the agent-directed repository instructions in apb2’s AGENTS.md were treated as source material.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | not claimed | disputed | Numeric parsing masks individual cells and retains aggregate diagnostics, undermining the report’s basis for treating value history as inapplicable. See 1. |
| TRN-PRV-STEP | ✓ | disputed | Result metadata records conversion configuration and inputs, while the named stages are logged separately. See 2. |
| TRN-STD-REPRO | not claimed | disputed | The cited ranges support the ProteoBench attribution and contain no WOMBAT-P paper citation. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| per-step provenance recording | false claim | The cited parser range assembles root input-file provenance and contains no record of individual processing stages. See 4. |
| machine-readable result summary | confirmed | The public writer publishes a versioned JSON summary adjacent to the result. See 5. |

# Details

## 1. TRN-PRV-VALUE: Rule-based masking without cell history

The cited README assigns normalization, aggregation and statistics to downstream tools. The cited numeric parser calls `_masked`, which replaces a numeric cell with null when a rule specifies a matching sentinel or threshold. The conversion record stores counts and examples for unreadable tokens and findings about omitted fields. The sidecar omits individual matrix cells. The report correctly identifies the absence of cell-level history, but its stated basis for treating the criterion as inapplicable overlooks intentional value-level masking. The session opened the cited range and the masking helper.

- [README.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [value_parsing.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L182-L228)
- [conversion_record.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/conversion_record.py#L14-L65)
- [result_io.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L52)

## 2. TRN-PRV-STEP: Stored metadata and stage logs

Root records capture input files and, when a parameter file is supplied, typed search settings. Level records describe the rule, resolved plan, and applicable preparation and sample matching. The CLI separately logs named stages including read, validation, parking and write, and offers an optional timings JSON at a user-specified path. The logger emits start and outcome messages. The persisted metadata contract lacks a complete record of those stages and their parameters. FASTA operation provenance is stored at the root. The cited range at lines 296–311 only inserts that provenance. The level records elsewhere in the file carry results, summaries and detail references.

- [metadata_specification.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L50-L73)
- [parser.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L220-L227)
- [compile.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L91-L93)
- [parse_rule_facade.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_rule_facade.py#L627-L635)
- [source_resolution.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/source_resolution.py#L227-L271)
- [prepare_source.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/prepare_source.py#L133-L140)
- [result_io.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L54)
- [cli.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L30-L35)
- [step_log.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/data/step_log.py#L30-L47)
- [integration.py](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L266-L280)
- [integration.py](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L296-L352)

## 3. TRN-STD-REPRO: Publication citation and historical benchmarks

G1.5 covers code needed to reproduce the results behind performance claims in associated publications. The cited README and citation file identify the ProteoBench preprint as prior work. The README lists WOMBAT-P as a supported input without a paper citation, and the cited citation-file range only refers to the ProteoBench preprint. The reviewer opened both ranges. The dispute concerns the report’s claim about what its sources reference. The pinned material did not identify a publication making a performance claim for the reviewed tool. The benchmarks README identifies two historical sections and documents the missing module or failed import. The session read both scripts and checked the import paths without running them. The repository provides no identified publication tie for those historical measurements.

- [README.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L71-L77)
- [CITATION.cff](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CITATION.cff#L20-L27)
- [README.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/documentation/benchmarks/README.md#L1-L3)
- [parser_v2_stages.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/documentation/benchmarks/parser_v2_stages.py#L35-L36)

## 4. per-step provenance recording: Cited range records inputs

The cited implementation assembles root input-file records and returns the parsed result and timings as separate values. The cited documentation describes root and level metadata, while execution stages appear in the CLI logs. The label overstates the cited feature. None of the existing Transparency rows for cell-level provenance, visual QC and HTML/PDF reports duplicates it.

- [parser.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L220-L227)
- [metadata_specification.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L64-L73)
- [cli.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L31-L35)

## 5. machine-readable result summary: Versioned JSON sidecar

The public writer chooses a result writer and delegates sidecar publication. The naming helper appends `.apb.json` to the artifact name. The versioned JSON contains artifact and axis metadata, layer statistics, and bounded summaries. This feature is distinct from the existing Transparency rows, including the HTML/PDF report.

- [formats.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L163)
- [json_representation.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L40-L53)
- [json_representation.py](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L164-L179)
- [result_io.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L42-L56)

# Not run

- Runtime behavior of the tool, tests, examples and benchmarks was outside the skill’s source-only scope.
- External publication contents and publications beyond those identified in the pinned checkouts were not independently checked.
- The exact Codex harness version and backend model identifier were unavailable.
