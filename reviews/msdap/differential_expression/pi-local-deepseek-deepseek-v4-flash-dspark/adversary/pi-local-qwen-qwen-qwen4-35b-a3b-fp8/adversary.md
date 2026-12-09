---
title: "msdap — differential_expression: adversary review"
author: "pi user (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: "2026-12-09"
qpda:
  schema: 1
  kind: adversary
  tool: msdap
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
      reason: "The result tibble assembled in dea() carries contrast and peptide counts but no formula or design matrix. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "Coefficients and standard errors are returned, confint=TRUE output is dropped in select() and no per-feature nobs exists. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "confirmed"
      reason: "FDR adjustment is implemented and its legend documented, but no doc/ file mentions imputed values at all. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "Result rows carry contrast and dea_algorithm only; input intensity values are not linked to results. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "DEA tests are repeated-run equality and reference-package comparisons; no exact/simulated data or parameter recovery. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "SE present for limma/MSqRob methods but msempire returns standarderror = NA, no df/CI, no calibration documentation. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "dea() exists at the cited range and the vignette documents its use. See 7."
    - label: moderated t-test (limma or equivalent)
      outcome: "confirmed"
      reason: "de_ebayes() and de_deqms() exist at the cited lines and wrap limma::eBayes; documented in dea.R roxygen. See 7."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: "de_msqrobsum_msqrob() fits mixed-effects formulas and limma_wrapper() fits linear limma models, both exported. See 7."
    - label: peptide-level models
      outcome: "confirmed"
      reason: "de_msempire() is peptide-level and de_msqrobsum_msqrob(use_peptide_model = TRUE) runs msqrob on peptides; documented in intro.md. See 7."
  not_run:
    - "The tool was not installed or executed, per skill ground rules; whether the DEA tests actually pass or fail against this commit was not verified (the report's defect claims about outdated names/parameters were verified by reading the source only)."
    - "Whether MS-DAP normalization functions actually impute values in practice was not exercised; the absence of imputation documentation in doc/ was verified by grep over the whole doc/ tree."
    - "The report's feature entry 'Bayesian models: not found' is not checked, per the skill (not-found and unclear entries are not checked)."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: msdap
