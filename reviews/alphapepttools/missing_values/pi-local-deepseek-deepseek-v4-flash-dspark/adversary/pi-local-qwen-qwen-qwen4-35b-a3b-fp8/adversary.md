---
title: "alphapepttools — Missing values: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: missing_values
  reviewed_report:
    harness: "pi (version unknown)"
    model: DeepSeek-V4-Flash-DSpark
  harness: "pi 1.8.0"
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "Imputation guards check only NaN; no Inf/-Inf detection in the impute path, detect_special_values is not called by it. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "The impute_* signatures expose no error/ignore option; they always impute. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "group_column imputation exists but no flagging, down-weighting or uncertainty propagation reaches the diff-exp tests. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "Imputed values are written back into .X/a layer with no per-value observed/imputed marking anywhere in the module. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "Correctness tests against hard-coded reference arrays and all-NaN feature tests exist for all four methods at the cited lines. See 5."
  feature_checks:
    - label: matrix imputation
      outcome: "confirmed"
      reason: "All four impute_* functions exist and fill missing matrix entries; api.md lists them. See 6."
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      outcome: "confirmed"
      reason: "_impute_gaussian samples from a mean shifted 1.8 std below the feature mean (Perseus-style down-shifted normal), as the docstring states. See 7."
    - label: kNN or random-forest imputation
      outcome: "confirmed"
      reason: "_impute_knn wraps sklearn KNNImputer; the label allows kNN or random forest and kNN is implemented. See 8."
    - label: hierarchical or within-batch imputation
      outcome: "confirmed"
      reason: "group_column restricts imputation to observations sharing a label, which is within-batch when a batch column is passed; docs do not name batch explicitly, noted. See 9."
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      outcome: "confirmed"
      reason: "_nan_lmfit and nan_safe_ttest_ind fit/test on observed values only; ebayes docstring says 'Handles missing values without imputation'. See 10."
  not_run:
    - "Tests were read, not run; the tool was never installed or executed (consistent with the reviewed report's own Not run)."
    - "The claim that a group_column equal to a batch column yields 'within-batch' imputation rests on the generic group mechanism; no tutorial or doc in the repo demonstrates imputation with a batch group column, so the within-batch framing could not be checked against a documented example."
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

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (tag `v0.5.1`)
- Session read: the session shows the reviewer read the qpda-review skill files, cloned the repo, read `pp/impute.py`, `tests/pp/test_impute.py`, `pp/_utils.py`, `pp/__init__.py`, `_decorator.py`, `tl/diff_exp/ebayes.py` (ranges 119–240, 600–720, 720–920, 642–655, 155–175, 530–600), `tl/diff_exp/ttest.py` (1–280, 19–90), `pp/transform.py`, `pp/data.py`, `docs/api.md`, and grepped README/docs/notebooks/references.bib; then `nl -ba` passes over impute.py, _utils.py, api.md and test_impute.py, plus `git status` on the clone and a YAML/quote self-check of the report. No installation or execution of the tool; nothing else unaccounted for.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All five verdicts are confirmed against the pinned commit; no false feature claims — all five found features check out, with one caveat that "within-batch" imputation is only available through the generic `group_column` mechanism and is not demonstrated with a batch column in the documentation. The session shows every cited evidence file was opened and that the reviewer never installed or ran the tool; no prompt-injection-like text was found in the repository.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✗ | confirmed | NaN-only checks; G2.16 (Inf/-Inf) unmet by the impute functions. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | No error/ignore option in any impute_* signature. See 2. |
| MIS-UNB-LABELS | ✗ | confirmed | Group-aware imputation is not accounted for downstream. See 3. |
| MIS-PRV-MARK | ✗ | confirmed | No per-value observed/imputed marking. See 4. |
| MIS-STD-TEST | ✓ | confirmed | Correctness and all-NaN tests present at the cited lines. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | Four impute_* functions exist and fill missing matrix entries. See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | Down-shifted normal (Perseus-style) implemented in _impute_gaussian. See 7. |
| kNN or random-forest imputation | confirmed | kNN via sklearn KNNImputer; label is satisfied by the kNN branch. See 8. |
| hierarchical or within-batch imputation | confirmed | group_column restricts imputation to same-label observations; within-batch via batch column, not shown in docs. See 9. |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | confirmed | diff_exp_ebayes/_nan_lmfit and diff_exp_ttest/nan_safe_ttest_ind handle NaN in-model without imputation. See 10. |

