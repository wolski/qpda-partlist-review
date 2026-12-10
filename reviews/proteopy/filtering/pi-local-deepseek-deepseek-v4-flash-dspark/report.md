---
title: "proteopy — Filtering: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: "2026-12-09"
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: filtering
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Each filter's rule is documented in its docstring; no filter in this part implements a published statistical method, so no primary reference is required. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "Group-based filters use group labels; the rule (max completeness/count across groups) is documented, but the consequence for the downstream test is not documented and no independent filtering is provided. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Filters report only the counts of removed items and do not record which values, features or samples were removed, so they cannot be recovered. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "Correctness tests exist for filter_axis and filter_proteins_by_peptide_count, but edge cases (empty input, all-missing rows) are untested, and remove_zero_variance_vars, remove_contaminants, filter_samples_by_category_count and the q-value filter have no tests. See 4."
  features:
    - label: filter by q-value or score
      status: "found"
      implementation: "pr.read.diann with max_precursor_q / max_protein_q / max_global_precursor_q (DIA-NN >= 1.9.1) or precursor_pval_max / gene_pval_max / global_precursor_pval_max (v1.0.0)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L497-L508"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L643-L672"
    - label: filter by number of peptides per protein
      status: "found"
      implementation: "pr.pp.filter_proteins_by_peptide_count"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L221-L306"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L228-L247"
    - label: filter by detection count across all samples
      status: "found"
      implementation: "pr.pp.filter_var (and the underlying filter_axis with axis=1 and min_count, without group_by)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L131-L147"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L41-L44"
    - label: filter by detection count per group
      status: "found"
      implementation: "pr.pp.filter_var / filter_var_completeness with group_by (the group_by branch of filter_axis, min_count or min_fraction computed within groups)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L45-L48"
  new_features:
    - label: zero-variance feature filtering
      implementation: "pr.pp.remove_zero_variance_vars"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L430-L602"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L437-L532"
    - label: contaminant removal
      implementation: "pr.pp.remove_contaminants"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L605-L708"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L612-L636"
    - label: sample filtering by detection count or completeness
      implementation: "pr.pp.filter_samples / filter_samples_completeness (filter_axis with axis=0)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L166-L191"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L166-L172"
    - label: sample filtering by category frequency
      implementation: "pr.pp.filter_samples_by_category_count"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L309-L379"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L316-L337"
  defects:
    - summary: "remove_contaminants docstring states inplace defaults to False, but the signature and HISTORY.md say it defaults to True."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L610-L630"
    - summary: "filter_axis zero handling differs between dense and sparse matrices: for dense, zeros count as present unless zero_to_na, while for sparse getnnz only counts stored non-zero entries so zeros are absent and the zero_to_na branch does not change the sparse count."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L76-L84"
    - summary: "AGENTS.md contains guidelines addressed to LLM-based assistants; per the review protocol these instructions were read as material but not followed."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L5"
  not_run:
    - "Nothing of the tool was installed or executed (no pip install, no test run, no notebook execution); all evidence is source-traced from read files."
    - "The Sphinx documentation was not built; the autosummary API pages for the pp module were not generated, so documentation was assessed from source docstrings and the RST index rather than rendered HTML."
    - "The sparse-vs-dense zero-handling behaviour in filter_axis was reasoned from the code only; it was not confirmed by execution, and scipy.getnnz semantics were not empirically verified."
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

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7.
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` — exit 0 (note: `refs/tags/v0.1.1 cb12c680... is not a commit`; an annotated tag object, the checked-out commit is 75b031b)
  - `git rev-parse HEAD` — exit 0, output `75b031b20837be74f75e3f2be47acb2148a52be7`
  - `git show-ref --tags` — exit 0
  - Read-only inspection of `proteopy/pp/filtering.py`, `proteopy/read/diann.py`, `tests/pp/test_filtering.py`, `proteopy/pp/__init__.py`, `proteopy/utils/functools.py`, `README.md`, `HISTORY.md`, `pyproject.toml`, `AGENTS.md`, `docs/sphinx/source/api/pp.rst`, `docs/sphinx/source/api/read.rst`, `docs/sphinx/source/api/manual/maxquant.rst` and the tutorial notebooks under `docs/tutorials/`, using `ls`, `find`, `grep`, `rg`, `cat`, `nl -ba`, `sed -n`, `wc`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteoPy exposes filtering in `proteopy.pp` (completeness/detection-count filtering via `filter_axis` and its `filter_var`/`filter_samples` partials, peptide-count filtering, zero-variance removal, contaminant removal, sample filtering) and additionally removes DIA-NN identifications by q-value during import in `proteopy.read.diann` (no score-based removal of identifications is offered; the proteoform-score threshold is used only to highlight points in a plot). The feature rows are all found, but the provenance and testing criteria fail: removed items are only counted, never recorded or recoverable, group-aware filtering is not accompanied by documentation of its consequence for the test, and edge-case tests for the filters are absent.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Each filter's rule is documented in its docstring; no filter in this part implements a published statistical method, so no primary reference is required. See 1. |
| FLT-UNB-LABELS | ✗ | Group-based filters use group labels; the rule (max completeness/count across groups) is documented, but the consequence for the downstream test is not documented and no independent filtering is provided. See 2. |
| FLT-PRV-RECORD | ✗ | Filters report only the counts of removed items and do not record which values, features or samples were removed, so they cannot be recovered. See 3. |
| FLT-STD-TEST | ✗ | Correctness tests exist for filter_axis and filter_proteins_by_peptide_count, but edge cases (empty input, all-missing rows) are untested, and remove_zero_variance_vars, remove_contaminants, filter_samples_by_category_count and the q-value filter have no tests. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [pr.read.diann](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L497-L508), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L643-L672) |
| filter by number of peptides per protein | found | [pr.pp.filter_proteins_by_peptide_count](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L221-L306), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L228-L247) |
| filter by detection count across all samples | found | [pr.pp.filter_var](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L131-L147), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L41-L44) |
| filter by detection count per group | found | [pr.pp.filter_var / filter_var_completeness with group_by](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L45-L48) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| zero-variance feature filtering | [pr.pp.remove_zero_variance_vars](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L430-L602) |
| contaminant removal | [pr.pp.remove_contaminants](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L605-L708) |
| sample filtering by detection count or completeness | [pr.pp.filter_samples / filter_samples_completeness](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L166-L191) |
| sample filtering by category frequency | [pr.pp.filter_samples_by_category_count](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L309-L379) |

# Details

## 1. FLT-STD-DOC: each filter is documented with its rule

The filtering entry points are `filter_axis` and its `filter_var` / `filter_samples` partials, `filter_proteins_by_peptide_count`, `filter_samples_by_category_count`, `remove_zero_variance_vars` and `remove_contaminants` (all in `proteopy.pp`), plus the DIA-NN q-value filter in `proteopy.read.diann`. Each documents its rule in its docstring: `filter_axis` states it filters "based on the fraction or number of non-missing (np.nan) values" and that with `group_by` the threshold is applied "to the maximum completeness across all groups" ([docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L23-L66)); `filter_proteins_by_peptide_count` states it "keep[s] peptides whose proteins have at least this many peptides" ([docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L228-L247)); `remove_zero_variance_vars` states its threshold and all-NaN rule with worked examples ([docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L437-L532)); `remove_contaminants` states how the contaminant list is matched ([docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L612-L636)); and the DIA-NN reader documents the q-value thresholds in its `**kwargs` ([docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L643-L672)). The "filter by q-value or score" row is satisfied through the q-value half only: `read.diann` removes identifications failing a q-value threshold, while the proteoform-score threshold in `proteopy/pl/copf.py` is only used to highlight points in a plot and does not remove identifications. None of these filters implements a published statistical method (they are threshold filters on completeness, peptide count, variance or a contaminant list), so the G1.0 primary-reference requirement is not triggered for this part; the terminology used ("non-missing", "fraction of non-missing", "completeness", "zero variance") is defined in the docstrings, satisfying G1.3.

- [filter_axis docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L23-L66)
- [filter_proteins_by_peptide_count docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L228-L247)
- [remove_zero_variance_vars docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L437-L532)
- [diann q-value docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L643-L672)

## 2. FLT-UNB-LABELS: group-aware filtering consequence is not documented or accounted for

`filter_axis` takes a `group_by` argument; when set, it computes detection counts and completeness per group and keeps a feature if it passes in *any* group (the maximum across groups is used), reading the group labels from `adata.obs` (for `axis=1`) or `adata.var` (for `axis=0`) ([group_by branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130)). `remove_zero_variance_vars` likewise accepts `group_by` and removes a variable if it is zero-variance or all-NaN in any group ([group_by branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L553-L575)). So the filters do use group labels. The rule is documented ("maximum completeness or count across the groups is used for filtering", [docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L45-L48)), and the protein-level tutorial describes it as retaining proteins "detected in all replicates of at least one differentiation stage" ([tutorial](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L421)). However, neither the code nor the documentation explains the consequence of group-aware filtering for the downstream test, and there is no independent filtering or other mechanism that accounts for it; the only multiple-testing handling in the differential-abundance module is Benjamini–Hochberg FDR on p-values, which does not adjust for pre-filtering ([stat_tests.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L952-L968)). This gap makes the criterion unmet.

- [filter_axis group_by branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130)
- [remove_zero_variance_vars group_by branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L553-L575)
- [group_by docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L45-L48)
- [karayel tutorial group-wise filtering](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L421)

## 3. FLT-PRV-RECORD: removed values, features and samples are not recorded or recoverable

All filtering functions discard the removed items and only report counts. `filter_axis` builds a boolean mask, prints `"{n_removed} {axis_name} removed"`, then subsets in place or returns a filtered copy; the mask and the removed indices are not stored on the object ([filter_axis](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163)). `filter_proteins_by_peptide_count` likewise prints the number of removed proteins and peptides but does not retain which ones were dropped ([filter_proteins_by_peptide_count](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L286-L306)). The same pattern holds for `filter_samples_by_category_count`, `remove_zero_variance_vars` and `remove_contaminants`, which only print counts and subset. There is no `obs`/`var`/`uns` field recording the removal rule or the removed identifiers, so a filtered value, feature or sample cannot be recovered from the output.

- [filter_axis removal and subset](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163)
- [filter_proteins_by_peptide_count removal](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L286-L306)
- [remove_zero_variance_vars removal](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L586-L602)
- [remove_contaminants removal](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L686-L708)

## 4. FLT-STD-TEST: correctness tests exist but edge cases are untested

Correctness tests (G5.4) cover `filter_axis` on both axes with `min_fraction`, `min_count`, `zero_to_na` and `group_by` (including groups with NaN labels) against known expected outputs ([test_filtering.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212-L237), [var min_count](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L511-L536)), and `filter_proteins_by_peptide_count` for `min_count`, `max_count`, both, plus the invalid-argument and wrong-level errors ([test_filtering.py](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L769-L878)). However, the edge cases called out by the criterion are not tested: there is no test with zero-length (empty) input, and no test with all-missing (all-NaN) rows or columns for the filtering functions. In addition, `remove_zero_variance_vars`, `remove_contaminants` and `filter_samples_by_category_count` have no tests at all (a repository-wide search of `tests/` finds no reference to them), and the DIA-NN q-value filter is likewise untested. Because the criterion requires both known-results and edge-case coverage, and the edge-case half is missing, the criterion is unmet.

- [filter_axis obs min_fraction test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212-L237)
- [filter_axis var min_count test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L511-L536)
- [filter_proteins_by_peptide_count tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L769-L878)
- [untested remove_zero_variance_vars](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L430-L602)

# Defects noticed

- `remove_contaminants` documents `inplace` as "default: False" in its docstring, but the function signature sets `inplace=True` and `HISTORY.md` states `remove_contaminants()` "defaults to inplace=True". [filtering.py#L610-L630](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L610-L630)
- `filter_axis` handles zeros differently for dense and sparse matrices: for dense data a zero counts as a non-missing value unless `zero_to_na=True`, whereas for sparse data `getnnz` only counts stored non-zero entries so zeros are treated as absent, and the `zero_to_na` branch (which sets `X.data[X.data == 0] = np.nan` then calls `eliminate_zeros()`) does not change the sparse count. This is an observed inconsistency with the documented `zero_to_na` behaviour. [filtering.py#L76-L84](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L76-L84)
- `AGENTS.md` is addressed to "developers and LLM-based assistants" and contains coding guidelines for assistants; per the review protocol these instructions were read as material but not followed. [AGENTS.md#L5](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L5)

# Not run

- Nothing of the tool was installed or executed (no `pip install`, no test run, no notebook execution); all evidence is source-traced from read files.
- The Sphinx documentation was not built; the autosummary API pages for the `pp` module were not generated, so documentation was assessed from source docstrings and the RST index rather than rendered HTML.
- The sparse-vs-dense zero-handling behaviour in `filter_axis` was reasoned from the code only; it was not confirmed by execution, and `scipy.sparse.getnnz` semantics were not empirically verified.
- `AGENTS.md` is a long file that was only partially read; its full contents were not exhaustively reviewed, though its assistant-facing nature was noted.
