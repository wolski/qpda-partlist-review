---
title: "alphapepttools — Filtering: adversary review"
author: "Wolski (AI-assisted, pi / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: filtering
  reviewed_report:
    harness: "Codex version unavailable"
    model: GPT-6
  harness: "pi (session 01a25c42-ba07-7604-bea2-e3a5d2b25ba3)"
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "FLT-STD-DOC"
      outcome: "confirmed"
      reason: "The DIA-NN import filter names its q-value fields in a code comment but no user-facing documentation gives its cutoff or comparison rule. See 1."
    - criterion: "FLT-UNB-LABELS"
      outcome: "confirmed"
      reason: "Group-wise completeness filters by condition labels and no documentation states a consequence for the test or an adjustment. See 2."
    - criterion: "FLT-PRV-RECORD"
      outcome: "confirmed"
      reason: "Drop-mode filtering returns a slice and logs only aggregate counts; removed identifiers and rules are not recoverable from the output. See 3."
    - criterion: "FLT-STD-TEST"
      outcome: "confirmed"
      reason: "The reviewed filter tests assert known selections but contain no zero-length input case and no all-missing feature case. See 4."
  feature_checks:
    - label: "filter by number of peptides per protein"
      outcome: "confirmed"
      reason: "The tuple lower bound in _filter_by_tuple_mask is inclusive (>=) and DIA-NN protein-group tables carry a peptide_count var column. See 5."
    - label: "filter by detection count across all samples"
      outcome: "confirmed"
      reason: "filter_data_completeness with group_column=None thresholds missingness across all samples, documented with count and fraction modes. See 6."
    - label: "filter by detection count per group"
      outcome: "confirmed"
      reason: "The group-wise path with groups, keep_strategy and action is implemented and documented as claimed. See 7."
    - label: "filter samples or features by metadata"
      outcome: "confirmed"
      reason: "pp.filter_by_metadata exists, is exported, documented, and matches the neutral label; no existing part-list row covers generic metadata filtering. See 8."
    - label: "remove samples from singleton batches"
      outcome: "confirmed"
      reason: "pp.drop_singleton_batches exists, is exported, documented with the one-sample rule, and logs removed samples; no existing row covers it. See 9."
  not_run:
    - "The AlphaBase DIA-NN q-value cutoff and comparison could not be verified because AlphaBase is outside the pinned component; the report's own Not run entry stands."
    - "Notebook outputs were read as stored text; the notebooks were not executed, so stored shapes and logs could not be checked against live runs."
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

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (verified with `git rev-parse HEAD` on a fresh `--depth 1 --branch v0.5.1` clone).
- Session read: Codex session with 12 exec tool calls. All commands were read-only inspection: `git clone`, `git rev-parse`, `git status`, `rg` searches over src, tests and docs, `nl`/`sed`/`head` ranges of `pp/data.py`, `pp/batch_correction.py`, `pp/__init__.py`, `io/anndata_factory.py`, `io/psm_reader.py`, `io/pg_reader.py` (via search), `tl/diff_exp/ebayes.py`, `tests/pp/test_data.py`, `tests/pp/test_batch_correction.py`, `tests/io/test_anndata_factory.py`, the three tutorial notebooks and the filtering demo notebook, plus the skill's own partlist and standards files. No installation, build, test or notebook execution; the only file written was report.md. Every cited evidence range falls inside a range the session actually read.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt).

# Headline

All four verdicts (all ✗) are confirmed against the code and documentation at the pinned commit, and all three found features plus both proposed new features are confirmed with no false claims. The session shows only read-only inspection; the tool was never installed or executed. I found no evidence the reviewer missed: the documented filters, their tests and their logging match the report's description, and the gaps it identifies (undocumented DIA-NN q-value cutoff, undocumented label-based selection consequence, non-recoverable removal records, missing zero-length and all-missing test cases) are real at this commit.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✗ | confirmed | DIA-NN import filter's cutoff and comparison rule appear nowhere in user-facing docs; only a code comment names the q-value fields. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | Group-wise completeness uses condition columns (docstring examples use `group_column="condition"`); no doc anywhere states the consequence for testing or an adjustment. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | Drop mode returns a sliced copy and logs only the aggregate count; metadata filtering returns a bare slice; singleton removal logs IDs but stores nothing in the output. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Tests assert expected retained identifiers, including empty outputs, but no test passes a zero-length AnnData as input and no fixture has a globally all-missing feature. See 4. |

