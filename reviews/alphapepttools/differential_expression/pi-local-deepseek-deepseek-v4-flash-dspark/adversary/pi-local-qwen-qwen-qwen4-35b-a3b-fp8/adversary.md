---
title: "alphapepttools — Differential expression: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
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
      reason: "The output frame is flat DIFF_EXP_COLS + stat with no design/contrast matrix or formula, and no formula interface exists. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "No SE/CI column in any method's output, and per-feature ttest counts are dropped in standardisation; only group sizes are reported. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "nan_safe_bh_correction applies scipy BH and is used in both ttest and ebayes paths; the DE step handles NaNs without imputation and this is documented. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "Every result row carries condition_pair, method and a feature identifier linking back to the input AnnData. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "Parameter-recovery, exact-relationship and inmoose/limma oracle tests exist at the cited lines and assert what the report claims. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "No standard errors, degrees of freedom or confidence intervals are returned by any of the three methods; stdev_unscaled stays internal. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "diff_exp_ebayes/diff_exp_ttest/diff_exp_alphaquant exist at the cited ranges and are listed in the API docs. See 7."
    - label: moderated t-test (limma or equivalent)
      outcome: "confirmed"
      reason: "_ebayes_moderation calls inmoose limma.eBayes and returns moderated t/p values. See 8."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: "A linear model is fit via a one-hot design matrix and OLS least squares; the linear-model arm of the label is met. See 9."
    - label: peptide-level models
      outcome: "confirmed"
      reason: "diff_exp_alphaquant standardises and stacks a peptide modality, and the peptidomics study notebook applies ttest/ebayes to that data. See 10."
  not_run:
    - "The external alphaquant package was not installed or read, so what statistical model diff_exp_alphaquant delegates to could not be verified; only the alphapepttools wrapper was inspected."
    - "The inmoose package was not installed or read; only the parameters alphapepttools passes to it were read, not its implementation."
    - "No tool code, tests or notebooks were executed; all checks are read-only source inspection at the pinned commit."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: differential_expression
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1)
- Session read: the session shows the reviewer read README, docs/api.md, docs/index.md, docs/tutorials.md, the diff_exp package (`ttest.py`, `ebayes.py`, `alphaquant_wrapper.py`, `__init__.py`), `tl/defaults.py`, `tl/stats.py`, `tl/utils.py`, `tests/tl/test_diff_exp.py` (including ranges 707–742, 949–990, 1287–1360), study notebooks 01 and 02 and tutorial 01/04, ran only `git clone`/`git rev-parse`/`ls`/`find`/`grep`/`sed`/`nl` commands, and never installed or executed the tool. Every evidence link in the report was opened by the reviewer in the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (input/prompt_check.txt)

# Headline

All six verdicts are confirmed and all four found features are confirmed: the cited evidence at the pinned commit says what the report claims, the reviewer opened every cited link, and nothing in the repository contradicts any verdict (including for the ✗ verdicts, where no alternative entry point returns SEs/CIs, per-feature counts or the model specification). No false feature claims were found, and the reviewer did not install or execute the tool.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | Output is flat DIFF_EXP_COLS (+ stat); no design/contrast matrix, formula accessor or formula interface. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | No SE/CI column anywhere; per-feature n_{g1}/n_{g2} dropped in standardisation; sample counts are group-level constants. See 2. |
| DEA-UNB-MULTIPLE | ✓ | confirmed | NaN-safe BH correction applied and documented in both DE paths; no imputation, stated in docstring and notebook. See 3. |
| DEA-PRV-INPUT | ✓ | confirmed | condition_pair, method and feature identifier are on every result row. See 4. |
| DEA-STD-TEST | ✓ | confirmed | Parameter-recovery, exact-relationship and inmoose oracle tests exist and assert as claimed. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | Only p-values, FDRs, log2fc and a moderated t-statistic are returned; no SEs, dfs or CIs. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | Three documented entry points at the cited lines, listed in docs/api.md. See 7. |
| moderated t-test (limma or equivalent) | confirmed | _ebayes_moderation calls limma.eBayes via inmoose and returns moderated t/p values. See 8. |
| linear or mixed-effects models | confirmed | Design matrix + OLS linear fit implemented (linear arm of the label met). See 9. |
| peptide-level models | confirmed | alphaquant wrapper handles a peptide modality; peptidomics notebook applies ttest/ebayes on that data. See 10. |

# Details

## 1. DEA-STD-SPEC: flat output, no formula interface

