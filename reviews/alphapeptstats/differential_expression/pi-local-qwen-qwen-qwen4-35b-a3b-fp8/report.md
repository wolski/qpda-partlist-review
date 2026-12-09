---
title: "alphapeptstats — Differential expression: AI-assisted part review"
author: "qpda part-review harness operator (AI-assisted, pi / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: differential_expression
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: pi (version not recorded)
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "No model specification or assumption set is returned with the results; the Wald formula is hardcoded and assumptions appear only in one docstring. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "The main results carry p-value, log2 fold change and q-value only; no coefficients, standard errors, confidence intervals or per-feature observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✗"
      reason: "Multiple testing is controlled for the t-test and SAM paths, but not for ANOVA, and the influence of imputed values on test statistics is not documented anywhere. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "The GUI result object retains method parameters and preprocessing flags, but the documented API entry points return bare DataFrames with no link to model, contrast or inputs. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "Correctness tests with fixed expected values exist, but there are no parameter-recovery, simulation or noiseless-relationship tests. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Reported uncertainty is essentially p-values and q-values; standard errors and confidence intervals are absent from the main output and calibration is nowhere documented. See 6."
  features:
    - label: differential-expression testing
      status: found
      implementation: "DataSet_Statistics.Statistics.diff_expression_analysis (methods 'ttest', 'paired-ttest', 'welch-ttest', 'wald', 'sam'); GUI analysis 'Differential Expression Analysis (Two Groups)' (independent/paired t-test); DataSet.plot_volcano"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L16-L224; https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L315-L489; https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L543-L601"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L65-L71; https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/statistics.rst#L10-L14"
    - label: moderated t-test (limma or equivalent)
      status: not found
    - label: linear or mixed-effects models
      status: found
      implementation: "Wald test on a generalized linear model fitted via diffxpy (method='wald'); ANCOVA with covariates via pingouin (DataSet.ancova); one-way ANOVA via scipy.stats.f_oneway"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L127-L137; https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L95-L121"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L37-L58; https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L68-L71"
      note: "No mixed-effects models are offered; the row is satisfied by the linear-model offerings only."
    - label: peptide-level models
      status: not found
    - label: Bayesian models
      status: not found
  new_features:
    - label: "permutation-based SAM testing with empirical FDR estimation"
      implementation: "method='sam' in DataSet.diff_expression_analysis and DataSet.plot_volcano, backed by alphastats.multicova"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L84-L125; https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L187-L234"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L386-L405"
    - label: "multivariate covariate regression with permutation-based FDR"
      implementation: "DataSet.multicova_analysis wrapping MultiCovaAnalysis.calculate (alphastats.multicova.multicova.full_regression_analysis)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/multicova_analysis.py#L132-L155; https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L123-L152"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/api_reference/statistics.rst#L16-L20"
  defects:
    - summary: "The docstring of Statistics.diff_expression_analysis promises a 'qval' (multiple testing corrected p-value) for every method, but the default 'ttest' path never computes any multiple-testing correction."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L45-L57 and https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L174-L195"
    - summary: "The same docstring lists output columns 'grad', 'coef_mle', 'coef_sd', 'll' (LIKER-style names) that match none of the output frames the implemented methods actually build."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L50-L57"
  not_run:
    - "Tests were read, not run; whether the hardcoded expected p-values in tests/tl/test_differential_expression_analysis.py still match the current implementation was not verified by execution."
    - "The output columns of the external libraries diffxpy (Wald test), pingouin (ANCOVA) and pyComBat were not inspected, as they live outside the reviewed repository; only the repository code that calls them was read."
    - "The deployed Streamlit GUI app was not run or inspected; GUI findings are based on the GUI source code in the repository."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: differential_expression
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Commands run (exit status 0 unless noted): `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD && git -C src/alphapeptstats rev-parse HEAD`; `git -C src/alphapeptstats rev-parse HEAD`; `git -C src/alphapeptstats status --porcelain` (empty, repository unmodified); plus read-only `ls`, `grep`, `nl -ba`, `sed -n`, `find` inspection commands and `date +%F`, `env | grep PI_`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapeptstats offers differential expression testing between two groups through a Python API (`DataSet.diff_expression_analysis` with t-test, paired, Welch, Wald/SAM methods), a Streamlit GUI ("Differential Expression Analysis (Two Groups)", independent or paired t-test with BH/Bonferroni FDR), and volcano-plot integration, plus ANOVA/Tukey, ANCOVA and a permutation-based multivariate covariate analysis. The testing itself is implemented soundly enough for two-group comparisons, but the documented design around it is thin: results are bare p-value/q-value/log2FC tables without coefficients, standard errors, per-feature counts, model specifications or provenance links, multiple testing is not applied on the ANOVA path or the legacy t-test path, imputation's influence on test statistics is undocumented, and the test suite contains fixed-value correctness tests but no parameter-recovery tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | No formula interface, no model specification or assumptions returned with results. See 1. |
| DEA-STD-OUTPUT | ✗ | Results carry p-value, log2FC and q-value only; no coefficients, SEs, CIs or per-feature n. See 2. |
| DEA-UNB-MULTIPLE | ✗ | FDR control present for t-test (BH/Bonferroni) and SAM, absent for ANOVA and legacy t-test; imputation's effect on test statistics undocumented. See 3. |
| DEA-PRV-INPUT | ✗ | GUI result objects keep parameters and preprocessing flags, but API results are bare DataFrames. See 4. |
| DEA-STD-TEST | ✗ | Fixed-value correctness tests exist; no parameter-recovery or simulation tests. See 5. |
| DEA-UNC-REPORT | ✗ | Uncertainty is reported as p/q-values only; no SEs/CIs, no calibration documentation. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [Statistics.diff_expression_analysis](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L16-L224), [DifferentialExpressionAnalysisTTest](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L315-L489), [GUI widget](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L543-L601), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L65-L71) |
| moderated t-test (limma or equivalent) | not found | |
| linear or mixed-effects models | found | [Wald GLM via diffxpy](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L127-L137), [ANCOVA via pingouin](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L95-L121), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L68-L71) (no mixed-effects models) |
| peptide-level models | not found | |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| permutation-based SAM testing with empirical FDR estimation | [method='sam'](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L84-L125) |
| multivariate covariate regression with permutation-based FDR | [DataSet.multicova_analysis](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/multicova_analysis.py#L132-L155) |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions with the results

The part's testing entry points take group labels and a fixed model shape rather than a user-specified model. The Wald path builds the formula internally as `"~ 1 +" + self.column` and never exposes or returns it ([differential_expression_analysis.py L127-137](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L127-L137)); `perform` dispatches to the methods and returns only a plain `pd.DataFrame` ([L203-224](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L203-L224)). No model object, formula or fitted parameters are returned with any result, so RE4.4 is not met. RE1.0 (formula interface) is not met and the deviation is not documented. Assumptions are documented only sparsely: the generic t-test docstring says it assumes "log-normally distributed data" ([L149-160](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L149-L160)), the SAM t-test has an equal-variance assumption only in an inline code comment ([multicova.py L31-36](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L31-L36)), and nothing documents implications of violations (RE1.4).

- [Wald formula hardcoded, result is a bare DataFrame](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L127-L137)
- [perform dispatch returns DataFrame only](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L203-L224)
- [t-test assumption in docstring only](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L149-L160)

## 2. DEA-STD-OUTPUT: coefficients, SEs/CIs and per-feature counts

The new two-group t-test implementation validates its output to contain exactly "p-value", "q-value" and "log2(fold change)" and builds nothing else ([tl/differential_expression_analysis.py L128-147](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L128-L147) and [L473-489](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L473-L489)); a TODO in the code acknowledges the t-statistic is not returned ([L462](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L462)). The legacy t-test path likewise returns only index, pval and log2fc ([L174-195](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L174-L195)). The ANOVA output is an ANOVA p-value plus per-comparison Tukey p-values ([anova.py L39-51, L97-105](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/anova.py#L39-L51)). No path reports the number of observations per feature. The Wald path returns diffxpy's summary frame, which per the docstring is meant to include coefficient columns ([dataset/statistics.py L50-57](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L50-L57)), but that is one of five methods, still lacks per-feature observation counts, and the documented column names do not match anything the repository's own code produces. RE4.2/RE4.3/RE4.5 are therefore not met by the documented design.

- [Output validation fixes three columns](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L128-L147)
- [Result frame construction: p-value, log2FC, q-value](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L473-L489)
- [ANOVA output columns](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/anova.py#L39-L51)

## 3. DEA-UNB-MULTIPLE: multiple testing control and imputation influence

Multiple testing is controlled on the main paths: the two-group t-test applies `statsmodels.stats.multitest.multipletests` with a user-selectable method restricted to `fdr_bh` or `bonferroni` ([tl/differential_expression_analysis.py L367-368](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L367-L368) and [L482-488](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L482-L488)), the method is selectable in the GUI ([analysis.py L558-568](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L558-L568)), and SAM estimates a permutation-based FDR with a pi0 correction ([multicova.py L187-234](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L187-L234), exposed via the `fdr`/`perm` parameters in [dataset.py L392-398](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L392-L398)). However, the legacy API `ttest` path returns no correction at all despite the wrapper docstring promising a `qval` (Defects noticed), and the ANOVA path applies Tukey correction only within a protein, never across features ([anova.py L97-105](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/anova.py#L97-L105)). On the second half of the criterion: the tool imputes missing values in preprocessing, and the documentation describes imputation methods ([data_preprocessing.md L45-59](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L59)) but nowhere discusses how imputed values influence test statistics; the tests only observe that NaNs are omitted per row (`nan_policy="omit"`, [tl L464-471](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L464-L471)). Half met, so ✗.

- [FDR method validation and application](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L363-L368)
- [multipletests applied to p-values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L482-L488)
- [ANOVA performs no cross-feature correction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/anova.py#L97-L105)
- [Imputation documentation does not address test statistics](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L59)

## 4. DEA-PRV-INPUT: results linked to model, contrast and inputs

The GUI path attaches provenance to its result: `DifferentialExpressionTwoGroupsAnalysis._do_analysis` constructs `DifferentialExpressionTwoGroupsResult` with the preprocessing state and the full method-parameter dict (which includes the group contrast) ([analysis.py L572-601](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L572-L601)), and `ResultComponent` stores `dataframe`, `preprocessing`, `method` and the feature map ([result.py L37-77](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L37-L77)). The input values themselves (the matrix) are not stored in the result. But the criterion requires this of *each* result, and the documented API entry points do not provide it: `Statistics.diff_expression_analysis` returns a bare DataFrame with no model, contrast or input linkage ([dataset/statistics.py L28-70](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L28-L70)), as do `anova`, `ancova` and the legacy SAM/Wald methods; `DataSet.plot_volcano` keeps the statistics inside the plot object, documented only as `plot.plotting_data` ([functions.rst L47-52](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/functions.rst#L47-L52)). Verdict ✗.

- [GUI result keeps method parameters and preprocessing state](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L572-L601)
- [ResultComponent stores dataframe, preprocessing, method](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L37-L77)
- [API entry point returns a bare DataFrame](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L28-L70)

## 5. DEA-STD-TEST: testing with exact/simulated relationships and parameter recovery

The dedicated test module `tests/tl/test_differential_expression_analysis.py` checks the framework (validation, decorator enforcement) and contains correctness tests for the t-test that compare against hardcoded expected p-values, log2FCs and q-values on small deterministic inputs, including the log2-transformation path ([L294-343](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/tl/test_differential_expression_analysis.py#L294-L343)); these are fixed-value correctness tests (G5.4-style), not tests of noiseless exact relationships (RE7.0/RE7.1) nor parameter recovery from simulated data (G5.6). `tests/test_dataset.py` adds smoke tests that `plot_volcano` runs and rejects wrong sample names ([L438-451](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L438-L451)). I found no test that simulates data from a known relationship and recovers parameters, for the t-test, Wald, SAM or ANOVA paths, and no multi-seed recovery tests. Fixed-value tests alone leave the criterion half met, so ✗.

- [Fixed expected values for the t-test path](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/tl/test_differential_expression_analysis.py#L294-L317)
- [Volcano smoke tests](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L438-L451)

## 6. DEA-UNC-REPORT: calibrated, documented uncertainty beyond p-values

The documented and validated result of the part's main entry point consists of a p-value, a q-value and a log2 fold change ([tl/differential_expression_analysis.py L19-25](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L19-L25) and [L128-147](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L128-L147)); the legacy t-test path carries a TODO to return the t-statistic ([L174](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L174)). The SAM path additionally returns t-statistics computed with an explicit degrees of freedom `n_x + n_y - 2` ([multicova.py L31-55](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L31-L55)), but no standard errors or confidence intervals are reported anywhere in the repository's own result construction, and no documentation discusses calibration of reported uncertainty; the permutation machinery calibrates a significance threshold (FDR line), not uncertainty of effect sizes. The criterion is therefore not met: what is reported is p-values (plus q-values and fold changes), not calibrated SEs/CIs.

- [Result columns are p-value, q-value, log2FC](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L19-L25)
- [TODO: t-statistic not returned](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L174-L182)
- [SAM t-statistics with explicit degrees of freedom](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L31-L55)

# Defects noticed

- The docstring of `Statistics.diff_expression_analysis` documents a `qval` ("multiple testing - corrected p-value") as part of every result ([dataset/statistics.py L45-57](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L45-L57)), but the default `ttest` method returns only index, pval and log2fc with no correction ([statistics/differential_expression_analysis.py L174-195](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L174-L195)).
- The same docstring lists output columns `grad`, `coef_mle`, `coef_sd`, `ll` (LIKER-style names) that match no output frame the implemented methods build, and describes the `method` argument as only `'wald'`/`'paired-ttest'` while the implementation also accepts `ttest`, `welch-ttest` and `sam` ([dataset/statistics.py L43-57](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L43-L57), [statistics/differential_expression_analysis.py L203-224](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L203-L224)).

# Not run

- Tests were read, not run; whether the hardcoded expected values in `tests/tl/test_differential_expression_analysis.py` still match the implementation was not verified by execution (the skill forbids running the tool's code).
- The output columns of external libraries (diffxpy for the Wald test, pingouin for ANCOVA, pyComBat for batch correction) were not inspected, since they are outside the reviewed repository.
- The deployed Streamlit GUI application was not run or inspected online; GUI findings rest on the repository's GUI source code.