# Feature checks

The report's feature "filter by q-value or score" has status "unclear" and is not checked, per the skill. The remaining checks:

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by number of peptides per protein | confirmed | Inclusive lower bound via tuple `(n, None)` on a supplied `peptide_count` var column exists and is documented. See 5. |
| filter by detection count across all samples | confirmed | Global path in `filter_data_completeness` implements and documents the missingness threshold. See 6. |
| filter by detection count per group | confirmed | Group-wise path with `groups`, `keep_strategy`, `action` implemented and documented as claimed. See 7. |
| filter samples or features by metadata (new) | confirmed | `pp.filter_by_metadata` exists, is exported, documented; label is neutral; no part-list filtering row covers generic metadata filtering. See 8. |
| remove samples from singleton batches (new) | confirmed | `pp.drop_singleton_batches` exists, is exported, documented; no existing row covers it. See 9. |

# Details

## 1. FLT-STD-DOC: DIA-NN import filter is not documented with its rule

The completeness docstring (`filter_data_completeness`), the metadata docstring (`filter_by_metadata`) and the singleton-batch docstring all state their rules, and the ComBat entry point explains the singleton precondition in a comment. But for the DIA-NN import filter, the only place the rule appears is a code comment in `AnnDataFactory._get_reader_configuration` ("Defaults to filters by Q value, Library Q value, Global Q value if MBR is active") enabling `filter_first_search_fdr`/`filter_second_search_fdr`. The `read_psm_table` docstring says only that `**reader_kwargs` are "passed to alphabase...get_reader", and searches of `docs/` (references.md, index.md, api.md, README, tutorial_00) find no q-value cutoff or comparison rule for this import. The criterion requires each filter to be documented with its rule; a comment in the implementation of a delegated default is not user-facing documentation of the cutoff. The verdict ✗ is supported.

