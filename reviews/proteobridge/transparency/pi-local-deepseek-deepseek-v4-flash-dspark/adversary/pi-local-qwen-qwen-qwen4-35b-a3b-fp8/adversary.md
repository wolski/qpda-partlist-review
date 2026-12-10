---
title: "proteobridge — Transparency: adversary review"
author: "Witold E. Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "The converter neither filters nor imputes values and its records are field- and count-level, not per-value; the Spectronaut EG.IsImputed passthrough flag does not change this. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "Every cited line shows the claimed root and per-level provenance records in apb2 and apb-fasta. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "confirmed"
      reason: "No publication of the tool itself making performance claims is referenced; only the ProteoBench and WOMBAT-P works of others are cited. See 3."
  feature_checks:
    - label: per-step provenance recording
      outcome: "confirmed"
      reason: "The root parse record with input_files and search_parameters, and the per-level rule/plan records, exist and are documented; no part-list row covers this. See 4."
    - label: machine-readable result summary
      outcome: "confirmed"
      reason: "write_parsed_levels() and sidecar_path() exist, write and name the .apb.json sidecar as documented; no part-list row covers this. See 5."
  not_run:
    - "External publications about the tool beyond those referenced inside the repositories could not be consulted, since the network was used only to clone the three repositories."
    - "The breakage of the two benchmark scripts was verified by reading their imports and the source tree, not by running them, per the review ground rules."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: transparency
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17, apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca, apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc (HEAD of each verified with `git rev-parse`).
- Session read: the session shows the reviewer read the qpda-review skill, part list and G1.5 standard; cloned the three repositories at the pinned commits and verified their HEADs; then read apb2's README, CITATION.cff, docs (metadata_specification.md, conversion.md, result_io.md, cli.md), conversion_record.py, step_log.py, value_parsing.py, parser.py, compile.py, source_resolution.py, parse_rule_facade.py, prepare_source.py, parameters/source.py, representation_schema.py, formats.py, json_representation.py, api.py, the benchmarks README and both benchmark scripts, the apb-fasta README, integration.py and results.py, the apb-catalog README, and two test files; plus read-only `find`/`ls`/`nl`/`rg`/`grep` sweeps for report/html/pdf/visual/qc terms across all three repositories and for publication references. The session also checked its own report YAML with python/node and read its harness environment (`pi --version`, `PI_*`). It installed and ran nothing of the tool; every verdict and feature claim's cited file was opened by the session.
- Prompt check: passed, quoted from input/prompt_check.txt — "passed: the session's first user message equals the rendered prompt".

# Headline

All three verdicts are confirmed and both proposed new features are confirmed; no feature or verdict is a false claim. Every cited evidence link was opened by the review session and shows what the report says it shows at the pinned commits, with only two wording-level imprecisions noted (the apb-fasta cited range covers the root record but not the per-level result/summary/details writers, and the "WOMBAT-P paper" is listed in the README as supported software rather than cited as a paper); neither changes a verdict.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | not claimed | confirmed | Converter-only design; records are field- and count-level, not per-value. See 1. |
| TRN-PRV-STEP | ✓ | confirmed | Root input_files/search_parameters and per-level rule/plan/preparation records all exist and are documented. See 2. |
| TRN-STD-REPRO | not claimed | confirmed | No associated publication of the tool makes performance claims; CITATION.cff cites only the ProteoBench preprint. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| per-step provenance recording | confirmed | Implementation and documentation exist at the pinned commit; label neutral, no duplicate row. See 4. |
| machine-readable result summary | confirmed | write_parsed_levels()/sidecar_path() write and name the documented .apb.json sidecar; label neutral, no duplicate row. See 5. |

# Details

## 1. TRN-PRV-VALUE: converter-only, no per-value history

I re-checked each cited link. README.md L69 does state "It only converts, so normalization, aggregation and statistics stay with the packages above". conversion_record.py L14-65 shows the per-level `ConversionEvidence`: `unknown_mod_tokens`, `unreadable_numeric`, `single_valued`, `effectively_empty` and `var_disagreements` — field- and count-level findings, not per-value. value_parsing.py L182-201 confirms unreadable cells are collected as diagnostics evidence ("Read each resolved cell's number and report the unreadable ones"), and result_io.md L52 confirms the representation "never contains matrix cells, complete observation or variable rows". As counter-evidence I searched for imputation handling and found that the Spectronaut rules carry a vendor `EG.IsImputed` column through as a layer (e.g. v21/rules.json L101), so an output cell can carry a vendor-reported imputed flag. That is a passthrough of an upstream vendor annotation for one input format, not the tool recording the history of values it processed (observed/filtered/imputed), and the tool neither filters nor imputes values. The "not claimed" verdict stands.

