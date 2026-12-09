---
title: "DEprot — Differential expression: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: deprot
  part: differential_expression
  components:
    - name: DEprot
      repository: https://github.com/sebastian-gregoricchio/DEprot
      version: aadef39325590ac0bb627adf658de331054ec857
      commit: aadef39325590ac0bb627adf658de331054ec857
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✓"
      reason: "Model specification and assumptions are documented in the docstrings and the overview vignette and returned with the results (differential.analyses.params, limma.fit, prolfqua.out, proDA.fit). See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✓"
      reason: "Results include coefficients (log2.Fold), standard errors (lfcSE) and degrees of freedom; the number of observations per feature is reported directly by proDA (n.detected, n.approx) and recoverable for the other functions from sem = sd/sqrt(n). See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✓"
      reason: "Multiple testing is controlled via padj.method/padj (and fdrtool) and the influence of imputed values on the test statistics is documented in the docstrings and the vignette caveat. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✓"
      reason: "Each result is stored with the contrast, the model object and the parameters, inside a DEprot.analyses object that also carries the input counts and metadata. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "The tests are smoke and structural/self-consistency checks only; there are no parameter-recovery or exact/noiseless-relationship tests (RE7.0, RE7.1, G5.6). See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✓"
      reason: "Standard errors (lfcSE), degrees of freedom and the computation of confidence intervals are documented, and the under-estimation of uncertainty on imputed counts is stated. See 6."
  features:
    - label: differential-expression testing
      status: "found"
      implementation: "run.diff.analyses (t-test/Wilcoxon), run.diff.analyses.limma, run.diff.analyses.prolfqua, run.diff.analyses.proDA"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L282-L338"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1189-L1203"
    - label: moderated t-test (limma or equivalent)
      status: "found"
      implementation: "run.diff.analyses.limma"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L277-L300"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1632-L1634"
    - label: linear or mixed-effects models
      status: "found"
      implementation: "run.diff.analyses.prolfqua (strategy = 'lm', 'rlm', 'lmer')"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L271-L276"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1193-L1193"
    - label: peptide-level models
      status: "not found"
    - label: Bayesian models
      status: "found"
      implementation: "run.diff.analyses.proDA (proDA dropout-aware censored model with empirical-Bayes moderation)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L478-L487"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L43"
  new_features: []
  defects: []
  not_run:
    - "Nothing was executed: the tool and its dependencies were not installed, and no tests, examples or vignettes were run. All evidence is source-traced (read, not run)."
    - "The overview and time-course vignettes are built only on the package website; the repository contains the .Rmd sources (vignettes/articles) which were read, but their rendered HTML in docs/ was only used to cross-check that the documentation is in the repository."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: deprot
