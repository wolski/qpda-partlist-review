---
title: "msdap — Technical-effect correction: AI-assisted part review"
author: "qpda part reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "The batch-as-model-term approach is documented and the DEA methods carry primary references, but the assumptions of the correction are not documented and the term 'random variable' is used ambiguously for both a fixed-effect covariate (limma) and a random effect (msqrob). See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "Batch is handled as a model term (not a corrected matrix), so the regression accounts for its degrees of freedom, and a check rejects a regression variable that has no variation within either condition. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "not claimed"
      reason: "msdap never produces a technical-effect-corrected matrix, so there are no corrected values to keep alongside uncorrected ones; the raw intensity columns are used as-is with batch as a model term. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "The model-term technical-effect handling is not tested against data with a known technical effect; no correctness or parameter-recovery test exercises the covariate/block feature. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "not found"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "setup_contrasts(random_variables=...) / add_contrast(colname_additional_variables=...) (adds the technical column to the design matrix); dea() forwards it as random_variables to msqrob/msqrobsum; limma_wrapper(limma_block_variable=...) for custom block designs"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L784-L799, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L263-L267, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L428-L434, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L622-L629"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L182-L195, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L574-L576, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.md#L182-L232"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects:
    - summary: "The documentation uses the term 'random variable' for both a fixed-effect covariate (limma/DEqMS, added as columns of the design matrix via model.matrix(~ .)) and a random effect (msqrob, added as (1 | var)); the documentation does not distinguish these, and the underlying methods are described identically as 'will take provided covariates into account'."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L12-L20, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L795, https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L433"
  not_run:
    - "The package was not installed, built or executed; all evidence is source-traced. Tests were read, not run."
    - "The internal function de_msqrob_customformula() (R/stats_differential_abundance.R:485) builds a formula with ordered_variables=c('batch','condition'), but it is neither exported nor called anywhere in the package, so it was not treated as a user-facing technical-effect entry point."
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

qpda-review, from local plugin (<repository>/skills/qpda-review) at an unknown commit.

# Method

- Components cloned: msdap at 8af39053b3b0df82601ee63d75eda275b7cedf6a (git rev-parse HEAD returned 8af39053b3b0df82601ee63d75eda275b7cedf6a)
- Commands run, verbatim, with their exit status:
  - `git init -q src/msdap && git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a && git -C src/msdap checkout -q --detach FETCH_HEAD && git -C src/msdap rev-parse HEAD` → exit 0
  - `grep -rniE "batch|drift|technical|run.?order|correction" --include="*.R" R` → exit 0 (multiple matches)
  - `grep -rniE "batch|drift|run.?order|technical effect|confound" README.md README.Rmd` → exit 0
  - `grep -rniE "\bdrift\b|run.?order|injection.?order|removeBatchEffect|ComBat" --include="*.R" --include="*.md" --include="*.Rmd" .` → exit 1 (no matches; confirms no drift/run-order/batch-correction terms)
  - `grep -rniE "limma_wrapper|setup_contrasts|add_contrast|random_variables|colname_additional|block|model.matrix" tests/` → exit 0 (no technical-effect test found)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msdap handles batch and other technical effects as a **model term**: a technical column (e.g. "batch", "cohort") is added to the DEA design matrix via `setup_contrasts(random_variables=...)` / `add_contrast(colname_additional_variables=...)`, forwarded as random effects to msqrob/msqrobsum, or modelled as a block in the custom `limma_wrapper()` pathway. It does **not** provide a matrix-level technical-effect correction (no ComBat/`removeBatchEffect`) and no run-order drift correction; batch effects are otherwise only surfaced for QC (PCA, variance-explained). The documentation of the model-term method is brief and does not state its assumptions or clarify its terminology, and the feature is untested against a known technical effect.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | The model-term approach is documented and the DEA methods carry primary references, but the assumptions are not stated and "random variable" is used ambiguously. See 1. |
| TEC-UNB-BIOLOGY | ✓ | Batch is a model term (not a corrected matrix), so its degrees of freedom are accounted for; a check rejects a variable with no within-condition variation. See 2. |
| TEC-PRV-RAW | not claimed | No corrected matrix is produced, so there are no corrected values to keep alongside uncorrected ones. See 3. |
| TEC-STD-TEST | ✗ | The model-term feature is not tested against data with a known technical effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | not found | |
| technical effects handled as a model term | found | [setup_contrasts / add_contrast](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L784-L799), [dea() forwarding to msqrob](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L263-L267), [msqrob random-variable formula](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L428-L434), [limma_wrapper block design](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L622-L629); [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L182-L195) |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |

# Details

## 1. TEC-STD-DOC: documentation, primary reference and assumptions

