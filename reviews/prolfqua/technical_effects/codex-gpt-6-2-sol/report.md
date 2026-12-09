---
title: "prolfqua — Technical-effect correction: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unreported / GPT-6)"
date: 2026-12-08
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
  harness: "Codex (version unreported)"
  model: "GPT-6 (variant unreported)"
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "Calibration assumptions and blocking are explained, but the methods lack primary references specific to their use for technical effects. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "Joint batch modelling accounts for the batch term, but matrix calibration can shift biological contrasts and does not propagate uncertainty from estimated offsets. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "Both calibration paths retain uncorrected intensities alongside the corrected response. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "Calibration has fixed expected-value tests, but the batch-model tests do not verify recovery of a biological effect after a known batch perturbation. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "found"
      implementation: "transform_lfqdata(method = \"center_to_reference\" or \"subtract_offsets\"); LFQDataTransformer$center_to_reference(); LFQDataTransformer$subtract_sample_offsets(); prolfquapp DEA YAML processing_options$internal"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L72-L96"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L63-L98"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "build_contrast_analysis(modelstr); build_model(modelstr); DEAnalyse$build_facade(modelstr)"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacades.R#L436-L452"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Auxiliary_ExDesignSurvey.Rmd#L332-L338"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects:
    - summary: "prolfqua contains instructions addressed to coding agents in AGENTS.md."
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L11"
    - summary: "prolfquapp contains instructions addressed to coding agents in AGENTS.md."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L1-L11"
  not_run:
    - "Installation, execution, rendering, and test runs were outside the source-only review. Runtime behaviour and test pass status were not checked."
    - "The harness version, exact model variant and a human accountable author were not supplied. The report identifies the reviewing agent as Codex."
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

qpda-review, from local plugin.

# Method

