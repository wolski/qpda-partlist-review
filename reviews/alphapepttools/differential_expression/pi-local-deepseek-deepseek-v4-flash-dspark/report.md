---
title: "alphapepttools — Differential expression: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: differential_expression
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "The model specification and assumptions are documented in the docstrings, but the returned flat DataFrames do not carry the design matrix, contrast matrix or model formula, so RE4.4 is not met; RE1.0's formula interface is not provided. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "Results report log2fc (the coefficient) and group-level sample counts, but no standard errors or confidence intervals (RE4.3), and no per-feature number of observations (RE4.5); the per-feature counts computed in the t-test path are dropped during standardisation. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✓"
      reason: "Multiple testing is controlled with a NaN-safe Benjamini–Hochberg correction and documented; the DE step handles missing values without imputation, so there are no imputed values whose influence on test statistics would need documenting. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✓"
      reason: "Each result row carries the contrast (condition_pair), the model (method), the feature identifier (protein / feature_id) and per-condition sample counts, linking the result to the contrast, model and input feature. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✓"
      reason: "Tests include parameter recovery on simulated data with a known group effect and exact-relationship recovery of coefficients on noiseless data, alongside an oracle comparison against a direct inmoose/limma chain. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Reported uncertainty is p-values, FDRs and log2 fold changes (plus a moderated t-statistic for eBayes); no standard errors, degrees of freedom or confidence intervals are reported, so uncertainty is not calibrated/document beyond p-values. See 6."
  features:
    - label: differential-expression testing
      status: found
      implementation: "diff_exp_ebayes (limma eBayes), diff_exp_ttest (Welch t-test), diff_exp_alphaquant (delegates to alphaquant)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L851"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L42-L44"
    - label: moderated t-test (limma or equivalent)
      status: found
      implementation: "diff_exp_ebayes"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L405-L462"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1948-L1951"
    - label: linear or mixed-effects models
      status: found
      implementation: "diff_exp_ebayes (linear model via a design matrix and OLS least squares)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L230"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L693"
    - label: peptide-level models
      status: found
      implementation: "diff_exp_alphaquant (peptide modality), and diff_exp_ttest / diff_exp_ebayes applied to precursor or peptide-level AnnData"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L22-L149"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L540-L578"
    - label: Bayesian models
      status: not found
  new_features: []
  defects:
    - summary: "diff_exp_ttest's docstring documents a return that includes ratios and t-statistics, but the function returns only the standardised DIFF_EXP_COLS, dropping the ratio and t-value columns."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L167-L171"
  not_run:
    - "The external alphaquant package is not part of the reviewed component and was not installed or read, so its statistical method (whether it is Bayesian) could not be confirmed; only the alphapepttools wrapper was inspected."
    - "The inmoose package is an optional dependency; only the parameters the alphapepttools wrapper passes to it were read, not inmoose's own implementation."
    - "No tool code was executed: nothing was installed and no tests, notebooks or examples were run."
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

# Skill

