---
title: "msmu — Differential expression: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "Assumptions documented in dea.md and the run_de docstring, but DeaResult carries only contrast_label — no design matrix, formula, contrast vector or covariate list — and the interface is domain arguments, not a formula. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "to_df returns log2fc/statistic/p/q but no SE or CI; _fit_contrast computes SE and df_total internally and drops them; pct_ctrl/pct_expr are percentages of non-missing samples, not per-feature counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "R p.adjust family (PvalueCorrection.adjust) and permutation empirical FDR (PvalueCorrection.empirical) exist and are documented; run_de does not impute, per docs and code. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "DeaResult has no model/input link; @log_provenance records parameters and input hashes into the input MuData's uns['_log'], not into the returned result. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "Golden-value and edge-case tests verified at the cited lines; an independent grep over the DEA/permutation test files finds no parameter-recovery or noiseless exact-relationship tests. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "No SE, df or CI anywhere in LimmaResult, DeaResult or to_df; only p/q and a statistic are reported, matching the documented column table. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "run_de is the public DE entry point at the cited lines, exported as tl.run_de, and documented in dea.md L1-L9. See 7."
    - label: moderated t-test (limma or equivalent)
      outcome: "confirmed"
      reason: "_fit_contrast computes an empirical-Bayes moderated t via inmoose squeezeVar at the cited lines; documented as such in dea.md. See 8."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: "build_contrast builds a means-model linear design fitted with lmFit, including interaction and covariate-adjusted contrasts; the part-list row is 'linear or mixed-effects', so the linear path qualifies. See 9."
    - label: label-permutation test
      outcome: "confirmed"
      reason: "PermutationEngine implements a label-permutation two-group test with empirical FDR at the cited lines; the label is neutral and no existing part-list row covers it. See 10."
  not_run:
    - "Tests were not executed (read-only constraint); the absence of parameter-recovery and noiseless-relationship tests was checked by grep over the DEA-related test files, not by exhaustive semantic reading of every test file in the repository."
    - "The auto-generated docs/reference/tl/run_de.md is not present in the repository at this commit (as the report states), so the run_de docstring was used as the API documentation, as in the report."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: differential_expression
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at commit `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (annotated tag `v0.4.5`; `git rev-parse HEAD` in my clone confirms the same commit)
- Session read: the reviewed session cloned at v0.4.5, verified the commit with `rev-parse`/`ls-remote`, then read `docs/how-it-works/dea.md`, `msmu/_tools/_dea.py`, `msmu/_tools/__init__.py`, `msmu/_statistics/_de_base.py`, `_limma.py`, `_statistics.py`, `_permutation.py`, `_multiple_test_correction.py`, `msmu/_core/_provenance.py` (and `msmu/_provenance.py`), the DEA tests (`test_tools_limma.py`, `test_tools_dea_edge_cases.py`, `test_tools_dea_p_adjust.py`, `test_tools_dea_engine_default.py`, `test_tools_pca_umap_dea.py`, `test_tools_fc_pct_engine_independent.py`, `test_statistics_permutation_storey.py`, `test_statistics_permutation_floor.py`, `test_statistics_multiple_test_correction.py`, `test_statistics_statistics.py`, `conftest.py`), README, CHANGELOG and the DE tutorial notebook; it ran `nl -ba`/`grep` inspections over every range the report cites, and validated its own report YAML with python/ruby. Nothing of msmu or its dependencies was installed or executed. Every evidence link in the report was opened by the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt)

# Headline

All 6 verdict checks are confirmed and all 4 feature checks (3 found, 1 new) are confirmed; there are no false claims and no disputed verdicts. The reviewer opened every cited evidence link at the pinned commit, ran only read-only inspection, and the report's one noticed defect (the `pct_ctrl`/`pct_expr` docstring saying "non-zero" while the code computes non-missing percentage) also checks out at the cited lines.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | Assumptions documented; model specification not returned (only `contrast_label`), no formula interface. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | Coefficient returned; no SE/CI and no per-feature observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✓ | confirmed | Multiple testing controlled and documented; no imputation in run_de. See 3. |
| DEA-PRV-INPUT | ✗ | confirmed | Result carries no model/input link; provenance lives on the input MuData. See 4. |
| DEA-STD-TEST | ✗ | confirmed | Golden-value and edge-case tests only; no recovery/noiseless tests found. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | Only p/q values and a statistic; no SE, df or CI. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | `run_de` is the public DE entry point at the cited lines and is documented. See 7. |
| moderated t-test (limma or equivalent) | confirmed | Empirical-Bayes moderated t via inmoose `squeezeVar` at the cited lines. See 8. |
| linear or mixed-effects models | confirmed | Means-model linear design with interaction/covariate contrasts at the cited lines. See 9. |
| label-permutation test (new) | confirmed | `PermutationEngine` implements it at the cited lines; neutral label, no existing row covers it. See 10. |

# Details

## 1. DEA-STD-SPEC: model specification documented but not returned

I checked each cited range. `run_de` (L340-403) returns a `DeaResult`; its dataclass fields (`_de_base.py` L127-147) are `stat_method`, `ctrl`, `expr`, `features`, `repr_ctrl/expr`, `pct_ctrl/expr`, `log2fc`, `contrast_label`, `fc_pct_1/5` plus `statistic`/`p_value`/`q_value` copied in `__init__` from the test result — no design matrix, formula, contrast vector or covariate list. `build_contrast` (`_limma.py` L110-187) builds the design and weights internally; I confirmed the report's sub-claim that the label is set at L134/L161 before the covariate design is appended at L171-175, so a covariate-adjusted contrast's label does not name the covariates. The comparison is expressed through domain arguments (`category`, `ctrl`, `expr`, `interaction`, `interaction_levels`, `covariates`), not a formula (RE1.0). Assumptions (`min_pct`, no imputation, log2 expectation) are documented in `dea.md` L26-30 and the docstring, satisfying RE1.4. The criterion requires the specification to be *returned with the results*; it is not, so ✗ stands.

- [run_de signature/return](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L403)
- [DeaResult fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L127-L147)
- [build_contrast; label set before covariates appended](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L110-L187)

## 2. DEA-STD-OUTPUT: coefficient returned, but no SE/CI or observation counts

`to_df` (`_de_base.py` L149-162) returns exactly `features`, `repr_ctrl`, `repr_expr`, `pct_ctrl`, `pct_expr`, `log2fc`, `statistic`, `p_value`, `q_value` — no SE, CI or count column. `_fit_contrast` (`_limma.py` L213-250) computes `standard_error` and `df_total` at L241-246 to derive the moderated t and p-value, then returns only `(log2fc, moderated_t, p_value)`; `fit_limma` assembles a `LimmaResult` with the same four values plus q and the label, so neither SE nor df reaches the user. `_get_pct_expression` (`_statistics.py` L253-256) is `np.sum(~np.isnan(arr), axis=0) / arr.shape[0] * 100` — a percentage of samples with a non-missing value, not a per-feature observation count (RE4.5 not met; RE4.3 not met). The documented column table (`dea.md` L112-124) matches. ✗ stands.

- [to_df columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L149-L162)
- [SE and df computed internally, not returned](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L241-L250)
- [pct is a non-missing percentage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_statistics.py#L253-L256)

## 3. DEA-UNB-MULTIPLE: multiple testing controlled and documented, no imputation

`PvalueCorrection.adjust` (`_multiple_test_correction.py` L41-75) maps the R p.adjust names onto statsmodels `multipletests` and applies them to the non-NaN p-values; `PvalueCorrection.empirical` (L205-259) implements the permutation-based empirical FDR (pi0 from the null, FDR = pi0 * E[FP]/E[TP], monotonicity correction). `dea.md` documents both the correction table (L45-62), the empirical FDR estimator (L64-72), and the explicit statement that `run_de()` does not impute missing values (L30). The code path I read (`run_de` → engines → `fit_limma`/`PermutationTest`) contains no imputation step, and untestable features receive NaN in p/q. ✓ stands.

- [PvalueCorrection.adjust](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L41-L75)
- [PvalueCorrection.empirical](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L211-L259)
- [No-imputation statement](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)

## 4. DEA-PRV-INPUT: no result link to model, contrast or input values

`DeaResult` (verified as in section 1) carries only `contrast_label` and derived summaries — no design/contrast vector, covariate list, or reference to the input `MuData`. `run_de` is decorated with `@log_provenance` (`_dea.py` L340). In `_provenance.py` the provenance event records the bound `parameters` and input-entity hashes (L570-585), and when the return value is a `DeaResult` it is logged as an output while the log itself is stored on the *input* MuData: `target.uns["_log"] = deepcopy(log)` (L646-666), with the comment "DEA has a separate result object, while the history belongs to its input MuData". So provenance exists, but on the input container, not linked from the returned result; the criterion judges the result's links, so ✗ stands. The session opened both cited `_provenance.py` ranges.

- [run_de decorated with log_provenance](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L357)
- [Provenance event records parameters and input hashes](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L570-L585)
- [Log stored on the input MuData, DeaResult only an output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L666)

## 5. DEA-STD-TEST: golden-value and edge-case tests only

The cited test evidence checks out: `test_main_effect_matches_r_limma` and `test_interaction_matches_r_limma` (`test_tools_limma.py` L76-97) compare log2fc and p-value against R limma golden arrays; `test_adjust_matches_r_padjust` (`test_statistics_multiple_test_correction.py` L130-144) compares against transcribed R `p.adjust` references; `test_run_de_insufficient_samples_returns_renderable_fold_changes` (`test_tools_dea_edge_cases.py` L22-38) covers the too-few-samples edge case. My own grep for `recover|simulat|noiseless|exact` across the limma, dea, permutation and correction test files returns nothing, confirming the report's claim that there are no parameter-recovery tests with known effect sizes (G5.6) and no noiseless exact-relationship tests (RE7.0/RE7.1). The golden-value comparisons are correctness checks against a reference implementation, not parameter recovery. ✗ stands.

- [limma golden-value tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L76-L97)
- [p.adjust parity test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_statistics_multiple_test_correction.py#L130-L144)
- [Edge-case test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_dea_edge_cases.py#L22-L38)

## 6. DEA-UNC-REPORT: uncertainty is p/q and a statistic only

Same code facts as sections 1-2, re-verified: `_fit_contrast` computes `standard_error` and `df_total` but returns only `(log2fc, moderated_t, p_value)` (`_limma.py` L241-250); `DeaResult` has no SE/df/CI fields (`_de_base.py` L127-147); the documented result table (`dea.md` L114-122) lists only `log2fc`, `statistic`, `p_value`, `q_value` among numeric outputs. The `statistic` field docstring (`_de_base.py` L89-92) confirms it is the moderated t (or the observed parametric statistic for the permutation path). No calibrated interval is reported or documented. ✗ stands.

- [limma returns t and p only](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L241-L250)
- [DeaResult fields: no SE/df/CI](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L127-L147)
- [Documented result columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L114-L122)

## 7. differential-expression testing: run_de is the public DE entry point

`run_de` spans `_dea.py` L340-460 (verified end to end: validation, engine selection, test, fold change, guidance line, return), is imported and listed in `msmu/_tools/__init__.py` (exported as `tl.run_de`), and `dea.md` L1-9 introduces `mm.tl.run_de()` as the DE analysis entry point returning a `DeaResult`. The label matches the part-list scope ("Tests abundance differences between experimental conditions or contrasts"). Confirmed.

- [run_de](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L460)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L9)

## 8. moderated t-test (limma or equivalent): empirical-Bayes moderated t

`_fit_contrast` (`_limma.py` L213-250) fits with inmoose `lmFit`/`contrasts_fit`, then runs `squeezeVar` on sigma² and residual df to get the posterior variance and prior df, and computes `moderated_t = log2fc / standard_error` — a residual variance estimate moderated across features, matching the part-list scope. `dea.md` L34-41 documents `stat_method="limma"` as an Empirical-Bayes moderated-t using inmoose with the Smyth (2004)/Ritchie (2015) references. Confirmed.

- [_fit_contrast moderated t](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L34-L41)

## 9. linear or mixed-effects models: linear means-model design

`build_contrast` (`_limma.py` L110-187) builds a cell-means design (two-group, or four-cell difference-in-differences for interactions) plus a covariate design (numeric columns and dummy-encoded factors, L100-107), concatenated into a linear design fitted by `lmFit`. The part-list row reads "linear or mixed-effects", so the linear path qualifies even though no mixed-effects model exists; `dea.md` L74-78 documents interactions and covariates, and the code's docstring calls it a "means-model design". Confirmed (linear only; no mixed-effects component found).

- [build_contrast](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L110-L187)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L78)

## 10. label-permutation test (new feature): exists, neutral label, not a duplicate

`PermutationEngine` (`_dea.py` L168-243) implements a label-permutation test over the two groups for the welch/student/wilcoxon statistics, with `n_resamples` permutations and p-values corrected by the empirical permutation FDR by default (`fdr="empirical"` resolved from `"auto"`); `PermutationTest.run` exists in `_permutation.py` (L245). `dea.md` L38-43 documents the three permutation methods and the null-distribution description. The label is neutral, and no existing part-list row covers it: "differential-expression testing" is the generic row, "moderated t-test" is the parametric alternative, and the linear/mixed row is limma-specific — the engine's own docstring calls the parametric alternative limma "not a special mode of this engine". Confirmed as a genuinely new feature.

- [PermutationEngine](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L168-L243)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L38-L43)

# Not run

- Tests were not executed (read-only constraint); the absence of parameter-recovery and noiseless-relationship tests was checked by grep over the DEA-related test files, not by exhaustive semantic reading of every test file in the repository.
- The auto-generated `docs/reference/tl/run_de.md` is not present in the repository at this commit (as the report states), so the `run_de` docstring was used as the API documentation, as in the report.