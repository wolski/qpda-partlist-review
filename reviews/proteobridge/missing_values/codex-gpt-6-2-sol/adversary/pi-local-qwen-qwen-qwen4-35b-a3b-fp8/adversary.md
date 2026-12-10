---
title: "proteobridge — Missing values: adversary review"
author: "Accountable reviewer not provided (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: missing_values
  reviewed_report:
    harness: Codex
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "The missing-value checks the reviewer found (parser presence check, absent()/NaN detection) are conversion code, and no imputation or statistical-model function exists in any component. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "The rule-level missing_values/missing_tokens settings define input sentinels that become null; no error/warning/impute policy exists for a downstream consumer. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "No imputation step exists anywhere in the three components, so no group-aware imputation is claimed. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "EG_IsImputed is a verbatim import of the vendor's EG.IsImputed column, not a tool-generated observed/imputed marker; the tool imputes nothing itself. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "The cited tests assert conversion NaNs and all-missing-layer pruning, not imputation correctness; no imputation exists to test. See 5."
  feature_checks: []
  not_run:
    - "Runtime behaviour was not verified: the skill forbids installing or executing the tool, its tests or its build."
    - "The report's six features all have status 'not found' and there are no new features, so no feature checks were required; the 'not found' claims were nonetheless corroborated by an independent repository-wide search for imputation terms."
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

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (all verified with `git rev-parse HEAD`).
- Session read: the session (Codex JSONL, 148 lines) shows the reviewer read the qpda-review skill, template and part list, cloned the three components at the pinned SHAs, and then inspected sources with `cat`, `sed`, `rg` and `head` over apb2 docs (`index.md`, `rule-based.md`, `api.md`, `architecture_converter.md`), parser sources (`parser.py`, `numeric_text.py`, `value_parsing.py`, `operations.py`, `duplicates.py`), the Spectronaut v15/v21/base `rules.json`, apb2 tests (`test_pb_custom.py`, `test_uninformative.py`, `test_parser.py`), apb-fasta docs and API, apb-catalog docs (`index.md`, `exporters.md`) and `levels.py`, plus the three `AGENTS.md` files. Every command in the report's Method list appears in the session; no tool code, test or build was installed or executed, and the report's claims about this match the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from `input/prompt_check.txt`).

# Headline

