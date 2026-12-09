---
title: "proteobridge — Filtering: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteobridge
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "No component offers a filtering step; all cited evidence ranges show what the report says. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "With no filter there is no filter using group labels; the only label-adjacent op is sample-annotation subsetting, correctly scoped out. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "No filtering rule removes values, features or samples; the parser's validity drop-out of incomplete-key rows is documented converter mechanics, not a filter of this part. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "No filter exists to test; the cited test docstring mentions 'filter' only as parser mechanics. See 4."
  feature_checks: []
  not_run:
    - "Feature rows were not checked as features: all four report entries have status 'not found' and there are no new features, which the skill excludes from feature checks. Their 'not found' status was instead treated as counter-evidence hunting under the verdicts."
    - "The report's Method claims docs/cli.md was read; the session shows no read of that file (it exists and contains no filtering option, so no verdict is affected)."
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

- Components cloned: apb2 at `5d66eaa34d14fdcaf41c24f6d0b52debf821dd17`, apb-fasta at `2581d05ed7ca405c5a1bdfb0ea76614c36b63fca`, apb-catalog at `3b6ab5e10e320d78d322dcf6b3aa8bf26faf8cdc` (all `git rev-parse HEAD` verified)
- Session read: the pi session shows the reviewer read the qpda-review skill files, cloned the three components at the pinned commits, then read or viewed with `nl`/`grep`/`rg` only: apb2 `README.md`, `docs/index.md`, `docs/rule-based.md`, `docs/conversion.md`, `docs/quickstart.md` (partial, lines 124-145), `docs/sample_annotation.md` (lines 32-36), `docs/cli.md` not opened, `tests/parserV2/test_parser.py`, `src/apb2/cli` sources, `parserV2/parse_quant/parser.py` and `operations.py`; apb-fasta `README.md` and source/docs greps; apb-catalog `README.md` and source/docs greps; and ran only read-only inspections plus YAML validation of its own report. No tool code was installed or executed; no instructions addressed to reviewers or AI agents were found in the repositories.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four "not claimed" verdicts are confirmed: none of the three components offers a filtering step that removes precursors, peptides, proteins or samples by q-value, score, peptide count or detection count, and every evidence link the report cites shows, at the pinned commits, what the report says it shows. No false feature claims: the report found no features and proposed no new ones, so there is nothing to falsify there. One minor overstatement in the report's Method (docs/cli.md claimed as read but not opened in the session) does not affect any verdict, since that file contains no filtering option.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | not claimed | confirmed | No filter is offered anywhere in the three components, so there is no filter to document. See 1. |
| FLT-UNB-LABELS | not claimed | confirmed | No filter exists that could use group labels; the sample-annotation subsetting is outside this part. See 2. |
| FLT-PRV-RECORD | not claimed | confirmed | No filtering rule removes values, features or samples; missing-value marking and decoy flagging are not removal. See 3. |
| FLT-STD-TEST | not claimed | confirmed | No filter exists, so no filter tests against known results or edge cases. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | | The report marks all four feature rows "not found" and lists no new features; per the skill, "not found" entries are not checked as features. |

# Details

## 1. FLT-STD-DOC: no filtering step is offered, so none is documented

I re-verified both cited apb2 ranges at the pinned commit: `README.md` line 69 states "It only converts, so normalization, aggregation and statistics stay with the packages above", and `docs/index.md` lines 181-182 state "Conversion does not perform sample annotation, FASTA annotation, protein inference, or ProteoBench scoring. Run those operations explicitly after conversion." The apb2 CLI (`src/apb2/cli/app.py`) exposes only `convert`, `reformat` and `annotate`; `docs/cli.md` lists no filtering option. apb-fasta's CLI exposes `verify-peptides`, `merge-annotations` and `run`, and its documentation describes flagging and annotation (unmatched peptides keep diagnostics), not removal. apb-catalog resolves field meanings; its `filter` hits are Polars queries in its own coverage CLI, not proteomics filtering. `docs/sets.md` mentions "apb-aggregate: the proteotypic filter", but apb-aggregate is a different tool outside the reviewed components. The session opened every evidence link the report cites (README, index.md, rule-based.md, both sibling READMEs), so no verdict rests on unopened evidence. The report's Method also claims it read `docs/cli.md`, which the session does not show; that file exists and contains no filtering option, so no verdict is affected. Confirmed.

