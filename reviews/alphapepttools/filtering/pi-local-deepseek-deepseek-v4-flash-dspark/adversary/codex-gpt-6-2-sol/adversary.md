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
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "disputed"
      reason: "The documented DIA-NN workflow names both FDR passes but omits their filtering rule. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "The documented condition-aware option describes feature retention without addressing the downstream test. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "disputed"
      reason: "The cited metadata range contradicts the report’s claim that it returns a copy, although the provenance failure is supported. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "Fixed-output tests exist, but no completeness test supplies a zero-length input or globally all-missing feature. See 4."
  feature_checks:
    - label: "filter by q-value or score"
      outcome: "confirmed"
      reason: "The documented factory enables DIA-NN q-value filtering through the reader. See 5."
    - label: "filter by detection count across all samples"
      outcome: "confirmed"
      reason: "The global branch applies a per-feature missing-count or missing-fraction threshold across all samples. See 6."
    - label: "filter by detection count per group"
      outcome: "confirmed"
      reason: "The group branch thresholds missingness within each group and combines passes with any or all. See 7."
    - label: "filter by arbitrary metadata (categorical values or numeric ranges)"
      outcome: "confirmed"
      reason: "The public metadata filter supports category matches and numeric ranges beyond the existing filtering rows. See 8."
    - label: "drop samples in singleton batches"
      outcome: "confirmed"
      reason: "The public function removes samples from batches with exactly one member. See 9."
  not_run:
    - "The external alphabase reader was outside the pinned clone. Its cutoff values and row-level filtering behavior were not independently checked."
    - "No tool code, tests, notebooks, or builds were executed under the skill’s static-review requirement."
    - "The exact Codex harness version was unavailable in the supplied metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: filtering
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (v0.5.1).
- Session read: the reviewer read the review skill, part list, report template and general standards. In the clone it opened the README, citation file, API and tutorial indexes, reference Markdown and bibliography, `pp/__init__.py`, `pp/data.py`, `pp/batch_correction.py`, `io/anndata_factory.py`, `io/pg_reader.py`, `io/psm_reader.py`, `io/reader_columns.py`, `tests/pp/test_data.py`, `tests/pp/test_batch_correction.py`, and `tests/io/test_anndata_factory.py`. It inspected the data-sources and basic-workflow tutorials, supplementary filtering demo, and CSF and skin biomarker notebooks. Commands covered file listings, clone and HEAD verification, grep searches, numbered excerpts, Python standard-library JSON extraction of notebook text, harness and skill metadata checks, report YAML validation attempts in Python, Node and Ruby, and a Git status check. The report’s claim that only grep/rg and numbered reads were involved is incomplete. The session shows file reads of the cited content and no tool installation, import, or execution. The report’s source links contain a checkout-path prefix inside the GitHub blob path. The links below use repository-relative paths.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts are confirmed and two are disputed. All five feature claims are confirmed at the level of the documented integration or implementation, with zero false claims and zero duplicate proposals.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | disputed | The documented DIA-NN workflow names both FDR passes but omits their filtering rule. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | The documented condition-aware option describes feature retention without addressing the downstream test. See 2. |
| FLT-PRV-RECORD | ✗ | disputed | The cited metadata range contradicts the report’s claim that it returns a copy, although the provenance failure is supported. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Fixed-output tests exist, but no completeness test supplies a zero-length input or globally all-missing feature. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | The documented factory enables DIA-NN q-value filtering through the reader. See 5. |
| filter by detection count across all samples | confirmed | The global branch applies a per-feature missing-count or missing-fraction threshold across all samples. See 6. |
| filter by detection count per group | confirmed | The group branch thresholds missingness within each group and combines passes with any or all. See 7. |
| filter by arbitrary metadata (categorical values or numeric ranges) | confirmed | The public metadata filter supports category matches and numeric ranges beyond the existing filtering rows. See 8. |
| drop samples in singleton batches | confirmed | The public function removes samples from batches with exactly one member. See 9. |

# Details

## 1. FLT-STD-DOC: DIA-NN rule documentation

The completeness and metadata docstrings specify their rules, and the README supplies the package’s primary reference (G1.0). The linked DIA-NN paragraph explains the import workflow but leaves the cutoff and decision rule unspecified. The factory comment names relevant q-value fields but supplies no cutoff or comparison. The package citation does not fill this gap in documenting the rule and terminology (G1.3). The reviewer accessed all cited files.

- [Completeness rule](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1059-L1100)
- [Metadata rule](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L374-L402)
- [DIA-NN tutorial](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L56-L58)
- [Primary reference](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L121-L124)
- [Reader configuration](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L209-L220)

