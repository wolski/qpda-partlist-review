---
title: "proteopy — Missing values: adversary review"
author: "Adversary agent (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "impute_downshift folds zeros/Inf into NaN, builds miss_mask = ~isfinite, and computes all stats on finite values only. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "impute_downshift is the only missing-value handler and offers no error or ignore-with-warning choice; completeness filtering removes axes rather than offering those options. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "group_by pools per label and the output carries the imputation mask the criterion names as an accounting mechanism. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "_store_downshift_imputation_metadata writes layers['imputation_mask_X'] = miss_mask.astype(bool) covering every position. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "tests/ contains no imputation test at all: only test_filtering.py and test_quantification.py in tests/pp, and grep for imput over tests/ has no matches. See 5."
  feature_checks:
    - label: matrix imputation
      outcome: "confirmed"
      reason: "impute_downshift fills missing entries of .X from a fitted Gaussian and writes the imputed matrix back. See 6."
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      outcome: "confirmed"
      reason: "_impute_rows samples from N(median - downshift*sd, (width*sd)^2), a Perseus-style left-censored downshift. See 7."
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

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1, peeled; matches the report)
- Session read: the reviewer read the qpda-review skill, part list, report template and standards (G2.13–G2.16, G5.4, G5.8); cloned the repo; read README.md, proteopy/pp/imputation.py (in full and in ranges), proteopy/pp/__init__.py, docs/sphinx/source/api/pp.rst, proteopy/utils/anndata.py, proteopy/utils/array.py, proteopy/tl/stat_tests.py (200–260, 224–240), proteopy/pl/intensities.py (930–1050, 1060–1150, 1070–1085), a tutorial notebook section, and tests/pp/test_filtering.py and test_quantification.py (1–12); ran greps for "imput"/"imputation_mask" over tests/, docs/, and the package (no test matches), listed tests/pp, inspected the repository's AGENTS.md only as material, checked harness env vars; wrote and YAML-validated report.md; confirmed the clone was left unmodified. Nothing of the tool was installed or executed.
- Prompt check: passed: the session's first user message equals the rendered prompt

# Headline

All five verdicts are confirmed and both found features are confirmed; there are no false feature claims and nothing disputed. The report's evidence links all resolve to the cited code at the pinned commit, the session shows every cited link was actually opened, and the absence of imputation tests — the basis of the two ✗ verdicts — reproduces exactly.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | confirmed | Missing/undefined handling is real and on the documented path. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | No error or ignore-with-warning option exists anywhere in the part. See 2. |
| MIS-UNB-LABELS | ✓ | confirmed | group_by is group-aware and imputed values are flagged in a mask. See 3. |
| MIS-PRV-MARK | ✓ | confirmed | The mask marks exactly the imputed positions; every value carries a flag. See 4. |
| MIS-STD-TEST | ✗ | confirmed | No imputation test exists in the repository at this commit. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | impute_downshift fills missing entries of .X; cited lines show the imputation dispatch and output. See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | Sampling from a left-shifted Gaussian with a Perseus citation; cited lines show the sampler. See 7. |

# Details

## 1. MIS-STD-CHECKS: checks for missing and undefined values, never assumes their absence

Checked at the pinned commit. `impute_downshift` (proteopy/pp/imputation.py) calls `check_proteodata(adata)` at entry, which raises on infinite values in `.X` (`_check_matrix_values`, utils/anndata.py L212-220). The body then converts zeros to NaN (`zero_to_na`), folds `~np.isfinite` into NaN, builds `miss_mask = ~np.isfinite(Y)` (L308-321), and computes global median/sd only on `y_finite = Y[np.isfinite(Y)]` with a guard for fewer than three finite values or non-finite/non-positive sd (L326-339). The per-group helper filters with `np.isfinite` before `np.median`/`np.std` (L140-151, cited range matches). The log-transform heuristic in utils/array.py filters non-finite values before computing statistics (L30-31, within the cited L22-33). The cited ranges all show the claimed code; no counter-evidence found. The session shows the reviewer opened imputation.py, utils/array.py and utils/anndata.py. Confirmed.

