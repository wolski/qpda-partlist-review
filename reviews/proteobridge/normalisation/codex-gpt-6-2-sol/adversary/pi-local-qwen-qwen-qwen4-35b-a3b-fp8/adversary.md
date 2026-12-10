---
title: "proteobridge — Normalisation: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: normalisation
  reviewed_report:
    harness: "Codex CLI (version unavailable)"
    model: "GPT-6"
  harness: "pi 1.8.0"
  model: "Qwen/Qwen4-35B-A3B-FP8"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "No cross-sample intensity normalisation exists in any component; the cited README line assigns normalisation to downstream packages. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "The cited reader, lookup and annotation code contain no normalisation step, so there is nothing in which group labels could be used. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "Cited rules, writer and tests show separate vendor raw and normalised layers with no own normalisation transform, supporting the not-claimed verdict. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "Cited tests assert vendor-field lookup only and the cited summary is descriptive, so no normalisation algorithm is in scope. See 4."
  feature_checks: []
  not_run:
    - "Feature rows were not checked: the report lists all five features as 'not found' with no implementation claims, and the skill excludes 'not found' entries from feature checks; an independent sweep of all three repositories found no normalisation implementation, consistent with the report."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: normalisation
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (verified with `git rev-parse HEAD`).
- Session read: the session is Codex-format (`response_item` lines with `custom_tool_call` exec payloads). It shows the reviewer read the qpda-review skill and template, cloned the three components, then read only: the partlist normalisation section and general.md standards; `rg`/`nl` over the three READMEs; `rg` sweeps for normalisation-related terms; `nl`/`rg -A/-B` over apb2 `value_parsing.py`, `rules.json` (diann v2), `anndata_writer.py`, `uninformative.py`, `skills/directed-folder-imports/SKILL.md`; apb-catalog `levels.py`, `docs/getting-started.md`, `docs/sets.md`, `tests/test_catalog.py`; and apb-fasta `api.py`. No tool code was installed or executed; tests were read, not run. Every evidence link the report cites appears among the commands whose output the session shows was read.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt".

# Headline