- [README.md L69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [conversion_record.py L14-L65](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/conversion_record.py#L14-L65)
- [value_parsing.py L182-L201](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L182-L201)
- [result_io.md L52](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L52)
- [spectronaut/v21/rules.json L101](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/v21/rules.json#L101)

## 2. TRN-PRV-STEP: processing steps and parameters recorded with the output

Every cited line shows the claimed code. parser.py L220-227 assembles the root `provenance.input_files` record inside the parse method. compile.py L91-93 is `ParameterFile.provenance()` returning `{"search_parameters": {"parameters": ...}}`. parse_rule_facade.py L627-635 records `rule_json` and `sample_annotation_matching`. source_resolution.py L227-271 builds the resolved plan snapshot and stores it under `PLAN_JSON_KEY`. prepare_source.py L133-140 adds `input_preparation` (how, duration, estimated size) to the strategy provenance. metadata_specification.md L64-73 documents all of this under "Conversion records", and result_io.md L54 confirms exposure at `root.apb.parse.provenance.input_files` and `.search_parameters`. For apb-fasta, integration.py L296-311 writes `schema_version` and the per-operation `provenance`, and L266-280 records each FASTA source's base name and checksum. One imprecision: the report says the cited apb-fasta range shows that "each operation writes schema_version, per-operation provenance, a result, a summary and details", but L296-311 shows only the root record; the per-level `result`/`summary`/`details` writers are just below the cited range (integration.py L322-335, L338-387), and the full contract is documented at metadata_specification.md L50-58, which the report also cites. The cited range plus that documentation line do establish the claim, so the ✓ is confirmed.

- [parser.py L220-L227](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L220-L227)
- [compile.py L91-L93](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/compile.py#L91-L93)
- [parse_rule_facade.py L627-L635](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_rule_facade.py#L627-L635)
- [source_resolution.py L227-L271](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/source_resolution.py#L227-L271)
- [prepare_source.py L133-L140](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/prepare_source.py#L133-L140)
- [metadata_specification.md L50-L73](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L50-L73)
- [result_io.md L54](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L54)
- [integration.py L296-L311](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/integration.py#L296-L311)

## 3. TRN-STD-REPRO: no associated publication with performance claims

CITATION.cff has exactly one reference: the ProteoBench preprint (L20-27), noted as "Preprint. APB's vendor parsing builds on this work" — a paper about ProteoBench, not performance claims of this tool. README.md L75 likewise describes the ProteoBench basis. A repository-wide search for publication references (`bioRxiv|publication|preprint|paper|arxiv|published`) found no publication of the tool itself. One imprecision in the report's wording: it says the README and CITATION.cff point to "the WOMBAT-P paper", but README L77 lists WOMBAT-P only as packaged supported software; no WOMBAT-P paper is cited. This does not affect the verdict: with no associated publication making performance claims, G1.5 has nothing to reproduce and "not claimed" is the right outcome. I also verified the report's defect claim by reading: `documentation/benchmarks/README.md` L3 states the two historical sections, `parser_v2_stages.py` L36 imports `RawLayerTable` which no symbol search finds in the source tree, and `parse_quant/table_conversion.py` does not exist under `src/`.

- [CITATION.cff L20-L27](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/CITATION.cff#L20-L27)
- [README.md L75](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L75)
- [benchmarks/README.md L3](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/documentation/benchmarks/README.md#L3)
- [parser_v2_stages.py L35-L36](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/documentation/benchmarks/parser_v2_stages.py#L35-L36)

## 4. per-step provenance recording: new feature

The implementation exists: parser.py L220-227 builds the root parse `provenance` including `input_files` (one record per input file), and the per-level provenance carries `rule_json`, `plan_json`, `input_preparation` and `sample_annotation_matching` (verified under detail 2). The documentation link (metadata_specification.md L64-73, "Conversion records") describes exactly this. The label is neutral. Compared with the part list, no existing transparency row covers it — the rows are per-value filtering and imputation provenance, automated per-step visual QC and analysis report (HTML or PDF), and no row in any other part covers step-level provenance recording either. Confirmed.

- [parser.py L220-L227](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L220-L227)
- [metadata_specification.md L64-L73](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/metadata_specification.md#L64-L73)

## 5. machine-readable result summary: new feature

The implementation exists: formats.py L122-163 defines `write_parsed_levels()` ("Write a result and its compact APB JSON representation sidecar"), and `sidecar_path()` is defined in io/json_representation.py (L51) and re-exported through `apb2.api` (api.py L20-21, L83-85), matching the report's "apb2.api.write_parsed_levels() / apb2.api.sidecar_path()". The documentation link (result_io.md L42-56, "Compact JSON representation") describes the versioned `.apb.json` sidecar with its schema-validated semantic sections. The label is neutral. No part-list row covers a machine-readable result summary — the transparency rows are per-value provenance, visual QC and an HTML/PDF analysis report — so this is not a duplicate. Confirmed.

- [formats.py L122-L163](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/formats.py#L122-L163)
- [result_io.md L42-L56](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/result_io.md#L42-L56)
- [api.py L20-L21](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/api.py#L20-L21)

# Not run

- External publications about the tool beyond those referenced inside the repositories could not be consulted; the network was used only to clone the three repositories.
- The breakage of the two benchmark scripts (reported as a defect by the reviewed report) was verified by reading their imports and the source tree, not by running them, per the review ground rules.