---
title: "prolfqua — Technical-effect correction: adversary review"
author: "Witold E. Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: prolfqua
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "The calibration vignette cites no published reference for center_to_reference/subtract_offsets, while the model-term path is referenced. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "Blocking factors are documented and auto-included as model terms, the criterion's stated alternative. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "transform_lfqdata returns a new LFQData and prolfquapp exports rawData and transformedData assays side by side. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "No test injects a known technical effect and verifies recovery of the biological effect; the cited tests verify other properties. See 4."
  feature_checks:
    - label: technical effects handled as a corrected matrix
      outcome: "confirmed"
      reason: "center_to_reference and subtract_offsets exist and are documented in the cited vignette and prolfquapp transform_data(). See 5."
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "build_model/build_contrast_analysis accept arbitrary formulas, the nested facade derives random effects, and prolfquapp auto-includes all factor keys. See 6."
  not_run:
    - "Tests were read, not run; nothing of prolfqua or prolfquapp was installed or executed, matching the reviewed report."
    - "The 'Under the hood' article referenced by build_contrast_analysis() lives on the package website and is not in the repository, so it could not be checked at the pinned commit."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: prolfqua
> Part: technical_effects
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned:
  - prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
  - prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Session read: the session shows the reviewer cloned both components at the pinned SHAs, then read or inspected with grep/sed/nl (all read-only; nothing of the tool was installed or executed): the qpda-review skill references, `R/tidyMS_build_model.R`, `R/build_contrast_analysis.R`, `R/ContrastsChildToParentFacades.R`, `R/transform_lfqdata.R`, `R/LFQDataTransformer.R`, `R/prolfqua-package.R`, `R/AnalysisConfiguration.R`, `vignettes/TransformingLFQData.Rmd`, `vignettes/articles/`, `tests/testthat/test-centring.R`, `test-design-checks.R`, `test-recovery.R`, `test-null_split.R`, `test-variance_explained.R`, and in prolfquapp `R/R6_DEAnalyse.R`, `R/R6_ProteinDataPrep.R`, `R/R6_DEAReportGenerator.R`, `R/R6_AnnotationProcessor.R`, `R/R6_AppConfiguration.R`, `vignettes/Auxiliary_ExDesignSurvey.Rmd`, `vignettes/bibliography.bib`, `vignettes/Grp2Analysis_V2_R6.qmd`, README, NEWS, and the prolfquapp tests. Every evidence link cited in the report was opened by the reviewer. Repository text was treated as data; no instructions in it were followed and none directed at reviewers were found.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts of the report are confirmed and both found features are confirmed; no false feature claims were found. The reviewer opened every cited evidence file, ran no tool code, and its ✗ verdicts survive an independent search of the repositories for counter-evidence (calibration references, batch-effect tests, run-order drift correction).

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | No published reference for center_to_reference/subtract_offsets anywhere in the cited vignette, help pages or prolfqua.bib. See 1. |
| TEC-UNB-BIOLOGY | ✓ | confirmed | The blocking-factor model-term path is documented in the design survey and auto-included by prolfquapp; the criterion's "batch is a model term instead" alternative applies. See 2. |
| TEC-PRV-RAW | ✓ | confirmed | transform_lfqdata leaves its input unchanged and the SummarizedExperiment output carries rawData and transformedData assays. See 3. |
| TEC-STD-TEST | ✗ | confirmed | An independent grep of both test suites found no test that injects a known technical effect and verifies recovery of the biological effect. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | center_to_reference and subtract_offsets exist, do per-sample shifts, and are documented in the cited vignette and prolfquapp code. See 5. |
| technical effects handled as a model term | confirmed | build_model/build_contrast_analysis accept arbitrary formulas, the nested lmer facade derives random effects, and prolfquapp builds the formula from all relevant factor keys. See 6. |

# Details

## 1. TEC-STD-DOC: no primary reference for the calibration methods

Checked `vignettes/TransformingLFQData.Rmd` lines 61-98: the two calibration sections state their assumptions in prose ("Select proteins expected to have stable amounts across samples"; "The caller is responsible for establishing that the external measurement tracks a multiplicative effect shared by the features in that sample") and cite nothing. A grep of the whole vignette and of `vignettes/prolfqua.bib` for batch, technical, calibrat, offset, center, reference, DOI and citation keys returns no published reference for these methods, and the help text of `transform_lfqdata()` (lines 1-53) gives none either. The model-term path, by contrast, is referenced: the design survey cites the NIST/SEMATECH e-Handbook for blocking factors (line 338), and `vignettes/bibliography.bib` holds BatesBokler2015 (lines 284-294), lmerTest2017 (line 322) and faraway2004linear (lines 441-446); the prolfqua glossary (lines 91-166) clarifies Factor, mixed-model dependence, null hypothesis, FDR, confidence interval and linear-model assumptions. Since the criterion asks for a primary reference per method and the corrected-matrix method has none, the ✗ verdict stands.