- [DIA-NN reader configuration](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/anndata_factory.py#L209-L220)
- [Reader docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/io/psm_reader.py#L67-L75)

## 2. FLT-UNB-LABELS: Label-based selection without a documented testing consequence

The group-wise path in `filter_data_completeness` thresholds missingness within each level of a user-supplied `adata.obs` column and combines with `any`/`all`; the docstring examples use `group_column="condition"` and describe keeping condition-specific features. The eBayes docstring explicitly delegates pre-fit completeness filtering to the caller and gates only reported fold changes, without discussing the consequence of selecting on the same labels used in the contrast, and searches for any statement of testing consequence or selection adjustment ("consequence", "independent filtering", "selection bias", "selective inference") find nothing relevant in src or docs. The verdict ✗ is supported.

- [Condition-based examples](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1163-L1178)
- [Global and group-wise masks](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1193-L1215)
- [eBayes pre-fit filtering guidance](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L659)

## 3. FLT-PRV-RECORD: No recoverable record of each removal and its rule

In `filter_data_completeness`, `action="drop"` returns `adata[:, keep_mask].copy()` and logs only `"<action> <n_dropped> / <size> features with ><threshold>"` — no removed identifiers or per-feature rule are stored in the returned object; `action="flag"` does store a Boolean, which the report acknowledges. `filter_by_metadata` returns a slice with no record of the filter expression or removed identifiers. `drop_singleton_batches` logs removed sample IDs and batch levels via `logger.info` but the returned object carries no provenance. The criterion requires every removed value, feature or sample to be recorded with the rule and recoverable; that is not met for the drop paths. The verdict ✗ is supported.

- [Completeness outputs and logging](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1217-L1228)
- [Metadata output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L434-L447)
- [Singleton batch log and output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L101-L118)

## 4. FLT-STD-TEST: No zero-length input or all-missing feature cases

The metadata test parametrization includes empty *expected outputs* (cases 3.5 and 3.7 expect `n_obs == 0`) but every input is the full fixture; no test passes a zero-length AnnData into `filter_by_metadata` or `filter_data_completeness`. The completeness fixture (features A–E) gives every feature at least one detection in the full dataset (E has one, in cell5), so there is no globally all-missing feature case; features D and E are all-missing within batch 1 only, which the report states correctly. The remaining completeness tests cover thresholds, invalid strategies, and unknown groups; `test_drop_singleton_batches` asserts remaining batch labels; the DIA-NN factory test asserts the FDR kwargs passed to a mocked reader. G5.8a (zero-length data) and G5.8c (all-NA fields) are unmet as inputs. The verdict ✗ is supported.

- [Metadata cases with empty outputs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L672-L746)
- [Completeness fixture](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L908-L937)
- [Mocked reader assertion](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L275-L292)

## 5. filter by number of peptides per protein: tuple lower bound on supplied metadata

`_filter_by_tuple_mask` (pp/data.py L315-L328) builds the mask with `feature >= lower` (inclusive) and `feature < upper` (exclusive); a `filter_dict` entry `{"peptide_count": (n, None)}` on `axis=1` therefore drops proteins below `n`, matching the part-list scope. The `filter_dict` docstring (L386-L402) documents inclusive-lower/exclusive-upper tuple semantics, and tutorial_00 shows DIA-NN protein-group output carrying a `peptide_count` var column. The report's wording "on a supplied peptide_count column, using an inclusive lower bound" and "uses existing protein metadata" is accurate; the documentation link describes the generic mechanism rather than a peptide-count-specific guide, but the cited ranges show what the report claims they show. Confirmed.

- [Tuple mask implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L315-L328)
- [peptide_count in DIA-NN pg output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_00_data_sources.ipynb#L1447-L1458)

## 6. filter by detection count across all samples: global completeness threshold

With `group_column=None`, `filter_data_completeness` computes missingness (count or fraction) across all samples and keeps features at or below the threshold (`<= max_missing`), documented at L1078-L1089 with the strict-greater-than removal rule; test cases 1.1–1.5 assert exact retained feature sets at fixed thresholds. The report's equivalence note (fixed sample count makes max-missing equivalent to min-detection) is a fair reading. Confirmed.

- [Global path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1193-L1198)
- [Threshold documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1078-L1089)

## 7. filter by detection count per group: group-wise path

The group-wise branch validates the requested groups (raising `ValueError` for unknown ones), computes per-group missingness, and combines with `keep_strategy` (`any`/`all`); the docstring at L1082-L1104 and L1096-L1100 documents `groups`, `keep_strategy` and the group-size caveat for counts, and tests 2.x/5.x assert exact per-group selections. Matches the label and the implementation string in the report. Confirmed.

- [Group-wise masks](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1198-L1219)
- [Group-wise documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1082-L1104)

## 8. New feature: filter samples or features by metadata

`pp.filter_by_metadata` (L367-L447) is exported from `pp/__init__.py`, listed in `docs/api.md`, documented with matching operators, list/tuple semantics, axes and keep/drop actions, and implemented exactly as the evidence range L434-L447 shows (mask on obs or var, optional inversion, slice return). The label is neutral. Comparing with the part-list filtering rows: they cover q-value/score, peptide count, and detection counts (global and per group); none covers generic metadata-based selection, so this is not a duplicate. Confirmed.

- [filter_by_metadata implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L434-L447)
- [filter_by_metadata documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L374-L406)

## 9. New feature: remove samples from singleton batches

`pp.drop_singleton_batches` (batch_correction.py L64-L118) is exported, documented with the one-sample rule and example, coerces NA batch levels, counts samples per batch level, and drops levels with a single sample while logging the removed sample IDs and levels. The ComBat entry point (L211-L219) documents why the rule exists. The label is neutral and no existing part-list row (filtering or technical-effect correction) covers removing samples from singleton batches. Confirmed.

- [drop_singleton_batches](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L64-L118)
- [ComBat precondition](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L211-L219)

# Not run

- The AlphaBase DIA-NN q-value cutoff, exact comparison, and row-level behavior were not verified; AlphaBase is a separate package outside the pinned component, and the report lists the same limitation.
- Notebooks were read as stored JSON only; stored outputs (shapes, log lines) could not be executed or compared against live runs.
- The harness version of the reviewed report ("Codex version unavailable") could not be established from the session file beyond `cli_version 0.174.0` in the session metadata.