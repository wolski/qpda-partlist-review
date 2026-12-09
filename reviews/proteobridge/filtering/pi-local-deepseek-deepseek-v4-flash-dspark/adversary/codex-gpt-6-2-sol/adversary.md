---
title: "proteobridge — Filtering: adversary review"
author: "wolski (AI-assisted, Codex 0.174.0 / gpt-6.2-sol)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex 0.174.0
  model: gpt-6.2-sol
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "disputed"
      reason: "APB2 documents sample allowlisting and Boolean inclusion in its annotation command. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "disputed"
      reason: "The observation filter is in scope and accepts a user-selected Boolean annotation field. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "disputed"
      reason: "The documented filter removes observations and their measurements, with partial diagnostics. See 3."
    - criterion: FLT-STD-TEST
      outcome: "disputed"
      reason: "APB2 has known-result and edge-case tests for observation selection. See 4."
  feature_checks: []
  not_run:
    - "Runtime behavior and test results were not checked because the adversary review permits source inspection only."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteobridge
> Part: filtering
> Components, each to be cloned at the given version:
> - apb2: https://github.com/anndata-omics-bridge/apb2 at 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17
> - apb-fasta: https://github.com/anndata-omics-bridge/apb-fasta at 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca
> - apb-catalog: https://github.com/anndata-omics-bridge/apb-catalog at 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`.
- Session read: The reviewer read the review skill, part list, report template, general standards, all three READMEs, APB2's `rule-based.md`, `conversion.md`, `index.md`, the opening of `test_parser.py`, and the completed report. Shell calls listed files, fetched and checked out all three pins, verified their SHAs, searched documentation, tests, and source with `grep` and `head`, and opened numbered excerpts of the READMEs, `index.md`, `rule-based.md`, `quickstart.md`, and `sample_annotation.md` with `nl -ba` and `sed -n`. All eight cited source locations were opened at the cited lines. The log has no `rg` call and does not show the reviewer opening `docs/cli.md`, despite the report's claims. It records harness and date checks, a write to `report.md`, and Python, Node and Ruby checks of the report itself. The final Ruby check parsed the YAML successfully.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Zero verdicts confirmed, four disputed, and zero false feature claims among the zero eligible feature entries. The session shows no installation or execution of component code. All three repositories contain agent-directed instructions in `AGENTS.md`, including requests to read local output-style settings, which this audit treated as repository content.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | not claimed | disputed | APB2 documents sample allowlisting and Boolean inclusion in its annotation command. See 1. |
| FLT-UNB-LABELS | not claimed | disputed | The observation filter is in scope and accepts a user-selected Boolean annotation field. See 2. |
| FLT-PRV-RECORD | not claimed | disputed | The documented filter removes observations and their measurements, with partial diagnostics. See 3. |
| FLT-STD-TEST | not claimed | disputed | APB2 has known-result and edge-case tests for observation selection. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. FLT-STD-DOC: Documented sample selection

The Filtering scope includes removing samples by rules before analysis. APB2 documents applying an annotation-membership allowlist with `--unmatched drop` and further requiring a true Boolean annotation field with `--include`. The CLI forwards both options to the annotation workflow, and the selection policy subsets the data. The cited APB2 README and index describe conversion. The cited sibling READMEs describe FASTA operations and field lookup. Those passages support their narrower descriptions, while APB2 exposes sample selection separately. The conversion documentation also describes excluding ambiguous and random-RT MetaMorpheus peaks during preparation.

- [APB2 conversion scope](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [APB2 post-conversion operations](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)
- [APB FASTA operations](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L10-L14)
- [APB Catalog field lookup](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L6)
- [Sample allowlist and Boolean inclusion](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/sample_annotation.md#L23-L35)
- [Annotation CLI](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/cli/app.py#L157-L177)
- [Vendor preparation rules](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L24-L30)
- [MetaMorpheus peak predicate](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/parserV2/joins/metamorpheus.py#L21-L29)

## 2. FLT-UNB-LABELS: Applicability to sample selection

The report correctly identifies the example at line 34. It then excludes sample subsetting even though this part covers sample removal. The built-in allowlist uses annotation membership, and the optional predicate uses a named Boolean column. The implementation assigns no special role to group or condition fields, so the filter does not directly require group labels. A caller can supply an inclusion flag derived from a group. Within the documented operation, the existence of the filter makes the criterion applicable.

- [Cited CLI example](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/sample_annotation.md#L30-L35)
- [Membership and Boolean predicates](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L58-L110)

## 3. FLT-PRV-RECORD: Selection and recovery

The cited conversion lines accurately describe flagging decoys and contaminants and interpreting declared missing-value sentinels. The separate sample selection policy removes observations and their aligned measurements and metadata. On the prolfquapp path the persisted report includes coverage counts, bounded unmatched examples, corrections and added columns. It is built from match coverage and does not serialize the selection mask or removed measurements, so these diagnostics do not establish per-item recovery.

- [Decoy and contaminant flags](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L275)
- [Missing-value threshold semantics](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L371)
- [Observation and layer subsetting](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L256-L282)
- [Selection report construction](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L209-L228)
- [Persisted report fields](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/application/policies.py#L344-L355)
- [Bounded unmatched examples](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/matching/core.py#L314-L331)
- [Prolfquapp provenance call](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/src/apb2/annotation/prolfquapp.py#L75-L91)

## 4. FLT-STD-TEST: Known results and edge cases

The cited parser docstring does describe incomplete identity as a filter. The annotation tests separately assert exact retained samples and measurements, observation-aligned metadata and pairwise subsetting, and rejection of a null matched selection flag. The MetaMorpheus test also asserts the exact surviving peak rows after the two documented exclusions. These assertions dispute the absence of filtering tests. They do not establish coverage of every empty-input or all-missing case.

- [Cited parser test docstring](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L1-L8)
- [Known selection result and null-flag edge case](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/annotation/test_annotation.py#L228-L253)
- [Known MetaMorpheus selection result](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_joins.py#L149-L167)

# Not run

- Runtime behavior and test results were not checked because the adversary review permits source inspection only.