> Part: differential_expression
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
- Session read: the session (pi, 180 lines) shows the reviewer read the qpda-review skill files, cloned the repo with `git init/fetch/checkout`, then read or inspected with `nl`/`grep` only: `R/dea.R`, `R/stats_differential_abundance.R`, `R/sample_metadata.R`, `R/filter_peptides.R`, `R/export_data_tables.R`, `R/quickstart.R`, `NAMESPACE`, `DESCRIPTION`, `doc/differential_expression_analysis.md`, `doc/custom_limma.md`, `doc/intro.md`, `doc/userguide.md`, `README.md`, `tests/testthat/test_dea_reproducibility.R`, `tests/testthat/test_pipeline-vs-msempire.R`, `tests/testthat/test_pipeline-vs-msqrob.R`, `tests/testthat/helper.R`, `tests/prepare_test_datasets.R`, and wrote/edited only `report.md`. Every evidence link cited in the report was opened by the reviewer (verified against the session's tool calls). Nothing of the tool was installed or executed; no repository files were modified; no instruction-like text aimed at reviewers or AI agents was found in the repository.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from input/prompt_check.txt)

# Headline

All six verdicts of the report are confirmed and all four found features are confirmed; no false feature claims. The reviewer opened every cited evidence file, ran only read-only commands, and its two defect claims (tests referencing `de_interface_ebayes()`, `eset_from_peptides_to_proteins()`, `input_intensities_are_log2` and `algo_de =` instead of `dea_algorithm`) also hold at the pinned commit.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | Result tibble has contrast/peptide counts but no formula or design matrix. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | SE present, but CIs computed with confint=TRUE then dropped, and no per-feature nobs. See 2. |
| DEA-UNB-MULTIPLE | ✗ | confirmed | FDR controlled and legend documented; zero mentions of imputation in doc/. See 3. |
| DEA-PRV-INPUT | ✗ | confirmed | Rows link contrast + algorithm only; no model spec or input-value link. See 4. |
| DEA-STD-TEST | ✗ | confirmed | Only reproducibility and reference-comparison tests exist. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | msempire SE = NA, no df/CI, no calibration documentation. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | dea() at R/dea.R#L140-L341, documented in the vignette. See 7. |
| moderated t-test (limma or equivalent) | confirmed | de_ebayes()/de_deqms() wrap limma::eBayes, documented in roxygen. See 7. |
| linear or mixed-effects models | confirmed | de_msqrobsum_msqrob() (mixed-effects) and limma_wrapper() (linear) exist and are exported. See 7. |
| peptide-level models | confirmed | de_msempire() and msqrob mode are peptide-level, documented in intro.md. See 7. |

# Details

## 1. DEA-STD-SPEC: model specification not returned with the result tibble

The report's verdict ✗ rests on the result table. `dea()` assembles `result_stats` at R/dea.R#L317-L331 from the algorithm output plus `peptides_used_for_dea`, `signif`, `signif_threshold_qvalue`, `signif_threshold_log2fc` and `contrast`; there is no formula or design-matrix column, and `dataset$de_proteins` is that tibble (R/dea.R#L339). The model matrix is only kept inside `dataset$contrasts` (built by `add_contrast()` at R/sample_metadata.R#L795). Counterevidence considered: since `dea()` returns the whole dataset, the model matrix is technically reachable via the `contrast` label; but the criterion (and RE4.4, "specification of the model ... via formula()" as a returned property) is about the results, which the report correctly frames. The documentation of the algorithms (R/dea.R#L7-L22) and the custom-limma model-specification vignette (doc/custom_limma.md#L127-L140, `stats::model.matrix()` at L131) are as claimed. Confirmed.

- [Result assembly with no model specification](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L317-L331)
- [Model matrix built in add_contrast()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L795-L798)

## 2. DEA-STD-OUTPUT: no confidence intervals, no per-feature nobs

`de_ebayes()` calls `limma::topTable(..., confint = TRUE)` at R/stats_differential_abundance.R#L144 but the `select()` at L155 keeps only `protein_id, pvalue, qvalue, foldchange.log2, effectsize, tstatistic, standarddeviation, standarderror`, dropping the `confint` columns; `de_deqms()` shows the same pattern (confint=TRUE at L224, select at L244). `standarderror` is computed (L149) so the coefficient/SE half of the criterion holds, but there is no number of observations per feature: `peptides_used_for_dea` (R/dea.R#L319) counts peptides per protein, not samples submitted to the model, and no `nobs`-equivalent (RE4.5) exists anywhere in the result table. Confirmed.

- [confint=TRUE then dropped in select()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L144-L155)
- [Same pattern in de_deqms()](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L224-L244)

## 3. DEA-UNB-MULTIPLE: FDR controlled and documented, imputation influence not documented

Multiple testing is controlled: `adjust.method = "fdr"` in both `topTable()` calls (R/stats_differential_abundance.R#L144, L224) and explicit `p.adjust(..., method = "fdr")` for DEqMS at L233; the export legend documents "qvalue (pvalue adjusted for multiple testing)" at R/export_data_tables.R#L46. On the second half, I grepped the entire `doc/` tree and `README.md` for "imput": the only hit is a README TODO ("implement various imputation approaches"), so no documentation of the influence of imputed values on test statistics exists, while R/filter_peptides.R#L808-L809 states that normalization functions are allowed to impute and can expand the peptide tibble, and `dea()` consumes the selected intensity column without any imputation flag (R/dea.R#L195-L214). Confirmed.

- [Normalization may impute and expand the peptide table](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L808-L822)
- [Exported legend documents FDR correction](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/export_data_tables.R#L39-L48)

## 4. DEA-PRV-INPUT: no link to model specification or input values

Each result row carries `contrast` and `dea_algorithm` (R/dea.R#L317-L331), and `dea_results_to_wide()` (R/dea.R#L500-L515) keeps only `protein_id, dea_algorithm, contrast, foldchange.log2, effectsize, pvalue, qvalue, signif` plus `peptides_used_for_dea` counts. The criterion requires a link to the model, the contrast and the input values: the contrast link exists, but the model specification is not attached to results (see 1) and no input intensity values are recorded per result (the used intensity column is only logged via `append_log`, not stored). Confirmed.

- [dea_results_to_wide() column selection](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L500-L515)

## 5. DEA-STD-TEST: only reproducibility and reference-comparison tests

The active DEA tests are `test_dea_reproducibility.R` (repeated-run equality of protein_id/foldchange/qvalue, R#L17-L28), `test_pipeline-vs-msempire.R` (comparison to `msEmpiRe::de.ana()` results, assertions at L83-L86) and `test_pipeline-vs-msqrob.R` (comparison to the msqrobsum reference, assertions at L114-L118). A grep over all tests for `rnorm|set.seed|simulat|recover|noiseless` finds only seed-fixing for reproducibility, no data generated with known coefficients. `test_fragpipe_parser.R` mentions dea only in commented-out code. So no exact/simulated-relationship or parameter-recovery test exists (RE7.0/RE7.1). Note: the report's evidence link for the msEmpiRe comparison points at L52-L62, which shows the data-conversion step rather than the comparison assertions at L83-L86; the cited file was opened by the reviewer and the claim itself is true, so this is a misaligned anchor, not a false claim. Confirmed.

- [Repeated-run equality test](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L17-L28)
- [msEmpiRe reference comparison assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msempire.R#L83-L86)

## 6. DEA-UNC-REPORT: SE reported for most methods, but msempire SE = NA and no df/CI/calibration

`de_ebayes()` computes `standarderror = sqrt(fit$s2.post) * fit$stdev.unscaled[...]` (R/stats_differential_abundance.R#L149); `de_msqrobsum_msqrob()` returns `standarderror = se` (L469); `de_msempire()` explicitly returns `tstatistic = NA` and `standarderror = NA` (L368, L372), preceded by the code comment "TODO: proper standarderror computation" (L315). No degrees of freedom or confidence intervals appear in any result table (CIs are dropped as shown in 2), and I found no documentation of how the reported uncertainty is calibrated. Confirmed.

- [de_msempire(): standarderror = NA, tstatistic = NA](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L366-L372)
- [de_msqrobsum_msqrob(): standarderror = se](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L462-L469)

## 7. Features: all four "found" entries exist at the pinned commit

- **differential-expression testing**: `dea()` spans R/dea.R#L140-L341 and is exported; `analysis_quickstart()` passes its `dea_algorithm` parameter through to `dea()` (R/quickstart.R#L119, L252); the vignette documents direct `dea()` usage at doc/differential_expression_analysis.md#L82-L116. Confirmed.
- **moderated t-test**: `de_ebayes()` (R/stats_differential_abundance.R#L127-L160) wraps `limma::eBayes()`; `de_deqms()` is the DEqMS variant; both are described in the `dea_algorithms()` roxygen at R/dea.R#L7-L14. Confirmed.
- **linear or mixed-effects models**: `de_msqrobsum_msqrob()` (R/stats_differential_abundance.R#L395-L473) builds mixed-effects formulas `expression ~ (1|condition) + (1|sample_id) + (1|peptide_id)` (L423); `limma_wrapper()` (L544, exported in NAMESPACE#L62) fits linear limma models and is documented in doc/custom_limma.md. The cited evidence range L395-L470 covers the mixed-effects function but not `limma_wrapper()` itself (defined at L544), a minor anchor imprecision; the function exists and does what the label says. Confirmed.
- **peptide-level models**: `de_msempire()` operates on the peptide ExpressionSet (R/stats_differential_abundance.R#L321-L377), and `de_msqrobsum_msqrob(use_peptide_model = TRUE)` runs mode "msqrob" on peptide data (L443-L444, called from R/dea.R#L262-L263); intro.md documents both as peptide-level DEA algorithms at doc/intro.md#L234-L252. Confirmed.

The report's two Defects claims also hold: `de_interface_ebayes`, `eset_from_peptides_to_proteins` and `input_intensities_are_log2` appear in tests/testthat/test_dea_reproducibility.R#L9-L11 but have no definition anywhere in `R/` (grep returns nothing), and tests/testthat/test_pipeline-vs-msempire.R#L49 and test_pipeline-vs-msqrob.R#L76 call `dea(..., algo_de = ...)` while `dea()`'s signature uses `dea_algorithm` (R/dea.R#L140) and `algo_de` occurs in no file under `R/`.

# Not run

- The tool was not installed or executed, per skill ground rules; whether the DEA tests actually pass or fail against this commit was not verified (the report's defect claims about outdated names/parameters were verified by reading the source only).
- Whether MS-DAP normalization functions actually impute values in practice was not exercised; the absence of imputation documentation in doc/ was verified by grep over the whole doc/ tree.
- The report's feature entry "Bayesian models: not found" is not checked, per the skill (not-found and unclear entries are not checked).