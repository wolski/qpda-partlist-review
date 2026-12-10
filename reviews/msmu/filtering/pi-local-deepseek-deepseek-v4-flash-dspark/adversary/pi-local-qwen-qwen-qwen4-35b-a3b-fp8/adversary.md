---
title: "msmu — Filtering: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: filtering
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: deepseek-v4-flash (pi provider local-deepseek)
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "filter.md documents the two-step rule, operators and examples; terminology is clarified in docstrings and docs. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "Per-group missingness filters and .obs group-label filters exist and are documented, but no documentation or code addresses the consequence for the downstream test. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "The rule (condition, mask, provenance parameters) is recorded, but apply_filter subsets and drops removed rows, which are not recoverable from the output. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "Cited tests exist at the pinned commit and assert the claimed known-result and edge-case behaviour, including empty input in calculate_missingness. See 4."
  feature_checks:
    - label: filter by q-value or score
      outcome: "confirmed"
      reason: "add_filter on q_value/score works on any .var column and is documented and used in the tutorials. See 5."
    - label: filter by number of peptides per protein
      outcome: "confirmed"
      reason: "count_stripped_peptide and count_psm are written by the protein aggregator and thresholdable via the documented generic filter. See 6."
    - label: filter by detection count across all samples
      outcome: "confirmed"
      reason: "calculate_missingness writes n_missing/missing_ratio and the documented filter workflow thresholds them. See 7."
    - label: filter by detection count per group
      outcome: "confirmed"
      reason: "group_obs writes missing_ratio_<level> per group and the documented workflow filters on them. See 8."
  not_run:
    - "The tool was not installed or executed; all checks were read-only inspection of the clone at the pinned commit."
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

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag `v0.4.5`)
- Session read: the session shows the reviewer read the qpda-review skill and references, cloned the repo, and read/inspected `msmu/_preprocessing/_filter.py`, `_missingness.py`, `_summarisation.py` (offset 540), `_core/_provenance.py`, `docs/how-it-works/filter.md` and `summarization.md`, `README.md`, `tests/test_preprocessing_filter.py`, `tests/test_preprocessing_missingness.py`, `tests/conftest.py` (offset 107), `tests/test_replay.py` (offset 465), plus `sed -n '855,862p'` on `docs/tutorials/dda-lfq.ipynb` and several greps over docs and tests. Nothing of the tool was installed or executed; no files were modified (`git status --porcelain` clean at the end). Every evidence link in the report was opened by the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and all four found features are confirmed; no false feature claims and no disputed verdicts. The reviewer opened every cited evidence file, ran nothing of the tool, and the code and tests at the pinned commit support each verdict as stated. No prompt-instruction-like text was found in the reviewed material.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | filter.md documents the rule, sources, operators and missing-value behaviour; terminology is clarified. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | Group-label-based filtering is offered but its consequence for the test is neither documented nor accounted for. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | The rule is recorded; removed rows are dropped by apply_filter and not recoverable. See 3. |
| FLT-STD-TEST | ✓ | confirmed | Cited tests exist and assert the claimed behaviour, including the empty-input and all-missing edge cases. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | Generic `add_filter` on `q_value`/`score` columns; documented and used in tutorials. See 5. |
| filter by number of peptides per protein | confirmed | `count_stripped_peptide`/`count_psm` produced by `to_protein` and thresholdable via the documented generic filter. See 6. |
| filter by detection count across all samples | confirmed | `calculate_missingness` + `add_filter` on `missing_ratio`/`n_missing`, documented workflow. See 7. |
| filter by detection count per group | confirmed | `calculate_missingness(group_obs=...)` writes `missing_ratio_<level>`; documented workflow filters on it. See 8. |

# Details

## 1. FLT-STD-DOC: filter rule documented, terminology clarified

`docs/how-it-works/filter.md` at the pinned commit describes the two-step `add_filter`/`apply_filter` workflow (L3-L8), the `on` sources (L12-L19), the `keep` operators (L21-L22), name handling (L24-L44), the missing-value rule (L46-L48), worked examples on `q_value` and on an `.obs` group column (L50-L70), the missingness section (L100-L116), and the decoy/contaminant terminology (L118-L134). The `add_filter` and `calculate_missingness` docstrings define the condition semantics and `missing_ratio`/`missing_ratio_<level>`. The generic filter implements no published method, so no primary reference is required for it; the README lists the tool preprint and `summarization.md` cites MSstats/DirectLFQ references. The verdict ✓ stands.