qpda-review, from local plugin (<repository>/skills/qpda-review).

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` (exit 0)
  - `git -C src/alphapepttools rev-parse HEAD` (exit 0) → `a72c02b051954b2bc63b8b3abf89d58c2fad7445`
- Nothing of the tool was installed or executed; tests, notebooks and examples were read, not run. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

alphapepttools offers differential-expression testing through three documented entry points: `diff_exp_ttest` (Welch/Student t-test), `diff_exp_ebayes` (limma eBayes moderated t-test via the inmoose port) and `diff_exp_alphaquant` (a wrapper that delegates to the external alphaquant package). All three return flat, per-feature DataFrames carrying `log2fc`, `p_value`, `fdr` and per-condition sample counts. The design documents and tests the statistical pipeline well (multiple-testing control, provenance of contrast/feature, and parameter-recovery tests), but the returned results omit standard errors, confidence intervals and per-feature observation counts, and never return the model specification, so the output- and specification-related criteria fail while the unbiasedness, provenance and testing criteria are met.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | Model specification and assumptions are documented, but not returned with the results. See 1. |
| DEA-STD-OUTPUT | ✗ | Coefficients and group-level sample counts are reported, but no SEs/CIs and no per-feature observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✓ | BH correction is applied and documented; the DE step does not impute. See 3. |
| DEA-PRV-INPUT | ✓ | Each result links to contrast, model method and feature. See 4. |
| DEA-STD-TEST | ✓ | Parameter recovery and exact-relationship tests are present. See 5. |
| DEA-UNC-REPORT | ✗ | No SEs, degrees of freedom or CIs are reported, only p-values/FDRs. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [diff_exp_ebayes / diff_exp_ttest / diff_exp_alphaquant](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L851), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L42-L44) |
| moderated t-test (limma or equivalent) | found | [diff_exp_ebayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L405-L462), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1948-L1951) |
| linear or mixed-effects models | found | [diff_exp_ebayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L230), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L693) |
| peptide-level models | found | [diff_exp_alphaquant, diff_exp_ttest, diff_exp_ebayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L22-L149), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_02_peptidomics_pelsa.ipynb#L540-L578) |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| _none_ | |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions documented and returned with the results

`diff_exp_ebayes` documents its model in detail: a linear model on a one-hot design matrix of conditions plus k-1 encoded covariates, contrasts against a reference condition, and limma eBayes moderation; the docstring spells out the assumptions (missing values handled without imputation, fold changes read as A - B, all features fit and contributing to the eBayes variance prior). The assumptions are therefore documented (RE1.4).

What is not met is that the specification is returned with the results. The functions return flat DataFrames. `diff_exp_ebayes` returns `_standardize_contrast_frame`, which builds a frame with only `tl_defaults.DIFF_EXP_COLS` plus the `stat` column; the design matrix, the contrast matrix, the covariate used and any model formula are not carried into the output. There is no formula accessor (RE4.4), and there is no formula interface (RE1.0) — the model is specified via `between_column`, `comparison` and `categorical_covariate_column`, and no explicit rationale for the absence of a formula interface is documented.

- [diff_exp_ebayes docstring documenting the model and assumptions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L693)
- [_standardize_contrast_frame building the flat result frame](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L576-L635)
- [Shared DIFF_EXP_COLS output contract](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)

## 2. DEA-STD-OUTPUT: coefficients, standard errors/confidence intervals and observations per feature

The output contract (`DIFF_EXP_COLS`) carries `log2fc` (the contrast coefficient), `p_value`, `fdr`, `method`, and `max_level_1_samples` / `max_level_2_samples`. So a coefficient (RE4.2) and group-level sample counts are reported. However there is no standard error or confidence interval column anywhere: `diff_exp_ebayes` computes an unscaled standard deviation (`stdev_unscaled`) internally in `_run_contrasts` and reports only the moderated t-statistic (`stat`) in the output; `diff_exp_ttest` computes a t-value but drops it in standardisation. RE4.3 is therefore not met.

The number of observations per feature is also not reported. For `diff_exp_ebayes`, `max_level_1_samples`/`max_level_2_samples` come from `determine_max_replicates`, which returns the group sizes in `.obs`, constant across features, not per-feature observed counts. For `diff_exp_ttest`, per-feature counts (`n_{g1}`, `n_{g2}`) are computed but then discarded because `_standardize_diff_exp_ttest_results` returns only `DIFF_EXP_COLS`. RE4.5 is therefore not met.

- [diff_exp_ebayes output frame with `stat` and sample counts only](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L614-L635)
- [diff_exp_ttest standardisation dropping ratio/tvalue/per-feature n columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L94-L135)
- [determine_max_replicates returning group sizes, not per-feature counts](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/utils.py#L59-L100)

## 3. DEA-UNB-MULTIPLE: multiple testing controlled and documented

`nan_safe_bh_correction` applies `scipy.stats.false_discovery_control(method="bh")` to non-NaN p-values and preserves NaNs, and is used both in `diff_exp_ttest` (line 254) and in `_standardize_contrast_frame` (line 614). The correction is documented in the function docstring and exercised in tests. The second clause, the influence of imputed values on test statistics, does not arise because the DE step does not impute: `diff_exp_ebayes` states it "Handles missing values without imputation", and the study notebook notes "filter but don't impute for differential expression analysis since diff_exp_ebayes method can handle missing values".

- [nan_safe_bh_correction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/stats.py#L11-L57)
- [BH correction applied in diff_exp_ebayes output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L613-L614)
- ["filter but don't impute for differential expression"](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1975-L1976)

## 4. DEA-PRV-INPUT: each result links to the model, the contrast and the input values

Each result row carries `condition_pair` (the contrast, e.g. "B_VS_A" or "biochemical_AD_VS_biochemical_control"), `method` (the statistical model: "ttest", "limma_ebayes_inmoose", "alphaquant"), a feature identifier (`protein` for ttest/ebayes; `modality` + `feature_id` for the stacked alphaquant output), and `max_level_1_samples`/`max_level_2_samples`. This links a result to its contrast and to the feature (and thereby to that feature's rows in the input AnnData), and identifies the model by name. The link is by identifier rather than by embedding the input matrix or the full design; the specific covariate used is not carried in the output, but the contrast, feature and method are recorded.

- [diff_exp_ebayes result frame with condition_pair/method/protein/sample counts](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L616-L635)
- [alphaquant stacked output with modality and feature_id](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L122-L149)
- [diff_exp_ttest result frame carrying condition_pair and method](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L256-L276)

## 5. DEA-STD-TEST: tested with exact or simulated relationships and parameter recovery

The test suite exercises the DE pipeline against known relationships. `test_diff_exp_ebayes_covariate_corrects_confounded_batch` simulates data with a known group effect (`_COVARIATE_TRUE_EFFECT = 1.0`) and an unbalanced batch offset, and asserts that modelling the covariate recovers the true effect within a tolerance (`_COVARIATE_MAX_ADJUSTED_ERROR = 0.5`) while the unadjusted estimate is inflated — a parameter-recovery test (G5.6). `test__nan_lmfit_complete_feature` and `test__nan_lmfit_drops_empty_condition_column` use noiseless data and assert that the fit recovers exact group means, residual variances and degrees of freedom — exact-relationship recovery (RE7.1-style). `test_diff_exp_ebayes_matches_inmoose_limma_reference` compares the output against a direct inmoose/limma chain on complete data (a correctness oracle).

- [Parameter-recovery test for the covariate-adjusted model](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1287-L1351)
- [Exact-relationship recovery on noiseless features](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L949-L978)
- [Oracle comparison against a direct inmoose/limma chain](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L707-L742)

## 6. DEA-UNC-REPORT: reported uncertainty is calibrated and documented, not only p-values

The output reports `p_value`, `-log10(p_value)`, `fdr`, `-log10(fdr)`, `log2fc`, and for eBayes the moderated t-statistic (`stat`). No standard error, degrees of freedom or confidence interval is produced or returned by any of the three methods: `_run_contrasts` computes `stdev_unscaled` internally but it is not written to the result, and the t-test path does not return a standard error. Consequently the reported uncertainty is p-values/FDRs (and a test statistic), not calibrated standard errors or confidence intervals, so the criterion is not met.

- [diff_exp_ebayes output carrying stat but no SE/CI](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L616-L635)
- [diff_exp_ttest output carrying no SE/CI](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L256-L276)
- [Shared DIFF_EXP_COLS contract with no uncertainty column](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)

# Defects noticed

- The docstring of `diff_exp_ttest` states the return is a "DataFrame with ratios, deltas, t-statistics, p-values, and adjusted p-values", but the function returns `_standardize_diff_exp_ttest_results`, which returns only `DIFF_EXP_COLS` and therefore drops the `ratio` and `tvalue` (t-statistics) columns — the documented output does not match what is returned. ([docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L167-L171) vs [return](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L94-L135))

# Not run

- The external `alphaquant` package is not part of the reviewed component; it was not installed or read, so whether its method is Bayesian could not be confirmed from this repository — only the alphapepttools wrapper was inspected. This is why the "Bayesian models" feature row is reported as not found.
- The `inmoose` package (optional dependency) was not installed or read; only the parameters the alphapepttools wrapper passes to it were inspected.
- No tool code was executed: nothing was installed and no tests, notebooks or examples were run. All verdicts are based on reading documentation, source and tests at the pinned commit.
