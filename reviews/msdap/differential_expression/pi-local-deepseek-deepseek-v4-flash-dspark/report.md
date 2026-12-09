---
title: "msdap — Differential expression: AI-assisted part review"
author: "AI-assisted (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: "2026-12-09"
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: differential_expression
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "Model specification and assumptions are documented, but the model specification is not returned with the results (result tibble has no formula/design matrix). See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "Results include coefficients (foldchange.log2) and standard errors, but no confidence intervals (computed by topTable confint=TRUE then dropped) and no number of observations per feature. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✗"
      reason: "Multiple testing is controlled and documented (FDR q-values), but the influence of imputed values on test statistics is not documented. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "Each result links to the contrast and names the DEA algorithm, but not to the model specification or the input values that produced it (only a peptide count). See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "DEA tests only cover reproducibility and agreement with reference packages; there are no tests with exact/simulated relationships or parameter recovery. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Standard errors are reported for most methods, but degrees of freedom and confidence intervals are not reported, msempire reports SE = NA, and calibration is not documented. See 6."
  features:
    - label: differential-expression testing
      status: "found"
      implementation: "dea() (and analysis_quickstart() via its dea_algorithm parameter)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L140-L341"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/differential_expression_analysis.md#L82-L116"
    - label: moderated t-test (limma or equivalent)
      status: "found"
      implementation: "de_ebayes() and de_deqms()"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L127-L160"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L7-L14"
    - label: linear or mixed-effects models
      status: "found"
      implementation: "de_msqrobsum_msqrob() (mixed-effects) and limma_wrapper() (linear)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L395-L470"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.md#L127-L140"
    - label: peptide-level models
      status: "found"
      implementation: "de_msempire() and de_msqrobsum_msqrob() with use_peptide_model = TRUE"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L321-L377"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L234-L252"
    - label: Bayesian models
      status: "not found"
  new_features: []
  defects:
    - summary: "test_dea_reproducibility.R calls de_interface_ebayes(), eset_from_peptides_to_proteins() and passes an input_intensities_are_log2 argument, none of which exist in the checked-out R code."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L9-L11"
    - summary: "test_pipeline-vs-msempire.R and test_pipeline-vs-msqrob.R call dea(..., algo_de = ...), but the current dea() signature has dea_algorithm, not algo_de, so these tests do not run against the checked-out version."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L49"
  not_run:
    - "No tool code was installed or executed; tests were read but not run. Whether the DEA tests pass as written against this commit could not be checked (they reference outdated function names/parameters)."
    - "Whether the normalization functions actually impute (and how often) in a given dataset was not exercised; the imputation flow was judged from the source comments and the DEA intensity-column selection only."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: differential_expression
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (`<repository>/skills/qpda-review`).

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a.
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/msdap rev-parse HEAD` (exit 0; output `8af39053b3b0df82601ee63d75eda275b7cedf6a`)
  - Read-only inspection: `ls`, `nl -ba`, `grep`, `find` (all exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP offers a mature differential-expression module that runs several DEA algorithms (limma eBayes, DEqMS, MS-EmpiRe, MSqRob/MSqRobSum, limpa) on user-defined contrasts through the `dea()`/`analysis_quickstart()` entry points, and it does control multiple testing with FDR-adjusted q-values. However, the result table reports only a thin summary (foldchange, p/q-value, effect size, standard error) and does not return the model specification, confidence intervals, or the number of observations per feature; the DEA tests cover reproducibility and agreement with reference packages but not parameter recovery from data with known relationships. Overall the part is claimed and implemented, but the statistical reporting and testing criteria are not fully met.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | Model spec documented but not returned with results. See 1. |
| DEA-STD-OUTPUT | ✗ | Coefficients + SE present, but no CIs and no nobs per feature. See 2. |
| DEA-UNB-MULTIPLE | ✗ | Multiple testing controlled, but imputed-value influence on test statistics not documented. See 3. |
| DEA-PRV-INPUT | ✗ | Result links to contrast and algorithm name, not to model spec or input values. See 4. |
| DEA-STD-TEST | ✗ | Only reproducibility and reference-comparison tests; no parameter recovery. See 5. |
| DEA-UNC-REPORT | ✗ | SE reported for most methods, but no df/CI, msempire SE = NA, calibration not documented. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [dea()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L140-L341), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/differential_expression_analysis.md#L82-L116) |
| moderated t-test (limma or equivalent) | found | [de_ebayes(), de_deqms()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L127-L160), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L7-L14) |
| linear or mixed-effects models | found | [de_msqrobsum_msqrob(), limma_wrapper()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L395-L470), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.md#L127-L140) |
| peptide-level models | found | [de_msempire()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L321-L377), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.md#L234-L252) |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |

# Details

## 1. DEA-STD-SPEC: model specification documented but not returned with the results

The DEA algorithms and their model structure are documented: the `dea_algorithms()` docstring describes each method, including that limma eBayes is applied to a protein-level matrix after peptide-to-protein rollup and that MSqRob/MSqRobSum are mixed-effects models; the custom-limma vignette shows how a model is specified with `stats::model.matrix()` and `limma::makeContrasts()`. The design matrix is built for the standard workflow from a formula inside `add_contrast()`.

However, the result table produced by `dea()` does not carry the model specification: the tibble is assembled from the algorithm output plus `signif`, thresholds, `contrast` and `peptides_used_for_dea`, and there is no formula or design-matrix column. Because the criterion requires the model specification to be *returned with the results*, this is not met. Assumptions about the input (e.g. log2 intensities; MS-EmpiRe expects non-log data) are documented in the code, but the implications of violations are not tested.

- [dea_algorithms() documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L7-L22)
- [model matrix built from formula in add_contrast()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L795-L798)
- [result table assembled with no model specification](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L317-L331)
- [custom limma model specification documented](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.md#L127-L140)

## 2. DEA-STD-OUTPUT: coefficients and SE present, but no confidence intervals and no nobs per feature

For the limma-based methods, the coefficient of interest (`foldchange.log2` = logFC) and a standard error (`standarderror`) are returned; the `dea()` wrapper adds `peptides_used_for_dea`. However, confidence intervals are computed by `limma::topTable(..., confint = TRUE)` and then dropped in the `select()` that keeps only `pvalue, qvalue, foldchange.log2, effectsize, tstatistic, standarddeviation, standarderror`. There is also no number of observations per feature: `peptides_used_for_dea` is the number of peptides per protein, not the number of observations (samples) submitted to the model, and no `nobs`-equivalent is reported.

- [de_ebayes(): confint=TRUE then dropped in select](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L144-L155)
- [de_deqms(): same pattern](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L224-L244)
- [dea() result columns: peptides_used_for_dea, no nobs](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L317-L331)

## 3. DEA-UNB-MULTIPLE: multiple testing controlled, but imputed-value influence not documented

Multiple testing is controlled: q-values are FDR-adjusted (limma `adjust.method="fdr"`, and `p.adjust(..., "fdr")` for DEqMS), and the exported table legend documents that q-values are p-values adjusted for multiple testing. The influence of imputed values on the test statistics, however, is not documented. MS-DAP can impute missing values during normalization (the filter code notes that normalization functions may impute and thereby expand the peptide table), and `dea()` then consumes the filtered/normalized intensity column without flagging which values were imputed. No documentation in `doc/` describes the effect of imputed values on DEA statistics.

- [dea() consumes the filtered/normalized intensity column](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L195-L214)
- [normalization may impute and expand the peptide table](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L808-L822)
- [DEqMS FDR adjustment](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L233)
- [exported legend documents FDR correction](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L39-L48)

## 4. DEA-PRV-INPUT: result links to contrast and algorithm, not to model spec or input values

The `dea()` result carries a `contrast` column and a `dea_algorithm` column, so a row can be traced to a contrast and to which algorithm produced it. It does not, however, link to the model specification (the design matrix/formula) or to the input intensity values that produced the row; the only per-row provenance is `peptides_used_for_dea`, a count. The wide-format export drops the standard-error/effect-size columns and keeps only foldchange, effectsize, p/q-value and signif, and adds peptide counts.

- [dea() result assembly](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L317-L331)
- [dea_results_to_wide(): only counts + foldchange/effectsize/p/q/signif](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L500-L515)

## 5. DEA-STD-TEST: no exact/simulated relationship or parameter-recovery tests

The DEA tests only (a) assert that repeated runs on the same input give identical results, and (b) compare MS-DAP output to the reference implementations (msEmpiRe, msqrobsum) on shared data. There are no tests with noiseless exact relationships between predictor and response, and no parameter-recovery tests that generate data with known coefficient values and check recovery.

- [test_dea_reproducibility.R: repeated-run equality](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L17-L28)
- [test_pipeline-vs-msempire.R: comparison to msEmpiRe reference](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L52-L62)
- [test_pipeline-vs-msqrob.R: comparison to msqrobsum reference](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L114-L118)

## 6. DEA-UNC-REPORT: SE reported for most methods, but no df/CI and msempire SE = NA

The limma-based methods and MSqRob/MSqRobSum return a `standarderror` (and a `standarddeviation`), so the output is not limited to p-values. But degrees of freedom and confidence intervals are not reported, MS-EmpiRe explicitly returns `standarderror = NA` and `tstatistic = NA`, and there is no documentation of how the reported uncertainty is calibrated. Because the criterion requires standard errors, degrees of freedom and confidence intervals to be calibrated and documented, and because only part of that is present, the criterion is not met.

- [de_ebayes(): standarderror computed](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L147-L150)
- [de_msempire(): standarderror = NA, tstatistic = NA](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L366-L372)
- [de_msqrobsum_msqrob(): standarderror = se](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L462-L469)

# Defects noticed

- [test_dea_reproducibility.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L9-L11) calls `de_interface_ebayes()`, `eset_from_peptides_to_proteins()` and passes an `input_intensities_are_log2` argument; none of these functions/parameters exist in the checked-out `R/` code, so this test does not run as written against this commit.
- [test_pipeline-vs-msempire.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L49) and [test_pipeline-vs-msqrob.R](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L76) call `dea(..., algo_de = ...)`, but the current `dea()` signature (`R/dea.R#L140`) uses `dea_algorithm`, not `algo_de`.

# Not run

- No tool code was installed or executed; tests were read, not run. Whether the DEA tests pass as written against this commit could not be checked, because they reference function names/parameters (`de_interface_ebayes`, `eset_from_peptides_to_proteins`, `input_intensities_are_log2`, `algo_de`) that are absent from the checked-out source.
- Whether a given normalization function actually imputes values (and how often) was not exercised; the imputation flow was judged from the source comments in `filter_peptides.R` and the DEA intensity-column selection, not from running the pipeline.
