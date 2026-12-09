---
title: "alphapepttools — Differential expression: AI-assisted part review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "Design matrix and contrasts are documented in docstrings, but model assumptions are not documented at the entry points and no model specification is returned with the results. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "Results carry effect estimates and p/FDR values but no standard errors, no confidence intervals and no per-feature observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✗"
      reason: "Benjamini-Hochberg control is implemented and documented, but the influence of imputed values on test statistics is documented nowhere. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "Results record the contrast name and method, but not the model (design, covariate, layer) nor any link to the input values. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✓"
      reason: "t-test results are checked against manual scipy computations; the eBayes path is checked against a frozen reference, an independent inmoose-limma oracle and simulations with known true effects. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Only p-values, FDR and t-statistics are reported; no standard errors, degrees of freedom or confidence intervals are in the outputs or documented. See 6."
  features:
    - label: "differential-expression testing"
      status: "found"
      implementation: "at.tl.diff_exp_ttest, at.tl.diff_exp_ebayes, at.tl.diff_exp_alphaquant"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L138-L276; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L851; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L326"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L40-L44"
    - label: "moderated t-test (limma or equivalent)"
      status: "found"
      implementation: "at.tl.diff_exp_ebayes (moderation via inmoose limma eBayes)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L405-L462; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L851"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L700"
    - label: "linear or mixed-effects models"
      status: "found"
      implementation: "at.tl.diff_exp_ebayes (per-feature linear model with one-hot design matrix and optional categorical covariate; no mixed-effects models)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L117; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L119-L231"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L117"
    - label: "peptide-level models"
      status: "found"
      implementation: "at.tl.diff_exp_alphaquant (peptide-level results stacked under modality 'peptide'); at.tl.diff_exp_ttest run on a peptide/precursor-level AnnData, as in its documented example"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L326; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L178-L193"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L200"
    - label: "Bayesian models"
      status: "unclear"
      note: "ebayes.py implements empirical-Bayes variance moderation via inmoose's limma eBayes and its module docstring calls it an 'Empirical Bayes moderated t-test', which is Bayesian in nature; however this is the same mechanism as the 'moderated t-test (limma or equivalent)' row, and no separate Bayesian model for differential-abundance inference is offered, so it is unclear whether this row is meant to be satisfied by it."
  new_features:
    - label: "multi-level (protein, peptide, proteoform) differential expression via an external pipeline"
      implementation: "at.tl.diff_exp_alphaquant (delegates to the AlphaQuant pipeline and stacks protein, proteoform and peptide results into one frame)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L326"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L200"
  defects:
    - summary: "diff_exp_ttest's docstring promises a result frame with ratios, deltas and t-statistics, but the standardisation step drops the ratio, t-statistic and per-group count columns and renames the mean difference to 'log2fc'."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L167-L171 vs https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L94-L135"
    - summary: "diff_exp_alphaquant raises errors labelled 'Error in group_ratios_ttest_ind', a function name that does not exist in this version (stale message from a former implementation)."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L237-L241"
  not_run:
    - "No code, tests or notebooks were installed or executed; all evidence is source-traced, per the review skill."
    - "AlphaQuant's internal statistical model (what produces the peptide/protein/proteoform p-values relayed by diff_exp_alphaquant) lives in the external alphaquant package and was not reviewed; only the wrapper in this repository was read."
    - "inmoose's limma eBayes implementation itself (the upstream port alphapepttools calls) was not reviewed; only its call sites and the tests that compare against it were read."
    - "Whether the built Sphinx documentation renders the docstrings as user-facing pages was not checked; only the in-repository sources (docs/api.md, docstrings) were read."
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

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1)
- Commands run, verbatim, with their exit status
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` (exit 0)
  - `git -C src/alphapepttools rev-parse HEAD` (exit 0)
  - read-only inspection only (`ls`, `find`, `grep`, `nl`, `wc`, `cat`, `sed -n`) plus reads of the files under review (exit 0 throughout)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools offers three differential-expression entry points — a Welch/Student t-test (`diff_exp_ttest`), a limma-style empirical-Bayes moderated t-test with covariate support and multiple contrasts (`diff_exp_ebayes`, via inmoose), and a wrapper around the external AlphaQuant pipeline (`diff_exp_alphaquant`, protein/peptide/proteoform levels) — all returning a shared flat result frame with log2 fold change, p-value and BH-FDR. Testing is solid: the t-test is checked against manual scipy computations and the eBayes path against a frozen reference, an independent limma oracle and simulations with known true effects. The output design is the weak point: results are flat DataFrames without standard errors, confidence intervals, per-feature degrees of freedom or observation counts, and without any record of the model, covariate or input values that produced them; the one defect found is a docstring that promises columns the code then drops.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | Design and contrasts are documented in docstrings, but assumptions are not and no model specification is returned with the results. See 1. |
| DEA-STD-OUTPUT | ✗ | Effect estimates and p/FDR are included; standard errors, confidence intervals and per-feature observation counts are not. See 2. |
| DEA-UNB-MULTIPLE | ✗ | BH control is implemented and documented; the influence of imputed values on test statistics is not documented. See 3. |
| DEA-PRV-INPUT | ✗ | Contrast and method are recorded; model and input values are not linked. See 4. |
| DEA-STD-TEST | ✓ | Exact (manual scipy) and oracle/simulated checks with parameter recovery exist for both main paths. See 5. |
| DEA-UNC-REPORT | ✗ | Only p-values, FDR and t-statistics are reported; no calibrated uncertainty beyond that. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [at.tl.diff_exp_ttest, at.tl.diff_exp_ebayes, at.tl.diff_exp_alphaquant](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L138-L276), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L40-L44) |
| moderated t-test (limma or equivalent) | found | [at.tl.diff_exp_ebayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L405-L462), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L700) |
| linear or mixed-effects models | found | [at.tl.diff_exp_ebayes (linear models only)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L119-L231), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L117) |
| peptide-level models | found | [at.tl.diff_exp_alphaquant (peptide modality); at.tl.diff_exp_ttest on peptide/precursor-level AnnData](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L326), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L200) |
| Bayesian models | unclear | Empirical-Bayes moderation via inmoose limma eBayes exists and is documented as "Empirical Bayes moderated t-test" ([ebayes.py#L1-L2](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L1-L2)), but it is the same mechanism as the moderated t-test row and no separate Bayesian model is offered; undecided whether the row is meant to be satisfied by it. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| multi-level (protein, peptide, proteoform) differential expression via an external pipeline | [at.tl.diff_exp_alphaquant](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L152-L326) |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions not returned with results

The part claims three entry points, all exported from `alphapepttools.tl` and listed in the API docs ([api.md#L38-L44](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L38-L44)). `diff_exp_ebayes` fits a genuine linear model: `_build_design_matrix` one-hot encodes the condition column and optionally adds a categorical covariate in k−1 fashion, and `_nan_lmfit` fits each feature by least squares with per-feature degrees of freedom ([ebayes.py#L63-L231](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L231)). These internal functions document their design choices in docstrings, and `diff_exp_ebayes` documents its parameters, contrast direction (A − B) and missing-value gating ([ebayes.py#L638-L740](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L740)).

However, the criterion requires the specification *and its assumptions* to be documented and returned with the results. Two gaps: (a) the user-facing docstrings do not state the model's assumptions — that inputs are expected log-transformed (the test fixture comments "data has to be log-transformed", [test_diff_exp.py#L408-L434](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L408-L434), and the effect column is named `log2fc`), or anything about residual normality or variance moderation — so RE1.4 is not met at the entry points; (b) nothing about the specification is returned with the results: the output is a flat DataFrame with the shared `DIFF_EXP_COLS` columns ([defaults.py#L11-L22](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)) plus `stat` for eBayes; the design matrix, the covariate used, the tested layer and the per-feature degrees of freedom (computed inside `_nan_lmfit` but not exported) are all dropped, so there is no model object and no `formula()`-equivalent (RE4.4). Half met → ✗.

- [diff_exp_ebayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L851)
- [DIFF_EXP_COLS output contract](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)
- [_nan_lmfit computes per-feature dfs but returns them only internally](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L119-L231)

## 2. DEA-STD-OUTPUT: no standard errors, confidence intervals or per-feature observation counts

All three entry points return effect estimates (`log2fc`), p-values and BH-adjusted FDR, plus `max_level_1_samples`/`max_level_2_samples` — the total number of samples in each compared condition ([defaults.py#L11-L22](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)). For the t-test, `diff_exp_ttest` additionally computes the ratio, the t-statistic and the per-group counts of non-NaN samples (`n_{g1}`, `n_{g2}`) — but `_standardize_diff_exp_ttest_results` then reindexes to `DIFF_EXP_COLS`, dropping all of them ([ttest.py#L94-L135](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L94-L135)); the returned frame therefore has no per-feature observation count. `diff_exp_ebayes` returns `log2fc`, `p_value`, `fdr` and the moderated `stat`, but no standard errors of the coefficients (the unscaled variances are computed in `_run_contrasts` and discarded), no confidence intervals, and the per-feature degrees of freedom from the fit are not in the output ([ebayes.py#L282-L337](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L282-L337), [ebayes.py#L576-L636](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L576-L636)). Against RE4.2 (coefficients — partially: effect sizes yes), RE4.3 (confidence intervals — no) and RE4.5 (nobs — no, only condition-level totals), the design lacks standard errors, intervals and per-feature observation counts → ✗.

- [diff_exp_ttest builds ratio/t/n columns that standardisation drops](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L230-L276)
- [_standardize_contrast_frame assembles the eBayes output columns](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L576-L636)

## 3. DEA-UNB-MULTIPLE: multiple testing controlled and documented; imputation influence not

Multiple testing is controlled: all three paths apply Benjamini-Hochberg via `nan_safe_bh_correction`, a documented NaN-safe wrapper around `scipy.stats.false_discovery_control(method="bh")` ([stats.py#L11-L58](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/stats.py#L11-L58)), exposed as `tl.nan_safe_bh_correction` in the API docs and producing the `fdr` column of every result (t-test: [ttest.py#L254](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L254); eBayes: [ebayes.py#L614](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L614)). That half is met.

The second half — "the influence of imputed values on test statistics is documented" — is not met. alphapepttools provides imputation functions (`pp.impute_gaussian`, `pp.impute_median`, `pp.impute_knn`, `pp.impute_bpca`, listed in [api.md#L20-L23](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L20-L23)) and the DE functions consume whatever matrix is in `.X` or a layer, so imputed values can and presumably do enter the tests; but none of the three DE docstrings mentions imputation (the only mentions are `diff_exp_ebayes` stating it handles missingness *without* imputation itself, [ebayes.py#L649](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L649), and `nan_safe_ttest_ind` noting it has no means of imputation, [ttest.py#L39-L41](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L39-L41)), and the impute docstrings say nothing about downstream test statistics. Half met → ✗.

- [nan_safe_bh_correction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/stats.py#L11-L58)
- [imputation functions offered elsewhere in the tool](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L20-L23)

## 4. DEA-PRV-INPUT: contrast recorded, model and input values not linked

Each result frame carries `condition_pair` (e.g. "treated_VS_control"), `method` ("ttest", "limma_ebayes_inmoose", "alphaquant") and the per-condition sample counts, so the contrast and the method are traceable from the result alone ([ttest.py#L125-L128](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L125-L128), [ebayes.py#L576-L636](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L576-L636)). Beyond that, nothing links a result to what produced it: the returned DataFrame does not record the AnnData it came from, the `layer` tested, the covariate column used in `diff_exp_ebayes`, the design matrix, or any of the input values; the functions return a plain `pd.DataFrame` and keep no model object or provenance attribute (all three entry points, e.g. [ebayes.py#L840-L851](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L840-L851)). The AlphaQuant wrapper writes its intermediates to a `tempfile.TemporaryDirectory` that is discarded, so even the samplemap and report handed to AlphaQuant are not retained ([alphaquant_wrapper.py#L279-L326](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L279-L326)). → ✗.

- [diff_exp_alphaquant runs in a temporary directory whose contents are discarded](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L279-L326)
- [results are plain DataFrames with no model or input reference](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L230-L276)

## 5. DEA-STD-TEST: exact and oracle-based checks with parameter recovery

The t-test path is tested against exact known results: `test_diff_exp_ttest` rebuilds the expected frame feature-by-feature from manual `scipy.stats.ttest_ind` calls, manual mean/ratio computation and the same BH correction, and compares frames to 1e-5 relative tolerance, including edge features (all-NaN, single valid value, zero mean) and both `.X` and layer input ([test_diff_exp.py#L131-L255](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L131-L255)); `nan_safe_ttest_ind` is checked against direct scipy calls and insufficient-data cases ([test_diff_exp.py#L88-L128](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L88-L128)).

The eBayes path is tested at three levels: a frozen regression anchor pinning exact log2fc/p/fdr/stat values for a complete-case dataset ([test_diff_exp.py#L436-L506](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L436-L506)); an independent oracle `_inmoose_limma_reference` that runs the straight inmoose limma `lmFit`→`contrasts_fit`→`eBayes`→`topTable` chain and requires agreement to numerical precision ([test_diff_exp.py#L651-L746](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L651-L746)); and joint multi-contrast fits checked against pairwise limma fits ([test_diff_exp.py#L749-L779](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L749-L779)). Parameter recovery on simulated data with known truth is covered by `test_diff_exp_ebayes_covariate_corrects_confounded_batch`, which builds data with a known group effect plus a confounded batch offset and asserts the unadjusted fold changes are biased while the covariate-adjusted ones recover the true effect within a tolerance ([test_diff_exp.py#L1292-L1354](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1292-L1354)), plus a three-condition fixture with known per-condition shifts and a sample-permutation invariance test ([test_diff_exp.py#L1169-L1198](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1169-L1198)). This satisfies RE7.0/RE7.1 (exact/simulated relationships) and G5.6 (known-result tests) → ✓. (Tests were read, not run.)

- [test_diff_exp_ttest vs manual scipy computations](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L131-L255)
- [frozen eBayes regression anchor](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L436-L506)
- [inmoose limma oracle](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L651-L746)
- [covariate parameter-recovery test on simulated confounded data](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1292-L1354)

## 6. DEA-UNC-REPORT: uncertainty beyond p-values is neither reported nor documented

The complete output contract is `DIFF_EXP_COLS` — `condition_pair`, `protein`, `log2fc`, `p_value`, `-log10(p_value)`, `fdr`, `-log10(fdr)`, `method`, `max_level_1_samples`, `max_level_2_samples` — plus, for eBayes only, the moderated t-statistic `stat` ([defaults.py#L11-L22](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22), [ebayes.py#L576-L636](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L576-L636)). No standard errors of the log2 fold changes, no confidence intervals, and no per-feature degrees of freedom appear in any result, although the underlying fits compute unscaled variances and per-feature dfs internally and discard them at output time ([ebayes.py#L282-L337](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L282-L337)). The documentation likewise describes only the reported columns and never discusses calibration of the uncertainty. The criterion is therefore not met → ✗.

- [output column contract](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/defaults.py#L11-L22)
- [_run_contrasts computes stdev_unscaled but it is not part of the output](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L282-L360)

# Defects noticed

- `diff_exp_ttest`'s docstring says the returned DataFrame contains "ratios, deltas, t-statistics, p-values, and adjusted p-values" ([ttest.py#L167-L171](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L167-L171)), but `_standardize_diff_exp_ttest_results` reindexes the frame to `DIFF_EXP_COLS`, dropping the `ratio_*`, `tvalue_*` and `n_*` columns it built, and renames the mean difference `delta_*` to `log2fc` ([ttest.py#L94-L135](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L94-L135)). The documented output and the actual output contradict each other (on non-log-transformed inputs the "log2fc" column is an arithmetic mean difference, not a log2 fold change).
- `diff_exp_alphaquant` raises `ValueError`s prefixed "Error in group_ratios_ttest_ind" ([alphaquant_wrapper.py#L237-L241](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py#L237-L241)), a function name that does not exist in this version — a stale message from a former implementation.

# Not run

- No code, tests or notebooks were installed or executed; all evidence is source-traced, per the review skill.
- AlphaQuant's internal statistical model (what produces the peptide/protein/proteoform p-values relayed by `diff_exp_alphaquant`) lives in the external alphaquant package and was not reviewed; only the wrapper in this repository was read.
- inmoose's limma eBayes implementation itself (the upstream port alphapepttools calls) was not reviewed; only its call sites and the tests that compare against it were read.
- Whether the built Sphinx documentation renders the docstrings as user-facing pages was not checked; only the in-repository sources (docs/api.md, docstrings) were read.