`diff_exp_ebayes` returns `_standardize_contrast_frame`, which builds `pd.DataFrame({...})` with exactly `tl_defaults.DIFF_EXP_COLS` plus `stat` (ebayes.py L616–635) and `DIFF_EXP_COLS` is a fixed 10-column list (defaults.py L11–22). Neither the design matrix (`_build_design_matrix`, L63–116), the contrast matrix, nor any formula object is carried into the output, and the package exposes no formula accessor; the model is specified via `between_column`, `comparison` and `categorical_covariate_column` (L638–646). The docstring at L647–693 does document the model and assumptions as the report says. The ✗ verdict is supported: the specification is documented but not returned with the results.

- [_standardize_contrast_frame returns DIFF_EXP_COLS + stat](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L616-L635)
- [DIFF_EXP_COLS fixed contract](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)
- [diff_exp_ebayes signature and docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L693)

## 2. DEA-STD-OUTPUT: no SEs/CIs, per-feature counts dropped

I checked all three entry points for an SE/CI column and per-feature observation counts. `DIFF_EXP_COLS` (defaults.py L11–22) contains none. `diff_exp_ttest` computes `n_{g1}`/`n_{g2}` per feature and `tvalue_...` (ttest.py L256–274) but `_standardize_diff_exp_ttest_results` returns `result_df[tl_defaults.DIFF_EXP_COLS]` (L135), dropping all of them. `_run_contrasts` computes `stdev_unscaled` internally (ebayes.py L336–337) and passes it to `_ebayes_moderation`, but the output frame carries only `stat`. `determine_max_replicates` (utils.py L98–100) returns group sizes from `.obs`, constant across features, so `max_level_1_samples`/`max_level_2_samples` are not per-feature counts. The ✗ verdict is supported.

