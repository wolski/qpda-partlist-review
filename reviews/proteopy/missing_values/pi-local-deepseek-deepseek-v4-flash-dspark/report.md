---
title: "proteopy — Missing values: AI-assisted part review"
author: "Review agent (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: missing_values
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "The imputation function checks for missing/undefined values and never assumes their absence. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Only imputation (G2.14c) is offered; no user-selectable error (G2.14a) or ignore-with-warning (G2.14b) handling. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✓"
      reason: "group_by uses group labels but imputed values are flagged via .layers['imputation_mask_X']. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✓"
      reason: "Each value is marked observed/imputed in .layers['imputation_mask_X']. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✗"
      reason: "No tests exist for the imputation function (correctness or all-NA edge cases). See 5."
  features:
    - label: matrix imputation
      status: "found"
      implementation: "proteopy.pp.impute_downshift (fills missing entries of .X)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L341-L355"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L195-L218"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "found"
      implementation: "proteopy.pp.impute_downshift (downshifted Gaussian, Perseus-style)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L124-L132"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L197-L200"
    - label: kNN or random-forest imputation
      status: "not found"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "not found"
    - label: hierarchical or within-batch imputation
      status: "unclear"
      note: "impute_downshift accepts a generic `group_by` obs column that pools the reference distribution per group (any obs column, not batch-specific) and documents no batch hierarchy; it only partly matches this row."
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "not found"
  new_features: []
  defects: []
  not_run: []
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: missing_values
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 912e504db7a59dfd339b80b940f5d85af7d351ca.

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1 resolves to commit 75b031b20837be74f75e3f2be47acb2148a52be7; the tag object was peeled by `git clone --depth 1 --branch v0.1.1`).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` → exit 0 (warned the tag is not a commit; switched to detached HEAD at 75b031b…)
  - `git -C src/proteopy rev-parse HEAD` → `75b031b20837be74f75e3f2be47acb2148a52be7` (exit 0)
  - `find src/proteopy/proteopy -type f | sort` → exit 0
  - `find src/proteopy/docs -type f | sort` → exit 0
  - `find src/proteopy/tests -type f | sort` → exit 0
  - `grep -rn "imput" src/proteopy/tests` → exit 1 (no matches; no imputation tests)
  - `ls -la src/proteopy/tests/pp/` → exit 0 (only test_filtering.py, test_quantification.py)
  - `grep -rn "imputation_mask" src/proteopy/proteopy` → exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.
- The repository contains an `AGENTS.md` (repository/agent instructions). It was read only as material to assess; its instructions were not followed.

# Headline

ProteoPy's missing-values part is a single imputation function, `proteopy.pp.impute_downshift`, a Perseus-style downshifted-Gaussian (left-censored) imputer that fills `.X` and records an imputation mask and run metadata. The part offers matrix and left-censored imputation only, marks observed/imputed values, and does not use group labels except through an optional `group_by`; it is not covered by any tests and offers no choice of error/ignore handling.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | The function checks for missing and undefined values and never assumes their absence. See 1. |
| MIS-STD-OPTIONS | ✗ | Only imputation (G2.14c) is offered; no error (G2.14a) or ignore-with-warning (G2.14b) user choice. See 2. |
| MIS-UNB-LABELS | ✓ | `group_by` uses group labels but imputed values are flagged in `.layers['imputation_mask_X']`. See 3. |
| MIS-PRV-MARK | ✓ | Every value is marked observed/imputed in `.layers['imputation_mask_X']`. See 4. |
| MIS-STD-TEST | ✗ | No tests exist for the imputation function (correctness or all-NA edge cases). See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [`proteopy.pp.impute_downshift`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L184-L385), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L195-L218) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [`impute_downshift` downshifted Gaussian](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L124-L132), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L197-L200) |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | unclear | `impute_downshift(group_by=...)` pools per-group stats; generic obs column, not batch-specific, no hierarchy (see Details 6). |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. MIS-STD-CHECKS: checks for missing and undefined values, never assumes their absence

The entry point is `proteopy.pp.impute_downshift`. At entry it calls `check_proteodata(adata)` (which validates structure, index uniqueness and rejects infinite values in `.X`), then builds a working matrix `Y`: `zero_to_na` turns exact zeros into `NaN`, and `Y[~np.isfinite(Y)] = np.nan` folds `Inf`/`-Inf` into missing (G2.13, G2.16). A `miss_mask = ~np.isfinite(Y)` is built and the function errors when fewer than three finite values remain or the global standard deviation is zero/non-finite. For G2.15, all summary statistics are computed only on the filtered finite values (`y_finite = Y[np.isfinite(Y)]`, then `np.median`/`np.std`), and the per-group helper filters with `np.isfinite` before `np.median`/`np.std`; the log-transform heuristic likewise filters with `np.isfinite`.

- [impute_downshift body — missing/undefined handling and finite checks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L308-L339)
- [per-group helper filters finite values](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L140-L151)
- [log-transform heuristic filters finite values](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/array.py#L22-L33)

## 2. MIS-STD-OPTIONS: users can choose error / ignore-with-warning / impute

The part's only user-facing function is `impute_downshift`, whose documented behaviour is to impute (G2.14c). Its parameters (`zero_to_na`, `downshift`, `width`, `group_by`, `inplace`, `force`, `random_state`, `verbose`) control how the imputation is performed, but provide no way to instead error on missing values (G2.14a) or ignore them with a default warning/message (G2.14b). The `ValueError` raised when fewer than three finite values exist or when data are non-log-transformed (`force=False`) is an input-validation failure, not a user-selectable missing-data handling option. G2.14 is therefore only partly met, so the criterion is ✗.

- [parameter list of impute_downshift](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L184-L193)
- [docstring documents imputation-only behaviour and the validation errors](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L264-L273)

## 3. MIS-UNB-LABELS: group-aware imputation is accounted for by flagging imputed values

`impute_downshift` accepts `group_by=<obs column>`; when set, `_impute_by_group` pools the reference distribution per label (using `adata.obs[group_by]`) and falls back to global stats when a group has fewer than three finite values. This is group-aware imputation, so group labels enter this step. The tool accounts for it by recording a per-value flag: `_store_downshift_imputation_metadata` writes `.layers["imputation_mask_X"]` (`True` where imputed) and records `group_by` in `.uns["imputation"]`. The plotting function `proteopy.pl.intensity_hist` resolves and colours by this mask. The differential-abundance test (`proteopy.tl`) does not consume the mask — it only requires the matrix to be free of `NA` before testing — but the documented design still flags the imputed values as the accounting mechanism.

- [group-aware imputation using adata.obs[group_by]](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156)
- [imputation mask and group_by recorded](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [plotting resolves the imputation mask](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1072-L1085)

## 4. MIS-PRV-MARK: every value is marked observed or imputed

`_store_downshift_imputation_metadata` writes `target.layers["imputation_mask_X"] = miss_mask.astype(bool)`, where `miss_mask = ~np.isfinite(Y)` marks exactly the positions that were imputed. Positions not marked (mask `False`) are observed, so each output value carries an observed/imputed flag. This is documented in the docstring ("`.layers["imputation_mask_X"]` — boolean mask; `True` marks positions that were imputed") and is used by `proteopy.pl.intensity_hist` to split measured vs imputed.

- [mask written to a layer](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L163-L166)
- [docstring documents the mask](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L256-L259)

## 5. MIS-STD-TEST: imputation is not tested

There is no test file for imputation. The `tests/pp/` directory contains only `test_filtering.py` and `test_quantification.py`; a search of the whole `tests/` tree for `impute`/`imput`/`imputation` returned no matches. Consequently there are no correctness tests (G5.4) for the downshifted-Gaussian sampling and no edge-condition tests (G5.8c) for all-`NA` rows/groups. The criterion is therefore ✗.

- [tests/pp directory contains only filtering and quantification tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L1-L9)
- [no imputation test alongside filtering tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L9)

## 6. hierarchical or within-batch imputation: partially matched

The row asks for a batch hierarchy or restricting imputation to observations within the same batch. `impute_downshift` provides `group_by`, which restricts the reference distribution used to impute each row to the group (label) the row belongs to. However, `group_by` accepts any `adata.obs` column (not a dedicated batch concept), there is no nested/hierarchical grouping, and the documentation describes it generically as "per-group distribution pooled across all samples sharing the same label." The code and documentation therefore only partly match the row, so the feature is `unclear`.

- [group_by parameter documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L233-L236)
- [per-group pooling implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L349-L353)

# Defects noticed

- none

# Not run

- none
