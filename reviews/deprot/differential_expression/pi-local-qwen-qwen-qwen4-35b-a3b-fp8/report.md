---
title: "deprot — Differential expression: AI-assisted part review"
author: "AI-assisted review (pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✓"
      reason: "Designs (group design matrix, GLS with replicate correlation, lmer, censored-model design) and assumptions (normality, censoring, imputation bias) are documented in the man pages and vignette, and the fitted model/design/contrast are stored in the returned object. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✓"
      reason: "Results tables carry the coefficient (log2.Fold), its standard error (lfcSE), df, per-group sd/sem, and per-feature observation counts (explicit n.detected/n.approx for proDA, per-feature non-NA n behind sem elsewhere), all documented in the vignette. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✓"
      reason: "Multiple testing is controlled via a documented padj.method (plus fdrtool empirical null), and the effect of imputation on the test statistics and standard errors is documented in every differential function and in the vignette. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✓"
      reason: "The DEprot.analyses object links each result to its contrast (named list, contrasts slot with group sample IDs), the parameters used (differential.analyses.params, counts.used) and the input counts matrices, and per-contrast model elements (limma.fit / prolfqua.out / proDA.fit). See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "The tests for the four differential functions are smoke tests plus structural consistency assertions (statistic = Fold/lfcSE, n.detected matching the counts); no test uses exact or simulated relationships with parameter recovery. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✓"
      reason: "Every function returns lfcSE and df, the vignette documents a CI recipe and states exactly when the standard errors are under-estimated (imputed counts) and how proDA propagates censoring uncertainty. See 6."
  features:
    - label: differential-expression testing
      status: "found"
      implementation: "run.diff.analyses (per-contrast t-test or Wilcoxon), run.diff.analyses.limma, run.diff.analyses.prolfqua, run.diff.analyses.proDA; results retrieved with get.results"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L266-L338"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1188-L1207"
    - label: moderated t-test (limma or equivalent)
      status: "found"
      implementation: "run.diff.analyses.limma (limma lmFit + contrasts.fit + eBayes; moderated posterior standard error returned as lfcSE); prolfqua moderate.variance = TRUE as a second moderated path"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L296-L300"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.limma.Rd#L64-L77"
    - label: linear or mixed-effects models
      status: "found"
      implementation: "run.diff.analyses.prolfqua with strategy = 'lm', 'rlm' or 'lmer' (mixed effects: log_protein_abundance ~ Group + (1|rep)); limma linear models (optionally GLS with replicate correlation)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L272-L276"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1361-L1373"
    - label: peptide-level models
      status: "not found"
    - label: Bayesian models
      status: "unclear"
      note: "No general Bayesian differential-expression model is offered. The package contains SAINTq(), a Bayesian interaction-scoring method (posterior probabilities via Bayes' theorem, Bayesian FDR), but it is documented under a separate top-level 'SAINT score' section for bait-vs-control interaction scoring, not as a differential-expression method between conditions; whether it belongs to this part could not be decided."
  new_features:
    - label: "dropout-aware (left-censored) differential model"
      implementation: "run.diff.analyses.proDA (proDA censored model with per-sample dropout curves, Wald test on the contrast)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L421-L530"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1448-L1539"
    - label: "empirical-null FDR estimation (fdrtool local FDR)"
      implementation: "padj.method = \"fdrtool\" in run.diff.analyses.limma and run.diff.analyses.proDA (fdrtool::fdrtool on the moderated statistics; q-values replace padj, lfdr added as an extra column)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L341-L343"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1316-L1340"
    - label: "power and sample-size analysis from differential results"
      implementation: "estimate.power (FDR-controlled average power and required replicates, from the fold changes and per-group sds stored in the results table)"
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/estimate.power.R#L77-L78"
      documentation: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L2233-L2242"
  defects:
    - summary: "The overview vignette presents 'logistf' (Firth's bias-reduced logistic regression) as an available prolfqua strategy ('four alternatives', 'a logistic regression', and a strategy-table row), but the code rejects it: the strategy check accepts only 'lm', 'glm', 'rlm', 'lmer', and the roxygen details state that logistf is not among the available strategies."
      evidence: "https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L179-L184"
  not_run:
    - "No code was executed: the numerical correctness of the limma, proDA and prolfqua fits, and the empirical calibration of the reported standard errors and intervals, could not be checked by running the tool or its tests."
    - "The vignette chunks that produce the documented tables and plots were not executed; documentation was read as written (many chunks are eval = FALSE)."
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

qpda-review, from a local plugin (skill directory `skills/qpda-review` of the qpda-partlist-review workspace; no commit known).

# Method

