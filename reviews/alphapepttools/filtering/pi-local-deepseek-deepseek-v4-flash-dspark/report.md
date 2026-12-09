---
title: "alphapepttools — Filtering: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: filtering
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Each filter is documented with its rule and the tool cites a primary reference (the preprint) for G1.0. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "filter_data_completeness accepts group_column and keep_strategy='any' (detection in at least one group) but does not document the consequence for the test or account for it (no independent filtering). See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "The 'flag' action records a per-feature boolean, but no filter records every removed value/feature/sample with the rule that removed it in a recoverable way. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Known-results tests are present (G5.4), but the empty-input and all-missing edge cases (G5.8a, G5.8c) are not tested for the completeness filter. See 4."
  features:
    - label: filter by q-value or score
      status: "found"
      implementation: "AnnDataFactory._get_reader_configuration / from_files (DIA-NN FDR filtering at import); pp.filter_by_metadata as a generic metadata filter"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/io/anndata_factory.py#L209-L220"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L58"
    - label: filter by number of peptides per protein
      status: "unclear"
      note: "No dedicated function or documentation describes a peptide-count filter. The generic pp.filter_by_metadata could filter a protein-level AnnData on a peptide_count var column when such a column is present, but the column is reader-dependent and this use is not documented."
    - label: filter by detection count across all samples
      status: "found"
      implementation: "pp.filter_data_completeness (global mode, group_column=None)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1195-L1221"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1059-L1073"
    - label: filter by detection count per group
      status: "found"
      implementation: "pp.filter_data_completeness (group_column / groups / keep_strategy)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1197-L1215"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1086-L1100"
  new_features:
    - label: filter by arbitrary metadata (categorical values or numeric ranges)
      implementation: "pp.filter_by_metadata"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L367-L447"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/supplementary/supplementary_01_filtering_demo.ipynb#L85"
    - label: drop samples in singleton batches
      implementation: "pp.drop_singleton_batches"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/batch_correction.py#L64-L118"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/batch_correction.py#L68-L99"
  defects:
    - summary: "Recorded notebook outputs state that filter_data_completeness dropped features with '>0.25 missing in any group', but the shown source call passes no group_column; the stored output is stale relative to the documented global call."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_03_biomarker_skin.ipynb#L355"
    - summary: "The basic-workflow tutorial records the same '>0.25 missing in any group' output while its source calls filter_data_completeness without group_column."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L867"
  not_run:
    - "The actual DIA-NN FDR filtering behaviour (filter_first_search_fdr / filter_second_search_fdr) is implemented in the external alphabase dependency, which was not cloned; only the configuration that alphapepttools forwards to the reader could be inspected."
    - "Nothing of the tool was installed or executed; tests were read, never run. All evidence is source-traced."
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

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review at 7341e1d8a615b5ce498bbdbc6b1340d7739532ad.

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445.
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` — exit 0
  - `git -C src/alphapepttools rev-parse HEAD` — exit 0, prints `a72c02b051954b2bc63b8b3abf89d58c2fad7445`
  - `grep`/`rg` searches over `src/alphapepttools/src`, `tests`, `docs` for `filter`, `q.value`, `score`, `completeness`, `peptide_count`, `singleton`, `independent filtering` — exit 0
  - `nl -ba <file>` reads of the source, test and documentation files — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

`alphapepttools` implements filtering mainly through `pp.filter_data_completeness` (detection-count / missingness filtering, global or per-group) and `pp.filter_by_metadata` (arbitrary metadata filters), and applies DIA-NN q-value/FDR filtering automatically at import. The four feature rows are unevenly covered: q-value/score and the two detection-count filters are found, while a dedicated "filter by number of peptides per protein" is absent. The filter rules and tests are documented, but group-aware filtering is not justified for the downstream test, removed items are not fully recorded, and the empty-input/all-missing edge cases are not tested.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Each filter is documented with its rule; the tool cites a primary reference (preprint) for G1.0. See 1. |
| FLT-UNB-LABELS | ✗ | `filter_data_completeness` uses group labels (`group_column`, `keep_strategy="any"`) without documenting or accounting for the test consequence. See 2. |
| FLT-PRV-RECORD | ✗ | `flag` records a per-feature boolean, but no filter records every removed item with its rule in a recoverable way. See 3. |
| FLT-STD-TEST | ✗ | Known-results tests exist, but empty-input and all-missing edge cases are not tested for the completeness filter. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [AnnDataFactory._get_reader_configuration / from_files](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/io/anndata_factory.py#L209-L220), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L58) |
| filter by number of peptides per protein | unclear | `pp.filter_by_metadata` could filter on a peptide_count var column when present, but there is no dedicated function or documentation for a peptide-count filter, and the column is reader-dependent. |
| filter by detection count across all samples | found | [pp.filter_data_completeness](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1195-L1221), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1059-L1073) |
| filter by detection count per group | found | [pp.filter_data_completeness](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1197-L1215), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1086-L1100) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter by arbitrary metadata (categorical values or numeric ranges) | [pp.filter_by_metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L367-L447) |
| drop samples in singleton batches | [pp.drop_singleton_batches](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/batch_correction.py#L64-L118) |

# Details

## 1. FLT-STD-DOC: filters are documented with their rule and the tool cites a primary reference

The three filtering capabilities are each documented with their rule. `pp.filter_data_completeness` has a detailed docstring stating that the threshold is a fraction or an absolute count, that exactly one must be given, and describing global versus per-group operation and the `keep_strategy`/`action` semantics. `pp.filter_by_metadata` documents the `filter_dict` semantics (exact string, list membership, numeric tuple ranges), the `and`/`or` logic and the `keep`/`drop` action. The DIA-NN q-value/FDR filter is described in the basic-workflow tutorial, which states that the full DIANN report is "an unfiltered table" and that `alphapepttools` handles "false-discovery-control for first and second search passes" with its AnnData factory.

For G1.0 the tool lists a primary reference: the README cites the `AlphaPeptTools` preprint. For G1.3, the terminology used by the filters (missing values, missing fraction, data completeness, keep/drop) is defined in the docstrings. These filters are generic utilities rather than implementations of a named published method, so no method-specific primary reference is required.

- [filter_data_completeness docstring (rule)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1059-L1073)
- [filter_by_metadata docstring (rule)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L374-L402)
- [DIA-NN FDR filter documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L58)
- [Primary reference (preprint)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/README.md#L123-L124)

## 2. FLT-UNB-LABELS: group-aware filtering is offered but its test consequence is not documented

`filter_data_completeness` accepts a `group_column`, a subset of `groups`, and a `keep_strategy` of `all` or `any`. With `keep_strategy="any"` this is exactly "detection in at least one group": a feature is kept if it passes the threshold in at least one group. The docstring describes the mechanical behaviour and the intended biological benefit ("retains condition-specific features"), but it does not document the consequence for the downstream test and does not account for it — there is no mention of independent filtering, of how group-based completeness selection can distort the null, or of any adjustment. A repository-wide search for "independent filtering" and related terms returned nothing in the source or documentation.

- [filter_data_completeness group parameters](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1086-L1100)
- [keep_strategy / group aggregation logic](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1197-L1215)
- [Group-wise keep_strategy examples](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1163-L1178)

## 3. FLT-PRV-RECORD: removed items are not recorded with the rule that removed them

The only mechanism that records a filter decision is `action="flag"` in `filter_data_completeness`, which writes a boolean column (`passed_threshold_missing_values`) to `adata.var` for the features that pass the threshold. This records a per-feature decision for one filter, but it does not record the removed values themselves, does not record the rule (only a boolean), and `filter_by_metadata` records nothing about what it removed. There is no per-value provenance and no general record of removed features/samples that could be recovered after a drop. The user-facing pattern of stashing data in a layer (seen in the study notebooks) copies the surviving matrix, not the removed rows/columns.

- [flag vs drop action](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L1217-L1221)
- [filter_by_metadata returns a filtered copy without recording removals](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L440-L447)

## 4. FLT-STD-TEST: known-results tests are present, but the cited edge cases are not

Both filters have correctness tests that assert expected output on fixed data. `test_filter_data_completeness` is heavily parametrised across thresholds, group-wise modes, `keep_strategy`, and invalid inputs; `test_filter_by_metadata` covers string/list/tuple filters, `and`/`or`, `keep`/`drop`, NA handling, and empty results. For G5.8a and G5.8c, however, the completeness filter is not tested with zero-length input (its validator raises on zero features, but there is no test of that branch) nor with an all-`NA` column/row — the fixture's most-incomplete feature still has one observed value. `test_filter_by_metadata` covers empty *output* (no matches, all removed), which is only part of the edge-case requirement.

- [test_filter_data_completeness](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L1219-L1249)
- [test_filter_by_metadata](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L738-L746)
- [Completeness validator (zero-feature branch, untested)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L955-L956)
- [DIA-NN FDR config forwarding test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/io/test_anndata_factory.py#L292-L303)

# Defects noticed

- The recorded output of `study_03_biomarker_skin.ipynb` states `Dropped 4484 / 9719 features with >0.25 missing in any group`, while the source cell shown just above it calls `filter_data_completeness(adata, max_missing_fraction=0.25, action="drop")` with no `group_column`; the stored output appears stale relative to the documented global call. [evidence](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_03_biomarker_skin.ipynb#L355)
- The basic-workflow tutorial records the same `drop 533 / 2162 features with >0.25 missing in any group` output while its source cell calls `filter_data_completeness` without `group_column`. [evidence](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L867)

# Not run

- The actual DIA-NN FDR filtering behaviour (the `filter_first_search_fdr` / `filter_second_search_fdr` reader options) is implemented in the external `alphabase` dependency, which was not cloned; only the configuration that `alphapepttools` forwards to the reader could be inspected.
- Nothing of the tool was installed or executed; tests were read, never run. All evidence is source-traced.
