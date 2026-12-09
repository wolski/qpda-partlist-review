---
title: "proteobridge — Filtering: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteobridge
  part: filtering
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
    - criterion: FLT-STD-DOC
      verdict: "not claimed"
      reason: "The tool offers no filtering step in this part, so there are no filters to document. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "not claimed"
      reason: "No filter in this part uses group labels, because the tool offers no filtering. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "not claimed"
      reason: "No value, feature or sample is removed by a filtering rule, so nothing is recorded. See 3."
    - criterion: FLT-STD-TEST
      verdict: "not claimed"
      reason: "No filter is offered, so there are no filter tests against known results or edge cases. See 4."
  features:
    - label: filter by q-value or score
      status: "not found"
    - label: filter by number of peptides per protein
      status: "not found"
    - label: filter by detection count across all samples
      status: "not found"
    - label: filter by detection count per group
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "No code in any component was executed, installed or tested; only source, documentation and tests were read."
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

# Skill

qpda-review, from local plugin at `<repository>/skills/qpda-review` (commit not known).

# Method

- Components cloned (all pinned commits, `git rev-parse HEAD`):
  - apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`
  - apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`
  - apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc`
- Commands run, verbatim, with exit status 0 (all succeeded):
  - `git init -q src/apb2 && git -C src/apb2 fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb2 5d66eaa34d14fdcaf41c24f6d0b52debf821dd17 && git -C src/apb2 checkout -q --detach FETCH_HEAD && git -C src/apb2 rev-parse HEAD`
  - `git init -q src/apb-fasta && git -C src/apb-fasta fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-fasta 2581d05ed7ca405c5a1bdfb0ea76614c36b63fca && git -C src/apb-fasta checkout -q --detach FETCH_HEAD && git -C src/apb-fasta rev-parse HEAD`
  - `git init -q src/apb-catalog && git -C src/apb-catalog fetch -q --depth 1 https://github.com/anndata-omics-bridge/apb-catalog 3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc && git -C src/apb-catalog checkout -q --detach FETCH_HEAD && git -C src/apb-catalog rev-parse HEAD`
  - read-only inspection with `find`, `grep`, `rg`, `nl -ba`, `head`, `sed -n`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

Proteobridge (apb2, apb-fasta, apb-catalog) is a rules-driven converter and annotation/catalog layer, not an analysis tool: apb2 turns vendor quantification tables into AnnData/MuData/Parquet/DuckDB and explicitly states it "only converts, so normalization, aggregation and statistics stay with the packages above". I searched the documentation and source of all three components for a filtering step that removes precursors, peptides, proteins or samples by q-value, score, peptide count or detection count, and found none. The four criteria are therefore "not claimed" and the four feature rows are "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | not claimed | The tool offers no filtering step in this part, so there are no filters to document. See 1. |
| FLT-UNB-LABELS | not claimed | No filter in this part uses group labels, because the tool offers no filtering. See 2. |
| FLT-PRV-RECORD | not claimed | No value, feature or sample is removed by a filtering rule, so nothing is recorded. See 3. |
| FLT-STD-TEST | not claimed | No filter is offered, so there are no filter tests against known results or edge cases. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | not found | |
| filter by number of peptides per protein | not found | |
| filter by detection count across all samples | not found | |
| filter by detection count per group | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. FLT-STD-DOC: no filters are offered, so none are documented

I read the apb2 documentation (README, `docs/index.md`, `docs/conversion.md`, `docs/rule-based.md`, `docs/quickstart.md`, `docs/cli.md`) and searched the source for a step that removes precursors, peptides, proteins or samples by q-value, score, peptide count or detection count. There is none. The tool states its scope is conversion only.

- [apb2 README, line 69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69): "It only converts, so normalization, aggregation and statistics stay with the packages above".
- [apb2 docs/index.md, lines 181-182](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182): "Conversion does not perform sample annotation, FASTA annotation, protein inference, or ProteoBench scoring. Run those operations explicitly after conversion."

The two sibling components do not add a filtering step either: apb-fasta verifies peptides against a FASTA, merges protein annotations and adds peptide properties ([apb-fasta README, lines 10-14](https://github.com/anndata-omics-bridge/apb-fasta/blob/2581d05ed7ca405c5a1bdfb0ea76614c36b63fca/README.md#L10-L14)), while apb-catalog resolves APB result field names by reviewed meaning ([apb-catalog README, line 6](https://github.com/anndata-omics-bridge/apb-catalog/blob/3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc/README.md#L6)). Neither documents any filter.

## 2. FLT-UNB-LABELS: no filter uses group labels

Because the tool offers no filtering step, there is no filter that could consult group/condition/contrast labels. The apb2 converter treats columns purely as axes, layers and var fields; it never conditions row or feature retention on an experimental group. The only label-adjacent operation I found is sample annotation subsetting (`--unmatched drop --include COLUMN` in the `annotate` command), which drops *samples* (observations) by a Boolean annotation field, not precursors, peptides or proteins by group ([apb2 docs/sample_annotation.md, line 34](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/sample_annotation.md#L34)). That is outside this part's scope, so the criterion is not claimed.

## 3. FLT-PRV-RECORD: nothing is removed by a filtering rule, so nothing is recorded

The converter records what it reads and how, but it does not apply a filtering rule that removes values, features or samples, so there is no removed-item provenance to record. Values at or below a declared threshold are *marked missing*, not removed as a filter: `missing_values` such as `"<=0"` "treats all values at or below zero as missing", applied during parsing ([apb2 docs/rule-based.md, line 371](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L371)). Decoys and contaminants are kept and flagged rather than filtered out: "APB2 keeps the rows and sets both Boolean columns" ([apb2 docs/rule-based.md, line 275](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L275)). I therefore found no value/feature/sample removed by a rule of this part.

## 4. FLT-STD-TEST: no filter, so no filter tests against known results or edge cases

I searched the apb2 test suite for tests of a filter by q-value/score, peptide count or detection count, and found none. The tests that mention "filter" concern parser mechanics (e.g. an "incomplete identity is a filter" in the parser algorithm tests, [apb2 tests/parserV2/test_parser.py, line 6](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L6)) rather than a user-facing filtering step of this part. There are no known-result or edge-case tests for such a filter because none is offered.

# Defects noticed

none

# Not run

- No code in any component was executed, installed or tested; only source, documentation and tests were read. No filter was probed for because none is offered.
