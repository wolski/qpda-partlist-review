---
title: "msmu — Filtering: AI-assisted part review"
author: "Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: filtering
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Each filter is documented with its rule and the terminology is clarified. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "Filters can use group labels (per-group detection counts) but the consequence for the test is not documented or accounted for. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "The rule (condition and mask) is recorded but removed values/features/samples are dropped by apply_filter and not recorded in a recoverable form. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✓"
      reason: "Filters are tested against known results and all-missing edge cases; empty input is tested in calculate_missingness. See 4."
  features:
    - label: filter by q-value or score
      status: "found"
      implementation: "msmu.pp.add_filter on the 'q_value' or 'score' column (e.g. column='q_value', keep='lt', value=0.01), then msmu.pp.apply_filter"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L16-L147"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L50-L70"
    - label: filter by number of peptides per protein
      status: "found"
      implementation: "msmu.pp.add_filter on the 'count_stripped_peptide' or 'count_psm' column of the protein .var after msmu.pp.to_protein, then msmu.pp.apply_filter"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L16-L147"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L12-L22"
    - label: filter by detection count across all samples
      status: "found"
      implementation: "msmu.pp.calculate_missingness(mdata, modality=...) then msmu.pp.add_filter on 'missing_ratio' or 'n_missing' (e.g. column='missing_ratio', keep='lt', value=0.5), then msmu.pp.apply_filter"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L35-L115"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116"
    - label: filter by detection count per group
      status: "found"
      implementation: "msmu.pp.calculate_missingness(mdata, modality=..., group_obs=...) then msmu.pp.add_filter on 'missing_ratio_<level>' (e.g. column='missing_ratio_A', keep='lt', value=0.5), then msmu.pp.apply_filter"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L98"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116"
  new_features: []
  defects: []
  not_run:
    - "Nothing of msmu was installed or executed; tests and source were read only."
    - "The mkdocstrings-generated API reference pages under docs/reference/pp/ are not committed to the repository, so the docstrings in the source files were used as the API documentation instead."
    - "The tool's code was not run against example data, so the correctness of the filter behaviour in live execution was not verified beyond reading the tests."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: filtering
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from a local plugin at `<repository>/skills/qpda-review/SKILL.md` (repository URL unknown; local plugin).

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag `v0.4.5`; the annotated tag `bb13d348d3b5c53a5d0030fdc69c7203807a2514` resolved to commit `fafd424c`).
- Commands run, verbatim, with exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` — exit 0
  - `git -C src/msmu rev-parse HEAD` — exit 0, output `fafd424cfe6f96e45f34524878d6983b5c4d4d82`
  - `nl -ba src/msmu/msmu/_preprocessing/_filter.py` (and similarly `_missingness.py`, `_summarisation.py`, test files, `docs/how-it-works/filter.md`) — exit 0
  - `grep`, `find`, `sed -n` over the cloned source and docs — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu implements filtering as a two-step generic comparison filter (`add_filter` then `apply_filter`) that operates on any `.var`, `.obs`, `.varm` or `.obsm` column, with a companion `calculate_missingness` step that writes per-feature (and optionally per-group) detection/missingness counts to `.var` for use as filter columns. All four feature rows of the part are offered through this generic mechanism. The design is well documented and tested, but it records the filter *rule* without recording the removed values/features/samples in a recoverable form, and it lets filters use group labels without documenting or accounting for the consequence on the downstream test.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Each filter is documented with its rule and the terminology is clarified. See 1. |
| FLT-UNB-LABELS | ✗ | Filters can use group labels (per-group detection counts) but the consequence for the test is not documented or accounted for. See 2. |
| FLT-PRV-RECORD | ✗ | The rule (condition and mask) is recorded but removed values/features/samples are dropped by apply_filter and not recorded in a recoverable form. See 3. |
| FLT-STD-TEST | ✓ | Filters are tested against known results and all-missing edge cases; empty input is tested in calculate_missingness. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [`msmu.pp.add_filter` on `q_value`/`score`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L16-L147), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L50-L70) |
| filter by number of peptides per protein | found | [`msmu.pp.add_filter` on `count_stripped_peptide`/`count_psm`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L16-L147), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L12-L22) |
| filter by detection count across all samples | found | [`msmu.pp.calculate_missingness` + `msmu.pp.add_filter` on `missing_ratio`/`n_missing`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L35-L115), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116) |
| filter by detection count per group | found | [`msmu.pp.calculate_missingness(group_obs=...)` + `msmu.pp.add_filter` on `missing_ratio_<level>`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L98), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116) |

The "filter by number of peptides per protein" row is offered through the same documented generic filter: the protein-level `.var` exposes `count_stripped_peptide` (unique stripped peptides) and `count_psm`, written by the protein aggregator of `to_protein`, which `add_filter` can then threshold. See [the protein aggregator producing these counts](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L602-L626) and [the protein `.var` output shown in the tutorial](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-lfq.ipynb#L859-L859).

New features (no row yet): none.

# Details

## 1. FLT-STD-DOC: Each filter documented with its rule, and terminology clarified

The filtering mechanism is documented in `docs/how-it-works/filter.md`, which describes the two-step workflow, the `on` sources (`.var`/`.obs`/`.varm`/`.obsm`), the `keep` operators (`eq`, `ne`, `lt`, `le`, `gt`, `ge`, `contains`, `not_contains`), the automatic and explicit `name` handling, and the rule that missing source values never pass. The rule of each filter is thereby documented. The generic comparison filter does not implement a named published method, so the criterion's "where it implements a published method" clause does not require a primary reference for the filter itself; the software nevertheless lists primary references (a preprint in the README and MSstats/DirectLFQ references in `summarization.md`), satisfying G1.0. Statistical terminology used by the filters (`q_value`, `missing_ratio`, decoy, contaminant) is clarified in the filter/summarization docs and the `calculate_missingness` docstring, satisfying G1.3.

- [filter.md — define/apply filters, operators, missing-value rule](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L1-L98)
- [filter.md — missingness section (missing_ratio, per-group levels)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)
- [filter.md — contaminants and decoys terminology](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L118-L134)
- [calculate_missingness docstring — defines missing_ratio and per-group columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L41-L70)
- [add_filter docstring — condition semantics](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L28-L49)

## 2. FLT-UNB-LABELS: Filters can use group labels but the consequence is not documented or accounted for

The feature "filter by detection count per group" is offered: `calculate_missingness(..., group_obs=...)` writes `missing_ratio_<level>` per group in `.var`, and those columns are then used as filter columns by `add_filter` (documented in the Missingness section of `filter.md`). The `.obs` source of `add_filter` also lets a filter be defined on a group-label column (e.g. `condition`). This is exactly the "detection in at least one group" case the criterion anticipates. However, no documentation describes the consequence of group-based feature filtering for the downstream differential-expression test, and no independent-filtering or equivalent accounting mechanism is present or documented. Because the tool uses group labels in filters without documenting or accounting for the consequence, the criterion is not met.

- [calculate_missingness per-group missing_ratio_<level> columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L98)
- [filter.md — group_obs and per-group missingness filter example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)
- [filter.md — sample-level filter on a group-label column](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L61-L69)
- [add_filter `on` sources including `.obs`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L67-L84)

## 3. FLT-PRV-RECORD: The rule is recorded but the removed values/features/samples are not recoverable

`add_filter` records the filter condition in `adata.uns["filter_conditions"]` (for named filters) and stores the boolean mask in `.varm["filter"]` / `.obsm["filter"]`, and the provenance logger records the call parameters. However, `apply_filter` subsets the modality and returns a copy in which the removed features/samples are dropped; the mask stored on the filtered object is itself subset to the kept rows, so the removed features/samples are not present in the output and cannot be recovered from it. The provenance log records the rule (parameters) but not the specific removed values/features/samples. Therefore "every removed value, feature or sample is recorded with the rule that removed it and can be recovered" is not satisfied.

- [add_filter — records condition and stores mask](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L101-L145)
- [apply_filter — subsets modality and drops removed rows](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L294-L316)
- [provenance — records call parameters, not removed values](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L294-L355)

## 4. FLT-STD-TEST: Filters are tested against known results and edge cases

The filter functions are tested against known results (mask operator behaviour and the resulting kept feature names) and against missing/all-missing values (numeric and string filters reject missing values; filtering drops a feature missing everywhere). The detection-count computation (`calculate_missingness`) is tested against known counts and against empty input (zero observations raise `ValueError`). The all-missing edge case is covered both in the filter functions and in the missingness workflow.

- [test_mask_boolean_filter_ops — known operator results](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L13-L25)
- [test_add_filter_and_apply_filter_with_decoy — known kept features](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L33-L41)
- [test_numeric_filters_reject_missing_values — missing values never pass](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L314-L318)
- [test_string_filters_reject_missing_values — missing values never pass](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L321-L325)
- [test_filter_missing_values_in_targets_and_decoys — NA in filter column](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L328-L334)
- [test_filter_on_missingness_drops_empty_features_and_keeps_decoys — all-missing feature dropped](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L76-L81)
- [test_no_observations_raises — empty input raises](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L119-L124)
- [test_counts_match_between_dense_and_sparse_and_cover_groups — known counts](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L54-L73)

# Defects noticed

none

# Not run

- Nothing of msmu was installed or executed; tests and source were read only.
- The mkdocstrings-generated API reference pages under `docs/reference/pp/` are not committed to the repository, so the docstrings in the source files were used as the API documentation instead.
- The tool's code was not run against example data, so the correctness of the filter behaviour in live execution was not verified beyond reading the tests.
