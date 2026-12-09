---
title: "msdap — Technical-effect correction: AI-assisted part review"
author: "qpda review harness (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msdap
  part: technical_effects
  components:
    - name: msdap
      repository: https://github.com/ftwkoopmans/msdap
      version: 8af39053b3b0df82601ee63d75eda275b7cedf6a
      commit: 8af39053b3b0df82601ee63d75eda275b7cedf6a
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "Primary references are given for every DEA wrapper that carries the covariate, but the assumptions of the covariate adjustment are nowhere documented and the parameter name 'random_variables' does not match its fixed-effect use in the limma-based algorithms. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "Technical variables enter only as model terms in the same regression that estimates the condition coefficient; no corrected matrix is produced. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "not claimed"
      reason: "The tool performs no matrix-level technical-effect correction in this part, so there are no corrected values that uncorrected ones would have to sit alongside. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "Covariate adjustment is documented and offered, but no test exercises random_variables/colname_additional_variables or checks a correction against data with a known technical effect. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: not found
    - label: technical effects handled as a model term
      status: found
      implementation: "setup_contrasts(..., random_variables = ...) and add_contrast(..., colname_additional_variables = ...); consumed by de_msqrobsum_msqrob (random effects), de_ebayes, de_deqms and de_limpa (via the contrast model matrix)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L784-L799 ; https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L255-L267 ; https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L428-L439"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L182-L195 ; https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/add_contrast.Rd#L42-L44"
    - label: run-order drift correction
      status: not found
  new_features:
    - label: "variance decomposition of sample metadata (variance-partitioning diagnostic)"
      implementation: "plot_variance_explained(); analysis_quickstart(..., var_explained_sample_metadata = ...)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L115-L158"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/analysis_quickstart.Rd#L69"
  defects:
    - summary: "doc/userguide.md describes covariates as 'a random variable to the regression model', but for the limma-based algorithms (ebayes, deqms, limpa) the same variables enter as fixed effects through the contrast model matrix built with stats::model.matrix(~ .)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L184-L186 ; https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L795"
    - summary: "man page of de_msqrob_customformula documents its ordered_variables parameter (whose default includes 'batch') as 'TODO'"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_msqrob_customformula.Rd#L25"
  not_run:
    - "Behaviour of external packages called by the wrappers (msqrobsum, limma, DEqMS, limpa, variancePartition) was not verified; only how msdap composes formulas and model matrices and passes them on was read."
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

# Skill

qpda-review, from local plugin (no repository URL or commit given).

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD && git -C src/msdap rev-parse HEAD` (exit 0; HEAD = 8af39053b3b0df82601ee63d75eda275b7cedf6a)
  - `ls` on the repository root, `R/`, `doc/`, `man/`, `tests/testthat` (exit 0)
  - `grep -rin "combat\|batch\|sva\|surrogate\|run.order\|run order" R man doc ...` (exit 0; no ComBat/sva/run-order correction found anywhere)
  - `grep -rin "drift\|loess\|qcnorm\|injection" R doc man ...` (exit 0; only distributional loess normalisation and plot smoothing)
  - `grep -rin "random_variables" R man` (exit 0; entry points and consumption sites)
  - `grep -rin "batch\|random_variables\|additional_variables" tests` (exit 0; no test exercises covariate adjustment)
  - `nl -ba` reads of R/sample_metadata.R, R/dea.R, R/stats_differential_abundance.R, R/plot_variance_explained.R, R/quickstart.R, doc/userguide.md, doc/intro.md, man/add_contrast.Rd, man/setup_contrasts.Rd, man/analysis_quickstart.Rd, tests/testthat/test_pipeline-vs-msqrob.R (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP handles technical effects (batch, gel, order-of-processing metadata) exclusively as model terms: users name sample-metadata columns in `setup_contrasts()`/`add_contrast()`, and those columns enter the per-contrast regression as fixed covariates for the limma-based algorithms or as random effects for MSqRob/MSqRobSum. There is no matrix-level technical-effect correction (no ComBat or equivalent), no run-order drift correction, and no test of the covariate machinery against data with a known technical effect; the design (batch as a model term, primary references for the wrapped algorithms) is sound and transparent in structure, but its documentation of assumptions is incomplete and the terminology ("random variable") is inconsistent with the fixed-effect use in the limma path.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | Primary references are documented for every algorithm that carries the covariate, but the assumptions of the covariate adjustment are not documented and the "random variable" wording contradicts the fixed-effect implementation. See 1. |
| TEC-UNB-BIOLOGY | ✓ | Technical variables are model terms in the same regression that estimates the condition coefficient; no corrected matrix is produced. See 2. |
| TEC-PRV-RAW | not claimed | No matrix-level correction exists in this part, so uncorrected-vs-corrected provenance does not arise. See 3. |
| TEC-STD-TEST | ✗ | No test exercises the covariate parameters or validates against data with a known technical effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | not found | |
| technical effects handled as a model term | found | [`setup_contrasts(random_variables=)`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L909-L936), [`add_contrast(colname_additional_variables=)`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L654), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L182-L195) |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| variance decomposition of sample metadata (variance-partitioning diagnostic) | [`plot_variance_explained()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/plot_variance_explained.R#L34), [`analysis_quickstart(var_explained_sample_metadata=)`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/analysis_quickstart.Rd#L69) |

