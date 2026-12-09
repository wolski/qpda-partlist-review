---
title: "proteobridge — Transparency: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: transparency
  reviewed_report:
    harness: codex-cli 0.174.0
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "Sentinel masking and row filtering leave only aggregate diagnostics, and no per-cell history is stored with the result. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "Step events go to the console logger and timings to an optional separate export; no executed-step record accompanies the artifact. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "The ProteoBench preprint is cited as prior work and no checkout claims a publication result to reproduce. See 3."
  feature_checks:
    - label: "conversion input and rule provenance"
      outcome: "confirmed"
      reason: "ParseRuleCompiler.compile() exists and the stored provenance carries input files, search parameters, rule_json and plan_json as documented. See 4."
    - label: "per-level conversion diagnostics"
      outcome: "confirmed"
      reason: "ConversionEvidence.record() writes per-level findings and summary counts, described in the conversion documentation. See 5."
    - label: "compact JSON result sidecar"
      outcome: "confirmed"
      reason: "write_parsed_levels() publishes the apb2-result-representation sidecar described in result_io.md. See 6."
    - label: "conversion phase timing export"
      outcome: "confirmed"
      reason: "--timings-output writes a separate JSON file of phase timings, documented in cli.md. See 7."
    - label: "FASTA annotation provenance"
      outcome: "confirmed"
      reason: "FastaAnnotator.verify_peptides(), merge_annotations() and add_peptide_properties() exist and record operation provenance as documented. See 8."
    - label: "rule coverage reporting"
      outcome: "confirmed"
      reason: "apb-catalog check produces console, TSV or Markdown coverage output including the invocation, as shown in the README. See 9."
  not_run:
    - "The ProteoBench preprint and any external publication were not opened, so the relationship claimed in the repositories between the preprint and APB2 was assessed only from the cited repository text."
    - "No tool code was installed or executed, per the skill's ground rules; all checks are source inspection at the pinned commits."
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

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`; each verified with `git rev-parse HEAD`
- Session read: the session (Codex, 217 lines) shows the reviewer reading the review skill and templates, cloning the three components, verifying HEADs, and inspecting source with `rg` and `nl -ba` over `src/apb2` (docs `rule-based.md`, `conversion.md`, `cli.md`, `result_io.md`, `metadata_specification.md`, README, CITATION.cff, benchmarks README, AGENTS.md; parser modules `value_parsing.py`, `conversion_record.py`, `step_log.py`, `parser.py`, `source_resolution.py`, `json_representation.py`, `joins/wombat.py`, `cli/app.py`, test `test_conversion_record.py`), `src/apb-fasta` (`docs/results.md`, `src/apb_fasta/integration.py`, `api.py`, AGENTS.md) and `src/apb-catalog` (`src/apb_catalog/cli.py`, README, AGENTS.md). Every file the report cites was opened in the session. No tool installation, tests, builds or execution appear in the session.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All three verdicts are confirmed against the pinned commits, and all six proposed new features are confirmed with no false claims and no duplicates of existing part-list rows. The report's three Defects-noticed entries about AGENTS.md reply-style directives are real text at the cited lines; treated as repository content, not followed. One note: the reviewer's evidence-link discipline held — every cited blob URL was opened by the session — and nothing the tool does was executed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | Masked and dropped values leave only aggregate counts, examples and logger output; no per-value history persists with the result. See 1. |
| TRN-PRV-STEP | ✗ | confirmed | Provenance and configuration are stored, but step execution lives in console logging and an optional separate timings file, not in the output. See 2. |
| TRN-STD-REPRO | not claimed | confirmed | The ProteoBench preprint is identified as prior work in README and CITATION.cff; no checkout claims a publication result. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| conversion input and rule provenance | confirmed | Input-file and rule/plan provenance exist and are documented. See 4. |
| per-level conversion diagnostics | confirmed | Per-level findings and summary counts exist and are documented. See 5. |
| compact JSON result sidecar | confirmed | Sidecar publication exists and is documented. See 6. |
| conversion phase timing export | confirmed | `--timings-output` exists and is documented. See 7. |
| FASTA annotation provenance | confirmed | FASTA operation provenance recording exists and is documented. See 8. |
| rule coverage reporting | confirmed | `apb-catalog check` console/TSV/Markdown coverage output exists and is documented. See 9. |

# Details

## 1. TRN-PRV-VALUE: No per-value history, aggregate diagnostics only

The documented rule path treats `missing_values` thresholds (e.g. `<=0`) and `missing_tokens` as missing before duplicate resolution and in the final layer, so quantitative values can be discarded by design. The numeric parser's `collect()` emits only `cell_count`, `distinct_token_count` and up to a few `examples`, and `_numeric_layer()` applies `_masked()` without recording which cells were masked. The test at `tests/parserV2/test_conversion_record.py#L44-L66` confirms the persisted record is exactly this aggregate shape (`unreadable_numeric` counts, examples, status counts), with no per-cell history. The WOMBAT-P join drops ambiguous rows and reports only a `logger.warning` count. No imputation entry point surfaced in the documentation searched. The ✗ verdict is supported; the reviewer opened every cited file.