The only documented entry point for technical effects is the "Dealing with batch effects" section of the user guide, which tells the user to pass a sample-metadata column via `random_variables` to `setup_contrasts()` so the regression model can "account for batch effects". It does not state any assumption of that approach (e.g. additivity of the batch effect, that batch is not confounded with condition), and it gives no reference for the correction itself — only the underlying DEA methods carry references.

Each DEA method is documented with a primary reference (limma PMID:25605792, DEqMS PMID:32205417, MSqRob PMID:26566788/PMID:32321741) and the description says the method "will take provided covariates into account (if any)" (G1.0 largely met). However, G1.3 (clarified, unambiguous statistical terminology) is not met: the documentation calls the supplied columns "random variable(s)", but for limma/DEqMS they enter the design matrix as fixed-effect columns (`model.matrix(~ . , data = samples %>% select(-sample_id))`), while for msqrob they are added as random effects `(1 | var)`. The documentation never distinguishes a fixed covariate from a random effect. Because half of the criterion (reference) is met but the assumptions and terminology are not, the verdict is ✗.

- [userguide: Dealing with batch effects](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.md#L182-L195)
- [dea_algorithms: covariates and PMIDs](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L6-L22)
- [add_contrast: batch as regression variable example](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L574-L576)
- [add_contrast: model_matrix built from condition + additional variables](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L795)
- [msqrobsum/msqrob: random variables as (1 | var) random effects](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L428-L434)

## 2. TEC-UNB-BIOLOGY: protection of biological differences and degrees of freedom

msdap does not correct a matrix for technical effects; it keeps the intensity values untouched and models the technical column in the DEA regression. Because batch is a model term, the degrees of freedom consumed by it are accounted for by the fit rather than being silently spent in a pre-correction step. Biological differences are protected in two ways documented in the code: the technical column is excluded from the condition variable (an overlap is rejected), and a regression variable that is constant within each condition — i.e. perfectly confounded with the condition — is rejected with an error, preventing the model from being unable to separate condition from batch.

- [dea(): msempire cannot take covariates; others forward random_variables](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L259-L267)
- [add_contrast: overlap between condition and additional variables rejected](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L692-L694)
- [add_contrast: reject a regression variable with no variation within either condition](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L745-L751)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected ones

msdap offers no technical-effect correction that produces corrected intensity values, so there is no pair of "uncorrected" and "corrected" matrices to keep side by side. The peptide table retains the raw and normalised intensity columns (`intensity`, `intensity_all_group`, `intensity_norm`, per-contrast columns) and these are fed to the DEA model with the technical variable added as a term; the technical column itself is never applied to the abundance values. This criterion therefore concerns a capability the tool does not offer within this part.

- [dea(): intensity values selected and used as-is (no batch correction applied to them)](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L211-L214)
- [dea(): batch only enters as a model term, not applied to the abundance matrix](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L250-L267)
- [get_column_intensity / intensity variants kept in the peptides table](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L69-L81)
- [VWMB normalization groups samples by biological group, not a technical column](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/filter_peptides.R#L96-L98)

## 4. TEC-STD-TEST: tested against data with a known technical effect

There is no test that exercises the technical-effect model term against data with a known batch/block/technical effect. The DEA tests compare msdap output to the reference MSqRobSum and MS-EmpiRe packages on a simple A/B dataset, and the reproducibility tests rerun the same analysis; neither introduces a technical effect nor asserts that the covariate/block term removes it. `limma_wrapper()` (the block-design entry point) has no test in the suite. No correctness (G5.4) or parameter-recovery (G5.6) test covers this feature, so the criterion is ✗.

- [test_pipeline-vs-msqrob.R: A/B comparison without a technical-effect term](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L64-L72)
- [test_dea_reproducibility.R: reproducibility rerun, no technical effect](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L20-L28)
- [tests: no occurrence of batch/block/technical-effect testing](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L86)

# Defects noticed

- The documentation describes the supplied columns with the term "random variable" / "additional regression variables", but for limma/DEqMS they become fixed-effect columns of the design matrix (`model.matrix(~ .)`), while for msqrob/msqrobsum they are random effects `(1 | var)`. The docs do not distinguish these, and `dea_algorithms()` describes both cases identically as "will take provided covariates into account (if any)". ([dea.R:12-20](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L12-L20), [sample_metadata.R:795](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L795), [stats_differential_abundance.R:433](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L433))

# Not run

- The package was not installed, built or executed; tests were read, not run. All evidence is source-traced.
- The internal function `de_msqrob_customformula()` (R/stats_differential_abundance.R:485) builds a formula with `ordered_variables = c("batch", "condition")`, but it is neither exported nor called anywhere in the package, so it was not treated as a user-facing technical-effect entry point.