- Components cloned: prolfqua at `2e5aca0ad442a849670ff4ea53c08882c1c2f038`, prolfquapp at `ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6`.
- Commands run, verbatim, with their exit status

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/prolfqua` (exit 0)
  - `git init -q src/prolfquapp` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -A 48 'id: technical_effects' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038` (exit 0)
  - `git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` (exit 0)
  - `rg -n -A 12 'G1\.0|G1\.3|G5\.4|G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/prolfqua checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/prolfquapp checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/prolfqua rev-parse HEAD` (exit 0)
  - `git -C src/prolfquapp rev-parse HEAD` (exit 0)
  - `ls src/prolfqua src/prolfquapp` (exit 0)
  - `rg -in -g '*.R' -g '*.Rmd' -g '*.Rd' -g '*.md' -g '*.py' 'batch|run.order|drift|combat|removeBatchEffect' src/prolfqua src/prolfquapp` (exit 0)
  - `rg -in 'covariat|blocking|random effect|fixed effect|model.formula|model_formula|sva::|loess|lowess|injection.order|plate.effect' src/prolfquapp/R src/prolfquapp/man src/prolfquapp/vignettes src/prolfqua/R src/prolfqua/vignettes` (exit 0)
  - `rg --files src/prolfqua/tests src/prolfquapp/tests` (exit 0)
  - `nl -ba src/prolfqua/tests/testthat/test-design-checks.R` (exit 0)
  - `rg -n 'model.matrix|lmFit|eBayes|lm\(|lmer\(' src/prolfqua/R/tidyMS_build_model.R` (exit 0)
  - `rg -n -i 'modelstr|block|normalize|assay' src/prolfquapp/R/CMD_DEA_V2.R src/prolfquapp/R/R6_DEAnalyse.R src/prolfquapp/R/run_dea.R` (exit 2)
  - `rg -n -i 'two.factor|background|offset|nuisance|sample effect' src/prolfqua/tests/testthat/test-recovery.R src/prolfqua/tests/testthat/helper-truth.R src/prolfqua/tests/testthat/test-facade-methods.R src/prolfqua/vignettes/ModellingMethods.Rmd` (exit 0)
  - `rg -n -A 26 'assert.*design|design.*check|new\(' src/prolfqua/R/build_contrast_analysis.R` (exit 0)
  - `rg -n -A 55 '^strategy_lm <-' src/prolfqua/R` (exit 0)
  - `rg -n -i 'batch|run.order|drift|combat|harmoni[sz]|ruv|sva::' src/prolfqua/inst src/prolfquapp/inst src/prolfquapp/altdoc src/prolfquapp/prolfquapp-dea -g '!*.svg' -g '!*.html'` (exit 0)
  - `rg -n -i 'review|claude|agent' src/prolfqua/AGENTS.md src/prolfquapp/AGENTS.md src/prolfqua/CLAUDE.md src/prolfquapp/CLAUDE.md` (exit 0)
  - `rg -n -A 26 'create_modelstr =|model_factors =' src/prolfquapp/R/R6_DEAnalyse.R` (exit 0)
  - `rg -n -A 12 '## Blocking factors' src/prolfquapp/vignettes/Auxiliary_ExDesignSurvey.Rmd` (exit 0)
  - `rg -n -A 25 'ContrastsFacadeLM <-' src/prolfqua/R/ContrastsFacades.R` (exit 1)
  - `rg -n -A 40 'StrategyLM <-' src/prolfqua/R/tidyMS_R6_Modelling.R` (exit 0)
  - `rg -n -i 'two_factor|background' src/prolfqua/tests src/prolfqua/R/sim* src/prolfqua/vignettes/articles/LowLevelAPI.Rmd` (exit 0)
  - `rg -n -i 'prior art|collinear|gaussian|independen|least squares|Smyth|Bates|modelstr' src/prolfqua/man/build_contrast_analysis.Rd` (exit 0)
  - `rg -n -i 'normaliz|center|centre' src/prolfquapp/R/R6_ProteinDataPrep.R src/prolfqua/R/tidyMS_R6_LFQData.R` (exit 2)
  - `rg -n -A 45 'id: normalisation' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `rg -n -A 68 '^build_contrast_analysis <-' src/prolfqua/R/build_contrast_analysis.R` (exit 0)
  - `rg -n -A 18 'Prior art' src/prolfqua/man/build_contrast_analysis.Rd` (exit 0)
  - `rg -n -A 43 'Transform and normalize protein' src/prolfquapp/R/R6_ProteinDataPrep.R` (exit 0)
  - `rg -n -A 45 'two factors"' src/prolfqua/tests/testthat/test-facade-methods.R` (exit 0)
  - `rg -n -A 29 'modelstr <- modelstr' src/prolfquapp/R/R6_DEAnalyse.R` (exit 0)
  - `rg -n -i 'relevant_factor_keys|lmfacade|strategy_lm\(formula|variance explained' src/prolfqua/R src/prolfquapp/R -g '*.R'` (exit 0)
  - `rg -n -A 30 '^ContrastsLMFacade <-' src/prolfqua/R/ContrastsFacades.R` (exit 0)
  - `rg -n -A 24 '^build_model <-' src/prolfqua/R/tidyMS_build_model.R` (exit 0)
  - `rg -n -A 20 'collinear_design|df.residual = function' src/prolfqua/R/conditions.R src/prolfqua/R/tidyMS_R6_Modelling.R` (exit 0)
  - `rg -n -i 'paired|sample_sd|sample_effect|sample_offset|batch|confound|nuisance' src/prolfqua/tests/testthat/test-recovery.R src/prolfqua/tests/testthat/helper-truth.R src/prolfqua/tests/testthat/test-reference-implementations.R src/prolfqua/R/simulate_LFQ_data.R src/prolfquapp/tests` (exit 0)
  - `rg -n -A 14 '^    relevant_factor_keys' src/prolfqua/R/LFQData.R` (exit 0)
  - `rg -n -A 14 '^# CLAUDE' src/prolfqua/AGENTS.md src/prolfquapp/AGENTS.md` (exit 0)
  - `rg -n -i 'assumption|heterosc|residual' src/prolfqua/vignettes/articles/LowLevelAPI.Rmd src/prolfqua/vignettes/ModellingMethods.Rmd` (exit 0)
  - `rg -n -A 35 '\.setup = function' src/prolfqua/R/ContrastsFacadeBase.R` (exit 0)
  - `rg -n -A 38 'The modelling call retains' src/prolfqua/vignettes/ModellingMethods.Rmd` (exit 0)
  - `rg -n -A 50 'facade_methods_input <-' src/prolfqua/tests/testthat/test-facade-methods.R` (exit 0)
  - `rg -n -i 'sample.*(offset|effect|shift)|technical.*(effect|replic)|batch|drift' src/prolfqua/tests/testthat src/prolfqua/R/simulate_LFQ_data.R src/prolfquapp/tests/testthat -g '*.R'` (exit 0)
  - `rg -n -A 5 'right-hand-side formula string' src/prolfqua/man/build_contrast_analysis.Rd` (exit 0)
  - `rg -n -A 10 'model formula string; auto-generated' src/prolfquapp/man/DEAnalyse.Rd` (exit 0)
  - `rg -n -A 12 '^[ ]*"center_to_reference"|^transform_lfqdata <-' src/prolfqua/R` (exit 0)
  - `nl -ba src/prolfqua/R/transform_lfqdata.R` (exit 0)
  - `rg -n -A 48 'subtract_sample_offsets = function' src/prolfqua/R` (exit 0)
  - `rg -n -A 29 'sample offsets adjust' src/prolfqua/tests/testthat/test-LFQData.R` (exit 0)
  - `rg -n -A 26 'R2 rises after' src/prolfqua/tests/testthat/test-variance_explained.R` (exit 0)
  - `nl -ba src/prolfqua/tests/testthat/test-centring.R` (exit 0)
  - `rg -n -i 'subtract_offsets|subtract_sample_offsets|center_to_reference' src/prolfqua/vignettes src/prolfqua/man src/prolfquapp/vignettes src/prolfquapp/R` (exit 0)
  - `rg -n -A 40 'Internal standards are' src/prolfqua/vignettes/TransformingLFQData.Rmd` (exit 0)
  - `rg -n -A 43 'center_to_reference = function' src/prolfqua/R/LFQDataTransformer.R` (exit 0)
  - `rg -n -i 'reference.*(zero|center|centre)|center_to_reference|calibrat' src/prolfqua/tests src/prolfquapp/tests -g '*.R'` (exit 0)
  - `rg -n -A 15 'The modelling call retains|run order puts' src/prolfqua/man/null_split_check.Rd` (exit 0)
  - `git -C src/prolfqua status --short` (exit 0)
  - `git -C src/prolfquapp status --short` (exit 0)
  - `rg -n -A 54 '^center_to_reference_cfg <-' src/prolfqua/R` (exit 0)
  - `rg -n -A 42 '^make_calibration_prep' src/prolfquapp/tests/testthat/test-ProteinDataPrep.R` (exit 0)
  - `rg -n -A 50 'Compare the two calibrations' src/prolfqua/vignettes/TransformingLFQData.Rmd` (exit 0)
  - `rg -n -A 33 'nested|assay' src/prolfquapp/R/R6_ProteinDataPrep.R` (exit 0)
  - `rg -n -A 12 'df_residual\(' src/prolfqua/R/Contrasts.R` (exit 1)
  - `rg -n -A 44 '^center_to_reference <-' src/prolfqua/R/LFQDataTransformer.R` (exit 0)
  - `rg -n -A 40 'calibrat|known' src/prolfqua/tests/testthat/test-transform_lfqdata.R` (exit 1)
  - `rg -n -i 'codex[- ]cli|gpt-6|harness version' .agents -g '!*.yaml'` (exit 0)
  - `rg -n -A 4 'installed-version list' src/prolfquapp/prolfquapp-dea/SKILL.md` (exit 0)

- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua can calibrate intensities using per-sample offsets from internal standards or external calibrants, and it can include batch in the differential model. Calibration retains the original intensities. The review found gaps in primary references, statistical safeguards for matrix calibration, and tests of recovery with batch in the model.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | Calibration assumptions and blocking are explained, but the methods lack primary references specific to their use for technical effects. See 1. |
| TEC-UNB-BIOLOGY | ✗ | Joint batch modelling accounts for the batch term, but matrix calibration can shift biological contrasts and does not propagate uncertainty from estimated offsets. See 2. |
| TEC-PRV-RAW | ✓ | Both calibration paths retain uncorrected intensities alongside the corrected response. See 3. |
| TEC-STD-TEST | ✗ | Calibration has fixed expected-value tests, but the batch-model tests do not verify recovery of a biological effect after a known batch perturbation. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [transform_lfqdata() calibration modes](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L72-L96), [prolfquapp processing_options$internal](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L125-L148), [documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L63-L98) |
| technical effects handled as a model term | found | [build_contrast_analysis()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L274-L285), [build_model()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_build_model.R#L36-L45), [DEAnalyse$build_facade()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L156-L169), [formula documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L7-L17), [batch blocking documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Auxiliary_ExDesignSurvey.Rmd#L332-L338) |
| run-order drift correction | not found | |

New features (no row yet):

none

# Details

## 1. TEC-STD-DOC: References and assumptions

The calibration vignette calls for stable internal standards and says external calibrant readings should track a multiplicative effect shared by the features in a sample. It explains how subtraction on the log2 scale affects within-sample and between-sample differences. The experimental-design survey defines blocking and names sample batch as an example, citing the NIST handbook. The model help identifies the fitting backends, and the formula vignette explains how a two-factor design is encoded. The calibration instructions give worked examples without primary literature for the calibration methods. The blocking survey gives a handbook reference and does not discuss when a batch term can be estimated separately from the biological effect.

- [Calibration assumptions and worked examples](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L63-L98)
- [Experimental-design survey](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Auxiliary_ExDesignSurvey.Rmd#L332-L338)
- [Model help and prior art](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/build_contrast_analysis.Rd#L195-L211)
- [Two-factor design and contrast coding](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/articles/LowLevelAPI.Rmd#L96-L109)

## 2. TEC-UNB-BIOLOGY: Biological contrasts and degrees of freedom

A formula such as `~ group_ + batch` includes biological group and batch in the same fit. The app constructs an additive formula from relevant factor keys by default, or uses the supplied formula. The facade checks the fixed-effect design at sample level and rejects exact aliasing, including a batch factor that duplicates group. The LM path fits the joint formula and takes residual degrees of freedom from the fit.

Matrix calibration groups reference measurements by sample ID or matches the supplied offsets by sample ID. It does not consult biology labels. The documentation explains that group contrasts can shift when offsets differ systematically across groups. The matrix path changes the active response before modelling and supplies no offset-estimation uncertainty or degrees-of-freedom adjustment to the fit. External offsets can be treated as fixed when known independently, but sample offsets estimated from measured internal standards also feed the ordinary downstream model in the app. The documented calibration assumptions are therefore important to preserving biological differences.

- [App model formula assembly](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L200-L209)
- [Formula checks and response construction](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L144-L156)
- [Fixed-effect rank check](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L313-L338)
- [LM formula and fit](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_R6_Modelling.R#L195-L211)
- [Residual degrees of freedom](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_R6_Modelling.R#L93-L100)
- [Reference centring by sample](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L522-L550)
- [External offset application](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L181-L191)
- [Documented contrast shifts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L22-L31)
- [Calibrated protein input passed to differential analysis](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L197-L209)

## 3. TEC-PRV-RAW: Original intensities

Internal centring joins sample reference summaries to the existing table and adds centred columns. The median-centred column becomes the response. External offsets are subtracted into a new column, with a unique name if needed, and the test asserts that all original columns survive. The app also keeps separate uncorrected and transformed protein LFQData objects. For batch as a model term, the analysis retains a copy of the modelling input and creates no separate batch-adjusted matrix.

- [Reference centring and output column](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L528-L550)
- [Response selection](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L572-L582)
- [Offset output and retention assertions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L217-L231)
- [App protein preparation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L125-L148)
- [Model input copy](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/ContrastsFacadeBase.R#L144-L156)

## 4. TEC-STD-TEST: Known technical effects

The app calibration fixture builds standards with known sample-to-sample shifts and checks the exact corrected intensities. A fixed prolfqua fixture checks subtraction of supplied offsets, including matching by sample ID and preserving missing values. Contrast tests also verify the expected change from a group-specific shift. For the batch-term path, tests reject perfect confounding and compare cell means and intervals with predictions from a fitted model. The fixture adds batch labels without injecting a known batch effect into the response, so it does not verify recovery after a known batch perturbation.

I found no dedicated run-order correction in either component. The documented null-split check flags run order as a possible source of a spurious contrast. Per-sample calibration accepts offsets from another source, with no documented acquisition-order fitting procedure.

- [Internal-calibration fixture and expected values](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-ProteinDataPrep.R#L60-L97)
- [External-offset arithmetic and retention assertions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-LFQData.R#L203-L231)
- [Expected contrasts after supplied shifts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L24-L38)
- [Batch aliasing fixture and assertions](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-design-checks.R#L9-L35)
- [Two-factor prediction test](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-facade-methods.R#L417-L445)
- [Run-order discussion in null-split help](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/null_split_check.Rd#L60-L65)

# Defects noticed

- prolfqua contains instructions addressed to coding agents in AGENTS.md. These instructions were treated as repository content. [Repository guidance](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/AGENTS.md#L1-L11)
- prolfquapp contains instructions addressed to coding agents in AGENTS.md. These instructions were treated as repository content. [Repository guidance](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/AGENTS.md#L1-L11)

# Not run

- Installation, execution, rendering, and test runs were outside the source-only review. Runtime behaviour and test pass status were not checked.
- The harness version, exact model variant and a human accountable author were not supplied. The report identifies the reviewing agent as Codex.