- Components cloned: DEprot at aadef39325590ac0bb627adf658de331054ec857
- Commands run, verbatim, with their exit status:
  - `git init -q src/DEprot && git -C src/DEprot fetch -q --depth 1 https://github.com/sebastian-gregoricchio/DEprot aadef39325590ac0bb627adf658de331054ec857 && git -C src/DEprot checkout -q --detach FETCH_HEAD && git -C src/DEprot rev-parse HEAD` — exit 0, HEAD = aadef39325590ac0bb627adf658de331054ec857
  - read-only inspection with `ls`, `find`, `wc`, `grep -n`, `nl -ba`, `sed -n`, `read` over `R/`, `man/`, `vignettes/`, `tests/`, `NAMESPACE`, `README.md` — all exit 0 (one `wc` exited 1 for a missing file name `man/diff.analyses.Rd`, which does not exist at this commit; no impact)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

DEprot performs differential expression on protein-level LFQ counts through four exported functions — per-contrast t-test/Wilcoxon (`run.diff.analyses`), limma linear models (`run.diff.analyses.limma`), prolfqua linear/robust/mixed-effects models (`run.diff.analyses.prolfqua`) and a dropout-aware censored model (`run.diff.analyses.proDA`) — all returning a common results table (coefficient, `lfcSE`, `df`, per-group dispersion) inside a `DEprot.analyses` object that keeps the contrasts, parameters and input counts alongside the fitted models. The part is heavily documented (man pages plus a very detailed vignette section, including explicit statements about when imputation biases the standard errors) and its outputs are rich in uncertainty information; the verdicts are mostly positive. The one failing criterion is testing: the differential functions are covered by smoke tests and structural consistency assertions, but no test exercises the models with exact or simulated relationships or checks parameter recovery.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✓ | Designs and assumptions are documented and the fitted model/design/contrast are returned with the results. See 1. |
| DEA-STD-OUTPUT | ✓ | Coefficients, standard errors, df and per-feature observation counts are in the documented results table. See 2. |
| DEA-UNB-MULTIPLE | ✓ | Multiple testing is controlled via a documented `padj.method` (plus fdrtool), and the influence of imputed values on the statistics is documented. See 3. |
| DEA-PRV-INPUT | ✓ | Each result is linked to its contrast, parameters and the stored input counts, plus the per-contrast fitted model. See 4. |
| DEA-STD-TEST | ✗ | Tests are smoke tests and structural assertions; no exact-relationship or simulated parameter-recovery tests for the DE models. See 5. |
| DEA-UNC-REPORT | ✓ | `lfcSE` and `df` are returned by all four functions, with a documented CI recipe and explicit calibration caveats. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [run.diff.analyses, run.diff.analyses.limma, run.diff.analyses.prolfqua, run.diff.analyses.proDA](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/NAMESPACE#L69-L72), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1188-L1207) |
| moderated t-test (limma or equivalent) | found | [run.diff.analyses.limma](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L296-L300), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.limma.Rd#L64-L77) |
| linear or mixed-effects models | found | [run.diff.analyses.prolfqua (strategy lm/rlm/lmer)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L272-L276), [documentation](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1361-L1373) |
| peptide-level models | not found | |
| Bayesian models | unclear | SAINTq() is a Bayesian interaction-scoring method (posterior probabilities, Bayesian FDR), but it is documented as a separate "SAINT score" analysis, not as differential expression between conditions. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| dropout-aware (left-censored) differential model | [run.diff.analyses.proDA](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L421-L530) |
| empirical-null FDR estimation (fdrtool local FDR) | [padj.method = "fdrtool"](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L341-L343) |
| power and sample-size analysis from differential results | [estimate.power](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/estimate.power.R#L77-L78) |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions documented and returned

Each of the four exported differential functions documents its model and assumptions in its roxygen `@details` (rendered into the man pages), and the vignette documents them again per method. `run.diff.analyses.limma` fits `lmFit` on a group design matrix `~ 0 + <metadata.column>` and, with `include.rep.model = TRUE`, a generalized least squares fit weighted by the consensus replicate correlation estimated by `duplicateCorrelation` (R/run.diff.analyses.limma.R L277-L300); the man page states that the coefficient is the contrast coefficient, that it coincides with the group-mean difference only for an unweighted least-squares fit, and that imputed counts compress the variance (man/run.diff.analyses.limma.Rd L64-L77). `run.diff.analyses.prolfqua` exposes the model through the `strategy` argument (`lm`, `glm`, `rlm`, `lmer`, the latter a mixed-effects model `log_protein_abundance ~ Group + (1|rep)`; R/run.diff.analyses.prolfqua.R L272-L276). `run.diff.analyses.proDA` documents the censored-model design (`~ 0 + <metadata.column>`, optionally plus a blocking fixed effect for replicates) and fits it with `proDA::proDA` before a Wald test (R/run.diff.analyses.proDA.R L421-L435, L478-L530).

The specifications are returned with the results: every contrast stores its fitted model — `limma.fit` (the `contrasts.fit`/`eBayes` object), `prolfqua.out` (transformed LFQData, scaling factors, fitted model, contrast object, complete contrast table) and `proDA.fit` (fit, design matrix, contrast vector, per-sample dropout curves, complete `test_diff` table) — alongside the `contrasts` slot and `differential.analyses.params` of the returned `DEprot.analyses` object (R/classes.and.methods.R L51-L76). Assumptions are also tested against the data where the tool can: `check.normality` is documented as the normality check for the limma path, and `run.diff.analyses.proDA` checks the censoring assumption through `missingness.diagnostic` before fitting (documented in its `@details`). The RE1.0 formula interface is not user-facing — the design is fixed per function — but the model formulas are explicitly documented per method, which is what the criterion's "documented and returned with the results" asks for.

- [limma design and GLS fit](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L277-L300)
- [limma man page details](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/man/run.diff.analyses.limma.Rd#L64-L77)
- [prolfqua strategy switch (lm/glm/rlm/lmer)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L272-L276)
- [proDA design construction](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L421-L435)
- [DEprot.analyses class slots](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/classes.and.methods.R#L51-L76)

## 2. DEA-STD-OUTPUT: coefficients, standard errors, and observations per feature

The results table built by every differential function carries, per protein: `log2.Fold_<groupA>.vs.<groupB>` (the coefficient: difference of group means for `run.diff.analyses`, the limma contrast coefficient, the prolfqua contrast estimate, the proDA censored-model estimate), `p.value`, `padj`/`FDR`, `statistic`, `df`, `diff.status`, per-group `sd.<group>` and `sem.<group>`, and `lfcSE` (R/run.diff.analyses.R L266-L273, L335-L338, L371-L391). The standard errors are the denominators of the reported statistics: the Welch/paired SE taken from the `t.test` object itself for `run.diff.analyses` (R/run.diff.analyses.R L298), the moderated posterior SE `stdev.unscaled * sqrt(s2.post)` for limma (R/run.diff.analyses.limma.R L419-L435), the prolfqua contrast SE (moderated when `moderate.variance = TRUE`) and the proDA censored-model SE (R/run.diff.analyses.proDA.R L653-L670). The vignette documents the whole column set, states that `statistic = log2(FoldChange)/lfcSE` holds in every case, and gives the CI recipe `log2(Fold) ± qt(1-α/2, df) * lfcSE` (vignette L1596-L1618, L1629-L1646).

Number of observations per feature: `run.diff.analyses.proDA` returns it explicitly — `n.detected.<groupA>`/`n.detected.<groupB>` (samples quantified per group) and `n.approx` (effective sample size of the censored model), plus `n_obs` in the stored `full.results` (R/run.diff.analyses.proDA.R L672-L677; vignette L1620-L1625). For the other three functions the per-feature count is the number of non-NA values behind `sem.<group> = sd/sqrt(n)`, computed per protein on non-NA values (documented in the code comments and in the vignette column table, "where n is the number of non-missing values"), and the counts matrices plus the `contrasts` slot are kept in the same object, from which the group sizes follow. This satisfies RE4.2 (coefficients), RE4.3 (SE/CI) and RE4.5 (nobs) for the documented design.

- [results table of run.diff.analyses (means, fold change)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L266-L273)
- [padj, statistic, df](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L335-L338)
- [sd, sem, lfcSE with per-feature sample sizes](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L371-L391)
- [moderated lfcSE in run.diff.analyses.limma](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L419-L435)
- [proDA lfcSE, n.detected and n.approx](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L653-L677)
- [vignette: columns of the results table](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1596-L1618)

## 3. DEA-UNB-MULTIPLE: multiple testing controlled and documented; imputation influence documented

Multiple testing is controlled in all four functions through a user-selectable method applied to the per-protein p-values: `stats::p.adjust` with `padj.method` (default "BH") for `run.diff.analyses` (R/run.diff.analyses.R L336) and `run.diff.analyses.proDA` (passed to `proDA::test_diff` as `pval_adjust_method`, R/run.diff.analyses.proDA.R L525-L530); `limma::topTable(adjust = ...)` for limma (R/run.diff.analyses.limma.R L303-L308); and prolfqua's own FDR, which cannot be changed from DEprot and is named `FDR` in the results (documented in the vignette L1345-L1349 and stored as `padj.method = "effective FDR"` in `differential.analyses.params`). The methods are documented in every man page (e.g. man/run.diff.analyses.limma.Rd L40). Additionally, `padj.method = "fdrtool"` fits an empirical null with `fdrtool::fdrtool` and adds an `lfdr` column, with a documented BH fallback below 200 features (R/run.diff.analyses.limma.R L341-L343; vignette L1316-L1340).

The influence of imputed values on the test statistics is explicitly documented: the `@details` of all four functions state that "when imputed counts are used, the imputation compresses the variance and sd, sem and lfcSE are consequently under-estimated" (e.g. R/run.diff.analyses.R L28-L29, R/run.diff.analyses.limma.R L36-L37), the vignette repeats it as a caveat ("intervals built from them are narrower than they should be", vignette L1649), and the fdrtool motivation is precisely the imputation-induced miscalibration of the statistic distribution (vignette L1316-L1340). `run.diff.analyses.proDA` goes further and refuses imputed/randomized counts (R/run.diff.analyses.proDA.R, the `stop` for imputed/randomized data), keeping the censoring information that imputation would destroy.

- [p.adjust with the documented padj.method](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L335-L338)
- [imputation bias documented in run.diff.analyses.limma @details](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L36-L37)
- [fdrtool empirical-null block](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L341-L343)
- [vignette: fdrtool rationale and caveats](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1316-L1340)

## 4. DEA-PRV-INPUT: results linked to model, contrast and input values

Each differential call returns a `DEprot.analyses` object that carries the provenance of every result: the `contrasts` slot (per contrast: metadata column, the two variables, the sample IDs of each group, paired flag), `differential.analyses.params` (all thresholds, `padj.method`, `counts.used`, test/strategy and, for proDA, the seed and the missingness stats), and copies of the raw, normalized, randomized and imputed counts matrices with the log-base and pre-processing flags of the input `DEprot` object (R/run.diff.analyses.R L561-L591; R/run.diff.analyses.limma.R L626-L642; R/run.diff.analyses.proDA.R L888-L912; class documented at R/classes.and.methods.R L51-L76). Results are stored in a list named `<column>_<var1>.vs.<var2>`, and `get.results()` attaches the contrast name to the returned table (R/get.results.R L138).

Each contrast additionally stores the model that produced it: `limma.fit` (the fitted `MArrayLM` from `contrasts.fit`/`eBayes`, R/run.diff.analyses.limma.R L594-L603), `prolfqua.out` (transformed data, per-sample scaling factors, fitted model, contrast object, complete contrast table, R/run.diff.analyses.prolfqua.R L672-L682), and `proDA.fit` (fit, design matrix, contrast vector, per-sample dropout curves, number of proteins fitted, complete `test_diff` table, R/run.diff.analyses.proDA.R L856-L865). The vignette documents these elements per method (vignette L1562-L1570, L1520-L1533). A result row can therefore be traced back to its contrast definition, its model and the input counts (identified by `counts.used` and stored in the object).

- [object construction with contrasts, params and all counts matrices](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L561-L591)
- [limma.fit stored per contrast](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.limma.R#L594-L603)
- [proDA.fit with design, contrast and dropout curves](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L856-L865)
- [get.results attaches the contrast name](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/get.results.R#L138)

## 5. DEA-STD-TEST: no exact-relationship or parameter-recovery tests (✗)

The criterion (RE7.0, RE7.1, G5.6) asks for tests with exact or simulated relationships and parameter recovery. What the repository contains for the differential functions is smoke testing plus structural consistency checks. `test-run.diff.analyses.R` and `test-run.diff.analyses.limma.R` assert only that wrong inputs error and that the analyses run without error (`expect_error`, `expect_no_error`; tests/testthat/test-run.diff.analyses.R L1-L42, test-run.diff.analyses.limma.R L1-L40). `test-run.diff.analyses.prolfqua.R` likewise contains error cases and one `expect_no_error` (L1-L29). `test-run.diff.analyses.proDA.R` is more substantial but still not a correctness test against known relationships: it checks the returned class and `differential.analyses.params`, one row per protein with the proDA columns, that `n.detected.<group>` equals the row-wise non-NA counts of the counts table, that `statistic = log2(Fold)/lfcSE` within 1e-6, that a dropout curve exists per sample, that contrasts sharing a metadata column share one fit, and that the contrast vector sums to zero with the right signs (tests/testthat/test-run.diff.analyses.proDA.R L117-L178).

These assertions are valuable (they test internal consistency of the documented identities), but none of them fits the models to data with a known exact relationship or to simulated data with recoverable parameters, so the implementation's statistical correctness against known results (G5.4/G5.6, RE7.0/RE7.1) is not demonstrated. Simulations exist elsewhere in the package (e.g. `test-missingness-diagnostic.R`, `test-timecourse.R`) but not for the differential-expression models. The verdict is ✗ on the testing criterion; the structural tests do not change it, per the skill's rule that verdicts judge the documented design.

- [smoke tests for run.diff.analyses](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.R#L1-L42)
- [smoke tests for run.diff.analyses.limma](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.limma.R#L1-L40)
- [proDA structural tests (identity statistic = Fold/lfcSE, n.detected vs counts)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.proDA.R#L117-L178)
- [prolfqua tests (error cases and one no-error run)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/tests/testthat/test-run.diff.analyses.prolfqua.R#L1-L29)

## 6. DEA-UNC-REPORT: uncertainty beyond p-values, documented (✓)

All four functions return the standard error of the fold change (`lfcSE`) and the degrees of freedom (`df`) next to the p-values, and the documented design is consistent: in every case `lfcSE` is the denominator of the reported `statistic` (R/run.diff.analyses.R L298, L335-L338; R/run.diff.analyses.limma.R L419-L435; R/run.diff.analyses.prolfqua.R L495-L503; R/run.diff.analyses.proDA.R L653-L670). The vignette has a dedicated "Notes on lfcSE" section that explains what each function's `lfcSE` measures, gives a worked recipe for confidence intervals from `lfcSE` and `df` (vignette L1629-L1646), and states the Wilcoxon exception (`lfcSE = NA`).

Calibration is addressed rather than left implicit: the documentation states exactly when the reported uncertainty is not calibrated — imputed counts compress the variance so that `sd`, `sem` and `lfcSE` are under-estimated and intervals are "narrower than they should be" (vignette L1649; `@details` of all four functions) — and offers the calibrated alternatives: the proDA censored model, whose `lfcSE` propagates the uncertainty of the not-detected values so that a protein detected in one of three replicates gets a wide standard error (R/run.diff.analyses.proDA.R L653-L659), and `fdrtool`'s empirical null for the statistic distribution (vignette L1316-L1340). The `check.pvalues` function additionally lets users inspect the p-value distribution. Whether the uncertainty is empirically calibrated cannot be verified without running the code, so this verdict judges the documented design, which reports and documents uncertainty (and its limits) beyond p-values.

- [lfcSE and df in run.diff.analyses (t.test stderr taken from the test object)](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.R#L294-L298)
- [vignette: Notes on lfcSE and the CI recipe](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1629-L1651)
- [imputation caveat ("narrower than they should be")](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/vignettes/articles/DEprot.overview.vignette.Rmd#L1649)
- [proDA lfcSE propagating censoring uncertainty](https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.proDA.R#L653-L670)

# Defects noticed

- The overview vignette presents `logistf` as an available `run.diff.analyses.prolfqua` strategy: the introduction says the strategy can pick "a linear model, a mixed-effects model or a logistic regression" (vignette L1193), the method paragraph says "four alternatives" (vignette L1344), and the strategy table lists `logistf | Firth's bias-reduced logistic regression` (vignette L1369, with L1373 stating that `lmer` and `logistf` need the replicate column). The code rejects `logistf`: the strategy check accepts only `'lm', 'glm', 'rlm', 'lmer'` and errors otherwise (R/run.diff.analyses.prolfqua.R L179-L184), and the roxygen details state that "Firth's bias-reduced logistic regression (`prolfqua::strategy_logistf`) is not among the available strategies" (R/run.diff.analyses.prolfqua.R L40-L44; man/run.diff.analyses.prolfqua.Rd L84). The documentation contradicts the implementation. Evidence: https://github.com/sebastian-gregoricchio/DEprot/blob/aadef39325590ac0bb627adf658de331054ec857/R/run.diff.analyses.prolfqua.R#L179-L184

# Not run

- No code was executed: the numerical correctness of the limma, proDA and prolfqua fits, and the empirical calibration of the reported standard errors, confidence intervals and p-value distributions, could not be checked by running the tool, its tests, or any simulation.
- The vignette code chunks that generate the documented tables and plots were not executed; several are marked `eval = FALSE` and were read as written.
- The behaviour of the external packages the tool delegates to (`limma`, `proDA`, `prolfqua`, `fdrtool`, `stats`) was not audited; only DEprot's own use of them was traced.
- `git` history beyond the single pinned commit was not inspected (shallow clone as instructed); the repository's CI status, test coverage and issue history were not checked.