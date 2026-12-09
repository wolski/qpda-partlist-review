---
title: "proteopy — Missing values: adversary review"
author: "Accountable reviewer unspecified (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: missing_values
  reviewed_report:
    harness: Codex
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "The imputer validates input, masks missingness and guards its reference estimates; all cited ranges match. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "Searches found no ignore-with-warning policy for missing values; only error, imputation and warned filtering exist. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "Group-wise imputation exists but no test consults the imputation mask; the mask is used only for plotting. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "Constant filling in the readers and quantification leaves no observed/imputed flag, so not every value is marked. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "No test anywhere in the tree references the imputer or its mask. See 5."
  feature_checks:
    - label: "matrix imputation"
      outcome: "confirmed"
      reason: "impute_downshift fills missing entries; read.long and read.diann fill_na implementations and docstrings match the cited lines. See 6."
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      outcome: "confirmed"
      reason: "The sampler draws from a downshifted Gaussian documented as simulating below-detection-limit signals. See 7."
    - label: "hierarchical or within-batch imputation"
      outcome: "confirmed"
      reason: "group_by restricts the reference distribution to the chosen obs column; a global fallback for sparse groups is documented. See 8."
    - label: "user-specified constant replacement"
      outcome: "duplicate"
      reason: "Covered by the existing matrix imputation row, which the report itself lists this same fill_na implementation under. See 9."
  not_run:
    - "Runtime behaviour was not checked: the adversary protocol forbids running the tool's code, so no imputation, reader or test was executed."
    - "The defects list of the report was not re-adjudicated; the adversary skill checks verdicts and features only."
    - "The exact Codex CLI version and GPT-6 model ID claimed by the reviewed report could not be independently verified beyond session metadata (cli_version 0.174.0, base instructions naming GPT-6)."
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

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (`git clone --depth 1 --branch v0.1.1`, HEAD matches the pinned commit).
- Session read: Codex JSONL session. The reviewer read the qpda-review skill, cloned the repo, verified HEAD, then read `proteopy/pp/imputation.py` in full (`nl`), `docs/sphinx/source/api/pp.rst`, `AGENTS.md`, and ran targeted `rg` searches over `proteopy/tl/stat_tests.py`, `proteopy/utils/anndata.py`, `proteopy/pp/filtering.py`, `proteopy/pp/normalization.py`, `proteopy/read/long.py`, `proteopy/read/diann.py`, `tests/pp/test_quantification.py` and `HISTORY.md`; a search of `src/proteopy/tests` for `imput|all.missing` returned no matches (exit 1). It then wrote `report.md` and validated its YAML. Every command in the session is read-only inspection; nothing of the tool was installed or executed, consistent with the report's Method section. No instruction addressed to reviewers or AI agents was found in the repository beyond the AGENTS.md note the report itself flags as material.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt).

# Headline

All 5 verdicts are confirmed and no feature claim is false. The one challenge is to the report's own new-feature entry: "user-specified constant replacement" is a duplicate of the existing "matrix imputation" row, which the report already covers with the same `fill_na` implementations. The session shows every cited evidence file was actually opened, and the report correctly notes AGENTS.md content as repository material.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | confirmed | Validation, missingness mask and guarded reference statistics are exactly at the cited lines. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | No ignore-with-warning path exists for missing values in the documented entry points. See 2. |
| MIS-UNB-LABELS | ✗ | confirmed | Group-aware imputation exists; no test reads the imputation mask or propagates imputation uncertainty. See 3. |
| MIS-PRV-MARK | ✗ | confirmed | Reader and quantification `fill_na` paths leave no per-cell observed/imputed flag. See 4. |
| MIS-STD-TEST | ✗ | confirmed | No test in the tree references imputation at all. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | `impute_downshift` and both `fill_na` readers exist at the cited lines and fill missing matrix entries. See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | The sampler is a downshifted Gaussian documented as simulating below-detection-limit signal (Perseus-style). See 7. |
| hierarchical or within-batch imputation | confirmed | `group_by` pools reference statistics per group; sparse-group global fallback is documented. See 8. |
| user-specified constant replacement (new) | duplicate | Covered by the existing "matrix imputation" row, which already lists the same `fill_na` implementations. See 9. |

# Details

## 1. MIS-STD-CHECKS: input checks verified at cited lines

`impute_downshift` calls `check_proteodata(adata)` (line 301), converts zeros to NaN when `zero_to_na` (310-311), maps all non-finite entries to NaN (312), builds `miss_mask = ~np.isfinite(Y)` (320), raises when fewer than three finite values exist globally (326-331) or the global spread is unusable (334-339), and `_check_matrix_values` rejects infinite values in `.X` (anndata.py 212-220). `_impute_by_group` filters to finite group values before estimating median/sd (142-149). All three cited ranges show exactly what the report says. The verdict is supported.