All four verdicts are confirmed: the components contain no cross-sample intensity normalisation, so every "not claimed" verdict is supported by the code and documentation at the pinned commits, and both defects the report noticed (the incorrect abundance keys in apb-catalog `docs/sets.md` and the agent-directed instructions in apb2's bundled contributor skill, the latter treated as repository content only) reproduce at the pinned versions. No false feature claims: all five feature rows are "not found" and an independent sweep found no normalisation implementation.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | not claimed | confirmed | No normalisation method exists in any component to document; the cited README line explicitly delegates normalisation to downstream packages. See 1. |
| NRM-UNB-LABELS | not claimed | confirmed | The cited numeric-layer reader, catalog field lookup and FASTA annotation paths contain no normalisation step. See 2. |
| NRM-PRV-RAW | not claimed | confirmed | Separate raw/normalised vendor layers are retained verbatim; no own normalisation transform exists whose output could be assessed. See 3. |
| NRM-STD-TEST | not claimed | confirmed | The cited tests assert vendor-field lookup and the cited summary is descriptive; no normalisation algorithm is in scope. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | The report marks all five feature rows "not found" and proposes no new features; per the skill, "not found" entries are not checked. An independent repository-wide sweep found no normalisation implementation, consistent with the report. |

# Details

## 1. NRM-STD-DOC: no normalisation method to document

Verified all three cited links. `apb2/README.md` L63–L69 lists related packages and states at L69: "It only converts, so normalization, aggregation and statistics stay with the packages above". `apb-catalog/docs/getting-started.md` L230–L243 documents keys standing for a kind and its qualifiers (raw, run-setting and unknown normalisation of vendor values) — documentation of vendor-reported fields, not of a normalisation method. `apb-fasta/README.md` L6–L16 describes three operations: peptide verification, protein-group annotation merge and sequence-derived peptide properties. An independent `rg` sweep of all three repositories for quantile/median/mean normalisation, variance stabilisation, robust scaling, total-ion and LFQ normalisation found only vendor parameter fixtures (test data recording the vendor tool's own settings), catalog key definitions, and string normalisers for sequences and basenames. There is no method with an entry point to document. Confirmed.

- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L63-L69)
- [Catalog key documentation](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/getting-started.md#L230-L243)
- [APB FASTA operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L6-L16)

## 2. NRM-UNB-LABELS: no normalisation step to assess

Verified all four cited links. `apb2/src/apb2/parserV2/parse_quant/value_parsing.py` L172–L196 is `_numeric_layer`, which reads each resolved cell's number, masks declared missing values and validates the numeric type — a value reader, not a transform across samples. `apb-catalog/src/apb_catalog/levels.py` L203–L214 (`get`) resolves a key to a stored field and returns its matrix; L124–L130 (`_matrix`, `_layer`) returns a cached wide matrix without alteration. `apb-fasta/src/apb_fasta/api.py` L124–L134 (`annotate`) composes peptide verification and protein-group annotation merge. None of these paths normalises, so there is no step in which group labels could be used. Confirmed.

- [APB2 numeric layer reader](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/value_parsing.py#L172-L196)
- [Catalog field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/levels.py#L203-L214)
- [Catalog matrix retrieval](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/src/apb_catalog/levels.py#L124-L130)
- [FASTA annotation entry point](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/src/apb_fasta/api.py#L124-L134)

## 3. NRM-PRV-RAW: vendor raw and normalised fields retained, no own transform

Verified all four cited links. `apb2/.../vendor_parse_rules/documents/diann/v2/rules.json` L54–L84 declares `Precursor_Normalised` (source `Precursor.Normalised`), `Precursor_Quantity` (source `Precursor.Quantity`), `Ms1_Normalised` and `Ms1_Area` as separate abundance layers — vendor-reported values, mapped by name. `apb2/.../parse_quant/io/anndata_writer.py` L548–L554 writes the primary layer to `X` and the remaining layers verbatim to `layers`. `apb-catalog/docs/getting-started.md` L230–L243 documents the `intensity`, `intensity_norm_settings` and `intensity_norm_unknown` keys over those vendor fields. `apb-catalog/tests/test_catalog.py` L540–L549 asserts the DIA-NN keys resolve to the expected vendor layer names and that the raw `intensity` key returns `None` for the PEAKS fixture (which supplies only `Normalized_Area`). The criterion asks whether unnormalised values are kept alongside normalised ones; here the fields are separate vendor provenance, not an output pair of a normalisation the tool performed, so the "not claimed" verdict — there is no normalisation whose raw/normalised pair could be assessed — is supported. Confirmed.

- [DIA-NN 2.x abundance mappings](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/vendor_parse_rules/documents/diann/v2/rules.json#L54-L84)
- [AnnData matrix writer](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/io/anndata_writer.py#L548-L554)
- [Catalog raw and run-setting intensity keys](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/getting-started.md#L230-L243)
- [Catalog DIA-NN and PEAKS lookup assertions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_catalog.py#L540-L549)

## 4. NRM-STD-TEST: no normalisation algorithm to test

Verified all three cited links. `apb-catalog/tests/test_catalog.py` L540–L549 asserts key-to-field-name resolution for vendor layers, with no algorithm involved. `apb2/.../parse_quant/uninformative.py` L161–L173 is `_summary`, a six-number descriptive summary (min, quartiles, median, mean, max) of an effectively empty layer — the quantile/median/mean calls describe values, they do not normalise. `apb2/README.md` L63–L69 reconfirms the conversion-only scope. There is no correctness-testable normalisation method in scope. Confirmed.

- [Catalog abundance lookup assertions](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/tests/test_catalog.py#L540-L549)
- [APB2 descriptive summary](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/parse_quant/uninformative.py#L161-L173)
- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L63-L69)

# Defects noticed in the report — re-verified

- The apb-catalog `docs/sets.md` overview defect is real: L44 names `intensity`, `normalized_intensity`, `intensity_unknown_normalization`, while the key table at L74–L78 and `tests/test_catalog.py` L540–L560 use `intensity_norm_settings` and `intensity_norm_unknown` (the overview also omits the `intensity_ms1*` keys). See [sets.md#L42-L46](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/docs/sets.md#L42-L46).
- The apb2 contributor-skill defect is real: `skills/directed-folder-imports/SKILL.md` L183–L185 instructs "Add the concise rule to project agent instructions only after the target tree is agreed" — an agent-directed instruction to edit project guidance. Treated as repository content, not followed. See [SKILL.md#L183-L189](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/skills/directed-folder-imports/SKILL.md#L183-L189).

# Not run

- Feature-row checks: the report lists all five features as "not found" with no implementation claims and proposes no new features; the skill excludes "not found" entries from feature checks. An independent read-only sweep (`rg` over all three repositories) found no normalisation implementation, consistent with the report.
- Runtime behaviour (conversions, catalog lookups, tests) was not run, per the read-only ground rule; only source inspection and `git` were used.
- The reviewed report's harness version ("Codex CLI, version unavailable") could not be independently verified from the session.