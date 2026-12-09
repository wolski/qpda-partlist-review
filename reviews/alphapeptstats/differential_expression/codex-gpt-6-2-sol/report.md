---
title: "alphapeptstats — Differential expression: AI-assisted part review"
author: "Accountable human unspecified (AI-assisted, Codex version unspecified / GPT-6)"
date: 2026-12-08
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
  harness: "Codex (version unspecified)"
  model: "GPT-6 (exact identifier unspecified)"
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "Some assumptions are documented, but regression uses fixed designs and results omit the fitted specification. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "Some paths report effect sizes and uncertainty, but the main results lack the full set of coefficients, uncertainty and observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✗"
      reason: "The GUI t-test and SAM provide correction, but cross-feature correction is incomplete and the effect of imputation on tests is undocumented. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "The GUI retains method and contrast settings, but the results lack a complete link to the model and exact fitted inputs. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "Small t-test fixtures check numerical outputs, but the model tests do not establish parameter recovery on exact or simulated designs. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Wald and standalone Tukey document uncertainty fields, but the main testing paths omit interval or standard-error reporting and coverage evidence. See 6."
  features:
    - label: "differential-expression testing"
      status: "found"
      implementation: "DataSet.diff_expression_analysis(); GUI Differential Expression Two Groups; DifferentialExpressionAnalysisTTest.perform(); DataSet.plot_volcano(); DataSet.anova(); DataSet.tukey_test(); DataSet.ancova(); DataSet.multicova_analysis()"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L203-L224"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L27-L58"
    - label: "moderated t-test (limma or equivalent)"
      status: "not found"
    - label: "linear or mixed-effects models"
      status: "found"
      implementation: "DataSet.multicova_analysis() (multiple linear regression); DataSet.diff_expression_analysis(method='wald') (GLM); DataSet.anova(); DataSet.ancova()"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L379-L406"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L95-L144"
    - label: "peptide-level models"
      status: "found"
      implementation: "DataSet.diff_expression_analysis() on peptide intensities imported with SpectronautLoader"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L161-L195"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L97"
    - label: "Bayesian models"
      status: "not found"
  new_features:
    - label: "Significance Analysis of Microarrays (SAM)"
      implementation: "DataSet.diff_expression_analysis(method='sam'); DataSet.plot_volcano(method='sam')"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L84-L125"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L386-L399"
    - label: "Pairwise Tukey HSD post-hoc testing"
      implementation: "DataSet.tukey_test(); DataSet.anova(tukey=True); GUI Tukey-Test and ANOVA follow-up"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/tukey_test.py#L35-L44"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/tukey_test.py#L12-L33"
  defects:
    - summary: "The shared differential-expression docstring lists q-values and likelihood-model fields without limiting them to applicable methods. The default t-test returns feature ID, p-value and log2 fold change."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L174-L208"
    - summary: "The volcano docstring lists uppercase SAM, but the method branch accepts lowercase sam."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/plots/volcano_plot.py#L130-L142"
    - summary: "The t-test class example supplies the log-scale flag to perform and uses group1_samples/group2_samples, although the flag is required at construction and perform takes group1/group2."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L370-L403"
    - summary: "The volcano test named and described as Wald calls the t-test."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L577-L589"
    - summary: "The spike-in notebook passes compare_preprocessing_modes, an argument commented out in the pinned plot_volcano signature."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L5640-L5642"
    - summary: "CLAUDE.md contains instructions addressed to a coding agent, including commands for running tests and installing dependencies. The audit treated them as repository content."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L35"
  not_run:
    - "Tool installation, execution, test runs, notebooks, and numerical calibration checks were outside the source-only review."
    - "Exact dependency-generated result columns and runtime behavior of delegated diffxpy, SciPy, statsmodels and Pingouin routines were not independently verified. The review used the pinned wrappers and their documentation."
    - "The harness version, exact model identifier and accountable human were not supplied in the review context."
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

qpda-review, from local plugin.

# Method

