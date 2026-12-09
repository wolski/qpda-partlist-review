---
title: "alphapepttools — Filtering: adversary review"
author: "wolski (AI-assisted, pi 1.10.3 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.10.3
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "Both filter docstrings state their rule, the tutorial describes the DIA-NN FDR filtering, and the README cites the preprint at the cited lines. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "keep_strategy='any' is group-aware filtering; no source or documentation mentions the consequence for the downstream test or any independent filtering. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "action='flag' writes only a per-feature boolean; filter_by_metadata returns a filtered copy without any record of removals. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "Known-results tests exist, but no test exercises the zero-feature validator branch or an all-missing input to the completeness filter. See 4."
  feature_checks:
    - label: filter by q-value or score
      outcome: "confirmed"
      reason: "AnnDataFactory._get_reader_configuration forwards DIA-NN first/second search FDR filtering at import, documented in the basic-workflow tutorial. See 5."
    - label: filter by detection count across all samples
      outcome: "confirmed"
      reason: "filter_data_completeness with group_column=None implements global missingness filtering, with matching docstring. See 6."
    - label: filter by detection count per group
      outcome: "confirmed"
      reason: "filter_data_completeness group_column/groups/keep_strategy implement per-group detection filtering, with matching docstring. See 6."
    - label: filter by arbitrary metadata (categorical values or numeric ranges)
      outcome: "confirmed"
      reason: "pp.filter_by_metadata exists with the documented filter_dict semantics; no existing filtering row covers generic metadata filtering. See 7."
    - label: drop samples in singleton batches
      outcome: "confirmed"
      reason: "pp.drop_singleton_batches exists with docstring and example; not covered by any filtering or technical-effect row in the part list. See 7."
  not_run:
    - "The actual DIA-NN FDR filtering behaviour is implemented in the external alphabase dependency, which was not cloned; only the configuration alphapepttools forwards to the reader could be checked."
    - "The report's 'unclear' feature row (filter by number of peptides per protein) was not checked, per the skill (only found and new features are checked)."
    - "Whether the stale notebook outputs really originate from an earlier group-aware call cannot be established from a single pinned commit; only the inconsistency between stored output and current source is verifiable."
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

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (verified with `git rev-parse HEAD`; matches the pinned commit).
- Session read: the session shows the reviewer read the qpda-review skill and part list, cloned v0.5.1, verified the commit, then read `README.md`, `docs/api.md`, `docs/tutorials.md`, `docs/references.bib`, `CITATION.cff`, `pp/__init__.py`, `pp/data.py`, `pp/batch_correction.py`, `io/anndata_factory.py`, `io/pg_reader.py`, `io/psm_reader.py`, `io/reader_columns.py`, `tests/pp/test_data.py`, `tests/pp/test_batch_correction.py`, `tests/io/test_anndata_factory.py`, and the tutorial/supplementary/study notebooks (via JSON parsing and `nl -ba` ranges), plus grep/rg searches for filter, q-value, score, completeness, peptide_count, singleton and independent-filtering terms. The reviewer installed and executed nothing; the only `python3` invocations parse notebook JSON (data inspection). Every evidence link cited in the report corresponds to a file range the session actually opened.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from input/prompt_check.txt).

# Headline

All 4 verdicts are confirmed and all 5 checked features (3 found, 2 new) are confirmed; there are no false feature claims. Every cited evidence range at the pinned commit shows exactly what the report says it shows, and the session shows the reviewer opened all cited evidence and never executed the tool. The two defects listed were also spot-checked and the cited inconsistencies exist as described.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | Docstrings document each filter's rule; tutorial describes DIA-NN FDR filtering; README cites the preprint. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | Group-aware filtering with `keep_strategy="any"` exists but its consequence for the test is nowhere documented or accounted for. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | Only `flag` records a decision (a boolean); no filter records removed items with their rule recoverably. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Known-results tests exist; zero-feature and all-missing edge cases are untested for the completeness filter. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | DIA-NN FDR filtering configured at import, documented in tutorial 01. See 5. |
| filter by detection count across all samples | confirmed | Global mode of `filter_data_completeness`, evidence and documentation ranges match. See 6. |
| filter by detection count per group | confirmed | Group mode of `filter_data_completeness`, evidence and documentation ranges match. See 6. |
| filter by arbitrary metadata (categorical values or numeric ranges) | confirmed | `filter_by_metadata` exists as described; not a duplicate of any filtering row. See 7. |
| drop samples in singleton batches | confirmed | `drop_singleton_batches` exists as described; not covered by any part-list row. See 7. |

# Details

## 1. FLT-STD-DOC: filters documented with their rule, primary reference cited

Checked at the pinned commit. `filter_data_completeness` (data.py L1059-1073) states the threshold is a fraction or absolute count, that exactly one must be given, and describes global vs per-group operation; `filter_by_metadata` (data.py L374-402) documents exact-string, list-membership and numeric-tuple-range semantics plus and/or logic and keep/drop. Tutorial 01 L58 describes the DIANN report as "an unfiltered table" and that alphapepttools "handles this filtering with its AnnData factory". README L123-124 cites the AlphaPeptTools bioRxiv preprint, satisfying G1.0 for the tool. The filters are generic utilities rather than implementations of a named published method, so the report's claim that no method-specific primary reference is required is consistent with the criterion's wording ("where it implements a published method"). The session shows the reviewer read all four cited ranges. Confirmed.

- [filter_data_completeness docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1059-L1073)
- [filter_by_metadata docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L374-L402)
- [DIA-NN FDR documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L58)
- [Primary reference](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L123-L124)

