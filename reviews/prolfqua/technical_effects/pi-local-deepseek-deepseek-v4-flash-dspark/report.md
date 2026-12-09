---
title: "prolfqua — Technical-effect correction: AI-assisted part review"
author: "Witold E. Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prolfqua
  part: technical_effects
  components:
    - name: prolfqua
      repository: https://github.com/fgcz/prolfqua
      version: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
      commit: 2e5aca0ad442a849670ff4ea53c08882c1c2f038
    - name: prolfquapp
      repository: https://github.com/prolfqua/prolfquapp
      version: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
      commit: ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "The model-term approach is documented with references and assumptions, but the corrected-matrix calibration methods (center_to_reference, subtract_offsets) have no primary reference from published academic literature. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "Batch/technical effects are handled as a model term (blocking factor), satisfying the 'batch is a model term instead' alternative; biological differences are protected. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "transform_lfqdata returns a new LFQData and leaves the input unchanged, and prolfquapp keeps rawData alongside transformedData in the output. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "No test introduces data with a known technical (batch) effect and verifies that the correction recovers the biological effect; the existing tests cover a different property. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "found"
      implementation: "transform_lfqdata(method = 'center_to_reference') (internal standards) and transform_lfqdata(method = 'subtract_offsets') (external calibrants); in prolfquapp via processing_options$internal in R6_ProteinDataPrep$transform_data()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L92-L95"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L61-L98"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "build_model(lfqdata, modelstr) / build_contrast_analysis(lfqdata, modelstr, ...) with a formula such as '~ group_ + batch'; ContrastsLmerNestedFacade (strategy_lmer) for random effects; in prolfquapp R6_DEAnalyse$create_modelstr() auto-includes all factors (including blocking factors)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L36-L44"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Auxiliary_ExDesignSurvey.Rmd#L332-L338"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects:
    - summary: "The prolfqua vignettes never mention batch or technical-effect correction; the only in-repository documentation of blocking factors is the prolfquapp experimental-design survey, so the model-term capability of prolfqua itself is not documented in its own vignettes."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L1-L40"
  not_run:
    - "Nothing of prolfqua or prolfquapp was installed or executed; tests were read, not run. All evidence is source-traced."
    - "The 'Under the hood' article referenced by build_contrast_analysis() is not in the repository (it lives on the package website), so its worked design-matrix examples could not be read at this commit."
    - "Whether a corrected matrix produced by center_to_reference/subtract_offsets consumes degrees of freedom when it later feeds a test is not documented, so this could not be checked from the repository."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prolfqua
> Part: technical_effects
> Components, each to be cloned at the given version:
> - prolfqua: https://github.com/fgcz/prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
> - prolfquapp: https://github.com/prolfqua/prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 2c63b1af1b4dad75cfd023c2ca8f2d67ddba5f95.

# Method

