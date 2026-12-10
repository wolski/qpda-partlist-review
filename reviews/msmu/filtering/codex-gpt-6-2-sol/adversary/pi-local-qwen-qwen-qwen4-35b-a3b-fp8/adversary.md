---
title: "msmu — Filtering: adversary review"
author: "Wolski (AI-assisted, pi 0.174.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: filtering
  reviewed_report:
    harness: "Codex version unknown"
    model: "GPT-6"
  harness: "pi / Qwen/Qwen4-35B-A3B-FP8"
  model: "Qwen/Qwen4-35B-A3B-FP8"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: FLT-STD-DOC
      outcome: "confirmed"
      reason: "The guide and API define every filter rule, the purity metric carries a primary reference, and the comparisons implement no published method. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "Group-driven feature and sample selection exists and no documentation accounts for it or states the consequence for testing. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "apply_filter slices out rejected entries; the output keeps only call parameters, not an item-level record of removals. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "Known-result and all-missing tests exist, but no test in the repository feeds zero-length data to add_filter or apply_filter. See 4."
  feature_checks:
    - label: "filter by q-value or score"
      outcome: "confirmed"
      reason: "add_filter/apply_filter apply the documented q-value and score thresholds; evidence and docs show the rule. See 5."
    - label: "filter by detection count across all samples"
      outcome: "confirmed"
      reason: "calculate_missingness writes n_missing and missing_ratio over all samples and the guide shows the filter on them. See 6."
    - label: "filter by detection count per group"
      outcome: "confirmed"
      reason: "group_obs writes missing_ratio_<level> per observed group, thresholdable by add_filter; documented in the docstring and guide. See 7."
    - label: "filter samples or features by metadata"
      outcome: "confirmed"
      reason: "add_filter supports on=obs/var/varm/obsm and the guide shows a condition-based sample rule. See 8."
    - label: "filter by contaminant flag"
      outcome: "confirmed"
      reason: "The generic comparison operates on the contaminant flag in .var and the guide recommends filtering on the flag. See 9."
    - label: "filter PSM contributions by precursor isolation purity"
      outcome: "confirmed"
      reason: "to_peptide(purity_threshold) installs a purity gt filter for TMT quantification aggregation, documented in the summarization guide. See 10."
    - label: "exclude shared peptides before protein rollup"
      outcome: "confirmed"
      reason: "to_protein discards non-unique peptide_type via add_filter/apply_filter before rollup; documented in the docstring and guide. See 11."
    - label: "restrict quantification rollup to top-ranked features"
      outcome: "duplicate"
      reason: "Covered by the existing summarisation-part row 'sum or top-N' (TopNAggregation): aggregating the N highest-intensity inputs. See 12."
  not_run:
    - "No part of the tool was installed or executed; all checks were read-only inspection of the source at the pinned commit."
    - "The report's Defects noticed list was not adjudicated as a verdict or feature; two cited ranges (varm decoy reindex and the strict purity cutoff) were read and are consistent with the summaries, but defect adjudication is out of scope here."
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

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82
- Session read: The session is a Codex run (cli_version 0.174.0, model GPT-6 per session metadata). It ran `git clone --depth 1 --branch v0.4.5`, then read-only inspection only: `cat` of the skill and template, `nl -ba` over `msmu/_preprocessing/_filter.py`, `docs/how-it-works/filter.md`, `msmu/_preprocessing/_missingness.py`, `msmu/_preprocessing/_summarise.py`, both preprocessing test files, `docs/how-it-works/dea.md`, `sed` over the JAPA general standards, and targeted `rg` over `_provenance.py`, `_dea.py`, `summarization.md`, `purity.md`, `provenance.md`, `_summarisation.py`, the README, and the dda-tmt tutorial, plus a `git -C src/msmu rev-parse HEAD` and `git status --short`. The command list in the report's Method section matches the session. Nothing of the tool was installed or executed. Every file cited as evidence in the report was opened or grepped in the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and all eight feature checks hold: seven features exist and do what their labels say, and the proposed top-ranked rollup is a duplicate of the existing summarisation-part row "sum or top-N". No false feature claims were found, no cited evidence link was left unopened by the reviewer, and nothing in the session or the repository indicated any execution of the tool or embedded instructions.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | Rules documented in the guide and API; purity metric cites Röst et al. 2014; comparisons implement no published method. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | Group-label-driven selection exists (group_obs fractions, condition-based obs filters); no documented accounting or stated consequence. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | Rejected entries are sliced out of the output; only call parameters and named conditions are recorded, no item-level removal record. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Known-result and all-missing tests exist; zero-length input is tested only for calculate_missingness, not add_filter/apply_filter. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | add_filter/apply_filter on q_value or score columns, with documented examples. See 5. |
| filter by detection count across all samples | confirmed | calculate_missingness n_missing/missing_ratio over all samples, documented in the guide. See 6. |
| filter by detection count per group | confirmed | missing_ratio_<level> per observed group via group_obs, thresholdable with add_filter. See 7. |
| filter samples or features by metadata | confirmed | add_filter on=obs/var/varm/obsm with a documented sample-condition example. See 8. |
| filter by contaminant flag | confirmed | Generic comparison works on the contaminant flag column; guide recommends flag-based filtering. See 9. |
| filter PSM contributions by precursor isolation purity | confirmed | to_peptide(purity_threshold) applies a purity gt mask to TMT quantification. See 10. |
| exclude shared peptides before protein rollup | confirmed | to_protein discards shared peptides via add_filter/apply_filter before aggregation. See 11. |
| restrict quantification rollup to top-ranked features | duplicate | Covered by the summarisation-part row "sum or top-N" (TopNAggregation). See 12. |

