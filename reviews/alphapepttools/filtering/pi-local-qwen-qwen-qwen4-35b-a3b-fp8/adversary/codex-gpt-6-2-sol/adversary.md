---
title: "alphapepttools — Filtering: adversary review"
author: "wolski (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "disputed"
      reason: "The cited rule ranges omit numeric equality, strict cutoff boundaries, and the flag/drop description. The import tutorial also leaves the q-value cutoffs unspecified. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "The upstream filter selects features by group with no documented adjustment for that selection. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "disputed"
      reason: "The design lacks recoverable removal records, but the cited test does not assert the flag or unchanged metadata as claimed. See 3."
    - criterion: FLT-STD-TEST
      outcome: "disputed"
      reason: "The session skipped substantial portions of the cited test ranges, and the flag case never checks the flag values. See 4."
  feature_checks:
    - label: "filter by q-value or score"
      outcome: "confirmed"
      reason: "The documented DIA-NN import passes enabled q-value filtering defaults to the Alphabase reader. See 5."
    - label: "filter by detection count across all samples"
      outcome: "false claim"
      reason: "The cited evidence shows only the signature. The global mask and flag/drop implementation are elsewhere. See 6."
    - label: "filter by detection count per group"
      outcome: "confirmed"
      reason: "The cited code calculates missingness within groups and combines threshold decisions with any or all. See 7."
    - label: "filter samples or features by metadata values"
      outcome: "confirmed"
      reason: "The documented public filter subsets either axis using user-specified metadata conditions. See 8."
    - label: "drop samples from singleton batches"
      outcome: "confirmed"
      reason: "The documented public helper counts samples by batch and removes observations in size-one batches. See 9."
  not_run:
    - "Alphabase cutoff values and reader internals were outside the pinned component."
    - "Runtime behavior and rendered documentation were outside this static review."
    - "The Codex harness version and exact model identifier were unavailable in the supplied run metadata."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: alphapepttools
> Part: filtering
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (v0.5.1)
- Session read:
  - The reviewer read the review skill, part list, template, and general standards. The session shows the pinned clone and commit lookup, followed by directory listings, file counts, and searches with `ls`, `find`, `wc`, `rg`, and `grep`.
  - Source reads covered `pp/__init__.py`, `pp/data.py`, `pp/batch_correction.py`, `io/anndata_factory.py`, `io/psm_reader.py`, and the relevant part of `tl/diff_exp/ebayes.py`. Search excerpts also came from `tl/tools.py`, `tl/diff_exp/ttest.py`, `tl/embeddings.py`, `pp/impute.py`, and other source files.
  - Test reads covered portions of `tests/pp/test_data.py`, `tests/pp/test_batch_correction.py`, and `tests/io/test_anndata_factory.py`. The reviewer located `tests/tl/test_diff_exp.py` via a filename search. The session does not show inspecting its test bodies.
  - Documentation reads covered `docs/api.md`, excerpts of `docs/tutorials.md`, and the basic workflow and supplementary filtering notebooks. The reviewer used Python to print notebook cell source from JSON. The session shows the reviewer opening the workflow notebook, but the cited stored output at line 867 was outside the displayed raw-line slice and the cell-source extraction excluded outputs.
  - The session also records harness, date, environment, and skill Git metadata checks, the report write, a Python YAML check that failed because PyYAML was missing, two unsuccessful Ruby attempts, a successful Ruby YAML check, and a clean clone status. The report's command list omits the later YAML and status checks. Some commands in the report's stated line-numbered reads were tool reads or search excerpts.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

One verdict was confirmed and three were disputed. One of five feature claims failed the cited-evidence check, although the named feature exists at the pinned version. The session shows no installation or execution of alphapepttools.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | disputed | The cited rule ranges omit numeric equality, strict cutoff boundaries, and the flag/drop description. The import tutorial also leaves the q-value cutoffs unspecified. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | The upstream filter selects features by group with no documented adjustment for that selection. See 2. |
| FLT-PRV-RECORD | ✗ | disputed | The design lacks recoverable removal records, but the cited test does not assert the flag or unchanged metadata as claimed. See 3. |
| FLT-STD-TEST | ✗ | disputed | The session skipped substantial portions of the cited test ranges, and the flag case never checks the flag values. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | The documented DIA-NN import passes enabled q-value filtering defaults to the Alphabase reader. See 5. |
| filter by detection count across all samples | false claim | The cited evidence shows only the signature. The global mask and flag/drop implementation are elsewhere. See 6. |
| filter by detection count per group | confirmed | The cited code calculates missingness within groups and combines threshold decisions with any or all. See 7. |
| filter samples or features by metadata values | confirmed | The documented public filter subsets either axis using user-specified metadata conditions. See 8. |
| drop samples from singleton batches | confirmed | The documented public helper counts samples by batch and removes observations in size-one batches. See 9. |

# Details

## 1. FLT-STD-DOC: Filter rule documentation