# Details

## 1. TEC-STD-DOC: references present, assumptions missing

MS-DAP offers technical-effect adjustment only through covariate/model terms in its DEA algorithms. Each wrapper documents a primary reference: `de_ebayes` (limma, PMID:25605792), `de_deqms` (PMID:32205417), `de_msqrobsum_msqrob` (PMID:26566788, PMID:32321741), `de_limpa` (Li et al. 2025), and `dea_algorithms()` states which algorithms "will take provided covariates into account" and which cannot (MS-EmpiRe). So G1.0 (primary reference) is met for the algorithms that carry the term.

The second half of the criterion — assumptions — is not met. No man page or vignette states the assumptions under which the covariate adjustment is valid (e.g. that the batch effect is additive on log2 scale and captured by the named column, distributional assumptions of the underlying regressions, or the consequences of confounding). Moreover, the parameter is named `random_variables` and the user guide calls it "a random variable to the regression model" (doc/userguide.md L184-195), while in the limma-based path (ebayes, deqms, limpa) the same columns enter as fixed effects via `stats::model.matrix(~ .)` (R/sample_metadata.R L795); only the MSqRob path adds them as random intercepts. This terminological inconsistency (G1.3) is unclarified anywhere. With references met but assumptions and terminology not, the criterion is half met: ✗.

- [de_ebayes roxygen with limma reference](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L105-L127)
- [de_deqms roxygen with DEqMS reference](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L164-L178)
- [de_msqrobsum_msqrob roxygen with MSqRob references and random_variables parameter](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L381-L395)
- [dea_algorithms: which methods take covariates](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L6-L27)
- [user guide "Dealing with batch effects"](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L182-L195)

## 2. TEC-UNB-BIOLOGY: batch as a model term, condition estimated jointly

The criterion is met through its second branch: batch is a model term instead of a pre-correction. `add_contrast()` selects the condition column plus the user-named additional variables into the contrast's sample table, validates that each additional variable is not constant across samples of one condition (R/sample_metadata.R L745-751), and builds `model_matrix = stats::model.matrix(~ ., data = samples)` including those columns (L795). This model matrix is passed unchanged to `de_ebayes` and `de_deqms`, which fit `limma::eBayes(limma::lmFit(x, model_matrix))` and report the `condition` coefficient (R/stats_differential_abundance.R L142, L201); `de_limpa` passes it to `limpa::dpcDE` (L284). For MSqRob/MSqRobSum, `de_msqrobsum_msqrob()` appends each random variable as a random intercept `(1 | <var>)` to the formula (L428-434). In every path the technical term and the condition term are estimated in the same model, so no matrix is altered before testing and biological differences are not removed by a preliminary correction.

Two things are worth noting for completeness (they do not change the verdict): MSqRob's formula list keeps a last-resort fallback `expression ~ (1 | condition)` that silently drops the technical term if the full model fails to fit; this fallback is logged (L436-439). And MS-EmpiRe is documented as unable to take covariates (R/dea.R L259-261), which the user guide states explicitly.

- [add_contrast stores the model matrix with additional variables](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L784-L799)
- [additional-variable validation within conditions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L745-L751)
- [DEA dispatch: model matrix / random variables passed to each algorithm](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L255-L267)
- [MSqRob formula composition with random intercepts and fallback](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L428-L439)
- [de_ebayes lmFit on the model matrix](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L141-L142)

## 3. TEC-PRV-RAW: no corrected matrix is produced

Searching the full repository for "combat", "sva", "surrogate", "batch correction" and equivalents returns nothing that modifies an abundance matrix using a technical variable. The normalisation algorithms offered (`util_normalization.R` L36: median, loess, vsn, rlr, msempire, vwmb, mwmb, modebetween variants) are distributional normalisations, not technical-effect corrections, and belong to the normalisation part. Because this part's correction capability in MS-DAP is exclusively the model term (verdict 2), the tool never produces corrected values that uncorrected values would need to sit alongside; the criterion does not arise here.