- Components cloned:
  - prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038
  - prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD` → `2e5aca0ad442a849670ff4ea53c08882c1c2f038` (exit 0)
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD` → `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua (with prolfquapp) handles technical effects primarily as **model terms**: the experimental-design survey documents blocking factors (including sample batch) that are auto-included in the model formula, and `build_model`/`build_contrast_analysis` accept arbitrary formulas (including mixed-effects `(1 | ...)` terms). A corrected-matrix path also exists through calibration (`transform_lfqdata` `center_to_reference` and `subtract_offsets`), but it is documented under normalisation/calibration rather than batch correction, and it carries no primary reference. There is no run-order drift correction and no test against data with a known technical effect, so two criteria fail while the model-term design is sound and raw values are retained.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | The model-term approach is documented with references and assumptions, but the corrected-matrix calibration methods have no primary reference. See 1. |
| TEC-UNB-BIOLOGY | ✓ | Batch is handled as a model term (blocking factor), satisfying the criterion; biological differences are protected. See 2. |
| TEC-PRV-RAW | ✓ | Uncorrected values are kept alongside corrected ones, both in `LFQData` and in the `SummarizedExperiment` output. See 3. |
| TEC-STD-TEST | ✗ | No test uses data with a known technical effect and verifies the correction recovers the biological effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [transform_lfqdata(method = "center_to_reference")](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L92-L95) / [subtract_offsets](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L181-L192), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L61-L98) |
| technical effects handled as a model term | found | [build_model / build_contrast_analysis](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L36-L44), [ContrastsLmerNestedFacade](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L59-L79), [prolfquapp create_modelstr](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L200-L209), [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Auxiliary_ExDesignSurvey.Rmd#L332-L338) |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. TEC-STD-DOC: primary reference and assumptions for each method

The part offers two ways to handle technical effects: as a model term and as a corrected matrix.

For the **model-term** approach, the design is documented and referenced. The prolfquapp experimental-design survey explains that a blocking factor (e.g. sample batch) "affects an experimental outcome but is itself of no interest" and that "including blocking-factors can improve the statistical model", citing the NIST/SEMATECH e-Handbook of Statistical Methods. The prolfquapp bibliography holds the primary references for the underlying linear and mixed models (`faraway2004linear`, `BatesBokler2015`, `lmerTest2017`), and the prolfqua package glossary clarifies "Factor", "Mixed models allow specified dependence within features" and the "Linear-model assumptions" (null hypothesis, p-value, FDR, confidence interval). This meets G1.0 and G1.3 for the model-term path.

For the **corrected-matrix** approach, the methods are documented but carry no primary reference. `transform_lfqdata(method = "center_to_reference")` and `subtract_offsets` are described in the "Transforming and calibrating LFQ data" vignette, which states their assumptions in prose ("Select proteins expected to have stable amounts across samples"; "The caller is responsible for establishing that the external measurement tracks a multiplicative effect shared by the features in that sample"). But no published academic reference is given for either calibration method, and the vignette frames them under normalisation/calibration, not batch correction. Because G1.0 asks for at least one primary reference per method and G1.3 for clarified terminology, and the corrected-matrix path lacks a reference, the criterion is only half met.

- [prolfquapp design survey, blocking factors](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Auxiliary_ExDesignSurvey.Rmd#L332-L338)
- [prolfquapp bibliography: Bates and lmerTest](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/bibliography.bib#L284-L345)
- [prolfquapp bibliography: Faraway, Linear Models with R](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/bibliography.bib#L441-L446)
- [prolfqua glossary and model assumptions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L91-L175)
- [transform_lfqdata method documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L1-L40)
- [TransformingLFQData vignette: calibration assumptions, no reference](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L61-L98)

## 2. TEC-UNB-BIOLOGY: protecting biological differences and degrees of freedom

The documented design handles batch/technical effects as a **model term**, not as a corrected matrix feeding a test. In prolfquapp the model formula is built from all relevant factor keys except control columns (`model_factors()`), so a blocking factor such as `Subject_`/`BioReplicate` becomes a term in the formula; the design survey tells users to record a blocking factor (e.g. sample batch) precisely so it is included in the model. In prolfqua, `build_model`/`build_contrast_analysis` accept an arbitrary right-hand-side formula, and `ContrastsLmerNestedFacade` derives random effects `(1 | <child>) + (1 | <sample>)`. When batch is a model term, the degrees of freedom it consumes are accounted for by the model, which satisfies the criterion's "batch is a model term instead" alternative. The blocking factor absorbs the technical variation, so the biological contrast is estimated with that variation controlled.

The corrected-matrix path also protects within-sample biological differences: the vignette states that a per-sample shift "preserves within-sample log2 differences", and a shift common to all samples changes `avg_abundance` but not contrast estimates, standard errors or p-values (tested in `test-centring.R`). The criterion's concern about a corrected matrix consuming degrees of freedom does not arise because the tool's documented answer to batch is the model term.

- [prolfquapp model_factors / create_modelstr](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L199-L209)
- [prolfqua build_model formula](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L1-L45)
- [ContrastsLmerNestedFacade random effects](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsChildToParentFacades.R#L42-L79)
- [TransformingLFQData vignette: per-sample shift preserves within-sample differences](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L96-L98)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected ones

`transform_lfqdata()` and `transform_response()` return a new `LFQData` and leave their input unchanged, so the uncorrected matrix remains available. In prolfquapp, `R6_ProteinDataPrep$transform_data()` keeps `self$lfq_data` (renamed to the `abundance` response) alongside `self$lfq_data_transformed` (`normalized_abundance`), and the DEA engine keeps `lfq_data_raw` for reporting. The `SummarizedExperiment` output exposes both the raw and the transformed matrices as separate assays (`rawData` and `transformedData`), so a consumer of the output has the uncorrected values next to the corrected ones.

- [transform_lfqdata returns a new LFQData, leaves input unchanged](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L20)
- [prolfquapp transform_data keeps raw and transformed](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L126-L148)
- [SummarizedExperiment rawData and transformedData assays](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L312-L324)

## 4. TEC-STD-TEST: correctness and parameter recovery for the correction

No test introduces data with a known technical (batch) effect and verifies that the correction recovers the biological effect. The tests that touch these features verify different things: `test-centring.R` checks the mathematical property that a per-sample shift leaves contrasts unchanged (and a per-group shift moves them by its difference); `test-design-checks.R` checks that a batch term can be fitted and that a batch factor aliased with another is rejected; `test-recovery.R` recovers simulated group differences but with no technical/batch effect present. None of these is a G5.4 correctness or G5.6 parameter-recovery test against data with a known technical effect, so the criterion is not met for the correction itself.

- [test-centring.R: effect of centring/offsets on contrasts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L16-L38)
- [test-design-checks.R: batch as a model term](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-design-checks.R#L11-L46)
- [test-recovery.R: group-difference recovery, no technical effect](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-recovery.R#L1-L70)

# Defects noticed

- The prolfqua vignettes never mention batch or technical-effect correction; the only in-repository documentation of blocking factors is the prolfquapp experimental-design survey, so the model-term capability that prolfqua itself provides (arbitrary `modelstr` including batch terms) is not documented in prolfqua's own vignettes.
  - [TransformingLFQData.Rmd (no batch/technical mention)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L1-L40)

# Not run

- Nothing of prolfqua or prolfquapp was installed or executed; tests were read, not run. All evidence is source-traced.
- The "Under the hood" article referenced by `build_contrast_analysis()` is not in the repository (it lives on the package website), so its worked design-matrix examples could not be read at this commit.
- Whether a corrected matrix produced by `center_to_reference`/`subtract_offsets` consumes degrees of freedom when it later feeds a test is not documented, so this could not be checked from the repository.
