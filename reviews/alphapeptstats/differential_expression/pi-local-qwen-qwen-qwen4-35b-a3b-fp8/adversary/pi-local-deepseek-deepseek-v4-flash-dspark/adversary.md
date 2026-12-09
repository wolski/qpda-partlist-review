---
title: "alphapeptstats — Differential expression: adversary review"
author: "qpda adversary-review harness operator (AI-assisted, pi / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: differential_expression
  reviewed_report:
    harness: pi
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "At the pinned commit the Wald formula is hardcoded (`~ 1 +` + column), `perform` returns a bare DataFrame, and assumptions appear only in the t-test docstring and a SAM code comment; no model specification or assumption set is returned. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "The validated main DEA path builds only p-value/q-value/log2FC and no path in the repository's own code reports per-feature observation counts; the report's 'no standard errors' phrasing is slightly overstated because `DataSet.tukey_test` returns an 'se' column, but the criterion is still unmet. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "FDR is applied on the t-test (BH/Bonferroni) and SAM paths but not on ANOVA (Tukey is within-protein only) nor the legacy default 'ttest' path, and imputation's influence on test statistics is undocumented in docs/data_preprocessing.md. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "The documented API entry points (`Statistics.diff_expression_analysis`, `anova`, `ancova`, `multicova_analysis`) return bare DataFrames with no model/contrast/input link, while the GUI result stores method params and preprocessing state but not the input matrix. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "tests/tl/test_differential_expression_analysis.py contains fixed-value correctness tests only; no noiseless-exact or parameter-recovery/simulation test exists for t-test, Wald, SAM or ANOVA paths. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "Reported uncertainty in the main output is p/q-values plus fold change; no SEs/CIs are constructed in the repository's own DEA result code and no calibration documentation exists; the 'no standard errors' phrasing is slightly overstated (tukey_test 'se'). See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "Statistics.diff_expression_analysis (methods ttest/paired-ttest/welch-ttest/wald/sam), the GUI 'Differential Expression Analysis (Two Groups)' widget and DataSet.plot_volcano all exist at the pinned commit and are documented in docs/functions.rst and docs/api_reference/statistics.rst. See F1."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: "Wald GLM via diffxpy, ANCOVA via pingouin and one-way ANOVA via scipy all exist; no mixed-effects model is offered, but the row is satisfied by the linear-model offerings, matching the report's note. See F2."
    - label: permutation-based SAM testing with empirical FDR estimation
      outcome: "confirmed"
      reason: "method='sam' dispatches to multicova.perform_ttest_analysis and get_pi0/get_fdr implement a permutation-based FDR with pi0 correction; not covered by an existing row (not a moderated t-test). See NF1."
    - label: multivariate covariate regression with permutation-based FDR
      outcome: "confirmed"
      reason: "DataSet.multicova_analysis wraps Statistics.multicova_analysis → MultiCovaAnalysis.calculate → multicova.full_regression_analysis, which permutes covariates and estimates FDR across deltas; not covered by an existing row (the 'linear or mixed-effects models' row is satisfied separately and does not describe permutation-FDR multivariate covariate regression). See NF2."
  not_run:
    - "Output columns of the external libraries (diffxpy for the Wald test, pingouin for ANCOVA and Tukey) were not inspected, so whether those paths report coefficients, standard errors, confidence intervals or per-feature observation counts could not be verified beyond the repository code that calls them."
    - "The hardcoded expected values in tests/tl/test_differential_expression_analysis.py were not re-checked by execution, as the tool's code must not be run."
    - "The deployed Streamlit GUI app was not run; GUI findings rest on the repository's GUI source code."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: alphapeptstats
