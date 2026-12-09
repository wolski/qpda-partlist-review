---
title: "msdap — Technical-effect correction: adversary review"
author: "qpda adversary reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "The cited user-guide section documents the model-term approach without assumptions and calls the columns 'random variable', while the code applies them as fixed-effect columns for limma/DEqMS and random effects for msqrob. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "Batch enters only as a model term, and add_contrast() rejects a variable constant within both conditions, matching the cited lines. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "No corrected matrix is produced anywhere in R/, doc/ or the READMEs (no removeBatchEffect/ComBat), so 'not claimed' is right. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "An independent grep of tests/ for batch/random_variable/colname_additional/block/limma_wrapper/duplicateCorrelation returns nothing, so no test exercises the covariate/block feature. See 4."
  feature_checks:
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "setup_contrasts/add_contrast add the column to the design matrix, dea() forwards it as random_variables to msqrob/msqrobsum, and limma_wrapper() implements a block design, all as documented. See 5."
  not_run:
    - "Nothing could not be checked; the tool was never installed or executed, in this review or in the reviewed session, and all verdicts and the feature were re-verified against the source at the pinned commit."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msdap
> Part: technical_effects
> Components, each to be cloned at the given version:
> - msdap: https://github.com/ftwkoopmans/msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (`git rev-parse HEAD` returned the pinned SHA)
- Session read: the reviewed session (pi, DeepSeek-V4-Flash-DSpark) shows the reviewer read the qpda-review skill files, cloned the repository, and then read or grepped: DESCRIPTION, NAMESPACE, `R/stats_differential_abundance.R`, `R/dea.R`, `R/sample_metadata.R` (offsets 540–960 and line ranges 571–805, 888–900), `R/filter_peptides.R` (88–105), `R/normalize_vwmb.R`, `R/plot_variance_explained.R`, `R/report_as_rmarkdown.R`, `inst/rmd/report.Rmd`, `doc/userguide.md` (offset 120), `doc/intro.md`, `doc/custom_limma.md` (whole file and lines 182–232), `doc/custom_norm_dea.md`, `tests/testthat/test_dea_reproducibility.R`, `tests/testthat/test_pipeline-vs-msqrob.R`, `tests/testthat/test_normalization.R`, plus greps for batch/drift/run-order/removeBatchEffect/ComBat/limma_wrapper/test terms and a check that `de_msqrob_customformula` is only defined, never called or exported. It wrote report.md, validated its YAML, and edited one evidence link. No installation, build, or execution of the tool or its tests appears in the session.
- Prompt check: passed — "passed: the session's first user message equals the rendered prompt"

# Headline

All 4 verdicts are confirmed and the single found feature is confirmed; no verdict or feature claim was disputed and there are no false feature claims. Every cited line range shows the claimed code, an independent grep of the tests confirms the absence of any technical-effect test, and the repository contains no instruction-like text aimed at reviewers.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | The cited user-guide section documents `random_variables` with no assumptions and no correction reference; the code applies the columns as fixed-effect design-matrix columns for limma/DEqMS but as random effects for msqrob, without the documentation distinguishing the two. See 1. |
| TEC-UNB-BIOLOGY | ✓ | confirmed | Batch is a model term (intensity values are never corrected), and `add_contrast()` errors when an additional variable has one distinct value within each condition, exactly at the cited lines. See 2. |
| TEC-PRV-RAW | not claimed | confirmed | An independent search of R/, doc/, and the READMEs for removeBatchEffect/ComBat finds nothing, so no corrected matrix exists to preserve raw values alongside. See 3. |
| TEC-STD-TEST | ✗ | confirmed | A grep of tests/ for `random_variable`, `colname_additional`, `additional_variables`, `batch`, `block`, `limma_wrapper`, `duplicateCorrelation` returns no matches; the cited tests are A/B comparisons and reruns without a technical effect. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a model term | confirmed | `setup_contrasts(random_variables=...)` / `add_contrast(colname_additional_variables=...)` store the column in the contrast model matrix, `dea()` forwards it as `random_variables` to msqrob/msqrobsum, and `limma_wrapper(limma_block_variable=...)` fits a limma block design; the user guide, the `add_contrast` example and `doc/custom_limma.md` document it. See 5. |

# Details

## 1. TEC-STD-DOC: assumptions and terminology not documented

I opened `doc/userguide.md` lines 182–195: the "Dealing with batch effects" section tells the user to add "a random variable" via `random_variables = "cohort"` in `setup_contrasts()` "to account for batch effects", states no assumption (e.g. additivity, no confounding), and gives no reference. `R/dea.R` lines 6–22 confirm each DEA method carries a primary reference (limma PMID:25605792, DEqMS PMID:32205417, MSqRob PMID:26566788/32321741) and describes all methods identically as "will take provided covariates into account (if any)". The ambiguity is real: `R/sample_metadata.R:795` builds `model_matrix = model.matrix(~ .)` from all sample columns (so a "random variable" becomes a fixed-effect column, which is how ebayes/deqms/limpa consume it at `R/dea.R:255-267`), while `R/stats_differential_abundance.R:432-434` appends the same variables to the msqrob formula as `(1 | var)` random effects. The documentation never distinguishes fixed covariate from random effect, so the ✗ verdict is supported.

