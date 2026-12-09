---
title: "msdap — Technical-effect correction: adversary review"
author: "qpda adversary harness (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msdap
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "Each wrapper documents a primary reference, and the covariate-adjustment assumptions are indeed undocumented while the 'random variable' wording conflicts with the fixed-effect limma path (G1.3). See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "Technical variables enter only as model terms in the same regression that estimates the condition coefficient; no corrected matrix is produced. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "No matrix-level technical-effect correction exists in this part, so the uncorrected-vs-corrected provenance criterion does not arise. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "No test exercises random_variables/colname_additional_variables or validates the covariate against data with a known technical effect. See 4."
  feature_checks:
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "setup_contrasts(random_variables=)/add_contrast(colname_additional_variables=) fold the covariate into the contrast model matrix consumed by ebayes/deqms/limpa and as random intercepts by msqrob/msqrobsum. See 5."
    - label: "variance decomposition of sample metadata (variance-partitioning diagnostic)"
      outcome: "confirmed"
      reason: "plot_variance_explained() imputes with missForest and fits variancePartition over sample metadata, wired into analysis_quickstart; no existing part row covers it and the label is neutral. See 6."
  not_run:
    - "Behaviour of the wrapped external packages (limma, DEqMS, msqrobsum, limpa, variancePartition, missForest) was not executed; only how msdap composes formulas and model matrices was read."
    - "Whether limpa::dpcDE honours arbitrary covariate columns beyond receiving the model matrix was not checked (limpa source is outside the reviewed repositories)."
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

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a` (HEAD confirmed by `git rev-parse HEAD`). The clone was performed with `git init`/`fetch --depth 1`/`checkout --detach`, read-only.
- Session read: the reviewer opened `R/sample_metadata.R`, `R/dea.R`, `R/stats_differential_abundance.R`, `R/plot_variance_explained.R`, `doc/userguide.md`, `doc/intro.md`, `man/analysis_quickstart.Rd` and `tests/testthat/test_pipeline-vs-msqrob.R` with `nl -ba`; it ran greps for combat/batch/sva/surrogate, drift/loess/qcnorm, random_variables, and additional_variables/batch across `R/`, `man/`, `doc/`, `tests/`. No tool code was installed or executed.
- Prompt check: "passed: the session's first user message equals the rendered prompt" (from `input/prompt_check.txt`).
- Discrepancy in the report's Method: it lists `nl -ba` reads of `R/quickstart.R`, `man/add_contrast.Rd`, `man/setup_contrasts.Rd` and `R/util_normalization.R`, but the session shows those files were only reached via `grep` (which surfaced the cited lines) or not opened with line numbers at all. The cited line contents themselves were still seen by the reviewer, so this does not change any verdict or feature outcome.

# Headline

All four verdicts in the report are confirmed against the code at the pinned commit: the covariate/adjustment terminology-and-assumptions documentation gap (TEC-STD-DOC ✗), the model-term-only design with no corrected matrix (TEC-UNB-BIOLOGY ✓, TEC-PRV-RAW not claimed), and the absence of a test of the covariate machinery (TEC-STD-TEST ✗). Both feature checks are confirmed: "technical effects handled as a model term" is genuinely implemented, and the proposed variance-decomposition diagnostic exists, is neutral in label and is not covered by an existing row. No false feature claims and no disputed verdicts were found.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | References documented per wrapper, but assumptions of the covariate adjustment are absent and the "random variable" wording contradicts the fixed-effect limma path. |
| TEC-UNB-BIOLOGY | ✓ | confirmed | Technical variables are model terms in the same regression as the condition; no corrected matrix is produced. |
| TEC-PRV-RAW | not claimed | confirmed | No matrix-level correction exists in this part, so uncorrected-vs-corrected provenance does not arise. |
| TEC-STD-TEST | ✗ | confirmed | No test passes the covariate parameters or validates against data with a known technical effect. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a model term | confirmed | Implemented and documented as claimed. |
| variance decomposition of sample metadata (variance-partitioning diagnostic) | confirmed | Exists at the pinned commit, neutral label, no covering row. |

# Details

## 1. TEC-STD-DOC: references present, assumptions and terminology not

The report's two claims hold. First, each wrapper that carries the covariate documents a primary reference: `de_ebayes` (limma, PMID:25605792), `de_deqms` (PMID:32205417), `de_msqrobsum_msqrob` (PMID:26566788, PMID:32321741) and `de_limpa` (Li M et al. 2025, bioRxiv), and `dea_algorithms()` states which methods take covariates and that MS-EmpiRe cannot. So G1.0 is met for the algorithms that carry the term. Second, no man page or vignette states the assumptions of the covariate adjustment. A search for "assum", "additive", "confound" and "distributional" across `doc/`, `man/` and `R/` finds nothing describing the validity conditions of the batch/covariate term; the only matches are unrelated (label-free assumption, "Assume that column..." example comments, a normal-distribution note in `export_stats_genesummary.R`). The user-guide section "Dealing with batch effects" (doc/userguide.md L184-186) says only "you can easily add a random variable to the regression model to account for batch effects," with no assumptions. The terminology inconsistency is real: the parameter is `random_variables` and the guide calls it "a random variable," but in the limma path the same columns enter as fixed effects through `stats::model.matrix(~ .)` (R/sample_metadata.R L795), while only the MSqRob path adds them as random intercepts. G1.3 is therefore not met. The ✗ (half met) is consistent with the review skill's no-partial rule.

- [de_ebayes roxygen with limma reference](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L105-L127)
- [de_deqms roxygen with DEqMS reference](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L164-L178)
- [de_msqrobsum_msqrob roxygen with MSqRob references](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L381-L395)
- [dea_algorithms: methods and covariate handling](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L6-L27)
- [user guide "Dealing with batch effects" (no assumptions)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L182-L195)
- [model matrix built with model.matrix(~ .)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L795)

## 2. TEC-UNB-BIOLOGY: batch as a model term, condition estimated jointly

The criterion is met through its second branch. `add_contrast()` selects the condition column plus the user-named additional variables into the contrast sample table (R/sample_metadata.R L709), validates each additional variable against within-condition constancy (L745-751), and stores `model_matrix = stats::model.matrix(~ ., data = samples %>% select(-sample_id))` (L795). This matrix is passed to `de_ebayes` (L256), `de_deqms` (L258) and `de_limpa` (L267), each of which fits the regression and reports the `condition` coefficient (`coef = model_matrix_result_prop`; de_ebayes L142/L144, de_deqms L201/L224, de_limpa L284/L288). For MSqRob/MSqRobSum, `de_msqrobsum_msqrob()` appends each random variable as a random intercept `(1 | <var>)` (L428-434) and keeps a last-resort `expression ~ (1 | <condition>)` fallback (L437). No abundance matrix is altered before testing, so biological differences are not removed by a preliminary correction. The report's two completeness notes (MSqRob fallback, MS-EmpiRe cannot take covariates) are also accurate (R/dea.R L259-261).

- [add_contrast stores the model matrix](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L784-L799)
- [additional-variable validation within conditions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L745-L751)
- [DEA dispatch: model matrix / random variables](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L255-L267)
- [MSqRob formula composition and fallback](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L428-L439)
- [de_ebayes lmFit on the model matrix](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L141-L144)

## 3. TEC-PRV-RAW: no corrected matrix is produced

Searching the repository for combat/sva/emBayes/removeBatchEffect/surrogate-variable batch correction returns nothing beyond unrelated matches (`dbIsValid`/`dbExistsTable` in `parse_encyclopedia.R`). The normalisation algorithms returned by `normalization_algorithms()` (R/util_normalization.R L36: median, loess, vsn, rlr, msempire, vwmb, mwmb, modebetween, modebetween_protein, vw, mw, pairscale_mode_protein) are distributional normalisations, not technical-effect corrections. Because the part's correction capability is exclusively the model term (verdict 2), no corrected values are produced and the criterion does not arise. The "not claimed" verdict is appropriate.

- [normalisation algorithm list (no batch-correction method)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L36)
- [DEA algorithm list (covariate handling only)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L24-L27)

## 4. TEC-STD-TEST: covariate adjustment is not tested

The tool documents and offers covariate adjustment (doc/userguide.md L182-195, man/add_contrast.Rd L42-94), so the criterion applies. Across `tests/testthat/` the only `setup_contrasts()` calls use plain group contrasts without `random_variables` (test_pipeline-vs-msqrob.R L64, test_pipeline-vs-msempire.R L47, and the commented example in test_fragpipe_parser.R L29); a grep for `random_variables`/`colname_additional_variables`/`additional_variables` in `tests/` returns nothing, and no test constructs data with a known technical effect to check that the covariate term absorbs it. G5.4/G5.6 are not met for this part. The ✗ is justified.

- [pipeline-vs-MSqRob test uses a plain group contrast](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L62-L78)
- [documented covariate workflow the tests do not cover](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L182-L195)

## 5. Feature: technical effects handled as a model term (found)

Confirmed. `setup_contrasts(dataset, contrast_list, random_variables=)` (exported; R/sample_metadata.R L909) passes the names to `add_contrast(..., colname_additional_variables=)` for every contrast (L932); `add_contrast` (exported; L654) validates them against the sample metadata (L687-703), enforces within-condition variation (L745-751) and folds them into the contrast model matrix (L795). Consumption is as described: `de_msqrobsum_msqrob` adds them as random intercepts (R/stats_differential_abundance.R L428-434), and `de_ebayes`, `de_deqms`, `de_limpa` receive the full model matrix (R/dea.R L255-267). Documentation exists at doc/userguide.md L182-195 and man/add_contrast.Rd L42-44. The feature does what its label says.

- [setup_contrasts forwards random_variables](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L909-L936)
- [add_contrast signature and model matrix](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L654)
- [DEA dispatch of model matrix / random variables](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L255-L267)
- [MSqRob random intercepts](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L428-L439)

## 6. New feature: variance decomposition of sample metadata (variance-partitioning diagnostic)

Confirmed. `plot_variance_explained()` is exported (R/plot_variance_explained.R L33, function at L34), rolls peptides to proteins (`rollup_pep2prot`, L59), imputes missing values with `missForest::missForest` (L122-124) and fits `variancePartition::fitExtractVarPartModel` over the user's sample-metadata columns (L138), returning per-factor variance contributions (L154-160). It is wired into the QC path via `analysis_quickstart(var_explained_sample_metadata=)` (R/quickstart.R L95, L129, L286; man/analysis_quickstart.Rd L69). The label is neutral (names the method, not the function) and no existing row of the `technical_effects` part (corrected matrix, model term, run-order drift) covers it, so it is not a duplicate.

- [plot_variance_explained variance partitioning](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L115-L158)
- [analysis_quickstart wiring](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/analysis_quickstart.Rd#L69)

# Not run

- Behaviour of the wrapped external packages (limma, DEqMS, msqrobsum, limpa, variancePartition, missForest) was not executed; only how msdap composes formulas and model matrices was read.
- Whether `limpa::dpcDE` honours arbitrary covariate columns beyond receiving the model matrix was not checked (limpa source is outside the reviewed repositories).