- Components cloned: alphapeptstats at `cfcaf9092a3b45b701d24519ac5be031032f5b06`.
- Commands run, verbatim, with their exit status:

    ~~~text
    cat .agents/skills/qpda-review/SKILL.md && ls -a
    ~~~
    Exit status 0.

    ~~~text
    git init -q src/alphapeptstats
    ~~~
    Exit status 0.

    ~~~text
    cat .agents/skills/qpda-review/references/report-template.md
    ~~~
    Exit status 0.

    ~~~text
    rg -A 100 'id: differential_expression' .agents/skills/qpda-review/references/partlist.yaml
    ~~~
    Exit status 0.

    ~~~text
    git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 5 'RE1\.0|RE1\.4|RE4\.[2345]|RE7\.[01]' .agents/skills/qpda-review/references/standards/regression.md
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 4 G5.6 .agents/skills/qpda-review/references/standards/general.md
    ~~~
    Exit status 0.

    ~~~text
    head -20 harness.log
    ~~~
    Exit status 0.

    ~~~text
    git -C src/alphapeptstats checkout -q --detach FETCH_HEAD
    ~~~
    Exit status 0.

    ~~~text
    git -C src/alphapeptstats rev-parse HEAD
    ~~~
    Exit status 0.

    ~~~text
    rg --files src/alphapeptstats -g '!*.ipynb'
    ~~~
    Exit status 0.

    ~~~text
    rg -n -i -l 'differential_expression|differential expression|limma|bayesian|mixed.effect|peptide.level' src/alphapeptstats -g '*.py' -g '*.md' -g '*.rst'
    ~~~
    Exit status 0.

    ~~~text
    nl -ba src/alphapeptstats/alphastats/tl/differential_expression_analysis.py
    ~~~
    Exit status 0.

    ~~~text
    nl -ba src/alphapeptstats/alphastats/statistics/differential_expression_analysis.py
    ~~~
    Exit status 0.

    ~~~text
    nl -ba src/alphapeptstats/tests/tl/test_differential_expression_analysis.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -i 'differential|anova|tukey|imput|fdr' src/alphapeptstats/docs/functions.rst src/alphapeptstats/docs/data_preprocessing.md src/alphapeptstats/alphastats/dataset/statistics.py src/alphapeptstats/CLAUDE.md
    ~~~
    Exit status 0.

    ~~~text
    nl -ba src/alphapeptstats/alphastats/statistics/differential_expression_analysis.py
    ~~~
    Exit status 0.

    ~~~text
    nl -ba src/alphapeptstats/alphastats/statistics/anova.py
    ~~~
    Exit status 0.

    ~~~text
    nl -ba src/alphapeptstats/alphastats/statistics/tukey_test.py
    ~~~
    Exit status 0.

    ~~~text
    nl -ba src/alphapeptstats/CLAUDE.md
    ~~~
    Exit status 0.

    ~~~text
    rg -n -i 'def |formula|stderr|std_err|coef|dof|conf_int|qval' src/alphapeptstats/alphastats/statistics/multicova_analysis.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n 'def |s0|qval|coef|stderr' src/alphapeptstats/alphastats/multicova/multicova.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -i 'ttest|wald|sam|anova|tukey|multicova' src/alphapeptstats/tests/test_dataset.py src/alphapeptstats/alphastats/gui/utils/analysis.py src/alphapeptstats/alphastats/plots/volcano_plot.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -i -l 'limma|bayes|mixed.effects|peptide.level|diff_expression_analysis|multicova' src/alphapeptstats/docs src/alphapeptstats/alphastats src/alphapeptstats/tests -g '!*.html'
    ~~~
    Exit status 0.

    ~~~text
    nl -ba src/alphapeptstats/alphastats/dataset/statistics.py
    ~~~
    Exit status 0.

    ~~~text
    nl -ba src/alphapeptstats/alphastats/statistics/multicova_analysis.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n '^' src/alphapeptstats/alphastats/multicova/multicova.py -A 91 -m 1 '^def get_res_parallel'
    ~~~
    Exit status 2.

    ~~~text
    rg -n '^' src/alphapeptstats/alphastats/tl/differential_expression_analysis.py -A 65 -m 1 '^        mat_transpose = mat.loc'
    ~~~
    Exit status 2.

    ~~~text
    rg -n -A 79 '^class .*Volcano.*:' src/alphapeptstats/alphastats/gui/utils/analysis.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 91 '^def get_res_parallel' src/alphapeptstats/alphastats/multicova/multicova.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 65 '^        mat_transpose = mat.loc' src/alphapeptstats/alphastats/tl/differential_expression_analysis.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 104 '^class .*TTest' src/alphapeptstats/alphastats/gui/utils/analysis.py
    ~~~
    Exit status 1.

    ~~~text
    rg -n -C 3 'diff_expression_analysis =|multicova_analysis =|def tukey_test|def diff_expression_analysis|def multicova_analysis' src/alphapeptstats/alphastats/dataset/dataset.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -C 4 'def _impute|fit_transform|IMPUTATION' src/alphapeptstats/alphastats/dataset/preprocessing.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -C 2 'SAM|sam|Differential' src/alphapeptstats/docs/functions.rst src/alphapeptstats/docs/api_reference/statistics.rst
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 14 'def test_plot_volcano_wald|def test_multicova_analysis_invalid_covariates' src/alphapeptstats/tests/test_dataset.py
    ~~~
    Exit status 0.

    ~~~text
    rg --files src/alphapeptstats -g '*.ipynb'
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 92 '^class .*Differential' src/alphapeptstats/alphastats/gui/utils/analysis.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -i 'diff_expression_analysis|multicova_analysis|".*sam.*"|imput.*(bias|test)|limma|bayesian|peptide.level' src/alphapeptstats/nbs -g '*.ipynb' -M 220
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 57 '^    def diff_expression_analysis' src/alphapeptstats/alphastats/dataset/dataset.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -C 5 'def plot_volcano|sam' src/alphapeptstats/alphastats/dataset/plotting.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -i -C 2 'imputation' src/alphapeptstats/docs/data_preprocessing.md
    ~~~
    Exit status 0.

    ~~~text
    rg -n -i -l 'parameter.recovery|simulate|wald|multicova|differential.expression' src/alphapeptstats/tests
    ~~~
    Exit status 0.

    ~~~text
    git -C src/alphapeptstats status --short
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 110 '^class DifferentialExpressionTwoGroupsResult' src/alphapeptstats/alphastats/gui/utils/result.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 32 '^def perform_regression' src/alphapeptstats/alphastats/multicova/multicova.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 21 '^def perform_ttest_analysis' src/alphapeptstats/alphastats/multicova/multicova.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -C 8 'method = "sam"' src/alphapeptstats/nbs/ramus_2016.ipynb
    ~~~
    Exit status 1.

    ~~~text
    rg -n -C 4 'def plot_volcano|method:.*ttest' src/alphapeptstats/alphastats/dataset/dataset.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 17 'def test_diff_expression|def test_anova_with_tukey' src/alphapeptstats/tests/test_dataset.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -i 'limma|empirical bayes|bayesian|mixed.effects|peptide.level' src/alphapeptstats/alphastats src/alphapeptstats/docs src/alphapeptstats/README.md src/alphapeptstats/requirements.txt -g '!*.html'
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 35 '^    def _calculate' src/alphapeptstats/alphastats/plots/volcano_plot.py
    ~~~
    Exit status 1.

    ~~~text
    nl -ba src/alphapeptstats/alphastats/loader/diann_loader.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -C 5 'pivot|feature_column|index_column' src/alphapeptstats/alphastats/dataset/factory.py src/alphapeptstats/alphastats/dataset/harmonizer.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -C 5 'method =.*sam|method=method' src/alphapeptstats/nbs/ramus_2016.ipynb -M 180
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 45 '^    def plot_volcano' src/alphapeptstats/alphastats/dataset/dataset.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -C 3 'self.method =|to_csv|self.preprocessing =' src/alphapeptstats/alphastats/gui/utils/result.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -i 'spike|ups_protein|assert|expected|true.positive|false.positive|roc' src/alphapeptstats/nbs/ramus_2016.ipynb -M 150
    ~~~
    Exit status 0.

    ~~~text
    rg -n -i 'peptide|strippedsequence' src/alphapeptstats/docs/import_data.md
    ~~~
    Exit status 0.

    ~~~text
    rg -n -C 6 'set_index\(Cols.INDEX\)|def create_matrix' src/alphapeptstats/alphastats/dataset/preprocessing.py src/alphapeptstats/alphastats/dataset/dataset.py
    ~~~
    Exit status 1.

    ~~~text
    rg -n -C 9 'elif self.method == "sam"' src/alphapeptstats/alphastats/plots/volcano_plot.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 14 '^def get_tstats' src/alphapeptstats/alphastats/multicova/multicova.py
    ~~~
    Exit status 0.

    ~~~text
    ls -a .agents/skills/qpda-review
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 23 -B 6 'PEP.StrippedSequence' src/alphapeptstats/docs/import_data.md
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 24 -B 5 'def create_matrix|\.T$|transpose\(' src/alphapeptstats/alphastats/dataset/factory.py src/alphapeptstats/alphastats/dataset/harmonizer.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 20 'def test_ancova' src/alphapeptstats/tests/test_dataset.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -C 3 'to_csv|download_button' 'src/alphapeptstats/alphastats/gui/pages_/07_Results.py'
    ~~~
    Exit status 1.

    ~~~text
    rg -n -i 'qpda|harness version' .agents/skills/qpda-review/SKILL.md
    ~~~
    Exit status 0.

    ~~~text
    nl -ba src/alphapeptstats/alphastats/loader/spectronaut_loader.py
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 91 '^    def run_analysis|^    def _get_download|to_csv|write\(' src/alphapeptstats/alphastats/gui/utils/result.py src/alphapeptstats/alphastats/gui/utils/analysis_helper.py
    ~~~
    Exit status 1.

    ~~~text
    rg -n -A 12 'compare_preprocessing_modes=True' src/alphapeptstats/nbs/ramus_2016.ipynb -M 160
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 18 '^    def test_dea_ttest_perform_runs' src/alphapeptstats/tests/tl/test_differential_expression_analysis.py
    ~~~
    Exit status 1.

    ~~~text
    rg -n -A 36 'from sklearn.metrics._ranking import auc' src/alphapeptstats/nbs/ramus_2016.ipynb -M 200
    ~~~
    Exit status 0.

    ~~~text
    rg -n -A 14 '# Example: Standardized spiked' src/alphapeptstats/nbs/ramus_2016.ipynb -M 200
    ~~~
    Exit status 0.

    ~~~text
    rg -n '^title:|^# |^## |^    - (criterion|label):' report.md
    ~~~
    Exit status 0.

    ~~~text
    git -C src/alphapeptstats status --short
    ~~~
    Exit status 0.

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

