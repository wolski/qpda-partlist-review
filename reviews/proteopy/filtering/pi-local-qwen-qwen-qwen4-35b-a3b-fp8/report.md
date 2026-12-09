---
title: "proteopy — Filtering: AI-assisted part review"
author: "pi user (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Every filter documents its rule in its docstring and on the API page; none implements a published method, so no primary reference is required. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "filter_axis and remove_zero_variance_vars use group labels via group_by, but nothing documents the consequence for downstream tests or accounts for it. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Filters print only a count of removed items and subset in place; removed rows, samples or features are not recorded with the rule and cannot be recovered. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "filter_axis and filter_proteins_by_peptide_count are tested against hand-computed results with group/NaN edge cases, but four of the filtering entry points have no tests and no empty-input or all-NaN-row tests exist. See 4."
  features:
    - label: "filter by q-value or score"
      status: "found"
      implementation: "pr.read.diann keyword arguments precursor_pval_max / gene_pval_max / global_precursor_pval_max (DIA-NN v1.0.0 handler) and max_precursor_q / max_protein_q / max_global_precursor_q (v1.9.1 handler)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L238-L250 and https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L497-L508"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L645-L662"
    - label: "filter by number of peptides per protein"
      status: "found"
      implementation: "pr.pp.filter_proteins_by_peptide_count (min_count / max_count)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L221-L306"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L228-L248 and https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L20-L20"
    - label: "filter by detection count across all samples"
      status: "found"
      implementation: "pr.pp.filter_var / pr.pp.filter_var_completeness / pr.pp.filter_samples / pr.pp.filter_samples_completeness (filter_axis with min_count / min_fraction, no group_by)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L131-L147"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L37-L44 and https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L137-L138"
    - label: "filter by detection count per group"
      status: "found"
      implementation: "pr.pp.filter_var / pr.pp.filter_samples with group_by (filter_axis)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L45-L48"
  new_features:
    - label: "zero-variance variable removal"
      implementation: "pr.pp.remove_zero_variance_vars"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L430-L602"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L437-L467 and https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L22-L22"
    - label: "contaminant removal"
      implementation: "pr.pp.remove_contaminants"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L605-L708"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/manual/maxquant.rst#L93-L111"
    - label: "sample filtering by metadata category count"
      implementation: "pr.pp.filter_samples_by_category_count"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L309-L379"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L316-L337 and https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L21-L21"
    - label: "decoy and non-proteotypic precursor removal at read time"
      implementation: "pr.read.diann (decoy and single-protein-mapping filtering inside both version handlers)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L228-L233 and https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L481-L489"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L689-L690"
  defects:
    - summary: "remove_contaminants docstring states inplace defaults to False, but the signature default is inplace=True (HISTORY.md confirms the change to True was intentional)."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L610-L610 and https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L630-L631"
    - summary: "The DIA-NN v1.0.0 reader tests q-value thresholds with truthiness (if precursor_pval_max:), so a threshold of 0 is silently ignored although the docstring documents these arguments as the maximum Q.Value."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L238-L250"
  not_run:
    - "No tests were executed; the test files were read only."
    - "Whether the doctest examples in remove_zero_variance_vars are exercised by CI could not be determined; no doctest configuration was found in pyproject.toml or the workflow file, so the examples were treated as documentation, not tests."
    - "Tutorials were read, not executed."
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