- [TransformingLFQData.Rmd, calibration sections without references](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L61-L98)
- [transform_lfqdata help text](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L1-L53)
- [Auxiliary_ExDesignSurvey.Rmd, blocking factors with NIST reference](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Auxiliary_ExDesignSurvey.Rmd#L332-L338)
- [bibliography.bib, BatesBokler2015](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/bibliography.bib#L284-L294)
- [bibliography.bib, faraway2004linear](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/bibliography.bib#L441-L446)
- [prolfqua-package.R glossary](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L91-L166)

## 2. TEC-UNB-BIOLOGY: batch as a model term

Checked `R6_DEAnalyse.R` lines 199-209: `model_factors()` returns all relevant factor keys except control columns and `create_modelstr()` pastes them into the formula, so a blocking factor such as Subject_ or BioReplicate becomes a model term automatically. The design survey (lines 332-338) instructs the user to record blocking factors (example: sample batch) so they enter the model. In prolfqua, `build_model()` (lines 36-44) accepts an arbitrary right-hand-side formula and `ContrastsLmerNestedFacade` (lines 59-79) derives `(1 | <deepest child>) + (1 | <sample>)` random effects. The criterion's degrees-of-freedom clause applies "where a corrected matrix feeds a test"; the documented answer to batch here is the model term, which is the criterion's explicit alternative. The corrected-matrix path also protects within-sample differences (vignette line 98: "All features in a sample receive the same shift, which preserves within-sample log2 differences"). The ✓ verdict stands.

- [R6_DEAnalyse.R, model_factors and create_modelstr](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L199-L209)
- [tidyMS_build_model.R, build_model](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L36-L44)
- [ContrastsChildToParentFacades.R, nested lmer facade](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L42-L79)
- [TransformingLFQData.Rmd, shift preserves within-sample differences](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L96-L98)

## 3. TEC-PRV-RAW: uncorrected values kept

Checked `transform_lfqdata.R` lines 3-4 and 40 ("The result is a new LFQData ... `lfqdata` is not changed"; "@return a new LFQData"), vignette line 20 (both transform functions "return a new `LFQData` and leave their input unchanged"), `R6_ProteinDataPrep.R` lines 126-148 (`transform_data()` keeps `self$lfq_data` renamed to `abundance` alongside `self$lfq_data_transformed` renamed to `normalized_abundance`), and `R6_DEAReportGenerator.R` lines 312-324 (`make_SummarizedExperiment` builds `assays <- list(rawData = mat.raw, transformedData = wide(dea$lfq_data))`; `lfq_data_raw` is the raw matrix and, per `R6_DEAnalyse.R` lines 52-55, `lfq_data` is the transformed data to model). The ✓ verdict stands.

- [TransformingLFQData.Rmd, line 20](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L20)
- [R6_ProteinDataPrep.R, transform_data](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L126-L148)
- [R6_DEAReportGenerator.R, rawData and transformedData assays](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L312-L324)

## 4. TEC-STD-TEST: no test against a known technical effect

Re-read the three cited tests. `test-centring.R` (lines 13-38) checks the mathematical property that a common or per-group shift moves contrasts by its difference — no known technical effect is injected and no recovery is asserted. `test-design-checks.R` (lines 9-50) checks that an aliased batch factor is rejected as collinear. `test-recovery.R` (lines 29-70) recovers simulated group differences fitted with `"~ group_"` only, with no technical effect in the simulation. My own independent grep of both test suites for batch/technical/offset/recover found the remaining batch mentions (`test-facade-methods.R` lines 417-452 uses `~ group_ * batch` but asserts agreement with `stats::predict` intervals, not recovery; `test-BinomialNested.R`, `test-conditions.R`, `test-setup-messages.R`, `test-null_split.R` use batch factors for formula fitting, PCA colouring, message merging and argument checks). None is a G5.4/G5.6 correctness or parameter-recovery test against data with a known technical effect. The ✗ verdict stands.

- [test-centring.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L16-L38)
- [test-design-checks.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-design-checks.R#L11-L46)
- [test-recovery.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-recovery.R#L29-L70)

## 5. Feature: technical effects handled as a corrected matrix

`transform_lfqdata.R` lines 92-95 dispatch `"center_to_reference"` and `"subtract_offsets"`; `LFQDataTransformer.R` lines 162-171 and 181-192 implement them (per-sample median-of-reference subtraction and per-sample offset subtraction, creating a new response column). The cited vignette section (lines 61-98) documents both, including the prolfquapp YAML route `processing_options$internal`, and `R6_ProteinDataPrep.R` lines 126-148 confirm prolfquapp calls `transform_lfqdata(..., "center_to_reference", ...)` when `internal` is set. The methods do per-sample shifts of the corrected matrix, which matches the label. Confirmed.

- [transform_lfqdata.R, method dispatch](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L92-L95)
- [LFQDataTransformer.R, subtract_sample_offsets](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L181-L192)
- [TransformingLFQData.Rmd, calibration documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L61-L98)
- [R6_ProteinDataPrep.R, processing_options$internal path](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L126-L148)

## 6. Feature: technical effects handled as a model term

`build_model()` (lines 36-44) and `build_contrast_analysis()` accept an arbitrary right-hand-side formula, so `~ group_ + batch` is a model term; `ContrastsLmerNestedFacade` (lines 59-79) derives `(1 | <child>) + (1 | <sample>)` random effects from the data for `strategy_lmer`; in prolfquapp `R6_DEAnalyse.R` lines 199-209 auto-include all relevant factor keys (including blocking factors) in the formula. The cited documentation (design survey lines 332-338) describes blocking factors including sample batch. The label matches what the code does. Confirmed.

- [tidyMS_build_model.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L36-L44)
- [ContrastsChildToParentFacades.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L59-L79)
- [R6_DEAnalyse.R](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L200-L209)
- [Auxiliary_ExDesignSurvey.Rmd](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Auxiliary_ExDesignSurvey.Rmd#L332-L338)

# Not run

- Tests were read, not run; nothing of prolfqua or prolfquapp was installed or executed, matching the reviewed report's own statement.
- The "Under the hood" article referenced by `build_contrast_analysis()` lives on the package website and is not in the repository, so it could not be checked at the pinned commit.
- The report's Defects noticed list was not re-adjudicated (defects are not verdicts); note only that a poster file `src/prolfquapp/inst/poster/SIB.Rmd` line 134 also mentions "blocking factor", so the defect's "only" claim is about vignettes/documentation proper, which holds.