- [Documented missing-value rules](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L358-L373)
- [Unreadable-token diagnostics are aggregate](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L153-L169)
- [Sentinel masking without per-cell record](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L173-L193)
- [Record shape asserted by the test](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_conversion_record.py#L44-L66)
- [WOMBAT-P drop logged, not recorded](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/wombat.py#L24-L41)

## 2. TRN-PRV-STEP: Execution record does not accompany the output

The stored metadata is rich: `provenance.input_files` with sha256, typed search parameters, and per-level `rule_json`/`plan_json` (attached at `source_resolution.py#L271`). But execution tracing is separate: `logged_step()` writes step start/done lines to the loguru logger (`data/step_log.py#L29-L47`), documented in `docs/cli.md#L35` as console logging, and phase durations require the optional `--timings-output` JSON export (`cli/app.py#L137-L138`). The stored `result` in each level's record holds findings and counts (`conversion_record.py#L28-L61`), not the executed steps. The FASTA side (`results.md#L62-L66`) and the catalog Markdown invocation record (`cli.py#L168-L177`) likewise record settings and operations selected, not a complete executed-step history. The ✗ verdict is supported.

- [Stored root and level provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L68-L73)
- [Resolved plan attached to provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/source_resolution.py#L267-L272)
- [Step logging goes to the logger](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/data/step_log.py#L29-L47)
- [Console step-log documentation](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L35-L35)
- [Timings need a separate export](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L133-L139)

## 3. TRN-STD-REPRO: No publication claim in the pinned checkouts

`README.md#L71-L77` describes APB2 as based on ProteoBench and links the preprint as origin, and `CITATION.cff#L20-L26` lists it as a reference with the note "Preprint. APB's vendor parsing builds on this work" — prior work, not a claim by this code. apb-fasta and apb-catalog carry only Zenodo software-deposition DOIs and no publication references; a search for publication, preprint, manuscript, figure and reproducibility claims across the three checkouts found none, apart from the repository-internal `documentation/benchmarks/README.md`, whose conversion benchmark is explicitly a local comparison with no mapping to a publication result. The "not claimed" verdict is supported.

- [APB2's origin statement](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L71-L77)
- [Preprint cited as prior work](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CITATION.cff#L20-L26)
- [Benchmarks are local, unmapped to a publication](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/documentation/benchmarks/README.md#L33-L63)

## 4. Feature: conversion input and rule provenance

`ParseRuleCompiler` and its `compile()` exist at `compile.py#L97` and `#L365`; the cited evidence range shows `provenance={**working.provenance, PLAN_JSON_KEY: snapshot}` being attached to the parser (`source_resolution.py#L267-L272`), and `docs/metadata_specification.md#L68-L73` documents input-file records with sha256, typed search parameters, and per-level `rule_json`/`plan_json`. The label is neutral and matches the evidence. No part-list feature row covers input/rule provenance (the closest row, "per-value filtering and imputation provenance", is about per-value records, which this feature does not claim). Confirmed.

- [Plan snapshot in provenance](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/source_resolution.py#L267-L272)
- [Documented provenance fields](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L68-L73)

## 5. Feature: per-level conversion diagnostics

`ConversionEvidence.record()` at `conversion_record.py#L28-L61` produces the stored per-level record: provenance, `result` findings (unreadable numeric, uninformative fields, var disagreements, unknown mod tokens) and a summary of counts. `docs/conversion.md#L114-L123` documents exactly these per-level `result.uninformative_fields` and summary entries. The parser attaches the record per level (`parser.py#L341`, `uns=evidence.record(...)`). Label is neutral and accurate. Not a duplicate of the "per-value filtering and imputation provenance" row, which requires per-value records. Confirmed.

- [Record() builds the per-level record](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/conversion_record.py#L28-L61)
- [Documented per-level findings](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/conversion.md#L114-L123)

## 6. Feature: compact JSON result sidecar

`write_result_with_representation()` at `json_representation.py#L164-L176` writes the artifact and then publishes the matching representation; `write_parsed_levels` is exported from `apb2.api` (`api.py#L20, L85`). `docs/result_io.md#L40-L54` documents the `<artifact>.apb.json` sidecar with format `apb2-result-representation`, its quantitative summaries, and its explicit exclusion of matrix cells. The label matches. No part-list row covers a compact JSON sidecar. Confirmed.

- [Sidecar publication helper](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/json_representation.py#L164-L176)
- [Documented sidecar contents](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L40-L54)

## 7. Feature: conversion phase timing export

The CLI option `--timings-output` is defined and used at `cli/app.py#L137-L138` (the cited range L133-L139 covers it), guarded against overwriting an existing path (`app.py#L85-L86`), with `write_conversion_timings` in `cli/conversion.py`. `docs/cli.md#L31` documents it as a separate JSON file of internal compile, read, parse and write durations. The label is neutral and matches. Not covered by any existing feature row. Confirmed.

- [Timings export wiring](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L133-L139)
- [Documented option](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md#L28-L33)

## 8. Feature: FASTA annotation provenance

`FastaAnnotator.verify_peptides()` and `merge_annotations()` exist at `api.py#L81` and `#L100`, and `add_peptide_properties()` at `api.py#L137`. The cited evidence range shows `_record_operation_metadata()` writing per-operation provenance into `parsed.metadata["fasta"]["provenance"]` (`integration.py#L296-L311`), refusing duplicate operations. `docs/results.md#L62-L66` documents the source checksums, ordinals, backend and `protein_fasta_version` recorded per operation. The label is neutral and matches; no existing row covers FASTA provenance. Confirmed.

- [Operation metadata recording](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L296-L310)
- [Documented FASTA provenance](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/results.md#L62-L66)

## 9. Feature: rule coverage reporting

The cited range `cli.py#L95-L103` shows the check command dispatching TSV, Markdown or console output, and `_markdown()` (`cli.py#L159-L195`) builds a coverage page that embeds the exact `apb-catalog check ...` invocation. `README.md#L46-L52` documents the command with its `--format md/tsv`, `--fail-on` and `--with` options. The label matches the evidence. It is not a duplicate of the "analysis report (HTML or PDF)" row: this is a rule-coverage check page in Markdown/TSV, not a human-readable HTML/PDF analysis report. Confirmed.

- [Check output dispatch](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/cli.py#L95-L103)
- [Invocation embedded in the Markdown page](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/cli.py#L159-L195)
- [Documented command](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L46-L52)

# Not run

- The ProteoBench preprint and any external publication were not opened, so the relationship claimed in the repositories between the preprint and APB2 was assessed only from the cited repository text.
- No tool code was installed or executed, per the skill's ground rules; all checks are source inspection at the pinned commits.