# Details

## 1. MIS-STD-CHECKS: NaN-only checks, no Inf handling

Verified at the pinned commit. Every public `impute_*` calls `_raise_on_nan_values(data, mode="all")` (impute.py L162, L279, L440, L565) and the internal helpers short-circuit via `_is_data_complete`, which tests only `np.isnan` (_utils.py L22); `_raise_on_nan_values` tests only `pd.isna`/`np.isnan` (_utils.py L49–65). The cited ranges L7–22 and L25–67 of `_utils.py` show exactly this. `detect_special_values` (transform.py L17–88) does detect `inf`/`negative_inf` at L78–79, but a repository grep shows it is used only in `metrics/sample_and_feature_level.py`, `pp/__init__.py` and `nanlog` — never by the imputation functions. So G2.13/G2.15 are met, G2.16 is not, and the ✗ verdict stands. All cited links were opened by the session.

- [`_is_data_complete`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/_utils.py#L7-L22)
- [`_raise_on_nan_values`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/_utils.py#L25-L67)
- [`detect_special_values`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/transform.py#L17-L88)

## 2. MIS-STD-OPTIONS: no user-selectable error/ignore/impute

Verified. `impute_median` (L203–209: `group_column`, `layer`, `inplace`), `impute_gaussian` (L75–84), `impute_knn` (L350–358) and `impute_bpca` (L482–490) have no parameter choosing between erroring, ignoring with a warning, or imputing; they always impute. The only automatic behaviours are the hard `ValueError` for all-NaN features and an info log when data is complete. Cited ranges L202–299, L74–184, L349–456 match. The ✗ verdict stands.

- [`impute_median`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L202-L299)
- [`impute_gaussian`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L74-L184)
- [`impute_knn`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L349-L456)

## 3. MIS-UNB-LABELS: group-aware imputation unaccounted for in the test

Verified. Each `impute_*` has a group branch computing group-specific statistics on `adata.obs.groupby(group_column, dropna=True).indices` (impute.py L164–177, L282–292, L443–449, L568–573 — the cited ranges match). Imputed values are written straight into `.X`/a layer; a grep of impute.py finds no mask, flag or uncertainty record, and `diff_exp_ebayes` (L638–656) / `diff_exp_ttest` consume the resulting matrix with no knowledge of imputed entries. The ✗ verdict stands.

- [`impute_gaussian` group branch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L164-L177)
- [`diff_exp_ebayes`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L656)

## 4. MIS-PRV-MARK: no observed/imputed marking

Verified. Write-back ranges match: impute_median L294–299, impute_gaussian L179–184, impute_bpca L575–580 (impute_knn L451–456 likewise). A grep for `mask|observed|flag` in impute.py returns nothing, and no `impute_*` writes to `adata.obs`, `adata.obsm` or any auxiliary store; the output is indistinguishable from a complete matrix. The ✗ verdict stands.

- [`impute_median` write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L294-L299)
- [`impute_bpca` write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L575-L580)

## 5. MIS-STD-TEST: correctness and edge-case tests

Verified. `test__impute_nanmedian` (L132), `test__impute_knn` (L141), `test__impute_gaussian` (L150) and `test__impute_bpca` (L159) each assert `np.isclose`/`allclose` against a hard-coded `X_ref` — the cited range L132–165 covers all four. All-NaN feature tests exist for gaussian (L261–269), median (L369–375), kNN (L473–477, misnamed `test_impute_median__feature_all_nan` inside `TestImputeKNNAnnData`) and bpca (L570–576), each asserting a `ValueError` on `dummy_data_all_nan` (fixture at L33–43). The report's claim that all four methods have all-NaN tests is true despite the kNN test's misnomer. The ✓ verdict stands.

- [`test__impute_*` correctness assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L132-L165)
- [`test_impute_gaussian__feature_all_nan`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L261-L269)
- [`dummy_data_all_nan`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L33-L43)

## 6. matrix imputation: exists and does what the label says

All four functions exist in impute.py and replace missing entries of the matrix; `docs/api.md` L20–23 lists `pp.impute_gaussian`, `pp.impute_median`, `pp.impute_knn`, `pp.impute_bpca` as documented API. The cited evidence range L187–299 shows only the median pair, but the other three implementations are visible in the same file at the lines the report cites elsewhere; the evidence does demonstrate the labelled capability. Confirmed.

- [`impute_median`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L187-L299)
- [api.md](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L20-L23)

## 7. left-censored imputation: down-shifted normal implemented

`_impute_gaussian` (impute.py L20–71) centers the sampling distribution at `means - std_offset * stds` with `std_offset=1.8` below the feature mean and samples from it for each NaN (L60–69); the docstring (L26–33, the cited documentation range) explicitly describes the Perseus-style down-shift. No minimum-value imputation exists, but the label's "e.g." is satisfied by the down-shifted normal. Confirmed.

- [`_impute_gaussian`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L20-L71)

## 8. kNN or random-forest imputation: kNN implemented

`_impute_knn` (impute.py L302–322) wraps `sklearn.impute.KNNImputer`; the public `impute_knn` (L350–456) adds group handling and layer/X write-back. The cited documentation range L360–410 is the docstring (which, as the report's defects note, mislabels the method "median imputation" — a defect, not a feature problem). No random forest, but the label is "kNN or random-forest". Confirmed.

- [`_impute_knn`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L302-L322)

## 9. hierarchical or within-batch imputation: group_column mechanism

The evidence range impute.py L164–177 shows the group branch and the documentation range L96–101 the `group_column` docstring; both match. When set, imputation is restricted to samples sharing a group label, which is within-batch imputation when the column is a batch column. Caveat: no tutorial or doc in the repo imputes with a batch group column (tutorial 01 calls `impute_gaussian` without `group_column`; other `group_column` uses in notebooks are for `normalize`/`irs`), and the docstring speaks of "groups", not batches; there is no batch hierarchy. The mechanism covers the "within-batch" half of the label, so confirmed, with the interpretation noted under Not run.

- [`impute_gaussian` group branch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L164-L177)
- [`group_column` docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L96-L101)

## 10. model-based handling without an imputed matrix: in-model NaN handling

`_nan_lmfit` (ebayes.py L119–230) fits each feature on observed values only (`obs_mask = ~np.isnan(y)`, L174–176) with per-feature degrees of freedom, and `diff_exp_ebayes` (L638–656) documents "Handles missing values without imputation" (L649, within the cited L647–655). `diff_exp_ttest` (ttest.py L138) delegates to `nan_safe_ttest_ind` (L19–90), which omits NaNs and returns NaN when fewer than `min_valid_values` observations exist. These account for unobserved values within the model without filling the matrix, matching the label (no hurdle model or probabilistic dropout, but the label's "e.g." is satisfied). Confirmed.

- [`_nan_lmfit`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L119-L230)
- [`diff_exp_ebayes` docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L655)
- [`nan_safe_ttest_ind`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L19-L90)

# Not run

- Tests were read, not run; the tool was never installed or executed (consistent with the reviewed report's own Not run).
- The claim that a `group_column` equal to a batch column yields "within-batch" imputation rests on the generic group mechanism; no tutorial or doc in the repo demonstrates imputation with a batch group column, so the within-batch framing could not be checked against a documented example.