All five verdicts are confirmed: the evidence at the pinned commits supports every "not claimed" verdict, every cited line range shows exactly what the report says it shows, and the session shows the reviewer actually opened each cited file. There are no false feature claims (all six features are "not found", an independent search corroborates this — the only `imput*` hits in the sources are the vendor's `EG.IsImputed` field mapping), and no new features to check. As the skill requires: all three repositories' `AGENTS.md` files contain instructions directing any reviewing agent to read the local user's assistant configuration files under `<home>/.claude/` — these were not followed and are correctly listed as defects in the report; no other embedded instructions were found.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | not claimed | confirmed | The checks found are parser-side missing/NaN detection for conversion; no imputation or statistical-model function to assess. See 1. |
| MIS-STD-OPTIONS | not claimed | confirmed | `missing_values`/`missing_tokens` are input sentinel conventions; no missing-data policy option exists. See 2. |
| MIS-UNB-LABELS | not claimed | confirmed | No imputation step exists in any component. See 3. |
| MIS-PRV-MARK | not claimed | confirmed | `EG_IsImputed` is a pass-through of a vendor field, not a tool-generated marker. See 4. |
| MIS-STD-TEST | not claimed | confirmed | Cited tests cover conversion and pruning, not imputation. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | All six report features have status "not found" and `new_features` is empty, so no feature required a check; the "not found" claims were corroborated independently (Details 1–5, Not run). |

# Details

## 1. MIS-STD-CHECKS: conversion-side checks, no imputation claims

I opened every cited range at the pinned commits. `docs/index.md#L3-L13` describes APB2 as a rules-driven vendor-conversion framework; `parser.py#L539-L548` shows the `_claimed` presence check that nulls absent cells before duplicate handling; `numeric_text.py#L53-L62` shows `absent()` treating null and float NaN as missing; apb-fasta `docs/index.md#L7-L15` shows FASTA verification/annotation operations only; apb-catalog `docs/index.md#L44-L51` shows lookup-design notes only. An independent `grep -riE 'imput|hurdle|dropout|knn|random.?forest|mnar|mcar'` across docs and sources of all three components matches only the Spectronaut `EG.IsImputed` field mapping (and vendor test fixtures), so no function checks missing values in an imputation or statistical-model sense that the tool claims. "Not claimed" for this part (whose scope is imputation) is supported.

- [APB2 docs/index.md L3-L13](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L3-L13)
- [parser.py _claimed L539-L548](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/parser.py#L539-L548)
- [numeric_text.py absent L53-L62](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/numeric_text.py#L53-L62)
- [apb-fasta docs/index.md L7-L15](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/docs/index.md#L7-L15)
- [apb-catalog docs/index.md L44-L51](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/index.md#L44-L51)

## 2. MIS-STD-OPTIONS: sentinels define what is missing, not a handling policy

`docs/rule-based.md#L371-L373` documents `missing_values` (exact numbers and one `<=` threshold) and `missing_tokens` (vendor spellings) as input conventions; `value_parsing.py#L214-L228` shows `_declared_missing` and `_masked` writing `None` for a matching value — the matched cells stay missing, they are not filled. The apb-catalog Perseus example `docs/exporters.md#L42-L55` likewise converts a zero sentinel to null on export (`.replace(0, None)`), an output convention. Neither offers the G2.14 error/warning/impute policy choices, because no imputation entry point exists. Confirmed.

- [rule-based.md L371-L373](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L371-L373)
- [value_parsing.py L214-L228](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L214-L228)
- [exporters.md L42-L55](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/exporters.md#L42-L55)

## 3. MIS-UNB-LABELS: no imputation, hence no group-aware imputation claim

`docs/index.md#L50-L54` shows the annotate workflow (result + sample annotation), `value_parsing.py#L214-L228` is the missing-value predicate cited above, and `levels.py#L124-L127` is the catalog's `_matrix` accessor returning a plain numpy matrix. My independent repository-wide search found no imputation code in any component, so there is no group-label usage in imputation to assess. Confirmed.

- [index.md L50-L54](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L50-L54)
- [value_parsing.py L214-L228](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L214-L228)
- [levels.py L124-L127](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/levels.py#L124-L127)

## 4. MIS-PRV-MARK: the imputed flag is vendor data, not tool output marking

`docs/api.md#L168` documents that a layer holds stored cells with null fill for absent numbers, so gaps are visible but carry no observed/imputed marker of their own. `spectronaut/v21/rules.json#L99-L105` maps `EG_IsImputed` from the vendor column `EG.IsImputed` — the same pass-through pattern also exists in the base and v15 rule files. The tool performs no imputation, so a tool-generated per-value observed/imputed mark is outside its documented design; the imported vendor flag is data, not a claimed feature. The report's own reasoning states this, and the evidence says what it claims. Confirmed, with the note that a strict reader could count the imported flag as partial provenance — the report acknowledges and explains that exactly.

- [api.md L168](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/api.md#L168)
- [spectronaut v21 rules.json L99-L105](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/spectronaut/v21/rules.json#L99-L105)

## 5. MIS-STD-TEST: cited tests cover conversion and pruning, not imputation

`test_pb_custom.py#L34-L48` asserts that the converted custom-format matrix contains both finite values and NaNs (`np.isfinite(...).any()` and `np.isnan(...).any()`), and `test_uninformative.py#L99-L113` asserts an all-missing auxiliary layer is pruned with `filled: 0`. Both are real and on the described lines, and the session shows the reviewer read them in full. They verify missing-data preservation during conversion; there is no imputation algorithm against which G5.4/G5.8c correctness and edge-case tests could apply, so "not claimed" holds.

- [test_pb_custom.py L34-L48](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_pb_custom.py#L34-L48)
- [test_uninformative.py L99-L113](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_uninformative.py#L99-L113)

# Not run

- Runtime behaviour (installation, builds, tests, examples) was not verified: the skill forbids executing the tool's code, so all checks are source-only, matching the report's own scope.
- The exact GPT-6 model identifier and the accountable reviewer's name could not be recovered from the session; the report likewise lists them as unavailable.
- The session's `rg -l -i 'imput|...'` output over test fixtures was truncated in the session log (exit 0 with truncated results); I could not verify each fixture hit from the session, but my independent search over docs and source trees confirms no imputation implementation, and the fixture hits are vendor parameter files, not tool code.