> Part: differential_expression
> Components, each to be cloned at the given version:
> - DEprot: https://github.com/sebastian-gregoricchio/DEprot at aadef39325590ac0bb627adf658de331054ec857
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review at 17f899caadb54377cae8f87b8789cb8f7b2c3962.

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857 (git rev-parse HEAD confirms aadef39325590ac0bb627adf658de331054ec857).
- Commands run, verbatim, with their exit status:
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD && git -C src/DEprot rev-parse HEAD` → exit 0, printed `aadef39325590ac0bb627adf658de331054ec857`.
  - `ls`, `find`, `wc -l`, `grep`/`rg` (read-only), and `nl -ba` (line-numbered reads) on the cloned repository and on the skill's `references/`.
  - `git -C src/DEprot status --short` → no output (no modifications).
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot's differential-expression part is implemented by four user-facing functions (`run.diff.analyses`, `run.diff.analyses.limma`, `run.diff.analyses.prolfqua`, `run.diff.analyses.proDA`), which share a common results table (coefficient, p-value, adjusted p-value, statistic, df, per-group sd/sem and `lfcSE`). The design and the assumptions are documented in detail and returned with the results, and the multiple-testing correction plus the effect of imputation on the test statistics are both documented. The main gap is testing: the test suite only exercises the functions for absence of errors and for structural self-consistency, with no parameter-recovery or exact/noiseless-relationship tests, so the statistical testing criterion fails. The part is offered, so none of the criteria is "not claimed".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✓ | Model specification and assumptions documented and returned with the results. See 1. |
| DEA-STD-OUTPUT | ✓ | Coefficients, standard errors, degrees of freedom and per-feature observation counts are present. See 2. |
| DEA-UNB-MULTIPLE | ✓ | Multiple testing controlled and documented; influence of imputation on statistics documented. See 3. |
| DEA-PRV-INPUT | ✓ | Results linked to model, contrast and input values. See 4. |
| DEA-STD-TEST | ✗ | No parameter-recovery or exact/simulated-relationship tests. See 5. |
| DEA-UNC-REPORT | ✓ | Standard errors, degrees of freedom and CI construction documented; imputation caveat stated. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [run.diff.analyses](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L63-L63), [run.diff.analyses.limma](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L83-L83), [run.diff.analyses.prolfqua](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L85-L85), [run.diff.analyses.proDA](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L129-L129), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1189-L1203) |
| moderated t-test (limma or equivalent) | found | [run.diff.analyses.limma](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L277-L300), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1632-L1634) |
| linear or mixed-effects models | found | [run.diff.analyses.prolfqua](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L271-L276), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1193-L1193) |
| peptide-level models | not found | |
| Bayesian models | found | [run.diff.analyses.proDA](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L478-L487), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L43) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

For "peptide-level models" I searched the documentation and the code and found no peptide-level differential model: the differential functions operate on a single feature matrix (the counts table, protein-level by design) and the overview vignette states that peptide-to-protein aggregation is not covered by `DEprot` (it suggests `export.external()` to `QFeatures`/`msqrob2` for that step).

- [Vignette: peptide-to-protein aggregation not covered by DEprot](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2948-L2948)

# Details

## 1. DEA-STD-SPEC: model specification and assumptions documented and returned

The overview vignette states that differential-expression testing is performed by four methods and describes the model of each one: individual t-/Wilcox tests, a linear model via `limma`, a linear/mixed/logistic model via `prolfqua` depending on the `strategy`, and a censored model via `proDA` in which missing values are read as observations below the detection limit. It also documents the design used by each method (`~ 0 + <metadata.column>` for limma and proDA, `log_protein_abundance ~ Group + (1|rep)` for the prolfqua lmer strategy) and how the replicate enters each model.

The assumptions are documented in the function docstrings: the distributional assumption of the t-test and the rank-based nature of the Wilcoxon test; the linear-model and moderated-variance assumptions of limma; the robust scaling (median/MAD) applied by prolfqua before the fit; and the left-censoring assumption of proDA, which is checked by `missingness.diagnostic` before the fit.

The model specification is returned with the results: the `DEprot.analyses` object carries `differential.analyses.params` (e.g. `stat.test`, `strategy`/`model.function`, `rep.model`, `counts.used`), and each contrast's list element also stores the fitted model (`limma.fit`, `prolfqua.out$model`, `proDA.fit$design`/`$contrast`). This satisfies RE1.0 (design choices are documented even where no user-supplied formula is exposed), RE1.4 (input assumptions documented) and RE4.4 (specification returned).

- [Vignette: four methods and their models](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1189-L1203)
- [Vignette: proDA model (dropout-aware censoring)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1448-L1451)
- [limma docstring: design and moderated SE](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L24-L37)
- [prolfqua docstring: strategy and robust scaling](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L11-L13)
- [prolfqua docstring: robust-scaling description](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L29-L38)
- [proDA docstring: censoring assumption](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L34-L43)
- [DEprot.analyses class: slots that return model, contrast, params](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L52-L76)
- [limma params stored with the object](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L634-L642)

## 2. DEA-STD-OUTPUT: coefficients, standard errors and observation counts in the results

All four functions build a results table that includes the contrast coefficient (`log2.Fold_<groupA>.vs.<groupB>`), the p-value, the adjusted p-value, the test statistic, the degrees of freedom, the per-group standard deviation and standard error of the mean, and `lfcSE` (the standard error of the log2 fold change). For `limma` the coefficient and the moderated standard error come from `topTable` and `stdev.unscaled * sqrt(s2.post)`; for `proDA` they come from `proDA::test_diff`; for `run.diff.analyses` the coefficient is the difference of the group means and `lfcSE` is the standard error of the t-test (NA for the Wilcoxon test); for `prolfqua` they come from the contrast table.

The number of observations per feature is reported directly by `proDA` through the extra `n.detected.<groupA>`, `n.detected.<groupB>` and `n.approx` columns; for the other three functions the per-feature sample size is recoverable from `sem.<group>` = `sd.<group>/sqrt(n)` and from `df`. Coefficients and standard errors (the primary outputs of RE4.2 and RE4.3) are present in all cases; confidence intervals are not a column but their construction from `lfcSE` and `df` is documented (see 6).

- [run.diff.analyses: t-test coefficients, SE, df, padj](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L282-L338)
- [limma: coefficient, p, padj, statistic, df](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L316-L326)
- [limma: moderated lfcSE from s2.post](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L419-L435)
- [proDA: coefficient, p, padj, statistic, df from test_diff](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L551-L561)
- [proDA: lfcSE and n.detected/n.approx columns](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L660-L677)
- [Vignette: common results-table columns](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1597-L1612)
- [Vignette: additional columns, including n.detected and n.approx](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1620-L1625)

## 3. DEA-UNB-MULTIPLE: multiple testing and the influence of imputed values

Multiple testing is controlled through the `padj.method` argument, whose default is Benjamini-Hochberg (`BH`) and which also accepts the other `stats::p.adjust` methods, `none` and (for limma and proDA) `fdrtool`. The adjusted value is reported as `padj` (or `FDR` in the prolfqua output, computed by prolfqua itself). The `fdrtool` path is documented as an empirical-null FDR estimation.

The influence of imputed values on the test statistics is explicitly documented: the docstrings of `run.diff.analyses`, `run.diff.analyses.limma` and `run.diff.analyses.prolfqua` all state that on imputed counts the imputation compresses the variance, so that `sd`, `sem` and `lfcSE` are under-estimated, and the vignette repeats this caveat. `run.diff.analyses.proDA` exists precisely to avoid imputation and keeps the missing-value uncertainty inside the model.

- [run.diff.analyses: padj via p.adjust](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L335-L338)
- [limma: padj.method and fdrtool fallback](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L303-L308)
- [limma: fdrtool FDR estimation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L343-L368)
- [limma docstring: imputation compresses variance](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L31-L36)
- [Vignette: caveat on imputed-count uncertainty](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1649-L1649)

## 4. DEA-PRV-INPUT: each result links to model, contrast and input values

The output of the differential functions is a `DEprot.analyses` object. It carries the `contrasts` slot (the metadata column, the two groups, the sample column IDs and whether the test was paired), the `differential.analyses.params` slot (thresholds, `padj.method`, `counts.used`, `stat.test`, and the strategy/model), and the `analyses.result.list` in which each contrast's element holds both the `results` table and the corresponding model object (`limma.fit`, `prolfqua.out`, `proDA.fit`). Because `DEprot.analyses` extends `DEprot`, it also inherits the input count matrices (`raw.counts`, `norm.counts`, `random.counts`, `imputed.counts`), the metadata and the imputation/normalization method slots, so the input values that produced each result are present in the same object.

- [DEprot.analyses class definition](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L52-L76)
- [DEprot class slots: input matrices and metadata](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L4-L45)
- [proDA: model, design, contrast, full results stored per contrast](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L890-L912)
- [Vignette: DEprot.analyses slots (contrasts, params, analyses.result.list)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1556-L1570)

## 5. DEA-STD-TEST: no parameter-recovery or exact-relationship tests

The tests that exercise the differential functions do not test parameter recovery or exact/noiseless relationships (RE7.0, RE7.1, G5.6). `test-run.diff.analyses.R` and `test-run.diff.analyses.limma.R` only assert that the functions error on an object of the wrong class or without the required counts, and that they run without error on the example data. `test-run.diff.analyses.prolfqua.R` contains only error and no-error checks. `test-run.diff.analyses.proDA.R` checks the class of the returned object, that the results table keeps one row per protein and contains the expected columns, that `n.detected` matches the counts, that `statistic = log2(FoldChange)/lfcSE` (a self-consistency identity), that a dropout curve is estimated per sample, and that contrasts on the same column share a fit; none of these is a parameter-recovery test against data with known effects. No simulated data with known group differences is generated in the differential test files, so the criterion is not met.

- [test-run.diff.analyses.limma.R: only error/no-error checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.limma.R#L1-L38)
- [test-run.diff.analyses.prolfqua.R: only error/no-error checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.prolfqua.R#L1-L29)
- [test-run.diff.analyses.proDA.R: structural/self-consistency checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.proDA.R#L114-L178)
- [test-run.diff.analyses.R: only error/no-error checks](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.R#L1-L42)

## 6. DEA-UNC-REPORT: uncertainty reported and documented beyond p-values

The results table reports, per protein, the test statistic, the degrees of freedom and `lfcSE` (the standard error of the log2 fold change). The vignette's "Notes on `lfcSE`" section explains what `lfcSE` measures for each of the four functions and shows how to build confidence intervals as `log2(FoldChange) +/- qt(1-alpha/2, df) * lfcSE`. The uncertainty is therefore reported and documented rather than reduced to p-values. The proDA function additionally propagates the uncertainty of the censored (below-detection-limit) values into `lfcSE`, and the vignette states the caveat that on imputed counts `sd`, `sem` and `lfcSE` are biased downwards, so intervals built from them are narrower than they should be.

- [Vignette: Notes on lfcSE](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1629-L1634)
- [Vignette: CI construction from lfcSE and df](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1636-L1647)
- [Vignette: imputation uncertainty caveat](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1649-L1649)
- [run.diff.analyses docstring: lfcSE, df and CI](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L22-L30)
- [proDA: censored uncertainty propagated into lfcSE](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L660-L660)

# Defects noticed

none

# Not run

- Nothing was executed: the tool and its dependencies were not installed, and no tests, examples or vignettes were run. All evidence is source-traced (read, not run).
- The overview and time-course vignettes are built only on the package website; the repository contains the .Rmd sources under `vignettes/articles/`, which were read, but their rendered HTML in `docs/` was only used to cross-check that the documentation is in the repository.
