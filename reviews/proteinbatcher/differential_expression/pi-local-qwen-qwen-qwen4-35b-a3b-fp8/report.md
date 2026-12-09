---
title: "proteinbatcher — Differential expression: AI-assisted part review"
author: "qpda automated reviewer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: differential_expression
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "Formula interface is documented, but model assumptions are not documented and the design formula is not returned with the results. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "Coefficients and confidence intervals are stored per feature, but the number of observations per feature (and standard errors) are not. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✓"
      reason: "BH FDR is recomputed after excluding features imputed LDV in both contrast groups; this is documented and tested. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "Contrasts and input values are traceable from the results, but the model that produced them is not recorded anywhere in the output. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "Smoke tests and one noiseless edge-case test exist, but no tests check estimated effects against exact or simulated relationships (no parameter recovery). See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Confidence intervals beyond p-values are reported and documented, but their calibration and the underlying degrees of freedom are neither documented nor tested. See 6."
  features:
    - label: "differential-expression testing"
      status: "found"
      implementation: "test_limma_customized() (exported); workflow entry point run_proteomics_pipeline()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L181"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L62-L93"
    - label: "moderated t-test (limma or equivalent)"
      status: "found"
      implementation: "limma::eBayes empirical-Bayes moderation applied to the fitted contrasts inside test_limma_customized()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L112"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L56-L60"
    - label: "linear or mixed-effects models"
      status: "found"
      implementation: "limma::lmFit linear model; with block_effect = TRUE a correlation-aware blocking model via limma::duplicateCorrelation (block_var, default donor_id)"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L95"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L77-L82"
    - label: "peptide-level models"
      status: "not found"
    - label: "Bayesian models"
      status: "unclear"
      note: "limma::eBayes (empirical-Bayes variance moderation across features) is used for every contrast, but the package documents its statistics as limma linear-model output and never presents a Bayesian model for differential-abundance inference; it cannot be decided whether the row is meant to cover empirical-Bayes moderation."
  new_features:
    - label: "imputation-aware FDR recomputation"
      implementation: "BH adjustment recomputed after excluding features imputed LDV in both groups of the contrast, inside .tl_run_contrasts used by test_limma_customized()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L124"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L33-L36"
    - label: "full-effect contrasts from interaction models"
      implementation: "test_limma_customized() additionally tests (main contrast) + (interaction contrast) via .tl_build_full_contrasts when interaction testing is enabled"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L165-L170"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L409-L412"
  defects:
    - summary: "Documentation says the effect-size column is named 'diff' (log2 fold-change), but the code writes columns named 'log2FC_<contrast>'."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L57-L59 vs https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L128-L133"
    - summary: "README says block_effect uses 'colData(se)$block', but the code uses the block_var column (default 'donor_id')."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L41-L43 vs https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L94"
  not_run:
    - "Nothing of the package was installed or executed; all tests were read, not run, so test outcomes could not be confirmed."
    - "The calibration of limma's own moderated statistics and confidence intervals (DEA-UNC-REPORT) cannot be verified from this repository; limma is an external dependency."
    - "Import (MzTab/DIA-NN readers), imputation, filtering and plotting code outside the differential-expression step were only skimmed where they intersect with testing (imputation_map provenance, effects organisation)."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: differential_expression
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review at 7341e1d8a615b5ce498bbdbc6b1340d7739532ad.

# Method

