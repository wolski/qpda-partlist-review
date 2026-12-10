---
title: "msmu — Missing values: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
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
      reason: "No imputation or model-based missing-value functions exist at the pinned commit; missingness is only counted and filtered. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "The public pp API has no imputation entry point, so no error/ignore/impute choice exists. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "No imputation exists; group_obs in calculate_missingness only computes per-group missing ratios for filtering. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "The tool never generates imputed values; the Fulcher tutorial imputes with external PIMMS and msmu only stores the result. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "Tests cover counting and NaN DE behaviour only; no imputation code exists to test. See 5."
  feature_checks: []
  not_run:
    - "All six report features have status \"not found\" and new_features is empty, so there are no feature checks to perform per the skill; absence of imputation was verified by repository-wide search instead."
    - "Tool code was not executed (read-only ground rule), so behaviour was confirmed by reading documentation, source and tests only."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: missing_values
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (`git clone --depth 1 --branch v0.4.5`; the tag object is not a commit, HEAD detaches at this SHA, matching the report)
- Session read: the session shows the reviewer cloned the repository, then read `_missingness.py`, `_preprocessing/__init__.py`, `__init__.py`, `_tools/_dea.py`, `_statistics/_de_base.py`, the tests `test_preprocessing_missingness.py` and `test_tools_dea_edge_cases.py`, and the docs `README.md`, `how-it-works/dea.md`, `how-it-works/filter.md`, `how-it-works/data.md`, `tutorials/2024_Fulcher/index.md`, `nav.md`, `CHANGELOG.md`; ran read-only `grep`/`rg`/`nl`/`sed` inspections (including `grep -rni "imput"`, `grep fillna|ffill|bfill|interpolate|knn|nearest|random.forest|hurdle|dropout|impute`, and a `hurdle|tobit|censored|probabilistic|dropout|mnar|mar|mcar` search), plus `git status --short`. No tool code, tests or installs were run. All files cited as evidence in the report were opened by the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from input/prompt_check.txt)

# Headline

All five verdicts are confirmed and no verdict is disputed: msmu at v0.4.5 genuinely offers no imputation and no model-based missing-value handling — the public `pp` API counts and filters missingness, quantile normalisation explicitly preserves `NaN`, and the DE path masks untestable features to `NaN` with documentation stating it does not impute. There are no found features or new features in the report, so no feature claims to check. The reviewer ran no tool code and opened every cited evidence link.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | not claimed | confirmed | No imputation or model-based missing-value functions exist; missingness is only counted and filtered. See 1. |
| MIS-STD-OPTIONS | not claimed | confirmed | No imputation entry point in the public `pp` API, so no error/ignore/impute choice exists. See 2. |
| MIS-UNB-LABELS | not claimed | confirmed | No imputation, so no group-label use in imputation applies; `group_obs` only drives filtering ratios. See 3. |
| MIS-PRV-MARK | not claimed | confirmed | The tool never produces imputed values; the tutorial's imputed layer comes from external PIMMS. See 4. |
| MIS-STD-TEST | not claimed | confirmed | Tests assert counting and NaN behaviour only; there is no imputation code to test. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | The report lists all six features as "not found" and no new features; per the skill these are not checked. |

# Details

## 1. MIS-STD-CHECKS: no imputation or model-based missing-value functions

I checked each cited link at the pinned commit and searched independently. `docs/how-it-works/dea.md` lines 26–30 state "run_de() does not impute missing values" under the heading "Missing values and test eligibility". `_missingness.py` lines 35–115 are `calculate_missingness`, which counts `n_missing`/`missing_ratio` into `.var` and returns a copy — no value is ever filled. `_de_base.py` lines 13–48 are `sufficient_feature_mask`, which only masks features by per-cell coverage. An independent `grep -rni "imput"` over `msmu/` (package code) returns no matches at all; `fillna` hits are DataFrame index/mask mappings in `_filter.py` and `_infer_protein.py`, not matrix imputation; the `interp1d` use in `_normalisation.py` is quantile normalisation that explicitly restores NaN (`normalizedVals[nanvals] = np.nan`, line 255); no `knn`, `random_forest`, `hurdle`, `tobit`, `censored` or `dropout` code exists. The verdict "not claimed" stands.

- [dea.md — Missing values and test eligibility](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)
- [_missingness.py — calculate_missingness](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L35-L115)
- [_de_base.py — sufficient_feature_mask](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L13-L48)

## 2. MIS-STD-OPTIONS: no error/ignore/impute choice exists

`_preprocessing/__init__.py` lines 17–36 list the complete public `__all__`: add_filter, apply_filter, calculate_missingness, add_meta, apply_sdrf_to_obs, attach_sdrf, log2_transform, normalise/normalize, correct_batch_effect, to_peptide/to_protein/to_ptm, infer_protein, adjust_ptm_by_protein, scale_data, collapse_obs, split_tmt. None imputes, and no function offers a missing-data handling option. The cited dea.md range (as above) confirms `run_de` neither imputes nor errors: it masks and leaves NaN. The verdict "not claimed" stands.

- [_preprocessing/__init__.py — public API](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/__init__.py#L17-L36)

## 3. MIS-UNB-LABELS: group labels drive filtering, not imputation

`_missingness.py` lines 83–98 show `group_obs` computing `missing_ratio_<level>` columns per group — counting only. `filter.md` lines 100–115 (the "Missingness" section) document the count-then-filter flow with `add_filter`/`apply_filter`. With no imputation anywhere in the package, group-aware imputation does not arise. The verdict "not claimed" stands.

- [_missingness.py — group_obs block](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L98)
- [filter.md — Missingness section](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L115)

## 4. MIS-PRV-MARK: no imputed values are produced or marked by msmu

`data.md` line 35 describes `.layers` as a store for additional matrices "such as imputed values" — storage for external results, with msmu "provid[ing] options to read from or write to" them. The Fulcher tutorial index (lines 9–18) shows notebook 02 "Fill missing protein intensities with PIMMS" and notes the imputed layer is a PIMMS product; I confirmed the notebook imports `pimmslearn`/`pimms` and not any msmu imputation (there is none). The DE path leaves NaN rather than marking. The verdict "not claimed" stands.

- [data.md — .layers line](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L35-L35)
- [tutorial index — PIMMS provides imputation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L9-L18)

## 5. MIS-STD-TEST: only counting and NaN behaviour are tested

`test_preprocessing_missingness.py` lines 57–80 assert exact missing counts/ratios (dense vs sparse, per-group, decoys) — no imputation assertions. `test_tools_dea_edge_cases.py` lines 22–38 assert that `run_de` returns NaN p-values (with finite fold changes) for untestable features. Repository-wide search finds no imputation code, so no imputation correctness or all-missing-edge test can exist. The verdict "not claimed" stands.

- [test_preprocessing_missingness.py — counting assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L57-L80)
- [test_tools_dea_edge_cases.py — NaN for untestable features](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_dea_edge_cases.py#L22-L38)

# Not run

- All six report features have status "not found" and `new_features` is empty, so per the skill there are no feature checks to perform; absence of imputation was instead verified by repository-wide search for imputation, fillna, kNN/random-forest, hurdle/tobit/censored/dropout and interpolation code.
- Tool code was not executed (read-only ground rule), so behaviour was confirmed by reading documentation, source and tests only.