## 2. FLT-UNB-LABELS: group-aware filtering without documented test consequence

The code at data.py L1197-1215 implements per-group filtering with `keep_strategy` "any"/"all"; the docstring (L1086-1100, examples L1163-1178) describes the mechanical behaviour and the biological rationale ("Retains condition-specific features") but says nothing about the consequence for the downstream test. My own repository-wide searches for "independent filtering" (source, docs, notebooks, case-insensitive) returned nothing, matching the reviewer's search. No tutorial or study notebook using `group_column` discusses test-level consequences either. The ✗ verdict — group labels used without documenting/accounting for the consequence — is supported. Confirmed.

- [group parameters docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1086-L1100)
- [keep_strategy aggregation logic](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1197-L1215)
- [keep_strategy examples](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1163-L1178)

## 3. FLT-PRV-RECORD: removed items not recorded with the rule

At data.py L1217-1221, `action="drop"` slices the AnnData (`adata[:, keep_mask].copy()`) with no record, and `action="flag"` writes only a boolean column — no rule, no removed values. `filter_by_metadata` (L440-447) returns a filtered copy and records nothing. I also checked the other filtering entry points (`drop_singleton_batches` logs dropped samples via `logging.info`, which is not a recoverable record of removed items with their rule). The criterion "every removed value, feature or sample is recorded with the rule that removed it and can be recovered" is not met; the ✗ verdict stands. Confirmed.

- [flag vs drop](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1217-L1221)
- [filter_by_metadata returns filtered copy](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L440-L447)

## 4. FLT-STD-TEST: known-results tests present, cited edge cases untested

`test_filter_data_completeness` (test_data.py L1219-1249) is parametrised over thresholds, group modes, keep_strategy and asserts expected var/obs indices and input immutability — G5.4 satisfied. `test_filter_by_metadata` (L738-746) covers string/list/tuple, and/or, keep/drop and NA handling, including empty output. However, no test anywhere in `tests/` exercises the zero-feature validator branch (`adata.shape[1] == 0`, data.py L955-956 — grep for "has no features"/"shape[1] == 0" in tests returns nothing), and the completeness fixture (L908-937) has its most-incomplete feature E with one observed value (17), so no all-missing input is tested either. G5.8a/G5.8c unmet for this filter; the ✗ verdict is supported. Confirmed.

- [test_filter_data_completeness](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1219-L1249)
- [test_filter_by_metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L738-L746)
- [zero-feature validator branch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L955-L956)
- [completeness test fixture](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L908-L937)

## 5. filter by q-value or score: confirmed

`AnnDataFactory._get_reader_configuration` (anndata_factory.py L209-220) sets `filter_first_search_fdr=True` and `filter_second_search_fdr=True` for the diann reader, i.e. DIA-NN q-value filtering is applied at import; `from_files` forwards this configuration. The tutorial documents that the DIANN report is unfiltered and that the AnnData factory handles FDR. The test `test_get_reader_configuration_with_valid_reader_type` (test_anndata_factory.py L295-303, cited as L292-303) asserts the same configuration, and L292 asserts the reader is called with those flags. The actual filtering lives in alphabase (external, not cloned), which the report acknowledges under Not run; the label "removes identifications or values that fail a q-value or score threshold" matches the configured behaviour. Confirmed.

- [_get_reader_configuration](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/io/anndata_factory.py#L209-L220)
- [FDR config forwarding test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L292-L303)

## 6. detection count across all samples / per group: confirmed

Global mode: `group_column is None` computes missingness across all samples (data.py L1195-1196); per-group mode computes within each group and combines by keep_strategy (L1197-1215). The cited evidence ranges (L1195-1221 and L1197-1215) and documentation ranges (L1059-1073 and L1086-1100) show exactly this. The parametrised tests assert the expected kept features for both modes. Both labels match the part-list scopes. Confirmed.

- [filter_data_completeness logic](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1195-L1221)

## 7. new features: arbitrary metadata filter and singleton-batch drop

`filter_by_metadata` (data.py L367-447) implements the documented filter_dict semantics (exact string, list membership, numeric tuple ranges with inclusive-lower/exclusive-upper), and/or logic and keep/drop, and is documented in the supplementary filtering demo notebook (L85 area: "built-in function `alphapepttools.pp.filter_by_metadata`"). No existing filtering feature row covers generic metadata filtering, so it is not a duplicate. `drop_singleton_batches` (batch_correction.py L64-118) drops samples from single-sample batches, with docstring and example (L68-99) and a test in test_batch_correction.py; it is not covered by any filtering row or by the technical-effect-correction rows (which cover corrected matrices and model terms, not sample removal). Labels are neutral. Both confirmed.

- [filter_by_metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L367-L447)
- [supplementary filtering demo documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_01_filtering_demo.ipynb#L85)
- [drop_singleton_batches](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/batch_correction.py#L64-L118)

# Not run

- The actual DIA-NN FDR filtering behaviour (`filter_first_search_fdr`/`filter_second_search_fdr` implemented in the external `alphabase` dependency) was not checked; alphabase was not cloned and the tool was never installed or executed, per the skill's rules.
- The report's "unclear" feature row (filter by number of peptides per protein) was not checked, per the skill (only "found" and new features are checked).
- Whether the stale notebook outputs (study_03 L355, tutorial_01 L867, both stating "missing in any group" while the current source calls pass no `group_column`) originate from an earlier group-aware call cannot be established from the pinned commit alone; only the output/source inconsistency itself is verifiable, and it exists as described.