AlphaPeptStats compares conditions using t-tests, Wald tests, SAM and analysis of variance, and offers multiple linear regression through MultiCova. All six criteria have gaps, including inconsistent multiple-testing correction, incomplete model and input provenance, and limited reporting and validation of uncertainty.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | Some assumptions are documented, but regression uses fixed designs and results omit the fitted specification. See 1. |
| DEA-STD-OUTPUT | ✗ | Some paths report effect sizes and uncertainty, but the main results lack the full set of coefficients, uncertainty and observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✗ | The GUI t-test and SAM provide correction, but cross-feature correction is incomplete and the effect of imputation on tests is undocumented. See 3. |
| DEA-PRV-INPUT | ✗ | The GUI retains method and contrast settings, but the results lack a complete link to the model and exact fitted inputs. See 4. |
| DEA-STD-TEST | ✗ | Small t-test fixtures check numerical outputs, but the model tests do not establish parameter recovery on exact or simulated designs. See 5. |
| DEA-UNC-REPORT | ✗ | Wald and standalone Tukey document uncertainty fields, but the main testing paths omit interval or standard-error reporting and coverage evidence. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [DataSet.diff_expression_analysis(); GUI Differential Expression Two Groups; DifferentialExpressionAnalysisTTest.perform(); DataSet.plot_volcano(); DataSet.anova(); DataSet.tukey_test(); DataSet.ancova(); DataSet.multicova_analysis()](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L203-L224), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L27-L58) |
| moderated t-test (limma or equivalent) | not found |  |
| linear or mixed-effects models | found | [DataSet.multicova_analysis() (multiple linear regression); DataSet.diff_expression_analysis(method='wald') (GLM); DataSet.anova(); DataSet.ancova()](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L379-L406), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L95-L144) |
| peptide-level models | found | [DataSet.diff_expression_analysis() on peptide intensities imported with SpectronautLoader](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L161-L195), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/import_data.md#L83-L97) (tests each imported peptide as a feature, with no peptide-to-protein model). [Spectronaut reshaping](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/loader/spectronaut_loader.py#L86-L107), [feature matrix construction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L51) |
| Bayesian models | not found |  |