> Part: differential_expression
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06 (fetched via `git fetch --depth 1` from the commit SHA; `git rev-parse HEAD` returned cfcaf9092a3b45b701d24519ac5be031032f5b06).
- Session read: the session shows the reviewer cloned the repo and read `alphastats/statistics/differential_expression_analysis.py` (L1-400), `alphastats/tl/differential_expression_analysis.py` (full), `alphastats/dataset/statistics.py` (L1-150), `alphastats/gui/utils/analysis.py` (L540-700), `alphastats/gui/utils/result.py` (L1-120, L287-470), `alphastats/statistics/anova.py` (full), `alphastats/multicova/multicova.py` (L1-260), `alphastats/statistics/multicova_analysis.py` (L1-160), `alphastats/dataset/dataset.py` (L48-70, L225-265, L360-470), `alphastats/plots/volcano_plot.py` (L1-90, L119-200), `alphastats/dataset/preprocessing.py` (L335-365), `docs/functions.rst` (L36-75), `docs/api_reference/statistics.rst` (full), `docs/data_preprocessing.md` (L1-70), `tests/tl/test_differential_expression_analysis.py` (L1-420), `tests/test_dataset.py` (L425-460), plus `ls`/`grep`/`find` inspection and the standards files. It also ran `git status --porcelain` (clean), `date +%F` and `env | grep ^PI_`. The only `python3 -c` invocations were to validate the report YAML and its GitHub URLs. The reviewer did **not** read `alphastats/statistics/tukey_test.py`, did not install the tool, and did not run any of its code or tests.
- Prompt check: passed (quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt").

# Headline

All six verdicts are confirmed and all four checked features are confirmed; there are no false feature claims and no disputes. Every evidence link the report cites was opened by the reviewer in the session. Two reasons contain a minor overstatement: the report claims "no standard errors" for the DEA results, but the documented `DataSet.tukey_test` post-hoc result carries an `se` column the reviewer never inspected; this does not change any verdict, because the relevant criteria (DEA-STD-OUTPUT, DEA-UNC-REPORT) are still unmet (no per-feature observation counts, no calibration documentation).

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | Hardcoded Wald formula, bare-DataFrame `perform`, assumptions only in one docstring/SAM comment. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | Main output is p/q/log2FC only, no per-feature observation counts; 'no SEs' slightly overstated (tukey_test 'se'). See 2. |
| DEA-UNB-MULTIPLE | ✗ | confirmed | FDR on t-test/SAM but not ANOVA or legacy t-test; imputation influence undocumented. See 3. |
| DEA-PRV-INPUT | ✗ | confirmed | API returns bare DataFrames; GUI result keeps params/preprocessing but not the input matrix. See 4. |
| DEA-STD-TEST | ✗ | confirmed | Fixed-value correctness tests only; no parameter-recovery/simulation. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | Main output p/q-values only; no SEs/CIs or calibration docs; 'no SEs' slightly overstated. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | Exists at pinned commit; methods ttest/paired-ttest/welch-ttest/wald/sam, GUI widget, plot_volcano, documented. See F1. |
| linear or mixed-effects models | confirmed | Wald (diffxpy), ANCOVA (pingouin), ANOVA (scipy); no mixed-effects but row satisfied by linear models. See F2. |
| permutation-based SAM testing with empirical FDR estimation | confirmed | method='sam' → multicova permutation FDR with pi0; not a duplicate. See NF1. |
| multivariate covariate regression with permutation-based FDR | confirmed | DataSet.multicova_analysis → MultiCovaAnalysis.calculate → multicova.full_regression_analysis; not a duplicate. See NF2. |

# Details

## 1. DEA-STD-SPEC: no model specification or assumption set returned

I confirmed the Wald formula is built internally as `"~ 1 +" + self.column` ([differential_expression_analysis.py L127-137](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L127-L137)) and is never returned; `perform` dispatches to the methods and returns only a plain `pd.DataFrame` ([L203-224](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L203-L224)). Assumptions are stated only in the generic t-test docstring ("assuming log-normally distributed data", [L149-160](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L149-L160)) and in the SAM code comment ([multicova.py L31-36](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L31-L36)). I searched docs/ and README for "formula"/"model spec"/"assumption" and found nothing beyond the data_preprocessing.md normalisation note. No formula interface exists and no reason for its absence is documented, so RE1.0/RE1.4/RE4.4 are not met. The verdict stands.

## 2. DEA-STD-OUTPUT: coefficients, SEs/CIs and per-feature counts

The validated t-test output fixes exactly three columns via `_validate_output` ([tl/differential_expression_analysis.py L128-147](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L128-L147)) and builds only p-value, log2FC and q-value ([L473-489](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L473-L489)), with a TODO acknowledging the t-statistic is not returned ([L462](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L462)). The legacy t-test path returns only index/pval/log2fc ([L174-195](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L174-L195)), ANOVA returns ANOVA p-value plus Tukey p-values ([anova.py L39-51, L97-105](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/anova.py#L39-L51)). I confirmed no repository code reports per-feature observation counts. One caveat: the report says "no ... standard errors ..." for the DEA results; the documented `DataSet.tukey_test` (and its underlying `tukey_test.py`) returns an `se` standard-error column and `hedges` effect size for pairwise comparisons ([tukey_test.py L21-34](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/tukey_test.py#L21-L34)), which the reviewer did not inspect (the session never opens tukey_test.py). The ANOVA path drops that column when pivoting ([anova.py L84-95](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/anova.py#L84-L95)), and no path provides per-feature observation counts, so the criterion remains unmet. The verdict is confirmed; the report's phrasing is slightly overstated.

## 3. DEA-UNB-MULTIPLE: multiple testing and imputation influence

FDR control exists on the t-test path via `multipletests` with a method restricted to `fdr_bh`/`bonferroni` ([tl/differential_expression_analysis.py L363-368, L482-488](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L363-L368)) and is selectable in the GUI ([analysis.py L558-568](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L558-L568)); SAM estimates a permutation-based FDR with a pi0 correction ([multicova.py L187-234](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L187-L234)). The ANOVA path applies Tukey correction only within a protein and never across features ([anova.py L97-105](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/anova.py#L97-L105)), and the default `method="ttest"` path in `Statistics.diff_expression_analysis` returns no correction at all despite the docstring promising a `qval` ([dataset/statistics.py L28-70, L45-57](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L28-L70)). Imputation is documented in `docs/data_preprocessing.md` ([L45-59](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L59)) but says nothing about how imputed values influence test statistics; the tests only observe NaN omission via `nan_policy="omit"` ([tl L464-471](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L464-L471)). The verdict stands.

## 4. DEA-PRV-INPUT: results linked to model, contrast and inputs

The GUI result keeps preprocessing state and the full method-parameter dict (including the group contrast) in `DifferentialExpressionTwoGroupsResult` ([analysis.py L572-601](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L572-L601)) and `ResultComponent` stores `dataframe`, `preprocessing`, `method` and the feature map ([result.py L37-77](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L37-L77)), but it does not store the input matrix. The documented API entry points (`Statistics.diff_expression_analysis` [dataset/statistics.py L28-70](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L28-L70), plus `anova`, `ancova`, `multicova_analysis`) all return bare DataFrames with no model, contrast or input linkage. `plot_volcano` keeps statistics in the plot object, documented only as `plot.plotting_data` ([functions.rst L47-52](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L47-L52); see [volcano_plot.py L369-376](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/plots/volcano_plot.py#L369-L376)). The criterion requires each result to link to model, contrast and input values; the API results do not, so the verdict stands.

## 5. DEA-STD-TEST: parameter recovery

The dedicated test module compares against hardcoded expected p-values/log2FCs/q-values on small deterministic inputs, including the log2-transformation path ([tests/tl/test_differential_expression_analysis.py L294-343](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/tl/test_differential_expression_analysis.py#L294-L343)); these are fixed-value correctness tests, not noiseless-exact-relationship (RE7.0/RE7.1) or parameter-recovery (G5.6) tests. `tests/test_dataset.py` adds only volcano smoke tests ([L438-451](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L438-L451)). I searched the whole test tree for "simulat"/"recover"/"noiseless"/"seed"/"random" and found none relevant. The verdict stands.

## 6. DEA-UNC-REPORT: calibrated documented uncertainty

The documented and validated result columns are p-value, q-value and log2(fold change) ([tl/differential_expression_analysis.py L19-25](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L19-L25)); the legacy t-test path has a TODO to return the t-statistic ([statistics/differential_expression_analysis.py L174-L182](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L174-L182)). The SAM path computes t-statistics with explicit df `n_x + n_y - 2` ([multicova.py L31-55](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L31-L55)) but reports no SEs/CIs, and the permutation machinery calibrates an FDR threshold rather than uncertainty of effect sizes. No documentation discusses calibration of reported uncertainty. As in point 2, the report's "no standard errors" is slightly overstated by `DataSet.tukey_test`'s `se` column, but the main DEA output reports p/q-values only and no calibration is documented, so the verdict stands.

## F1. differential-expression testing

`Statistics.diff_expression_analysis` dispatches on `method` to `_ttest`/`_pairedttest`/`_welch_ttest`/`_wald`/`sam` ([differential_expression_analysis.py L203-224](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L203-L224)); the two-group t-test is `DifferentialExpressionAnalysisTTest` ([tl L315-L489](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L315-L489)); the GUI widget is at [analysis.py L543-L601](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L543-L601); and it is documented in [functions.rst L65-L71](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L65-L71) and [statistics.rst L10-L14](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/statistics.rst#L10-L14). Confirmed.

## F2. linear or mixed-effects models

The Wald GLM via diffxpy is at [differential_expression_analysis.py L127-L137](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L127-L137), ANCOVA via pingouin at [dataset/statistics.py L95-L121](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L95-L121), and one-way ANOVA via `scipy.stats.f_oneway` at [anova.py L39-L51](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/anova.py#L39-L51). I confirmed there is no mixed-effects model in the repository. The row is satisfied by the linear-model offerings. Confirmed.

## NF1. permutation-based SAM testing with empirical FDR estimation

`method='sam'` dispatches to `sam()` ([differential_expression_analysis.py L84-L125](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L84-L125)), which calls `multicova.perform_ttest_analysis` and the `get_pi0`/`get_fdr`/`get_fdr_stats_across_deltas` permutation machinery ([multicova.py L187-L234](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L187-L234)); the `sam` method is documented in the `plot_volcano` docstring ([dataset.py L386-L405](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L386-L405)). The label is neutral and no existing row covers SAM (it is not a moderated t-test). Confirmed.

## NF2. multivariate covariate regression with permutation-based FDR

`DataSet.multicova_analysis` ([dataset.py L265-L276](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L265-L276)) wraps `Statistics.multicova_analysis` ([dataset/statistics.py L123-L155](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L123-L155)), which calls `MultiCovaAnalysis.calculate` ([multicova_analysis.py L132-L155](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/multicova_analysis.py#L132-L155)); `calculate` calls `multicova.full_regression_analysis`, which permutes covariates and estimates FDR across deltas ([multicova.py L641-L700](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L641-L700)). It is documented in [statistics.rst L16-L20](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/statistics.rst#L16-L20). The label is neutral. While it is a linear regression, the existing "linear or mixed-effects models" row is satisfied independently by Wald/ANCOVA/ANOVA and does not describe multivariate covariate regression with permutation-based FDR, so it is not a duplicate. Confirmed.

# Not run

- Output columns of the external libraries (diffxpy for the Wald test, pingouin for ANCOVA and Tukey) were not inspected, so whether those paths report coefficients, standard errors, confidence intervals or per-feature observation counts could not be verified beyond the repository code that calls them.
- The hardcoded expected values in tests/tl/test_differential_expression_analysis.py were not re-checked by execution, as the tool's code must not be run.
- The deployed Streamlit GUI app was not run; GUI findings rest on the repository's GUI source code.