qpda-review, from local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1)
- Commands run (all exit status 0 unless noted):
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy`
  - `git -C src/proteopy rev-parse HEAD`
  - `ls`, `find`, `grep -rn`, `nl -ba`, `sed -n`, `wc -l`, `grep -n "^def test"` over the clone (read-only inspection; exit status 1 only where a grep pattern had no match or a path did not exist)
  - `pi --version`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

proteopy offers a documented set of content-based filters in `proteopy.pp` (completeness/detection-count filtering on either axis, globally or per group, peptide-count filtering, zero-variance and contaminant removal) plus q-value, decoy and proteotypicity filtering inside the DIA-NN reader. Every filter rule is documented and the core filters are well tested against hand-computed expectations, but group labels enter filtering without any accounting for downstream testing, removed items are not recorded or recoverable, and several entry points have no tests at all.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Every filter documents its rule in its docstring and on the API page; none implements a published method. See 1. |
| FLT-UNB-LABELS | ✗ | `group_by` filters use group labels; the consequence for tests is neither documented nor accounted for. See 2. |
| FLT-PRV-RECORD | ✗ | Only removal counts are printed; removed rows/features/samples are not recorded with the rule and are not recoverable. See 3. |
| FLT-STD-TEST | ✗ | Two entry points are well tested with edge cases; four have no tests, and no empty-input or all-NaN-row tests exist. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [pr.read.diann q-value kwargs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L238-L250), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L645-L662) |
| filter by number of peptides per protein | found | [pr.pp.filter_proteins_by_peptide_count](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L221-L306), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L228-L248) |
| filter by detection count across all samples | found | [pr.pp.filter_var / filter_samples (filter_axis)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L131-L147), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L137-L138) |
| filter by detection count per group | found | [pr.pp.filter_var / filter_samples with group_by](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L45-L48) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| zero-variance variable removal | [pr.pp.remove_zero_variance_vars](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L430-L602) |
| contaminant removal | [pr.pp.remove_contaminants](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L605-L708) |
| sample filtering by metadata category count | [pr.pp.filter_samples_by_category_count](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L309-L379) |
| decoy and non-proteotypic precursor removal at read time | [pr.read.diann](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L481-L489) |

# Details

## 1. FLT-STD-DOC: filter rules documented

I read every filtering entry point exported from `proteopy.pp` ([`pp/__init__.py`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L1-L10)) and each docstring in [`pp/filtering.py`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L22-L66). Each filter states its rule precisely: `filter_axis` defines the minimum non-missing fraction or count and how `group_by` applies the threshold to the maximum across groups ([L37-L48](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L37-L48)); `filter_proteins_by_peptide_count` states the min/max peptide-count rule ([L235-L238](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L235-L238)); `remove_zero_variance_vars` states the variance-at-or-below-`atol` and all-NaN rules ([L437-L443](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L437-L443)); `remove_contaminants` states the identifier-matching rule and file formats ([L619-L629](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L619-L629)); the DIA-NN q-value thresholds are documented as arguments of `read.diann` ([L645-L662](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L645-L662)). All eight `pp` filters are listed on the [API page](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L10-L23), and the README shows the completeness filter in use ([L137-L138](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L137-L138)).

None of these filters implements a published method: they are content-based rules (non-missing count/fraction, peptide count, variance, contaminant identifier matching), and the q-value filtering applies thresholds to scores already computed by DIA-NN rather than computing a method itself. The criterion requires a primary reference only "where it implements a published method", so documenting each rule suffices. Terminology ("completeness", "non-missing", "zero variance") is defined in the docstrings, meeting G1.3 in this part.

- [filter_axis docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L22-L66)
- [filter_proteins_by_peptide_count docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L228-L248)
- [remove_zero_variance_vars docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L437-L467)
- [remove_contaminants docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L612-L637)
- [read.diann docstring, q-value kwargs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L645-L662)
- [API page, Filtering rubric](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L10-L23)

## 2. FLT-UNB-LABELS: group labels used without accounting for the test

Two documented filters use group labels. `filter_axis` accepts `group_by` and computes per-group non-missing counts/completeness, keeping a feature if it passes in *any* group ([L90-L130](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130)); the tests exercise this with group columns labelled `g1`/`g2` ([test_filtering.py L376-L428](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L376-L428)). `remove_zero_variance_vars` accepts `group_by` and removes a variable if its variance is at or below `atol`, or it is all-NaN, in *any* group ([L553-L575](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L553-L575)).

The criterion allows group-aware filters only where the tool documents the consequence for the test and accounts for it. Neither the `filter_axis` docstring ([L45-L48](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L45-L48)) nor the `remove_zero_variance_vars` docstring ([L449-L452](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L449-L452)) nor any tutorial or page in the repository discusses what a group-aware filter does to a subsequent differential-expression test (e.g. selection bias, independent filtering), and no code records or propagates such an accounting. The non-grouped filters do not use labels; the criterion fails on the group-aware ones.

- [filter_axis group_by branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L90-L130)
- [remove_zero_variance_vars group_by branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L553-L575)
- [group_by docstring (no test consequence stated)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L45-L48)

## 3. FLT-PRV-RECORD: removed items are not recorded or recoverable

I traced what each filter writes out. `filter_axis` computes a boolean mask, prints `"{n_removed} {axis_name} removed"` and subsets the AnnData in place or returns the filtered object ([L142-L163](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163)); `filter_proteins_by_peptide_count` prints counts of removed proteins and peptides ([L286-L306](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L286-L306)); `filter_samples_by_category_count` prints a count ([L368-L379](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L368-L379)); `remove_zero_variance_vars` optionally prints counts ([L586-L602](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L586-L602)); `remove_contaminants` prints counts ([L686-L708](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L686-L708)); the DIA-NN reader prints row counts and raises on empty results ([L510-L518](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L510-L518)).

None of them records *which* rows, samples or features were removed, nor the rule or threshold that removed each one, in the output AnnData (no `.obs`/`.var`/`.uns` entry is written) or to any file. The removed data is discarded by the in-place subsetting and is not recoverable from the result. The criterion requires every removed item to be recorded with its rule and be recoverable; neither is provided.

- [filter_axis removal path](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163)
- [filter_proteins_by_peptide_count removal path](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L286-L306)
- [remove_zero_variance_vars removal path](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L586-L602)

## 4. FLT-STD-TEST: partial test coverage, no edge-case coverage for empty or all-missing input

The test file [`tests/pp/test_filtering.py`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L1-L878) covers `filter_axis` on both axes for `min_fraction`, `min_count`, both combined, `zero_to_na`, `group_by` with singleton groups, multiple groups and NaN-valued group labels, asserting exact expected index lists for both inplace and copied modes ([L212-L321](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212-L321), [L323-L481](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L323-L481)); and `filter_proteins_by_peptide_count` for min, max, combined, invalid ranges and wrong input level ([L769-L878](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L769-L878)). These are correctness tests against hand-computed expectations (G5.4-style) with some edge conditions (G5.8c-style NaN group labels).

However, the criterion asks that filters be tested against known results *and* edge cases such as empty input and all-missing rows. I found no test constructing an empty AnnData or an all-NaN row/column for any filter; `tests/read/` contains no test for the DIA-NN reader, so the q-value, decoy and proteotypicity filtering is untested; and `remove_zero_variance_vars`, `filter_samples_by_category_count` and `remove_contaminants` — three of the eight exported filters — have no test file at all (the `tests/pp` directory contains only `test_filtering.py` and `test_quantification.py`). The criterion is half met: correctness tests exist for the two main entry points, but the required edge cases and coverage of the remaining filters are absent.

- [test_filter_axis obs tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212-L321)
- [test_filter_axis groupby tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L376-L481)
- [test_filter_proteins_by_peptide_count tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L769-L878)
- [test_filtering.py imports (only filter_axis and filter_proteins_by_peptide_count are tested)](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L6-L9)

# Defects noticed

- The `remove_contaminants` docstring states `inplace : bool, optional (default: False)` ([filtering.py L630-L631](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L630-L631)) while the signature default is `inplace=True` ([L610](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L610-L610)); [HISTORY.md L34](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/HISTORY.md#L34-L34) records the change to `inplace=True` as intentional, so the docstring contradicts the code.
- The DIA-NN v1.0.0 reader guards the q-value thresholds with truthiness (`if precursor_pval_max:`, `if global_precursor_pval_max:`, `if gene_pval_max:`) at [diann.py L238-L250](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L238-L250), so passing a threshold of `0` silently applies no filter, although the docstring documents these arguments as the maximum Q.Value.

# Not run

- No tests were executed; the test files were read only (per the skill's read-only rule).
- Whether the doctest examples in `remove_zero_variance_vars` are exercised by CI could not be determined: no doctest configuration was found in `pyproject.toml` or in `.github/workflows/format-code_perform-tests_on_push-pr.yaml`, so the examples were treated as documentation, not as tests.
- Tutorials (`.ipynb`) were read, not executed.