The checked differential-expression dispatch and active GUI options offer no limma-style empirical-Bayes variance moderation or Bayesian models. The SAM implementation adds a fixed `s0` to the denominator and uses permutations. [API dispatch](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L203-L224), [active GUI methods](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L543-L568), [SAM statistic](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L31-L55).

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| Significance Analysis of Microarrays (SAM) | [DataSet.diff_expression_analysis(method='sam'); DataSet.plot_volcano(method='sam')](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L84-L125), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L386-L399) |
| Pairwise Tukey HSD post-hoc testing | [DataSet.tukey_test(); DataSet.anova(tukey=True); GUI Tukey-Test and ANOVA follow-up](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/tukey_test.py#L35-L44), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/tukey_test.py#L12-L33) |

# Details

## 1. DEA-STD-SPEC: Model specification and assumptions

The Wald wrapper constructs an intercept-plus-group formula internally and returns the dependency summary. MultiCova accepts metadata column names, standardizes the predictors and fits an intercept plus those predictors. These regression entry points provide neither a user formula interface nor a documented reason for omitting one (RE1.0). The t-test helper documents log-normality and the SAM helper describes similar group variances. The regression descriptions do not cover the model assumptions and consequences of violating them (RE1.4). The result tables do not carry the model specification or fitted model (RE4.4).

- [Wald design and summary](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L127-L159)
- [MultiCova interface](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L123-L156)
- [Standardized design and output](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L641-L711)
- [SAM assumptions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L31-L55)

## 2. DEA-STD-OUTPUT: Coefficients, uncertainty and observation counts

The Wald summary is documented with coefficient estimates and coefficient standard deviations. Standalone Tukey HSD documents the mean difference and its standard error. The current GUI t-test returns feature identifiers, log2 fold changes and p- and q-values. Its output omits standard errors, confidence intervals and per-feature observation counts. MultiCova returns coefficients, but its `fc_std` field is a standardized coefficient. The code calculates coefficient standard errors for testing and discards them from the returned results. These outputs do not collectively meet RE4.2, RE4.3 and RE4.5.

- [Documented Wald summary columns](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L37-L57)
- [Tukey output fields](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/tukey_test.py#L21-L33)
- [T-test table construction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L462-L489)
- [Standardized coefficients and internal standard errors](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L379-L422)
- [MultiCova output columns](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L620-L633)

## 3. DEA-UNB-MULTIPLE: Multiple testing and imputation

The GUI selects Benjamini–Hochberg by default or Bonferroni and adjusts the non-missing p-values for the selected comparison. SAM uses group-label permutations to estimate false discovery rates, and MultiCova adjusts within each covariate. The ANOVA helper returns raw p-values across proteins, and the Tukey correction applies to pairwise comparisons within each protein. The documented default volcano uses a p-value cutoff.

Group labels enter the t-test when the method selects samples and forms the two test vectors. Earlier imputation fits the matrix without receiving contrast labels, replaces its values and records the method name. The test uses the resulting numbers directly. The preprocessing guide describes imputation methods, but the reviewed guidance does not explain their influence on the test statistic, p-values or uncertainty.

- [GUI correction choices and contrast arguments](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L543-L601)
- [Correction across available feature p-values](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L437-L489)
- [SAM permutation FDR](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L354-L375)
- [Per-covariate adjustments](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L666-L708)
- [ANOVA and within-protein Tukey](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/anova.py#L39-L94)
- [Volcano cutoff documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L386-L399)
- [Imputation, matrix replacement and method record](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L198-L235)
- [Imputation guide](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L45-L59)

## 4. DEA-PRV-INPUT: Model, contrast and exact inputs

The GUI attaches method parameters and preprocessing information to the result object, which can label the contrast. It does not attach the selected intensity matrix or a reference that identifies the exact transformed and omitted values used for each feature. The programmatic t-test returns feature-keyed statistics without model or contrast metadata. MultiCova retains sample intensities and prefixes coefficient columns with covariate names, but the result does not include the fitted design matrix or a model reference.

- [GUI result construction](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/analysis.py#L572-L601)
- [Contrast annotation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/result.py#L342-L369)
- [Programmatic t-test output](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L161-L195)
- [MultiCova design and returned table](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L641-L711)

## 5. DEA-STD-TEST: Exact designs and parameter recovery

The dedicated t-test fixture supplies hand-entered values and asserts expected p-values, q-values and fold changes with and without log transformation. That is a numerical check on a known contrast, including constant and missing rows. It does not test the noiseless predictor or predictor–response cases for fitted regression models (RE7.0 and RE7.1), or establish regression coefficient recovery from a known model (G5.6). The MultiCova test checks result width, and the Ramus notebook illustrates discrimination on spike-in data using ROC curves without coefficient recovery assertions.

- [Hand-entered test fixture](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/tl/test_differential_expression_analysis.py#L150-L160)
- [Expected output assertions](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/tl/test_differential_expression_analysis.py#L294-L342)
- [MultiCova result-width test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L790-L801)
- [Spike-in example and labels](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L45-L59)
- [ROC evaluation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L5663-L5699)

## 6. DEA-UNC-REPORT: Documented and calibrated uncertainty

Standalone Tukey HSD documents a standard error and the Wald documentation describes `coef_sd`. ANCOVA documents degrees of freedom. The main t-test paths return fold changes and p-values, with adjusted p-values in the current GUI. SAM calculates degrees of freedom internally for p-values but returns neither the degrees of freedom nor the standard error. The reviewed tests assert point estimates and p-values, with no uncertainty or interval-coverage checks.

- [Tukey standard error](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/tukey_test.py#L21-L33)
- [Wald coefficient uncertainty](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L45-L57)
- [ANCOVA degrees of freedom](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L106-L121)
- [SAM internal degrees of freedom and output](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/multicova/multicova.py#L31-L55)
- [GUI t-test output](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L462-L489)
- [Numerical tests](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/tl/test_differential_expression_analysis.py#L294-L342)

# Defects noticed

- The shared differential-expression docstring lists q-values and likelihood-model fields without limiting them to applicable methods. The default t-test returns feature ID, p-value and log2 fold change. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/statistics/differential_expression_analysis.py#L174-L208), [Related source](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/statistics.py#L45-L57).
- The volcano docstring lists uppercase SAM, but the method branch accepts lowercase sam. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/plots/volcano_plot.py#L130-L142), [Related source](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L389-L398).
- The t-test class example supplies the log-scale flag to perform and uses group1_samples/group2_samples, although the flag is required at construction and perform takes group1/group2. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L370-L403), [Related source](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L315-L337), [Related source](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/tl/differential_expression_analysis.py#L89-L105).
- The volcano test named and described as Wald calls the t-test. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L577-L589).
- The spike-in notebook passes compare_preprocessing_modes, an argument commented out in the pinned plot_volcano signature. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/nbs/ramus_2016.ipynb#L5640-L5642), [Related source](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L371-L385).
- CLAUDE.md contains instructions addressed to a coding agent, including commands for running tests and installing dependencies. The audit treated them as repository content. [Evidence](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/CLAUDE.md#L1-L35).

# Not run

- Tool installation, execution, test runs, notebooks, and numerical calibration checks were outside the source-only review.
- Exact dependency-generated result columns and runtime behavior of delegated diffxpy, SciPy, statsmodels and Pingouin routines were not independently verified. The review used the pinned wrappers and their documentation.
- The harness version, exact model identifier and accountable human were not supplied in the review context.