- [apb2 README, line 69](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/README.md#L69)
- [apb2 docs/index.md, lines 181-182](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/index.md#L181-L182)
- [apb2 docs/cli.md](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/cli.md)

## 2. FLT-UNB-LABELS: no filter uses group labels

With no filtering step in any component (see 1), no filter can consult group/condition/contrast labels. I confirmed the only label-adjacent operation is sample-annotation subsetting: `docs/sample_annotation.md` line 34 shows `apb2 annotate ... --unmatched drop --include include`, which drops samples (observations) by a Boolean annotation field, and `docs/cli.md` lines 61-62 document `--unmatched`/`--include` in the same annotation context. Dropping samples by annotation is not a precursor/peptide/protein filter by experimental group, and the report correctly scopes it out of this part. The session opened that file at lines 32-36. Confirmed.

- [apb2 docs/sample_annotation.md, line 34](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/sample_annotation.md#L34)

## 3. FLT-PRV-RECORD: nothing is removed by a filtering rule, so nothing is recorded

Both cited ranges check out: `docs/rule-based.md` line 371 says `missing_values` such as `"<=0"` "treats all values at or below zero as missing" (marked, not removed), and line 275 says "APB2 keeps the rows and sets both Boolean columns" for decoys and contaminants (flagged, not removed). As counter-evidence I looked for removal under other names: the parser does drop rows whose final identity key is incomplete (`parser.py` docstring lines 10-14, `docs/architecture_converter.md` line 71 "An incomplete final key removes its row and any layer cells pointing to it"), and `docs/result_io.md` line 75 records `nrows` as "data rows before any filter". I judged these documented converter validity mechanics rather than a filtering rule of this part: they remove structurally unplaceable rows during parsing, not identifications by score, detection count or a user-chosen rule, and the tool explicitly scopes itself to conversion. The report itself considered the parser case ("an incomplete identity is a filter" is parser mechanics). No value, feature or sample is removed by a filter rule, so there is no removed-item provenance to record. Confirmed.

- [apb2 docs/rule-based.md, line 371](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L371)
- [apb2 docs/rule-based.md, line 275](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/rule-based.md#L275)
- [apb2 docs/architecture_converter.md, line 71](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/docs/architecture_converter.md#L71)

## 4. FLT-STD-TEST: no filter, so no filter tests

The cited `tests/parserV2/test_parser.py` line 6 does say "an incomplete identity is a filter", within a docstring that frames it as parser mechanics ("an error, an incomplete identity is a filter, and none of the three is allowed to be mistaken for another"). I searched all three components' tests and sources for tests of a filter by q-value/score, peptide count or detection count and found none; the only "filter" occurrences in apb-fasta and apb-catalog sources are Polars `.filter()` calls internal to matching and coverage computation. With no filter offered, there are no known-result or edge-case filter tests to find. Confirmed.

- [apb2 tests/parserV2/test_parser.py, line 6](https://github.com/anndata-omics-bridge/apb2/blob/5d66eaa34d14fdcaf41c24f6d0b52debf821dd17/tests/parserV2/test_parser.py#L6)

# Not run

- The four feature rows were not checked as features: all report entries have status "not found" and `new_features` is empty, and the skill excludes "not found" and "unclear" entries from feature checks. Their correctness was instead probed as counter-evidence under the verdict checks, where nothing contradicting them was found.
- The report's claim that it read `docs/cli.md` could not be confirmed from the session (no read of that file appears); I opened it myself and it contains no filtering option, so this does not change any verdict.
- No code in any component was executed, installed or tested; only source, documentation and tests were read.