- [impute_downshift body](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L301-L355)
- [infinite-value check](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/anndata.py#L212-L220)
- [group reference statistics](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156)

## 2. MIS-STD-OPTIONS: no ignore-with-warning policy found

I searched the package for `nan_policy`, `skip_na`, `dropna`, `ignore`, and `warn` in the missing-value-relevant modules. The documented options are: explicit `ValueError` when t-test (stat_tests.py 227-238) or ANOVA (499-505) sees NaN, imputation via `impute_downshift`, constant replacement via `fill_na` in the readers, quantification and `differential_abundance` (docstring at 714-716), and the zero-variance filter which warns about and removes all-NaN variables (filtering.py 545-584). The only `warnings.warn` in stat_tests.py (908) concerns log-space transformation, not missing values. No mode proceeds on partially observed data with a warning, so the ✗ verdict stands.

- [t-test NaN error](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L227-L232)
- [zero-variance filter warning](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L545-L584)

## 3. MIS-UNB-LABELS: tests never consult the imputation mask

`impute_downshift(group_by=...)` estimates per-group reference distributions (imputation.py 135-156, branch at 349-353). `imputation_mask_X` is written by the imputer (164-166) and read only by the plotting module `pl/intensities.py` (946, 1078) for the `color_imputed` overlay. In `differential_abundance`, the matrix is taken from `.X` or a layer (829-832) and passed to `stats.ttest_ind` (256-261) or `stats.f_oneway` (509-513) without any reference to the mask, weights, or imputation uncertainty. Group-aware imputation exists and the tests do not account for it, so the ✗ verdict is supported.

- [global and group-aware branches](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L341-L353)
- [matrix selection for differential abundance](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L829-L840)
- [mask consumed only by plotting](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1074-L1082)

## 4. MIS-PRV-MARK: constant filling records no per-cell flag

The imputer writes `.layers["imputation_mask_X"]` and `.uns["imputation"]` in both copy and in-place paths (imputation.py 159-181, 369-385). In contrast, `read/long.py` fills with `intensity_matrix.fillna(float(fill_na))` (598-601) before `_finalize_adata` constructs the AnnData (376-380), and `read/diann.py` fills via `np.where(np.isnan(mat), fill_na, mat)` (598-601); neither records a mask. `pp/quantification.py` fills via `X[np.isnan(X)] = fill_na` (331-333) likewise without a flag. Since not every value in the output can be marked as observed or imputed, the ✗ verdict is supported.

- [mask and metadata writes](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [long-format constant replacement](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L598-L601)

## 5. MIS-STD-TEST: no imputation tests exist

A search of the whole `tests` tree for `imput` and for `downshift|impute` (case-insensitive) returns no matches; `tests/pp` contains only `test_filtering.py` and `test_quantification.py`. The report's cited test file does assert known aggregate values after constant replacement in quantification, including an all-NaN input (test_quantification.py 447-473), but nothing exercises `impute_downshift`, its draws, its mask, or all-missing rows or groups against known values. The ✗ verdict is supported. The session shows the reviewer ran the same negative search (exit 1) and opened the cited test range.

- [public imputation entry point](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L33-L39)
- [constant replacement tests for quantification](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L447-L473)

## 6. Feature: matrix imputation

`proteopy.pp.impute_downshift` exists (imputation.py 184, exported in `pp/__init__.py` line 13) and fills missing entries of the intensity matrix (301-355). `read.long` fills before pivoting/aggregation (long.py 598-601, documented 708-710) and `read.diann` fills after matrix construction (diann.py 598-601, documented 667-670). Every cited range shows the claimed code, and the function does what the label says. Confirmed.

- [impute_downshift](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L184-L226)

## 7. Feature: left-censored imputation

`_impute_rows` draws from `N(median - downshift*sd, (width*sd)^2)` (imputation.py 124-132), and the docstring states it simulates "expression signals below the detection limit as popularised by the Perseus platform" (197-200). This matches the row's scope of replacing missing values for below-detection measurements. Confirmed.

- [downshifted Gaussian sampler](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L124-L132)

## 8. Feature: hierarchical or within-batch imputation

With `group_by=<obs column>`, `_impute_by_group` estimates the reference distribution from finite values within each group only (imputation.py 135-156), documented at 205-212; the report itself notes that a group with fewer than three finite values falls back to global statistics, and the docstring discloses this fallback. The primary behaviour restricts imputation reference statistics to observations sharing a label, which covers the row's "within the same batch" scope when a batch column is used. Confirmed, with the disclosed fallback as a limitation rather than a false claim.

- [group-wise imputation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156)

## 9. New feature: user-specified constant replacement is a duplicate

The label is neutral and the implementation is real: `read.long` (598-601) and `read.diann` (598-601) accept `fill_na` and replace missing intensities with the given constant, documented at long.py 708-710 and diann.py 667-670. However, the part list's existing "matrix imputation" row covers "fills missing entries in a quantification matrix", which constant replacement is a special case of; the reviewed report itself lists the very same `fill_na` implementations under the "matrix imputation" found feature. The proposal is therefore a duplicate of that row.

- [read.long fill_na](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L598-L601)

# Not run

- Runtime behaviour was not checked: the adversary protocol forbids running the tool's code, so no imputation, reader or test was executed.
- The defects list of the report was not re-adjudicated; the adversary skill checks verdicts and features only.
- The exact Codex CLI version and GPT-6 model ID claimed by the reviewed report could not be independently verified beyond session metadata (cli_version 0.174.0, base instructions naming GPT-6).