- [impute_downshift missing/undefined handling and finite checks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L308-L339)
- [per-group helper filters finite values](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L140-L151)
- [check_proteodata rejects infinite values in .X](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/anndata.py#L212-L220)

## 2. MIS-STD-OPTIONS: no error / ignore-with-warning / impute choice

Looked for anything the reviewer might have missed: I grepped the whole package for missing-value handling and inspected proteopy/pp/filtering.py. The only user-facing missing-value handler is `impute_downshift`; its parameters (`zero_to_na`, `downshift`, `width`, `group_by`, `inplace`, `force`, `random_state`, `verbose`, L184-193) all control how imputation is done, not whether to error or ignore. `filter_samples_completeness` / `filter_var_completeness` drop whole samples/variables by a completeness threshold — that is filtering, not a selectable error/ignore-with-warning/impute handling of missing values. The `ValueError`s are input validation, as the report states. The cited docstring range (L264-273) documents exactly the imputation-only behaviour plus validation errors. Confirmed.

- [parameter list of impute_downshift](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L184-L193)
- [docstring documents imputation-only behaviour and the validation errors](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L264-L273)

## 3. MIS-UNB-LABELS: group-aware imputation is flagged

`group_by` selects `adata.obs[group_by]` and `_impute_by_group` pools the reference distribution per label with a global fallback when a group has fewer than three finite values (L135-156, cited range matches). `_store_downshift_imputation_metadata` writes `.layers["imputation_mask_X"]` and records `group_by` in `.uns["imputation"]` (L159-181, cited range matches). The criterion's own example of accounting is flagging imputed values, which the output does; `proteopy.pl.intensity_hist` resolves the mask (intensities.py L1072-1085, cited range matches). The report's honest note that `proteopy.tl` does not consume the mask (stat_tests.py only enforces NA-free input, L226-238) does not contradict the criterion's flagging example. The session shows all three cited files were opened. Confirmed.

- [group-aware imputation using adata.obs[group_by]](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156)
- [imputation mask and group_by recorded](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [plotting resolves the imputation mask](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1072-L1085)

## 4. MIS-PRV-MARK: every value is marked observed or imputed

L163-166 writes `target.layers["imputation_mask_X"] = miss_mask.astype(bool)`, where `miss_mask = ~np.isfinite(Y)` (L320) is exactly the set of positions written by the imputation step (L341-355), so `True` = imputed and `False` = observed for every entry. The docstring documents the mask at L256-259 (cited range matches) and the plotting function consumes it. The session shows the reviewer opened all cited ranges. Confirmed.

- [mask written to a layer](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L163-L166)
- [docstring documents the mask](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L256-L259)

## 5. MIS-STD-TEST: imputation is not tested

Reproduced independently at the pinned commit: `find src/proteopy/tests -type f` lists only test_filtering.py and test_quantification.py under tests/pp (plus unrelated read/tl/utils tests and data), and `grep -rni "imput" src/proteopy/tests` exits 1 with no matches. So there are no correctness tests (G5.4) for the downshifted-Gaussian sampler and no all-NA edge-condition tests (G5.8c). The session shows the reviewer ran the same searches and opened both cited test files (lines 1-12), so the cited evidence links were opened even though they only show imports; the verdict rests on the directory listing and the empty grep, both shown in the session. Confirmed.

- [tests/pp contains only filtering and quantification tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L1-L9)
- [no imputation test alongside filtering tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L9)

## 6. matrix imputation: found — implementation and evidence exist

`impute_downshift` replaces missing entries of `.X` by sampling from a fitted Gaussian and writes the filled matrix back (`adata.X = Z_out` / `adata_out.X = Z_out`, L355-385). The cited evidence range L341-355 shows the imputation dispatch and the output matrix construction; the cited documentation range L195-218 describes filling NaN (and optionally zero) entries. The label matches the part-list row "Fills missing entries in a quantification matrix". Confirmed.

- [imputation dispatch and output matrix](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L341-L355)
- [docstring describes filling missing entries](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L195-L218)

## 7. left-censored imputation: found — downshifted Gaussian, Perseus-style

`_impute_rows` computes `mu = median - downshift * sd` and samples `rng.normal(loc=mu, scale=width*sd)` into the missing positions (L124-132, cited range matches), i.e. a left-censored (below-detection) imputation. The docstring (L197-200, cited range matches) states it simulates signals below the detection limit "as popularised by the Perseus platform" and cites Tyanova et al. 2016. The label matches the part-list row. Confirmed.

- [downshifted Gaussian sampler](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L124-L132)
- [docstring documents the Perseus-style left-censored imputation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L197-L200)

# Not run

- none