- [_standardize_diff_exp_ttest_results drops tvalue/n columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L94-L135)
- [ttest computes ratio/tvalue/n then returns standardised frame](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L256-L276)
- [determine_max_replicates returns group sizes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/utils.py#L98-L100)

## 3. DEA-UNB-MULTIPLE: BH correction, no imputation

`nan_safe_bh_correction` (stats.py L11–58) removes NaNs, applies `scipy.stats.false_discovery_control(method="bh")` and re-inserts NaNs, with the behaviour documented in its docstring. It is called in `diff_exp_ttest` (ttest.py L254) and in `_standardize_contrast_frame` (ebayes.py L614), covering all three methods (alphaquant's `fdr` comes from the external package, but the alphapepttools DE paths all apply BH). The report's reading that the imputation clause does not arise is supported: the `diff_exp_ebayes` docstring states "Handles missing values without imputation" (L649) and study_01 states "filter but don't impute for differential expression analysis since diff_exp_ebayes method can handle missing values" (notebook line 1976). The ✓ verdict is supported.

- [nan_safe_bh_correction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/stats.py#L11-L58)
- ["filter but don't impute" note in study_01](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1975-L1977)

## 4. DEA-PRV-INPUT: contrast, method and feature on every row

Every result row carries `condition_pair` (e.g. "B_VS_A"), `method` ("ttest", `_METHOD_NAME` for eBayes, "alphaquant") and a feature identifier (`protein`, or `modality` + `feature_id` in the stacked alphaquant output, alphaquant_wrapper.py L122–149), plus group-level sample counts (ebayes.py L616–631; ttest.py L256–274). The link to the input values is by feature identifier into the input AnnData rather than by embedding them, and the specific covariate is not recorded; the report acknowledges both. That is a reasonable reading of "links to the model, the contrast and the input values", so the ✓ verdict stands, with the caveat that the covariate used is not traceable from the output.

- [ebayes result frame with condition_pair/method/protein](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L616-L631)
- [alphaquant stacked output with modality/feature_id](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L122-L149)

## 5. DEA-STD-TEST: recovery and oracle tests exist as cited

`test_diff_exp_ebayes_covariate_corrects_confounded_batch` (test_diff_exp.py L1327–1351) simulates data with `_COVARIATE_TRUE_EFFECT = 1.0` and an unbalanced batch, then asserts the covariate-adjusted estimate is within `_COVARIATE_MAX_ADJUSTED_ERROR = 0.5` of the truth while the unadjusted error exceeds the bias threshold — parameter recovery (G5.6). `test__nan_lmfit_complete_feature` and `test__nan_lmfit_drops_empty_condition_column` (L949–978) assert exact group means (4, 2), dfs and sigma2 on noiseless data — exact-relationship recovery (RE7.1-style). `test_diff_exp_ebayes_matches_inmoose_limma_reference` (L707–742) compares against a direct inmoose/limma chain with `assert_frame_equal`. The ✓ verdict is supported.

- [Parameter-recovery test for the covariate model](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1285-L1351)
- [Exact-relationship recovery tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L949-L978)
- [Oracle comparison against inmoose/limma](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L707-L742)

## 6. DEA-UNC-REPORT: no SEs, dfs or CIs in any output

I searched all three entry points: the returned columns are `DIFF_EXP_COLS` (+ `stat` for eBayes; + `quality_score`/proteoform/peptide columns for alphaquant). `_run_contrasts` computes `stdev_unscaled` (ebayes.py L336–337) and `_ebayes_moderation` builds an inmoose fit with `stdev_unscaled`/`df_residual`, but only `p` and `t` are scattered back (L457–462) and only `stat` reaches the frame (L628). The t-test path drops its `tvalue`. No standard error, degree of freedom or confidence interval is reported by any method, so the reported uncertainty is p-values/FDRs and a test statistic only. The ✗ verdict is supported.

- [stdev_unscaled computed but only t/p returned from moderation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L437-L462)
- [DIFF_EXP_COLS has no uncertainty column](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)

## 7. Feature: differential-expression testing

`diff_exp_ebayes` spans ebayes.py L638–851 (file has 851 lines, so the cited range covers the whole function), `diff_exp_ttest` is in ttest.py, and `diff_exp_alphaquant` in alphaquant_wrapper.py L152ff; docs/api.md L42–44 lists all three under the `tl` toctree. The label matches the part-list scope (testing abundance differences between conditions). Confirmed.

- [diff_exp_ebayes at L638–851](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L851)
- [API docs list the three entry points](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L42-L44)

## 8. Feature: moderated t-test (limma or equivalent)

`_ebayes_moderation` (ebayes.py L405–462) wraps the fit in `limma.MArrayLM`, calls `limma.eBayes(fit)` (inmoose port) and returns moderated p- and t-values per contrast and feature — exactly a moderated t-test whose residual variance is moderated across features. The cited study_01 notebook lines document the use of `diff_exp_ebayes` in a real study. Confirmed.

- [_ebayes_moderation calls limma.eBayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L405-L462)

## 9. Feature: linear or mixed-effects models

`_build_design_matrix` (L63–116) builds a one-hot condition matrix plus k-1 covariate columns and `_nan_lmfit` (L119–230) fits per feature with `np.linalg.lstsq`, computing coefficients, residual variance, dfs and unscaled covariance. This is a linear model (the label's "or mixed-effects" alternative is not required for the label to hold; no mixed-effects model exists, which the report does not claim). The cited documentation range (L647–693) describes the model. Confirmed.

- [_build_design_matrix and _nan_lmfit linear fit](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L230)

## 10. Feature: peptide-level models

The alphaquant wrapper maps the peptide level to `sequence` (`_FEATURE_COLUMN_PER_LEVEL`, L22), standardises peptide-level output with its own columns (L90–93), and stacks all three modalities with a `modality` column (L122–149); the `diff_exp_alphaquant` docstring documents selecting `modality == "peptide"` rows. The cited study_02 peptidomics notebook applies `diff_exp_ttest` and `diff_exp_ebayes` on the peptidomics data (notebook lines 540–578). This matches the part-list scope (differential abundance from peptide-level measurements). Confirmed, noting that the underlying peptide-level statistics live in the external alphaquant package, which was not inspected.

- [_FEATURE_COLUMN_PER_LEVEL and stacked columns include peptide](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L22-L35)
- [study_02 applies ttest/ebayes on peptidomics data](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L540-L578)

The report's Defects noticed entry is also accurate: the `diff_exp_ttest` docstring (ttest.py L167–171) promises "ratios, deltas, t-statistics, p-values, and adjusted p-values", but the function returns `_standardize_diff_exp_ttest_results`, which returns only `DIFF_EXP_COLS` (L135), dropping `ratio_*` and `tvalue_*`.

# Not run

- The external alphaquant package was not installed or read (read-only policy; not part of the reviewed component), so the statistical model behind `diff_exp_alphaquant` could not be verified; the wrapper was inspected only.
- The optional inmoose dependency was not installed or read; only the parameters alphapepttools passes to it were read.
- Nothing was executed: no tool code, tests, notebooks or examples were run; all checks are read-only inspection of the clone at a72c02b051954b2bc63b8b3abf89d58c2fad7445.
- The feature row "Bayesian models" is reported as "not found" in the report; per the skill, not-found entries are not checked, so the debatable classification of limma eBayes (empirical Bayes) was not re-adjudicated.