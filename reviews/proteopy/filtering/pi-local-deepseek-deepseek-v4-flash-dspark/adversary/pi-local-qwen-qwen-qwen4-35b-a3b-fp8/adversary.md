---
title: "proteopy — Filtering: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: "2026-12-09"
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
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
      reason: "Every in-scope filter documents its rule in its docstring at the cited lines; none implements a published statistical method, so no primary reference is triggered. See 1."
    - criterion: FLT-UNB-LABELS
      outcome: "confirmed"
      reason: "Group-aware filtering exists (filter_axis group_by, remove_zero_variance_vars group_by) but no text anywhere in the repo documents the consequence for the test and there is no independent filtering. See 2."
    - criterion: FLT-PRV-RECORD
      outcome: "confirmed"
      reason: "All filtering entry points subset in place or return copies after printing only counts; no mask, identifiers or rule are stored on the object. See 3."
    - criterion: FLT-STD-TEST
      outcome: "confirmed"
      reason: "Correctness tests exist for filter_axis and filter_proteins_by_peptide_count, but zero-length inputs are untested and remove_zero_variance_vars, remove_contaminants, filter_samples_by_category_count and the DIA-NN q-value filter have no tests at all. See 4."
  feature_checks:
    - label: filter by q-value or score
      outcome: "confirmed"
      reason: "read.diann removes identifications failing q-value thresholds (evidence L497-L508) and documents the kwargs (L643-L672); no score-based removal from the dataset exists, though get.proteoforms_df filters its returned dataframe by score (a getter, not a dataset filter). See 5."
    - label: filter by number of peptides per protein
      outcome: "confirmed"
      reason: "filter_proteins_by_peptide_count exists at L221-L306 with the docstring at L228-L247 and drops peptides of proteins below/above the count thresholds. See 6."
    - label: filter by detection count across all samples
      outcome: "confirmed"
      reason: "filter_var (exported in proteopy/pp/__init__.py) is filter_axis with axis=1 and no group_by; the cited L131-L147 shows the global count branch, not the partial itself, but the implementation claim holds. See 7."
    - label: filter by detection count per group
      outcome: "confirmed"
      reason: "The group_by branch of filter_axis (L90-L130) computes per-group counts/completeness and keeps the maximum; documented at L45-L48. See 8."
    - label: zero-variance feature filtering
      outcome: "confirmed"
      reason: "remove_zero_variance_vars exists at L430-L602 with a fully documented rule (atol, all-NaN handling, group_by); no existing part-list row covers variance filtering. See 9."
    - label: contaminant removal
      outcome: "confirmed"
      reason: "remove_contaminants exists at L605-L708 and removes variables whose protein_id matches a FASTA/TSV/CSV contaminant list; no existing part-list row covers contaminants. See 10."
    - label: sample filtering by detection count or completeness
      outcome: "confirmed"
      reason: "filter_samples and filter_samples_completeness exist at L166-L191 as axis=0 partials of filter_axis; the existing rows concern features, not samples, so this is not a duplicate. See 11."
    - label: sample filtering by category frequency
      outcome: "confirmed"
      reason: "filter_samples_by_category_count exists at L309-L379 and keeps/drops observations by category frequency with min_count/max_count; not covered by any existing row. See 12."
  not_run:
    - "The sparse-vs-dense zero-handling behaviour in filter_axis (a defect the report lists, not a verdict or feature) was not re-checked by execution; the adversary pass is also code-only, consistent with the ground rules."
    - "Whether get.proteoforms_df's score_threshold filtering should count as score-based identification removal for the 'filter by q-value or score' row was judged from the code and docstring only; it returns a filtered dataframe rather than removing identifications from the dataset, and the report's q-value evidence already satisfies the row either way."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: filtering
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1, an annotated tag object; the checked-out commit is 75b031b)
- Session read: the session shows the reviewer read the qpda-review skill, partlist, report template and general standards; cloned proteopy at v0.1.1; ran `git rev-parse HEAD` and `git show-ref --tags`; then read-only inspection (`ls`, `find`, `grep`, `rg`, `cat`, `nl -ba`, `sed -n`, `wc`) of `proteopy/pp/filtering.py`, `proteopy/pp/__init__.py`, `proteopy/read/diann.py`, `proteopy/read/__init__.py`, `proteopy/utils/functools.py`, `proteopy/tl/stat_tests.py`, `proteopy/pl/copf.py`, `tests/pp/test_filtering.py`, `README.md`, `HISTORY.md`, `pyproject.toml`, `AGENTS.md` (head), `docs/sphinx/source/api/pp.rst`, `docs/sphinx/source/api/read.rst`, `docs/sphinx/source/api/manual/maxquant.rst`, and the karayel-2020, bludau-2021 and proteodata_basics tutorial notebooks; plus `env`/`pi --version` and ruby/python YAML validation of its own report. Nothing of the tool was installed or executed; no pip install, no pytest, no notebook execution. The report's Method list matches the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from input/prompt_check.txt)