# Details

## 1. FLT-STD-DOC: Filter rules and references

The report's ✓ rests on the guide documenting the rules and on G1.0/G1.3. I re-read `docs/how-it-works/filter.md` in full: it defines the four sources (`on`), the eight `keep` operators, the missing-value rule, the naming scheme, `apply_filter` axis selection, the missingness counts and denominators, and the decoy convention. The comparisons themselves implement no published method, so no primary reference is required for them; the one documented metric with a published method, precursor isolation purity, is defined in `purity.md` with a primary citation (Röst et al., 2014, pyOpenMS). The session shows the reviewer opened both files. The verdict stands.

- [Filter guide, full text](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md)
- [Purity metric and reference](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/purity.md#L3-L20)

## 2. FLT-UNB-LABELS: Label-driven selection without accounting

The criterion fails when filters use group labels without documenting the consequence for the test or accounting for it. I confirmed both label-driven paths: `calculate_missingness(..., group_obs=...)` selects matrix rows per group and writes `missing_ratio_<level>` (lines 83-98), which a mask can threshold to remove features; and `add_filter(..., on="obs", column="condition", ...)` can remove samples by a condition label, shown in the guide (lines 61-69). Counter-evidence search: `docs/how-it-works/dea.md` documents `min_pct` within-test eligibility and the corrections, but grepping the whole `docs/` tree for "independent filtering", "selection bias", "post-selection", "double dip", or "consequence" finds no statement accounting for features or samples already removed by group labels. The reviewer's reading of `min_pct` as an eligibility rule on the supplied data is accurate. The ✗ verdict stands.

- [Group-wise missingness computation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L98)
- [Condition-based sample filter example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L61-L69)
- [DE eligibility and correction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L62)

## 3. FLT-PRV-RECORD: No item-level record of removals

The criterion requires every removed value, feature or sample to be recorded with its rule and recoverable. In `add_filter`, masks are stored in `varm["filter"]`/`obsm["filter"]` and named conditions in `uns["filter_conditions"]` (lines 113-147), but in `apply_filter` the output is `adata_to_filter[obs_mask, var_mask].copy()` (line 297) with the decoy table likewise sliced (lines 308-312): rejected entries and their rules leave the returned object. The provenance decorator records call parameters only (`_provenance.py` lines 573-585), and replay reruns the recorded calls from the original inputs (`provenance.md` lines 74-78), which reproduces but does not record the removals in the output. The report already concedes the replay route. I found no alternative record (no removed-item table, no log of dropped indices). The ✗ verdict stands.

- [Result subsetting drops rejected entries](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L297-L316)
- [Recorded call parameters](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L573-L585)

## 4. FLT-STD-TEST: Known results yes, empty-input edge case no

The criterion (G5.4, G5.8a, G5.8c) needs tests against known results and edge cases including empty input and all-missing rows. I verified the cited tests assert exactly what the report claims: exact retained features and decoys for score filtering (test lines 33-40), exact retained samples for group metadata filtering (lines 185-193), expected group-wise fractions for dense and sparse input (test_preprocessing_missingness lines 53-69), all-missing feature removal (lines 76-81), and the clear error for zero observations in `calculate_missingness` (lines 119-124). For the zero-length edge case on the filter functions themselves, I searched the whole tests tree: `test_matrix_filters_do_not_overwrite_other_sources` (line 354) asserts an empty *output* from a nonempty input, and every other test file calling `add_filter`/`apply_filter` (test_replay.py, test_hash_precision.py, test_hashing_h5mu_metadata.py, test_read_write_sdrf.py) uses nonempty fixtures. No test feeds zero-length data to `add_filter` or `apply_filter`. The report's own final grep of the filter tests returned no matches (exit 1), consistent with this. The ✗ verdict stands.

- [Empty output from nonempty input](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_filter.py#L337-L354)
- [Zero-observation error test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L119-L124)

## 5. filter by q-value or score: existing row confirmed

`add_filter` builds the comparison mask via `_mask_boolean_filter` (lines 150-171) on any named `.var` column, and the guide shows the strict q-value cutoff example (`q_value`, `lt`, 0.01) and the score example. The evidence range shows the comparison mechanism rather than a q-value-specific branch, which is the correct implementation for a generic threshold filter. Confirmed.

- [Comparison operators](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L150-L171)
- [Score example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L24-L32)

## 6. filter by detection count across all samples: existing row confirmed

`calculate_missingness` writes `n_missing` and `missing_ratio` = count over all samples (lines 77-81), and the guide (lines 100-116) shows the standard `missing_ratio` filter recipe and the decoy convention. The evidence and documentation match the label. Confirmed.

- [Overall counts](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L72-L81)
- [Guide's missingness section](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)

## 7. filter by detection count per group: existing row confirmed

With `group_obs`, the function writes `missing_ratio_<level>` for every level present using within-group denominators (lines 92-98), documented in the `calculate_missingness` docstring (lines 41-59) and the guide (line 104). A threshold on that fraction is a minimum detection count within the group, so the implementation does what the label says. Confirmed.

- [Per-group fractions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L101)
- [Docstring documenting group columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L41-L59)

## 8. filter samples or features by metadata: new feature confirmed

`add_filter` accepts `on` in {var, obs, varm, obsm} and resolves the source table accordingly (lines 65-91), storing the mask on the matching axis; the guide shows a sample-level rule removing samples whose condition contains "BLANK" (lines 61-69). The label is neutral and no existing filtering-part row covers generic metadata filtering. Confirmed.

- [Source resolution for all four targets](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L65-L91)
- [Sample-level example in the guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L61-L69)

## 9. filter by contaminant flag: new feature confirmed

There is no contaminant-specific code path; the documented recipe is filtering the recorded `contaminant` flag in `.var` through the generic `add_filter`/`apply_filter`, which the guide states explicitly (lines 125-134). The cited evidence range shows the comparison operators that implement such a filter. The implementation exists at the pinned commit and does what the label says; no existing part-list row covers it. Confirmed, with the note that the evidence is the generic comparison mechanism rather than contaminant-specific code, which is the correct implementation for this flag-based feature.

- [Contaminants and decoys guidance](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L125-L134)
- [Generic comparison used for the flag](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L150-L171)

## 10. filter PSM contributions by precursor isolation purity: new feature confirmed

`to_peptide` sets `filter_dict = {"purity": ("gt", purity_threshold)}` for TMT data when the column and threshold are present (lines 94-101 of `_summarise.py`), and `prep()` applies the resulting mask to the quantification frame only (lines 844-847 of `_summarisation.py`). The summarization guide documents the threshold at lines 93-97, including that it affects quantification aggregation only. The label is neutral and no part-list row covers purity filtering. Confirmed.

- [Purity threshold installed for TMT](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L94-L110)
- [Guide's purity_threshold paragraph](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/summarization.md#L93-L97)

## 11. exclude shared peptides before protein rollup: new feature confirmed

`to_protein` with the default `_shared_peptide="discard"` runs `add_filter(peptide_type, eq, "unique")` followed by `apply_filter(on="var")` before rollup (lines 235-250 of `_summarise.py`), documented in the function docstring (lines 215-224) and in `summarization.md` line 127 ("Only 'unique' peptides are used... 'shared' peptides are excluded"). The implementation exists and does what the label says; no part-list row covers shared-peptide exclusion. Confirmed.

- [Shared-peptide discard before rollup](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L235-L250)
- [Docstring stating the default](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L215-L224)

## 12. restrict quantification rollup to top-ranked features: duplicate

The mechanism exists: `to_peptide`, `to_protein`, and `to_ptm` all accept `top_n` and `rank_method` (`_summarise.py` lines 41-47, 206-211, 337-344), and the rank mask is applied in `prep()` (lines 849-852 of `_summarisation.py`). However, the part list already contains the summarisation-part feature row "sum or top-N" with scope "Summarises input intensities by summing them or aggregating the N highest-intensity inputs" (PSI draft term TopNAggregation), which covers restricting the rollup to the top-ranked features. Per the skill, this is a duplicate of that row.

- [Rank mask applied to quantification](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L804-L852)
- [to_protein signature with top_n and rank_method](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarise.py#L206-L211)

# Not run

- No part of the tool was installed or executed; all checks were read-only inspection of the source at the pinned commit.
- The report's Defects noticed list was not adjudicated as a verdict or feature; two cited ranges (varm decoy reindex and the strict purity cutoff) were read and are consistent with the summaries, but defect adjudication is out of scope here.
- Runtime behaviour of replay, hashing, and the tutorials was not exercised, consistent with the source-only protocol.