- [normalisation algorithm list (no batch-correction method)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/util_normalization.R#L36)
- [DEA algorithm list (covariate handling only)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L24-L27)

## 4. TEC-STD-TEST: covariate adjustment is not tested

The tool documents and offers covariate adjustment (user guide §"Dealing with batch effects", worked examples in `man/add_contrast.Rd` L42-L94), so the criterion applies. The test suite (`tests/testthat/`: test_dea_reproducibility.R, test_filtering.R, test_fragpipe_parser.R, test_normalization.R, test_normalization_reproducibility.R, test_pipeline-vs-msempire.R, test_pipeline-vs-msqrob.R) contains no test that passes `random_variables` or `colname_additional_variables`, and no test constructs data with a known technical (batch) effect to check that the covariate term absorbs it. The pipeline-vs-MSqRob and pipeline-vs-MS-EmpiRe comparisons set up plain group contrasts only (test_pipeline-vs-msqrob.R L64). G5.4/G5.6 are therefore not met for this part: ✗.

- [pipeline-vs-MSqRob test uses a plain group contrast](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L62-L78)
- [documented covariate workflow the tests do not cover](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L182-L195)

### Feature notes

**technical effects handled as a model term (found).** Entry points: `setup_contrasts(dataset, contrast_list, random_variables=)` (R/sample_metadata.R L909-936, parameter doc L894) forwards the variable names to `add_contrast(colname_additional_variables=)` for every contrast; `add_contrast` validates them against the sample metadata table (L687-703), enforces type conversion and within-condition variation (L742-751), and folds them into the contrast model matrix (L795). Consumption: `de_msqrobsum_msqrob` adds them as random intercepts (R/stats_differential_abundance.R L428-439); `de_ebayes`, `de_deqms`, `de_limpa` receive the full model matrix (R/dea.R L255-267). Documentation: doc/userguide.md L182-195, man/add_contrast.Rd L24 and L42-94, man/setup_contrasts.Rd L7 and L14, roxygen in R/dea.R L6-23.

**technical effects handled as a corrected matrix (not found).** No ComBat/sva/emBayes-style or any matrix-level batch correction exists in R/, doc/ or man/ at this commit (grep for combat/sva/surrogate/batch-correction returns nothing beyond unrelated matches).

**run-order drift correction (not found).** No drift, QC-normalisation or run-order correction is implemented; the only loess usage is column-wise distributional normalisation (`normalize_loess`, R/util_normalization.R L8, L73-75) and plot smoothing. Run order is only encouraged as sample metadata for inspection (doc/intro.md L340-345) and can be supplied as a covariate through the generic model-term route above.

**New feature: variance decomposition of sample metadata.** `plot_variance_explained()` (exported; R/plot_variance_explained.R L34) rolls peptides to proteins, imputes with missForest and fits `variancePartition::fitExtractVarPartModel` over the user's metadata columns (including batch-like ones), reporting each factor's contribution to abundance variance (L115-158); it is wired into the QC report via `analysis_quickstart(var_explained_sample_metadata=)` (R/quickstart.R L95; man/analysis_quickstart.Rd L69). This is a diagnostic that quantifies technical contributions, not a correction, and no part-list row covers it.

# Defects noticed

- doc/userguide.md L184-186 describes the covariates as "a random variable to the regression model" and lists only MSqRob/eBayes/DEqMS, but in the limma-based path the same variables enter as fixed effects through the model matrix built at R/sample_metadata.R L795, and `de_limpa` also accepts the model matrix (R/dea.R L266-267). Terminology and algorithm coverage in the guide do not match the code. https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L184-L186
- The man page of the (internal, non-exported) `de_msqrob_customformula`, whose `ordered_variables` default is `c("batch", "condition")` (R/stats_differential_abundance.R L485), documents that parameter as "TODO" (man/de_msqrob_customformula.Rd L25). https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/de_msqrob_customformula.Rd#L25

# Not run

- Behaviour of external packages called by the wrappers (msqrobsum, limma, DEqMS, limpa, variancePartition, missForest) was not verified; only how msdap composes formulas/model matrices and passes them on was read.
- Whether `limpa::dpcDE` honours arbitrary covariate columns beyond receiving the model matrix could not be checked (limpa is outside the reviewed repositories).
- The QC-report PDF templates (inst/rmd) were not exhaustively inspected for batch-related output beyond the parameter plumbing in R/quickstart.R.