# Headline

All four verdicts are confirmed and all eight feature claims (four found, four new) are confirmed; no false claims found. Every cited evidence line was opened at the pinned commit and shows what the report says it shows, and the session shows every cited file was actually read. One nuance: the report's statement that "no score-based removal of identifications is offered" overlooks `get.proteoforms_df(score_threshold=...)`, which filters its returned dataframe by proteoform score, though that is a getter rather than a dataset-removing filter and does not change any verdict. Note also that `AGENTS.md` in the repository contains guidelines addressed to "developers and LLM-based assistants"; per the protocol these were read as material and not followed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| FLT-STD-DOC | ✓ | confirmed | Each filter's docstring at the cited lines states its rule; no published statistical method is implemented, so G1.0 is not triggered. See 1. |
| FLT-UNB-LABELS | ✗ | confirmed | Group-aware filtering uses group labels; a repository-wide search finds no documentation of the consequence for the test and no independent filtering. See 2. |
| FLT-PRV-RECORD | ✗ | confirmed | All filters print counts and subset without storing the removed items, masks or rule anywhere. See 3. |
| FLT-STD-TEST | ✗ | confirmed | Correctness tests exist for filter_axis and filter_proteins_by_peptide_count; zero-length inputs, and remove_zero_variance_vars / remove_contaminants / filter_samples_by_category_count / the q-value filter, have no tests. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| filter by q-value or score | confirmed | read.diann removes identifications by q-value threshold and documents the kwargs; the score half is only a getter-level filter, which does not affect the row. See 5. |
| filter by number of peptides per protein | confirmed | filter_proteins_by_peptide_count exists and does what the label says. See 6. |
| filter by detection count across all samples | confirmed | filter_var is the axis=1, no-group_by partial of filter_axis; the cited lines show the global count branch. See 7. |
| filter by detection count per group | confirmed | The group_by branch of filter_axis keeps the maximum completeness/count across groups, as documented. See 8. |
| zero-variance feature filtering (new) | confirmed | remove_zero_variance_vars exists with documented atol/all-NaN/group_by rules; not covered by any existing row. See 9. |
| contaminant removal (new) | confirmed | remove_contaminants exists and matches protein ids against a contaminant list; not covered by any existing row. See 10. |
| sample filtering by detection count or completeness (new) | confirmed | filter_samples / filter_samples_completeness exist as axis=0 partials; the existing rows concern features, not samples. See 11. |
| sample filtering by category frequency (new) | confirmed | filter_samples_by_category_count exists and filters observations by category frequency; not covered by any existing row. See 12. |

# Details

## 1. FLT-STD-DOC: filters are documented with their rules

Opened `proteopy/pp/filtering.py` with line numbers. `filter_axis`'s docstring spans L23–L66 and states the rule ("based on the fraction or number of non-missing (np.nan) values", the `group_by` max-completeness rule, `zero_to_na`, `inplace`). `filter_proteins_by_peptide_count`'s docstring spans L228–L248 ("Keep peptides whose proteins have at least this many peptides"). `remove_zero_variance_vars`'s docstring spans L437–L533 with threshold, all-NaN rule, group_by rule and worked examples. `remove_contaminants`'s docstring spans L612–L637 (FASTA/TSV/CSV matching). `read.diann` documents the q-value kwargs at L643–L672. None of these implements a published statistical method — they are threshold filters on completeness, counts, variance or a contaminant list — so the G1.0 primary-reference clause is not triggered, and the terminology used is defined in the docstrings (G1.3). The report's claim that the proteoform-score threshold in `pl/copf.py` is only used to highlight plot points was verified: `copf.py` L207–L235 builds `is_above_threshold` and uses it as the scatter `hue` only. One counter-evidence candidate examined: `get/proteoforms.py` `proteoforms_df` accepts `score_threshold` and filters the returned dataframe (L101–L103), and `tl/copf.py` L611–L620 uses `min_score` only to set an `is_proteoform` flag, not to remove rows; neither removes identifications from the dataset, and both are documented in their docstrings, so the ✓ stands.