- [filter.md — full filtering documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L1-L134)
- [calculate_missingness docstring](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L41-L70)
- [README citation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/README.md#L51-L55)

## 2. FLT-UNB-LABELS: group-label filtering without documented or accounted consequence

The tool does use group labels in filtering: `calculate_missingness(group_obs=...)` writes `missing_ratio_<level>` per group (`_missingness.py` L83-L98), documented in filter.md L100-L116, and `add_filter(on="obs")` supports filtering on a group-label column, with a `condition` example at filter.md L61-L69. I searched the whole docs tree and the source for any statement of the consequence of group-based feature filtering for the downstream test (terms: independent filtering, consequence, selective inference, double dipping, power, bias, FDR after filtering); nothing was found, and no independent-filtering or equivalent mechanism exists in `_filter.py` or the statistics module. The report's ✗ stands.

- [calculate_missingness per-group columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L98)
- [filter.md — missingness and per-group filter example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)
- [filter.md — sample-level filter on a group-label column](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L61-L69)

## 3. FLT-PRV-RECORD: rule recorded, removed rows dropped

`add_filter` records the condition in `adata.uns["filter_conditions"]` (named filters, `_filter.py` L144-L145) and stores the boolean mask in `.varm["filter"]`/`.obsm["filter"]` (L113-L124); both functions carry `@log_provenance`, and `_serialize_parameters` in `_core/_provenance.py` records call parameters (rules), not removed data. `apply_filter` computes `var_mask`/`obs_mask` and replaces the modality with `adata_to_filter[obs_mask, var_mask].copy()` (L297, L314), so removed features/samples are absent from the output and their mask rows are dropped with them. No mechanism keeps the removed rows in a recoverable form. The report's ✗ stands.

- [add_filter — condition and mask recording](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L101-L145)
- [apply_filter — subsetting drops removed rows](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L294-L316)
- [_serialize_parameters — records parameters, not removed values](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L310-L355)

## 4. FLT-STD-TEST: known-result and edge-case tests exist as cited

Every cited test exists at the pinned commit with the claimed content: `test_mask_boolean_filter_ops` (L13-L25) asserts known operator results; `test_add_filter_and_apply_filter_with_decoy` (L33-L40) asserts kept feature names `["v2","v3"]` and matched decoys; `test_numeric_filters_reject_missing_values` (L314-L318) and `test_string_filters_reject_missing_values` (L323-L325) assert missing values never pass; `test_filter_missing_values_in_targets_and_decoys` (L328-L334) asserts NA in a filter column; `test_filter_on_missingness_drops_empty_features_and_keeps_decoys` (L76-L81) drops the all-missing feature; `test_no_observations_raises` (L119-L124) covers empty input via `calculate_missingness`; `test_counts_match_between_dense_and_sparse_and_cover_groups` (L54-L73) asserts known counts including per-group ratios. The report's ✓ stands.

- [test_preprocessing_filter.py — cited tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L13-L41)
- [test_preprocessing_missingness.py — cited tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L54-L124)

## 5. Feature: filter by q-value or score

`add_filter` is a generic column filter (`_filter.py` L16-L147) that thresholds any `.var`/`.obs`/`.varm`/`.obsm` column; the `q_value` and `score` columns are exactly the examples used in filter.md L50-L70 (L56 uses `column="q_value", keep="lt", value=0.01`) and in the dda-lfq/dda-tmt/dia-lfq tutorials (e.g. `dda-lfq.ipynb` cell text at line 512: `mm.pp.add_filter(mdata, modality="psm", column="q_value", keep="lt", value=0.01)`). The feature does what the label says. Confirmed.

- [add_filter implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L16-L147)
- [filter.md — q_value example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L50-L70)

## 6. Feature: filter by number of peptides per protein

The protein aggregator of `to_protein` writes `count_psm` (sum) and `count_stripped_peptide` (nunique stripped peptides) into the protein `.var` (`_summarisation.py` L617-L622), visible in the dda-lfq tutorial output at line 859 (`var: 'count_psm', 'count_stripped_peptide', 'PEP', 'q_value'`). The documented generic `add_filter` (filter.md L12-L22 describes the `on="var"` source and operators) can threshold these columns, dropping proteins with fewer supporting peptides as the part-list row describes. The report positions this row honestly as the same generic mechanism. Confirmed.

- [protein aggregator writes the count columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L602-L626)
- [tutorial protein .var with count columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-lfq.ipynb#L859-L859)

## 7. Feature: filter by detection count across all samples

`calculate_missingness` writes `.var["n_missing"]` and `.var["missing_ratio"]` (`_missingness.py` L77-L81, L100-L101), and filter.md L100-L116 documents the exact workflow `calculate_missingness` → `add_filter(column="missing_ratio", keep="lt", ...)` → `apply_filter`. Confirmed.

- [calculate_missingness counts](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L35-L115)
- [filter.md — missingness section](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)

## 8. Feature: filter by detection count per group

With `group_obs`, `calculate_missingness` writes one `missing_ratio_<level>` column per observed group level (`_missingness.py` L83-L98), tested by `test_counts_match_between_dense_and_sparse_and_cover_groups` and `test_missing_group_label_counts_only_towards_overall_columns`; the docstring and filter.md document that a filter can then be set within one group. Confirmed.

- [per-group missing_ratio columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L98)
- [group-filter test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L92-L103)

# Not run

- The tool was not installed or executed by this adversary review; all checks were read-only inspection of the clone at `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.
- The mkdocstrings-generated API reference pages under `docs/reference/pp/` are not committed, so the report's use of source docstrings as API documentation was accepted as described.