- Components cloned: ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD` — exit 0
  - `ls`, `grep -n`, `nl -ba`, `sed -n`, `wc -l` on the cloned repository (read-only inspection) — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher performs differential-expression testing by delegating to limma: `test_limma_customized()` fits a user-supplied linear design, tests named contrasts with moderated t-statistics, and stores log2 fold changes, confidence intervals and imputation-aware BH-adjusted p-values in `rowData(se)`; `run_proteomics_pipeline()` wraps this in a full workflow. The signature feature is FDR recomputation after excluding features imputed left-censored in both groups of a contrast, which is well documented and tested. The verdicts are mixed: multiple-testing control is sound, but the model specification and its assumptions are neither documented nor returned with results, per-feature observation counts are missing from the output, the model is not recorded with the results, and the DE models are not tested for effect recovery.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | Formula interface documented, but assumptions undocumented and the model is not returned with the results. See 1. |
| DEA-STD-OUTPUT | ✗ | Coefficients and CIs stored per feature; number of observations per feature missing. See 2. |
| DEA-UNB-MULTIPLE | ✓ | BH FDR recomputed after excluding LDV/LDV-imputed features; documented and tested. See 3. |
| DEA-PRV-INPUT | ✗ | Contrasts and inputs traceable, but the producing model is not recorded in the output. See 4. |
| DEA-STD-TEST | ✗ | Smoke and edge-case tests only; no exact-relationship or parameter-recovery tests. See 5. |
| DEA-UNC-REPORT | ✗ | CIs reported and documented, but calibration and degrees of freedom neither documented nor tested. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [test_limma_customized()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L181), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L62-L93) |
| moderated t-test (limma or equivalent) | found | [limma::eBayes in .tl_run_contrasts()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L112), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L56-L60) |
| linear or mixed-effects models | found | [limma::lmFit / duplicateCorrelation in .tl_fit_limma()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L95), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L77-L82) |
| peptide-level models | not found | |
| Bayesian models | unclear | limma::eBayes empirical-Bayes moderation is used, but no Bayesian model is documented for DA inference; see Features note above. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| imputation-aware FDR recomputation | [.tl_run_contrasts() BH recomputation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L124) |
| full-effect contrasts from interaction models | [.tl_build_full_contrasts()](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L165-L170) |

# Details

## 1. DEA-STD-SPEC: model specification and assumptions

The tool offers a formula interface: `test_limma_customized(design_formula = ~ 0 + condition, ref_condition, paired, block_effect, block_var)` is validated as a formula in `.tl_check_inputs()` and turned into a design matrix with `stats::model.matrix` in `.tl_make_design()` ([test_limma_helpers.R#L4-L28](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L4-L28), [test_limma_helpers.R#L66-L74](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L66-L74)), satisfying RE1.0. The formula interface and its parameters are documented in the man page and vignette ([test_limma_customized.Rd#L35-L58](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L35-L58)).

Two gaps remain. First, no documentation states the model's assumptions (RE1.4): neither the man page, the vignette nor the function docs mention the distributional or identifiability assumptions of the limma model, nor what happens when they are violated. Second, the model specification is not returned with the results (RE4.4): `test_limma_customized()` returns the input SummarizedExperiment with only the statistic columns appended to `rowData` ([Step2_DE_limma.R#L138-L181](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L181)); the only metadata written anywhere in the package is `imputation_map`, `exp_type` and `level` ([Wrapper_Imputation_helpers.R#L120](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L120), [Wrapper_Imputation_helpers.R#L558-L559](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L558-L559)). The design formula, reference level, and paired/block settings are not stored in the returned object.

- [test_limma_customized() signature and body](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L181)
- [man page details section](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L70-L93)
- [metadata writes in the package](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L558-L559)

## 2. DEA-STD-OUTPUT: coefficients, uncertainty, observations per feature

For each contrast, `.tl_run_contrasts()` calls `limma::topTable(..., confint = TRUE)` and stores, per feature, `log2FC` (coefficient), `CI.L`/`CI.R` (confidence interval bounds), `p.val` and `p.adj` in `rowData(se)` under `<stat>_<contrast>` names ([test_limma_helpers.R#L110-L134](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L134)). This satisfies the coefficient and confidence-interval parts of RE4.2/RE4.3, and the stored statistics are documented in the man page details ([test_limma_customized.Rd#L84-L93](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)) and the vignette ([Vignette.Rmd#L273-L280](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L273-L280)).

What is missing: standard errors are not retained (only CI bounds), and the number of observations per feature is recorded nowhere — not in `rowData`, not in `metadata`, not in the returned list of `run_proteomics_pipeline()` ([Step6_Wrapper_Workflow.R#L364-L370](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370)). RE4.5 is therefore not met; since there is no partial verdict, this is a ✗.

- [.tl_run_contrasts() output block](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L126-L134)
- [pipeline return value](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L370)

## 3. DEA-UNB-MULTIPLE: multiple testing and influence of imputed values

Multiple testing is controlled with the Benjamini–Hochberg procedure, and the tool's distinctive contribution is that it is recomputed per contrast after excluding features imputed as left-censored (LDV) in both groups of that contrast: `keep <- !(m1 == "ldv" & m2 == "ldv")`, then `p.adjust(..., method = "BH")` only on kept features, with excluded features set to `NA` ([test_limma_helpers.R#L110-L124](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L124)). The imputation status per group is derived from `metadata(se)$imputation_map` in `.tl_condition_imputation_map()` ([test_limma_helpers.R#L31-L44](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L31-L44)); the map is required input (`.tl_check_inputs` stops without it, [test_limma_helpers.R#L27-L28](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L27-L28)).

The influence of imputed values on the test statistics is documented: the function docs and man page explain that BH-FDR is recomputed after excluding LDV/LDV features "to prevent artificially significant results driven by LDV/LDV imputations" ([Step2_DE_limma.R#L10-L14](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L10-L14), [test_limma_customized.Rd#L70-L75](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L70-L75)), and the README highlights it as a key feature ([README.md#L33-L36](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L33-L36)). It is tested: a hand-built two-protein dataset asserts that an LDV/LDV feature is not spuriously significant ([test-test_limma_customized.R#L158-L215](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L158-L215)). Raw p-values are also retained alongside the adjusted ones. Verdict: ✓.

- [BH recomputation excluding LDV/LDV features](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L124)
- [test asserting LDV/LDV features are not spuriously significant](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L158-L215)

## 4. DEA-PRV-INPUT: linking results to model, contrast and inputs

Partially met. Each result column carries its contrast in the name (`<stat>_<contrast>`, e.g. `log2FC_IL13_vs_NoTreated`), and the pipeline's `effects` list is keyed by the main contrast, so every result block is linked to the contrast that produced it ([test_limma_helpers.R#L126-L133](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L126-L133), [Step6_Wrapper_Workflow.R#L312-L316](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L312-L316)). The input values remain traceable because `test_limma_customized()` returns the same SummarizedExperiment whose assay was fitted, and the pipeline returns `se_raw`, `se_filt`, `se_imp` alongside the effects ([Step6_Wrapper_Workflow.R#L364-L370](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370)).

The model, however, is not linked: the design formula, reference condition and paired/block settings are arguments only and are written to no output field or file (see Detail 1). A result object therefore cannot be traced back to the model that produced it. Since the criterion requires the link to the model as well, this is a ✗.

- [results written back onto the input SE](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L167-L180)
- [pipeline return list](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L370)

## 5. DEA-STD-TEST: tests with exact relationships and parameter recovery

The test suite exercises the DE step but only at the level of "runs and is sane". `test-test_limma_customized.R` runs the function end-to-end on the shipped extdata and checks that new numeric `rowData` columns appear and adjusted p-values lie in [0, 1] ([test-test_limma_customized.R#L1-L117](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L1-L117)); `test-block_var.R` checks that blocking runs and errors cleanly ([test-block_var.R#L48-L171](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L48-L171)); the pipeline test checks structure and that no missing values remain after imputation ([test-run_proteomics_pipeline.R#L1-L100](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-run_proteomics_pipeline.R#L1-L100)). One test uses noiseless, hand-computed data (two proteins, values 10/10/20/20 vs 1/1/1/1), but it asserts only that the LDV/LDV feature is not significant — it does not check any estimated coefficient, standard error or interval ([test-test_limma_customized.R#L158-L215](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L158-L215)).

There are no tests with simulated data from a known model and no parameter-recovery tests (RE7.0, RE7.1, G5.6): no test asserts that a known fold change is recovered within tolerance, and no test compares against a reference limma fit. Verdict: ✗.

- [smoke test on extdata](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L1-L117)
- [noiseless edge-case test (significance only, no coefficient checks)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L158-L215)

## 6. DEA-UNC-REPORT: calibrated, documented uncertainty

What is met: the results report uncertainty beyond p-values — confidence-interval bounds `CI.L`/`CI.R` per feature, obtained from `limma::topTable(..., confint = TRUE)` ([test_limma_helpers.R#L111-L112](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L111-L112)), and the man page documents these columns ([test_limma_customized.Rd#L84-L93](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)). The vignette documents that all linear modelling is delegated to limma ([Vignette.Rmd#L45-L46](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L45-L46)).

What is not met: nothing documents or verifies the calibration of the reported uncertainty. The degrees of freedom behind the moderated t-statistics and the CIs are not reported or discussed; the man page hedges the CIs as "confidence interval bounds (if computed)" without explaining when they are or are not computed; and no test or documentation examines coverage or calibration of the intervals this wrapper emits. Since calibration is neither documented nor tested, the criterion is half met and the verdict is ✗.

- [topTable with confint = TRUE](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L113)
- [man page statistic list ("if computed")](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)

# Defects noticed

- The function documentation and man page state that the per-contrast effect-size column is named `diff` ("diff: log2 fold-change estimate (logFC)"), but the code writes the column as `log2FC_<contrast>`: [Step2_DE_limma.R#L57-L59](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L57-L59) vs [test_limma_helpers.R#L128-L133](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L128-L133). The same `diff` name propagates into the effect-organisation helper's expected column list ([Step3_Organize_Output.R#L90-L100](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step3_Organize_Output.R#L90-L100)); the vignette, by contrast, correctly documents `log2FC`.
- The README says `block_effect = TRUE` "uses `limma::duplicateCorrelation()` with `colData(se)$block`", but the code blocks on the `block_var` column (default `"donor_id"`), not on a column named `block`: [README.md#L41-L43](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L41-L43) vs [test_limma_helpers.R#L79-L94](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L94).

# Not run

- Nothing of the package was installed or executed; all tests were read, not run, so their pass/fail status is unverified.
- The statistical calibration of limma itself (moderated t, confidence intervals, duplicateCorrelation) is an external property that could not be checked from this repository; it is cited only as the documented delegation target.
- Code outside the differential-expression step (DIA-NN/MzTab readers, filtering, imputation internals, volcano/deregulogram plotting) was only skimmed where it intersects with testing (the `imputation_map` provenance and the `effects` organisation).