- [userguide: Dealing with batch effects](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L182-L195)
- [dea_algorithms: covariates and PMIDs](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L6-L22)
- [add_contrast: model matrix built from all sample columns](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L795)
- [msqrob/msqrobsum: random variables as (1 | var)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L428-L434)

## 2. TEC-UNB-BIOLOGY: model term and confounding check

At the pinned commit the intensity values are selected per contrast and used as-is (`R/dea.R:211-214`); the technical column only enters via `contr$model_matrix` and `contr$colname_additional_variables`, never as a corrected matrix (`R/dea.R:250-267`), so the degrees of freedom used by the technical term are consumed by the regression fit itself. `R/sample_metadata.R:692-694` errors when an additional variable overlaps the condition variable, and `R/sample_metadata.R:745-751` errors when a variable has exactly one distinct value within each condition ("has no unique values in either condition"), i.e. it is perfectly confounded with condition. Both cited ranges show the claimed code, so the ✓ verdict stands.

- [add_contrast: overlap with condition rejected](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L692-L694)
- [add_contrast: variable constant within both conditions rejected](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L745-L751)
- [dea(): intensities used as-is, batch only as a model term](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L211-L267)

## 3. TEC-PRV-RAW: no corrected matrix to preserve raw values alongside

I searched R/, doc/, and the READMEs for `removeBatchEffect` and `ComBat` and found nothing, and the report's own session shows the same search. `get_column_intensity()` (`R/dea.R:69-81`) lists the intensity variants kept in the peptides table (`intensity`, `intensity_all_group`, `intensity_norm`, per-contrast `intensity_...`), and none of these is a batch-corrected matrix. Since the part's criterion concerns keeping uncorrected values alongside corrected ones, and no corrected matrix is produced, "not claimed" is the correct verdict.

- [get_column_intensity: intensity variants in the peptides table](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L69-L81)

## 4. TEC-STD-TEST: no test with a known technical effect

I independently grepped `tests/` for `random_variable|colname_additional|additional_variables|batch|block|limma_wrapper|duplicateCorrelation`: zero matches. `test_pipeline-vs-msqrob.R` lines 64–72 set up a plain A/B contrast and call `dea()` without additional variables; `test_dea_reproducibility.R` lines 20–28 only reruns the same fit three times and compares identifiers/foldchanges/q-values. No test introduces a technical effect or exercises the block design, so the ✗ verdict is supported.

- [test_pipeline-vs-msqrob.R: A/B contrast without additional variables](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L64-L72)
- [test_dea_reproducibility.R: reproducibility rerun only](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L20-L28)

## 5. Feature "technical effects handled as a model term": implementation and documentation match

Each claimed implementation element exists at the pinned commit: `setup_contrasts(random_variables=...)` (`R/sample_metadata.R:909-932`) forwards the names to `add_contrast(colname_additional_variables=...)`, which validates them (lines 688–701) and stores them in the contrast with a model matrix including them (lines 784–799); `dea()` passes `random_variables = contr$colname_additional_variables` to `de_msqrobsum_msqrob()` for msqrob/msqrobsum (`R/dea.R:262-265`), where they are appended to the formula as `(1 | var)` (`R/stats_differential_abundance.R:428-434`); the exported `limma_wrapper()` (NAMESPACE, `R/stats_differential_abundance.R:544-549`) accepts `limma_block_variable` and fits `limma::duplicateCorrelation()` + `lmFit(block=...)` (lines 622–629). Documentation links all show the feature: the user-guide batch section (182–195), the `add_contrast` example (574–576), and the block-design section of `doc/custom_limma.md` (182–232). The label "technical effects handled as a model term" describes exactly this. The report's Not run note also holds: `de_msqrob_customformula` (defined at `R/stats_differential_abundance.R:485` with `ordered_variables = c("batch","condition")`) appears nowhere else — not in NAMESPACE and not called — so treating it as non-user-facing is correct.

- [setup_contrasts: random_variables parameter](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L909-L932)
- [add_contrast example: batch as regression variable](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L574-L576)
- [dea(): forwarding random_variables to msqrob/msqrobsum](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L262-L265)
- [limma_wrapper: exported block-design fit](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L544-L549)
- [limma_wrapper: duplicateCorrelation / lmFit block fit](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L622-L629)
- [custom_limma.md: paired design and blocking with limma_wrapper](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.md#L182-L232)

# Not run

- Nothing could not be checked; the tool was never installed or executed, in this review or in the reviewed session, and all verdicts and the feature were re-verified against the source at the pinned commit.