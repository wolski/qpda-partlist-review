---
title: "alphapepttools — Missing values: AI-assisted part review"
author: "wolski (AI-assisted, pi / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: missing_values
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: "pi (version unknown)"
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✗"
      reason: "NaN checks (G2.13, G2.15) are present, but undefined values (Inf/-Inf; G2.16) are not checked or handled by the imputation functions. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Imputation functions offer only replace-with-imputed (G2.14c); no user-selectable error (G2.14a) or ignore-with-warning (G2.14b) option. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✗"
      reason: "Group-aware imputation via `group_column` uses group labels but the tool does not account for it in the test (no flagging, down-weighting or uncertainty propagation). See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✗"
      reason: "The imputed matrix is written back in place (X or a layer) with no per-value observed/imputed marking. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✓"
      reason: "Imputation is tested against known reference values (G5.4) and all-NaN features/columns (G5.8c). See 5."
  features:
    - label: matrix imputation
      status: "found"
      implementation: "at.pp.impute_median, at.pp.impute_gaussian, at.pp.impute_knn, at.pp.impute_bpca"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L187-L299"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L20-L23"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "found"
      implementation: "at.pp.impute_gaussian"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L20-L71"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L26-L33"
    - label: kNN or random-forest imputation
      status: "found"
      implementation: "at.pp.impute_knn"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L302-L322"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L360-L410"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "not found"
    - label: hierarchical or within-batch imputation
      status: "found"
      implementation: "group_column argument of at.pp.impute_gaussian, at.pp.impute_median, at.pp.impute_knn, at.pp.impute_bpca"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L164-L177"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L96-L101"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "found"
      implementation: "at.tl.diff_exp_ttest, at.tl.diff_exp_ebayes"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L119-L230"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L655"
  new_features: []
  defects:
    - summary: "impute_gaussian and impute_median docstrings say NaN group_column observations are 'ignored', but the code raises a ValueError."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L101"
    - summary: "impute_knn docstring says 'median imputation' and describes its group_column as 'Computes median separately for each group', contradicting the kNN implementation."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L360"
    - summary: "impute_bpca docstring describes its group_column as 'Computes median separately for each group', contradicting the BPCA implementation."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L517"
  not_run:
    - "The tool was never installed or executed; tests were read, not run. All evidence is source-traced from the checked-out commit."
    - "Nothing else was uncheckable: the part is offered, so every criterion and every feature row was assessed."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: missing_values
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from the local plugin at `<repository>/skills/qpda-review` (commit not recorded).

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (tag `v0.5.1`).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools.git src/alphapepttools` (exit 0)
  - `git -C src/alphapepttools rev-parse HEAD` (exit 0, printed `a72c02b051954b2bc63b8b3abf89d58c2fad7445`)
  - Read-only inspection: `ls`, `find`, `grep`, `rg`, `nl -ba`, `date`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools offers missing-value imputation in its preprocessing module (`at.pp.impute_gaussian`, `impute_median`, `impute_knn`, `impute_bpca`) on an AnnData matrix, and additionally handles missing values inside the statistical model in differential expression (`at.tl.diff_exp_ttest`, `at.tl.diff_exp_ebayes`). The imputation methods are implemented and tested against known values, but the design does not record which values were imputed, does not expose error/ignore/impute choices, and does not account for group-aware imputation in downstream tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | NaN checks (G2.13, G2.15) are present, but undefined values (Inf/-Inf; G2.16) are not checked or handled by the imputation functions. See 1. |
| MIS-STD-OPTIONS | ✗ | Imputation functions offer only replace-with-imputed (G2.14c); no user-selectable error (G2.14a) or ignore-with-warning (G2.14b) option. See 2. |
| MIS-UNB-LABELS | ✗ | Group-aware imputation via `group_column` uses group labels but the tool does not account for it in the test (no flagging, down-weighting or uncertainty propagation). See 3. |
| MIS-PRV-MARK | ✗ | The imputed matrix is written back in place (X or a layer) with no per-value observed/imputed marking. See 4. |
| MIS-STD-TEST | ✓ | Imputation is tested against known reference values (G5.4) and all-NaN features/columns (G5.8c). See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [`pp.impute_median`, `pp.impute_gaussian`, `pp.impute_knn`, `pp.impute_bpca`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L187-L299), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L20-L23) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [`pp.impute_gaussian`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L20-L71), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L26-L33) |
| kNN or random-forest imputation | found | [`pp.impute_knn`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L302-L322), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L360-L410) |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | found | [`group_column` of `pp.impute_*`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L164-L177), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L96-L101) |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | [`tl.diff_exp_ttest`, `tl.diff_exp_ebayes`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L119-L230), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L655) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. MIS-STD-CHECKS: checks for missing and undefined values

The imputation functions guard against missing data: each public `impute_*` calls `_raise_on_nan_values(data, mode="all")`, which raises when a feature is all-NaN, and the internal `_impute_*` helpers short-circuit via `_is_data_complete` when no NaN is present. The statistics used (`np.nanstd`, `np.nanmean`, `np.nanmedian`) are NaN-aware, so data with potential missing values is not passed to `na.rm = FALSE`-type base routines. This satisfies G2.13 and G2.15.

However, undefined values other than NaN — `Inf`, `-Inf` — are neither detected nor handled by the imputation functions. `_is_data_complete` tests only `np.isnan`, and `_raise_on_nan_values` tests only `np.isnan`/`pd.isna`; neither flags `Inf`. Detection of `Inf`/`-Inf` lives only in the separate `pp.detect_special_values`, which the imputation functions do not call. So G2.16 is not met by the part's main functions.

- [`_is_data_complete`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/_utils.py#L7-L22) — checks only `np.isnan`.
- [`_raise_on_nan_values`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/_utils.py#L25-L67) — checks only NaN (any/all modes), no `Inf`.
- [`impute_median` guard](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L278-L292) — NaN-aware median, but no `Inf` handling.
- [`detect_special_values`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/transform.py#L17-L88) — detects `nan`, `zero`, `negative`, `inf`, `negative_inf` (lines 75-79); a separate function not used by imputation.

## 2. MIS-STD-OPTIONS: user choice of error / ignore-with-warning / impute

The part's main functions always impute; they expose no parameter by which a user chooses to error on missing data, to ignore it with a warning, or to impute it. The only automatic behaviours are a hard error for all-NaN features and a log message when data is complete, neither of which is a selectable option. Thus G2.14c (replace with imputed) is offered, while G2.14a (error) and G2.14b (ignore with warning) are not offered as choices.

- [`impute_median`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L202-L299) — signature has `group_column`, `layer`, `inplace`; no missing-value handling option.
- [`impute_gaussian`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L74-L184) — same; only imputes.
- [`impute_knn`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L349-L456) — same; only imputes.

## 3. MIS-UNB-LABELS: group-aware imputation and the downstream test

Every `impute_*` function takes a `group_column` and, when set, computes group-specific statistics and imputes within each group (`adata.obs.groupby(group_column, dropna=True).indices`). This is group-aware imputation: the imputed values depend on group labels. The tool provides no mechanism to account for this in a later test — imputed values are not flagged, not down-weighted, and their uncertainty is not propagated; the imputation writes values straight back into `.X` or a layer. The differential-expression functions (`diff_exp_ttest`, `diff_exp_ebayes`) operate on the resulting matrix without knowledge of which entries were imputed.

- [`impute_gaussian` group-aware branch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L164-L177).
- [`impute_median` group-aware branch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L282-L292).
- [`impute_knn` group-aware branch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L443-L449).
- [`diff_exp_ebayes`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L656) — tests the resulting matrix; no awareness of imputed entries.

## 4. MIS-PRV-MARK: marking observed vs imputed values

The imputation functions write the imputed array back into `adata.X` or `adata.layers[layer]` in place (or return a modified copy when `inplace=False`). No boolean mask, column or attribute records which cells were imputed; there is no provenance of observed vs imputed per value. The output is indistinguishable from an originally complete matrix.

- [`impute_median` write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L294-L299).
- [`impute_gaussian` write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L179-L184).
- [`impute_bpca` write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L575-L580).

## 5. MIS-STD-TEST: correctness and edge-case tests

The tests assert imputation against known reference arrays: `test__impute_nanmedian`, `test__impute_knn`, `test__impute_gaussian`, `test__impute_bpca` each compare the imputed output to a hard-coded `X_ref` (G5.4). Edge cases are covered by tests that feed a feature containing only NaNs (`dummy_data_all_nan`) and assert a `ValueError` (G5.8c, all-NA column), for gaussian, median, kNN and BPCA. Group-column variants (global vs per-group) are also asserted against reference arrays.

- [`test__impute_*` correctness assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L132-L165).
- [`test_impute_gaussian__feature_all_nan`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L261-L269).
- [`test_impute_median__feature_all_nan`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L369-L375).
- [`test_impute_bpca__feature_all_nan`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L570-L576).
- [`dummy_data_all_nan` fixture](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L33-L43).

# Defects noticed

- `impute_gaussian` and `impute_median` docstrings state that NaN `group_column` observations are "ignored" ([gaussian L101](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L101), [median L228](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L228)), but the code raises a `ValueError` ([gaussian L164-L169](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L164-L169), [median L282-L285](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L282-L285)), which is confirmed by the tests that assert a `ValueError` ([gaussian test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L271-L277)).
- `impute_knn` docstring says "Impute missing values using median imputation" ([L360](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L360)) and describes `group_column` as "Computes median separately for each group" ([L375](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L375)), contradicting the kNN implementation.
- `impute_bpca` docstring describes `group_column` as "Computes median separately for each group" ([L517](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L517)), contradicting the BPCA implementation.

# Not run

- The tool was never installed or executed; tests were read, not run. All evidence is source-traced from the checked-out commit.
- Nothing else was uncheckable: the part is offered, so every criterion and every feature row was assessed.