- [filter_axis docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L23-L66)
- [filter_proteins_by_peptide_count docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L228-L248)
- [remove_zero_variance_vars docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L437-L533)
- [remove_contaminants docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L612-L637)
- [diann q-value kwargs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L643-L672)
- [copf.py score highlighting only](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/copf.py#L207-L235)

## 2. FLT-UNB-LABELS: the consequence of group-aware filtering is undocumented

Verified the `group_by` branch of `filter_axis` at L90–L130: it reads labels from `adata.obs` (axis=1) or `adata.var` (axis=0), computes per-group counts/completeness, and keeps the maximum across groups (`pd.concat(...).max(axis=1)`), matching the docstring at L45–L48. Verified `remove_zero_variance_vars`'s group branch at L553–L575 (removes a variable if zero-variance or all-NaN in any group). The karayel tutorial citation (L421) does describe retaining proteins "detected in all replicates of at least one differentiation stage". Counter-evidence hunt: repository-wide searches for "independent filter", "prefilter", "consequence", "group-aware" and "bias" in `proteopy/`, `docs/`, `README.md` and `HISTORY.md` return nothing; the only multiple-testing handling found is bonferroni/fdr_bh on p-values in `tl/stat_tests.py` L948–L973, which does not account for pre-filtering. The criterion requires the consequence for the test to be documented and accounted for; neither holds, so ✗ is supported.

- [filter_axis group_by branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130)
- [remove_zero_variance_vars group branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L553-L575)
- [stat_tests multiple-testing correction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L948-L973)

## 3. FLT-PRV-RECORD: removed items are only counted, never recorded

Opened the removal/subset code of every filter. `filter_axis` L142–L163: builds `mask_filt`, prints `f"{n_removed} {axis_name} removed"`, then subsets in place or returns a copy; the mask and removed indices are not stored. `filter_proteins_by_peptide_count` L286–L306: prints counts of removed proteins/peptides, subsets, stores nothing. `filter_samples_by_category_count` L360–L379, `remove_zero_variance_vars` L586–L602 and `remove_contaminants` L686–L708 follow the same pattern. Counter-evidence hunt: a grep for `.uns`, `provenance`, `history`, `removed_ids` in `proteopy/pp/` and `proteopy/utils/anndata.py` finds recording only in `imputation.py` (`.uns["imputation"]`) and `normalization.py` (`.uns["normalization_factors"]`), not in any filter. ✗ is supported.

- [filter_axis removal and subset](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163)
- [filter_proteins_by_peptide_count removal](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L286-L306)
- [remove_contaminants removal](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L686-L708)

## 4. FLT-STD-TEST: correctness tests exist; edge cases and three filters are untested

Listed all 19 tests in `tests/pp/test_filtering.py`: `filter_axis` on both axes with `min_fraction`, `min_count`, both combined, `zero_to_na`, `group_by` (singletons, multiple, NaN-label groups), plus five `filter_proteins_by_peptide_count` tests including the invalid-argument and wrong-level errors. The cited ranges L212–L237, L511–L536 and L769–L878 show exactly those tests with known expected outputs. Counter-evidence hunt: (a) no test constructs a zero-length AnnData (searches for `shape=(0`, `np.empty`, `empty`, `(0,` in the test file return nothing); (b) repository-wide greps of `tests/` for `remove_zero_variance`, `remove_contaminants`, `filter_samples_by_category_count`, `diann`, `precursor_pval`, `max_precursor_q` and `Q.Value` return nothing, so those filters have no tests; (c) the test module imports only `filter_axis` and `filter_proteins_by_peptide_count`. One nuance that does not change the outcome: the report says no test covers all-missing rows, but the `_make_adata_filter_var_groupby_singletons` fixture contains an all-NaN row (obs1 = [NaN, NaN]) within group g2, and `test_filter_axis_var_groupby_singletons` asserts expected results for it — a partial, group-context-only instance of the G5.8c edge case. With zero-length inputs (G5.8a) untested and three filter functions plus the q-value filter entirely untested, the criterion's edge-case half is unmet either way, so ✗ stands.

- [filter_axis obs min_fraction test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212-L237)
- [filter_axis var min_count test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L511-L536)
- [filter_proteins_by_peptide_count tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L769-L878)
- [singleton fixture with an all-NaN row in group g2](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L131-L146)

## 5. filter by q-value or score: found via read.diann

Verified `proteopy/read/diann.py` L497–L508: the v1.9.1 handler subsets `data` by `Q.Value`, `Protein.Q.Value` and `Global.Q.Value` thresholds (`max_precursor_q`, `max_protein_q`, `max_global_precursor_q`), and the v1.0.0 handler does the same with `precursor_pval_max`/`gene_pval_max`/`global_precursor_pval_max` (L238–L245); the `diann` docstring at L643–L672 documents both sets. `diann` is exported as `proteopy.read.diann` (`proteopy/read/__init__.py` L4). The row's scope ("removes identifications or values that fail a q-value or score threshold") is satisfied by the q-value half. The report's stronger claim that no score-based removal exists anywhere is slightly overstated: `get/proteoforms.py` `proteoforms_df(score_threshold=...)` (L101–L103) filters the returned dataframe by proteoform score, and `tl/copf.py` uses `min_score` to set an `is_proteoform` flag (L611–L620) — but neither removes identifications from the analysis dataset, so this does not disturb the feature claim or any verdict.

- [diann q-value filtering](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L497-L508)
- [diann kwargs documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L643-L672)
- [proteoforms_df score_threshold filter](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/proteoforms.py#L101-L103)

## 6. filter by number of peptides per protein: found

`filter_proteins_by_peptide_count` (L221–L306) requires peptide-level ProteoData, validates `min_count`/`max_count` (non-negative, min ≤ max), computes `value_counts()` of `protein_id` in `adata.var`, keeps peptides whose protein passes, and subsets in place or returns a copy. The cited docstring range L228–L247 states the rule. Matches the row's scope exactly.

- [filter_proteins_by_peptide_count](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L221-L306)

## 7. filter by detection count across all samples: found

`filter_var` is defined at L200–L204 as `filter_axis` with `axis=1` and is exported in `proteopy/pp/__init__.py` L4. Without `group_by`, `filter_axis` counts non-missing values per variable over all samples (L131–L140) and applies `min_count`/`min_fraction` (L142–L147). The report's evidence link (L131–L147) shows this global-count branch rather than the `filter_var` partial definition itself, a minor imprecision the implementation description already acknowledges ("and the underlying filter_axis"); the documentation link (L41–L44) shows the `min_count` parameter text. The feature does what the label says.

- [filter_var partial](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L200-L204)
- [global count branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L131-L147)

## 8. filter by detection count per group: found

The `group_by` branch (L90–L130) groups by a column of `adata.obs` (axis=1) or `adata.var` (axis=0), computes per-group counts and completeness, and keeps a feature if the maximum across groups meets the threshold; documented at L45–L48. Matches the row's scope ("detection count calculated within experimental groups").

- [group_by branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130)
- [group_by docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L45-L48)

## 9. zero-variance feature filtering: new feature confirmed

`remove_zero_variance_vars` (L430–L602) removes variables with variance ≤ `atol` (default 1e-8) or entirely NaN, globally or within any `group_by` group, with input validation (L382–L427), a UserWarning for all-NaN variables, and verbose counts. The cited evidence range covers the whole function and the documentation range L437–L532 the docstring with worked examples. The label is neutral. Duplicate check: the part list's filtering rows cover q-value/score, peptide count and detection counts (feature- and group-oriented); no row covers variance filtering, and a repository-wide partlist search finds no variance- or zero-related row in any part. Not a duplicate.

- [remove_zero_variance_vars](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L430-L602)

## 10. contaminant removal: new feature confirmed

`remove_contaminants` (L605–L708) loads contaminant ids from FASTA (header parsing via `header_parser`, default split on `|`), CSV or TSV (first column), matches against `adata.var[protein_key]`, prints counts of removed contaminating variables, and subsets in place or returns a copy. The label is neutral and matches the behaviour. No existing part-list row covers contaminant removal. (The report separately notes a docstring/signature mismatch on the `inplace` default — a defect, not a feature claim; the signature at L610 is `inplace=True` while the docstring at L630 says "default: False", which I confirmed but which does not affect the feature check.)

- [remove_contaminants](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L605-L708)

## 11. sample filtering by detection count or completeness: new feature confirmed

`filter_samples` (L173–L175) and `filter_samples_completeness` (L186–L191) are `partial_with_docsig` partials of `filter_axis` with `axis=0` (the latter with `min_count=None`), exported in `proteopy/pp/__init__.py` L2–L3; the docstring headers at L166–L172 and L206–L212 (var-side twin) describe the rule. The label is neutral. Duplicate check: the existing rows "filter by detection count across all samples" and "filter by detection count per group" have feature-oriented scopes ("Keeps features that meet..."), not sample-oriented ones; nothing in the part list covers removing samples by detection count or completeness. Not a duplicate.

- [filter_samples / filter_samples_completeness](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L166-L191)

## 12. sample filtering by category frequency: new feature confirmed

`filter_samples_by_category_count` (L309–L379) validates `min_count`/`max_count` (at least one, non-negative, min ≤ max), counts `value_counts(dropna=False)` of a `adata.obs` category column, keeps categories whose frequency is within bounds, prints the number of removed observations, and subsets in place or returns a copy. The label is neutral and matches the behaviour; no existing row covers category-frequency filtering of samples. Not a duplicate.

- [filter_samples_by_category_count](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L309-L379)

# Not run

- The sparse-vs-dense zero-handling behaviour in `filter_axis` (report defect 2) was not re-examined or executed; the adversary pass is code-only per the ground rules, and that item is a defect rather than a verdict or feature.
- Whether `get.proteoforms_df`'s `score_threshold` filtering should count as score-based identification removal for the "filter by q-value or score" row was judged from code and docstrings only; it was not run, and the judgment does not change any outcome since the row is satisfied by the q-value half regardless.
- The Sphinx documentation was not built (as in the reviewed report); documentation was assessed from source docstrings and the RST index only.