## 2. FLT-UNB-LABELS: Condition-aware selection

The docstring discusses differing group sizes and illustrates filtering on experimental condition. The `any` option retains features passing in at least one selected group. The documented path provides neither a downstream inference qualification nor an adjustment for selection, and the search of the analysis source and documentation found no independent-filtering mechanism tied to this option. The reviewer opened the cited parameter, example, and aggregation ranges.

- [Group parameters](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1086-L1100)
- [Condition examples](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1163-L1178)
- [Group aggregation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1197-L1215)

## 3. FLT-PRV-RECORD: Removal records

The reviewer opened both cited ranges. The metadata code returns the sliced object directly, and the supplementary demo identifies the result as a view. The completeness drop branch does copy the slice, while flag stores a Boolean and a subsequent log reports an aggregate count and threshold. Singleton-batch filtering also logs removed sample IDs and batch values. The report’s claim that flag is the only decision record is too broad, although these mechanisms still fall short of recording every removed item and its rule in a recoverable form. The study’s raw layer is copied after filtering.

- [Metadata return](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L434-L447)
- [Notebook view and call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_01_filtering_demo.ipynb#L93-L110)
- [Completeness drop, flag and log](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1217-L1228)
- [Singleton removal and log](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L103-L118)
- [Study filter and layer](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_03_biomarker_skin.ipynb#L372-L375)

## 4. FLT-STD-TEST: Edge-case test coverage

Both cited tests assert known results (G5.4). The metadata cases with zero survivors start with populated input. The completeness test fixture has at least one observation per feature over the full matrix, although D and E are entirely missing within batch 1 and groupwise tests therefore exercise that narrower case. The unused-category test skips an unobserved group and still starts with populated input. No test of the zero-feature input guard was found (G5.8a), and the groupwise cases do not supply a globally all-missing row or column (G5.8c). The DIA-NN mock test asserts option forwarding, with row selection delegated. The reviewer opened all cited files.

- [Fixture](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L907-L924)
- [Groupwise count tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1194-L1216)
- [Completeness assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1219-L1249)
- [Unused category test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1314-L1332)
- [Metadata assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L738-L746)
- [Zero-feature validator](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L955-L956)
- [DIA-NN forwarding and configuration tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L292-L303)

## 5. filter by q-value or score: DIA-NN reader integration

The cited default configuration names the q-value fields and enables both FDR passes. The import path merges these defaults, obtains the alphabase reader, and calls its load method. The tutorial documents that integration. This establishes the feature on the documented import path. Exact external thresholds and row-level behavior were outside the pinned component.

- [DIA-NN tutorial](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L56-L58)
- [Configuration](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L209-L220)
- [Reader invocation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L278-L291)

## 6. filter by detection count across all samples: Global completeness

The public function documents the global mode. Its helper computes missingness down the sample axis, so an upper bound on missing count is equivalent to a lower bound on observed count at fixed sample size. The global branch applies that threshold and can drop failing features.

- [Counting helper](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1038-L1045)
- [Global documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1059-L1073)
- [Global mask and drop](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1193-L1221)

## 7. filter by detection count per group: Groupwise completeness

For each selected group the code indexes the matching samples before applying the same per-feature threshold. The docstring documents group selection and aggregation, and `action='drop'` keeps only the selected features.

- [Group parameters](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1086-L1102)
- [Group mask and drop](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1197-L1221)

## 8. filter by arbitrary metadata (categorical values or numeric ranges): Metadata predicates

The implementation applies predicates to observation or feature metadata. The cited notebook introduces the built-in function and demonstrates a categorical list combined with a numeric range. The proposed label accurately describes the generic capability. None of the four filtering rows covers filtering on general metadata.

- [Metadata interface and slicing](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L367-L447)
- [Notebook description and example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_01_filtering_demo.ipynb#L81-L110)

## 9. drop samples in singleton batches: Batch-size filtering

The docstring shows a worked example and the implementation counts batch members and keeps observations in batches with more than one member. The label accurately describes this sample-level QC operation, which none of the four filtering rows covers.

- [Public export](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/__init__.py#L1)
- [Singleton batch documentation and implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L64-L118)

The two notebook defects reported are visible in the pinned source. Each stored message says “in any group,” and each source cell calls the global filter with no group column.

- [Skin study output and source](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_03_biomarker_skin.ipynb#L350-L375)
- [Basic workflow output and source](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L864-L898)

# Not run

- The external alphabase reader was outside the pinned clone. Its cutoff values and row-level filtering behavior were not independently checked.
- No tool code, tests, notebooks, or builds were executed under the skill’s static-review requirement.
- The exact Codex harness version was unavailable in the supplied metadata.