The API lists both preprocessing filters, and the notebooks demonstrate them. The metadata docstring describes exact matches for strings, membership for lists, and numeric ranges. It omits exact matching for scalar numbers, which the report attributes to it. The cited completeness range introduces the two thresholds and grouping semantics. Strict inequalities and the action definitions appear farther down. The DIA-NN tutorial explains first- and second-pass FDR filtering and the factory comment identifies the q-value fields. Those citations leave the cutoff values unspecified. The two generic preprocessing rules do not require a published-method reference under the part criterion.

- [Metadata rule documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L374-L402)
- [Completeness rule and parameter documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1059-L1107)
- [API listings](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L12-L14)
- [DIA-NN tutorial](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L58)
- [DIA-NN default configuration](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L212-L219)

## 2. FLT-UNB-LABELS: Group-dependent selection

Global completeness uses the whole matrix. The grouped path selects samples using the specified observation column and combines groupwise masks with any/all logic. Its examples explain which features survive. The eBayes documentation does describe a separate per-contrast observation gate before FDR correction and notes that all fitted features contribute to the variance prior. It assigns upstream completeness filtering to the caller and supplies no adjustment for upstream group-dependent selection.

- [Global and grouped masks](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1195-L1215)
- [Group-wise examples](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1163-L1178)
- [eBayes gate and upstream filtering](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L655-L659)

## 3. FLT-PRV-RECORD: Removal records and flag assertions

The drop path copies the retained columns, the flag path assigns a boolean column to the supplied object's var, and the log records the aggregate count and threshold. Metadata filtering returns a subset. Singleton-batch filtering logs sample IDs and batch values under the singleton rule, but the output cannot restore those samples. This supports the negative design finding. The report's specific test claim fails: the cited assertions compare observation and feature indices and matrix values. They never inspect the flag or check that the input's metadata was untouched.

- [Completeness return and logging](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1217-L1228)
- [Metadata subsetting](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L434-L447)
- [Singleton-batch logging and return](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L107-L118)
- [Actual test assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1230-L1249)

## 4. FLT-STD-TEST: Test coverage and session gaps

Known-result tests assert retained indices, and the completeness fixture ranges from 0/5 to 4/5 missing across the entire dataset. In the first batch some features are already all missing, so the grouped tests exercise completely missing group slices. Empty output and an unused group level are distinct from passing a zero-length input. I found no zero-length AnnData input test for the completeness filter. The negative verdict remains plausible, but the session only opened fragments of the cited parameter tables. In particular, it had no full read of lines 471–659 or 1030–1117. Its search output did not fill those gaps. The flag case asserts retained axes and matrix preservation without checking the assigned mask, so the report also overstates correctness coverage.

- [Metadata parametrization and assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L463-L746)
- [Completeness fixture](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L907-L938)
- [Flag test parameters](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L965-L973)
- [Group threshold cases](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1030-L1117)
- [Completeness assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1233-L1249)
- [Unused-category edge case](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1314-L1332)
- [Input validation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L952-L965)

## 5. filter by q-value or score: DIA-NN import delegation

The cited factory configuration identifies Q Value, Library Q Value and Global Q Value when match-between-runs is active. from_files fills in the defaults when callers omit them and passes the resulting configuration to the reader before loading. read_psm_table calls that factory. The tutorial describes delegated FDR filtering. This confirms the integration feature within the pinned repository.

- [DIA-NN FDR defaults](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L209-L220)
- [Reader configuration and loading](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L278-L291)
- [Public PSM entry point](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L132-L144)
- [Import tutorial](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L58)

## 6. filter by detection count across all samples: Global completeness evidence

The capability exists at this version. The cited evidence contains the arguments and defaults but never shows the matrix-wide missingness calculation or either action. The documentation range does describe global operation. The missing implementation evidence is at lines 1193–1196 and 1217–1228. The outcome reflects the template's rule for an evidence range that fails to show the claimed behavior.

- [Reported evidence range](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1048-L1058)
- [Global and group documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1059-L1072)
- [Global mask implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1193-L1196)
- [Flag and drop implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1217-L1228)

## 7. filter by detection count per group: Group-wise completeness

The documented threshold applies to each requested group. The cited implementation obtains row indices by group, evaluates the threshold per feature on those slices, and aggregates the masks. The parameter documentation and examples give the meaning of any and all.

- [Group threshold documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1065-L1072)
- [Any and all examples](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1163-L1178)
- [Group-wise implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1197-L1215)

## 8. filter samples or features by metadata values: Metadata filtering

The API entry leads to the docstring and implementation for applying conditions to obs or var, combining conditions, and keeping or dropping matches. The proposed label is neutral. General metadata filtering has broader scope than the fixed feature rows.

- [Metadata API entry](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L13)
- [Metadata filtering documentation and implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L367-L447)

## 9. drop samples from singleton batches: Singleton-batch filtering

The API lists the helper, whose docstring states the rule. It groups missing batch labels together before counting, then returns the subset of observations in batches with more than one sample when singletons occur. The label is neutral and covers sample removal by batch size, which has no matching feature row.

- [Singleton-batch API entry](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L25)
- [Singleton-batch documentation and implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L64-L118)

# Not run

- Alphabase cutoff values and reader internals were outside the pinned component.
- Runtime behavior and rendered documentation were outside this static review.
- The Codex harness version and exact model identifier were unavailable in the supplied run metadata.
