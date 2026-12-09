---
title: "prolfqua — Technical-effect correction: AI-assisted part review"
author: "qpda review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "Assumptions of every method are documented in detail, but no primary reference is given for the default robscale method or for the two calibration methods, and vsn's reference appears only in a prolfquapp report vignette, not in the method's own documentation. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "No group label enters any correction; the corrected matrix's effect on contrast estimates, standard errors and p-values is stated in the documentation and asserted in tests, and residual batch effects can be checked with null_split_check(). See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "Corrections return a new object and keep the uncorrected column in it; prolfquapp additionally exports raw and normalized matrices side by side. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✓"
      reason: "Tests inject known per-sample shifts and known offsets into simulated data and check that the correction removes or accounts for them exactly. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: found
      implementation: "transform_lfqdata() with methods robscale, vsn, log2, none, center_to_reference, subtract_offsets, built on LFQDataTransformer; in prolfquapp, processing_options$transform and processing_options$internal applied by ProteinDataPrep$transform_data()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97 ; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L126-L149"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L61-L98 ; https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L253-L275"
    - label: technical effects handled as a model term
      status: unclear
      implementation: "build_contrast_analysis() accepts any right-hand-side formula (modelstr), so a batch factor registered in the configuration can be a model term; prolfquapp's R6_DEAnalyse builds the modelstr from the relevant factor keys"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L18-L21 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-facade-methods.R#L417-L431"
      note: "The general model-formula mechanism exists and tests exercise a batch factor as a model term, but no documentation in either repository describes technical effects or blocking factors as model terms for the analysis pipeline: prolfquapp's annotation processor registers only the grouping factor and an optional Subject_ factor, and the ExDesignSurvey vignette mentions blocking factors only as a design questionnaire. The code only partly matches the row."
    - label: run-order drift correction
      status: not found
  new_features:
    - label: "calibration check of a correction (null-split)"
      implementation: "null_split_check()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_null_split.R#L52-L59"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L123-L177"
  defects:
    - summary: "prolfquapp's zipdir_name() docstring lists \"quantile\" as a data transformation method, but prolfqua's transform_lfqdata() rejects \"quantile\" (its method set does not include it and a test asserts the error)."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L175-L184 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L55-L59 ; https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L63"
  not_run:
    - "Nothing was installed or executed; all tests and vignettes were read, not run."
    - "The vsn package's justvsn() implementation and its own documentation were not inspected (external dependency)."
    - "The published prolfqua paper (Wolski et al. 2023, cited in inst/CITATION) was not available offline; whether it documents robscale as a method could not be checked."
    - "Whether prolfquapp's End-to-end pipeline would accept a batch factor end to end was not verified; only the annotation-processor code paths were read."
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

qpda-review, from local plugin (<repository>/skills/qpda-review).

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status (all exit 0):
  - `git init -q src/prolfqua && git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038 && git -C src/prolfqua checkout -q --detach FETCH_HEAD && git -C src/prolfqua rev-parse HEAD`
  - `git init -q src/prolfquapp && git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6 && git -C src/prolfquapp checkout -q --detach FETCH_HEAD && git -C src/prolfquapp rev-parse HEAD`
  - `ls src/prolfqua; ls src/prolfqua/R | head -80; ls src/prolfquapp`
  - `grep -ril "batch" src/prolfqua/R src/prolfqua/man src/prolfqua/vignettes; grep -ril "batch\|drift" src/prolfquapp`
  - `grep -rin "drift\|combat\|loess\|quantile.norm\|normalis\|normaliz" src/prolfqua/R --include="*.R" -l`
  - `grep -rin "technical\|batch\|drift" src/prolfqua/vignettes src/prolfqua/README.md src/prolfqua/DESCRIPTION`
  - `grep -n "" src/prolfqua/R/transform_lfqdata.R | head -100`
  - `grep -n "" src/prolfqua/R/LFQDataTransformer.R | head -150`
  - `grep -n "" src/prolfqua/R/tidyMS_null_split.R | head -80`
  - `grep -n "" src/prolfquapp/prolfquapp-dea/SKILL.md; grep -rn "batch\|drift" src/prolfquapp/vignettes/Auxiliary_ExDesignSurvey.Rmd`
  - `ls src/prolfqua/tests/testthat; grep -rln "transform_lfqdata\|robscale\|subtract_offsets\|center_to_reference" src/prolfqua/tests/testthat`
  - `grep -rin "run order\|injection order\|run_order\|order effect" src/prolfqua src/prolfquapp`
  - `grep -n "" src/prolfqua/tests/testthat/test-transform_lfqdata.R | head -120`
  - `grep -n "" src/prolfqua/tests/testthat/test-centring.R`
  - `grep -n "sim_lfq_data\|with_missing\|seed\|n_proteins\|effect\|batch" src/prolfqua/R/simulate_LFQ_data.R; grep -n "" src/prolfqua/tests/testthat/test-recovery.R | head -40`
  - `grep -rn "processing_options\|transform\b" src/prolfquapp/R/R6_AppConfiguration.R src/prolfquapp/R/R6_DEAnalyse.R`
  - `grep -rn "transform_lfqdata\|get_Transformer\|robscale\|vsn" src/prolfquapp/R/*.R`
  - `nl -ba src/prolfquapp/R/R6_ProteinDataPrep.R | sed -n '1,60p;100,180p'`
  - `grep -n "modelstr\|group_\|formula" src/prolfquapp/R/R6_DEAnalyse.R; grep -rn "blocking\|batch" src/prolfquapp/vignettes/Grp2Analysis_V2_R6.qmd src/prolfquapp/vignettes/Grp2Analysis_V2_SE_tabset.qmd`
  - `grep -rn "model\b\|design" src/prolfquapp/R/R6_AppConfiguration.R; grep -n "" src/prolfquapp/R/R6_AppConfiguration.R | sed -n '1,60p'`
  - `nl -ba src/prolfquapp/R/R6_DEAnalyse.R | sed -n '195,230p'; nl -ba src/prolfqua/R/build_contrast_analysis.R | sed -n '1,80p'`
  - `ls src/prolfqua/vignettes; grep -rn "relevant_factor_keys" src/prolfqua/R/LFQData.R`
  - `nl -ba src/prolfqua/vignettes/TransformingLFQData.Rmd | head -120`
  - `nl -ba src/prolfqua/vignettes/TransformingLFQData.Rmd | sed -n '120,220p'`
  - `grep -rn "shift" src/prolfqua/tests/testthat/*.R; grep -rn "Huber\|vsn\|Wolski\|robscale" src/prolfqua/vignettes/prolfqua.bib; cat src/prolfqua/inst/CITATION`
  - `grep -n "" src/prolfqua/man/transform_lfqdata.Rd | head -60`
  - `nl -ba src/prolfqua/tests/testthat/test-variance_explained.R | sed -n '120,175p'; grep -n "" src/prolfqua/tests/testthat/test-null_split.R | head -60`
  - `grep -rn "HuberVSN\|valikangas\|@article\|@misc" src/prolfquapp/vignettes/bibliography.bib src/prolfqua/vignettes/prolfqua.bib; find src/prolfquapp -name "*.bib"`
  - `grep -rn "robscale\|robust scaling\|median absolute" src/prolfqua/vignettes/*.Rmd src/prolfqua/README.md src/prolfqua/inst/CITATION; cat src/prolfqua/inst/CITATION`
  - `nl -ba src/prolfquapp/vignettes/Grp2Analysis_V2_R6.qmd | sed -n '245,325p'`
  - `grep -n "batch\|blocking\|factor" src/prolfqua/vignettes/TwoFactorDesigns.Rmd; grep -rn "batch" src/prolfqua/tests -r`
  - `nl -ba src/prolfqua/tests/testthat/test-facade-methods.R | sed -n '410,445p'; nl -ba src/prolfqua/tests/testthat/test-design-checks.R | sed -n '1,45p'`
  - `grep -rn "blocking\|Blocking" src/prolfquapp; grep -rn "factor" src/prolfquapp/vignettes/Grp2Analysis_V2_R6.qmd`
  - `nl -ba src/prolfqua/R/AnalysisConfiguration.R | sed -n '109,129p'`
  - `nl -ba src/prolfquapp/vignettes/Grp2Analysis_V2_R6.qmd | sed -n '140,175p'; grep -rn "factor" src/prolfquapp/R/anndata_to_lfqdata.R src/prolfquapp/R/R6_DEAResultReader.R`
  - `grep -rn "factors\b\|group_" src/prolfquapp/R/R6_DEAResultReader.R; grep -rn "AnalysisConfiguration\|create_configuration\|set_factors\|factors <-" src/prolfquapp/R/*.R`
  - `nl -ba src/prolfquapp/R/R6_AnnotationProcessor.R | sed -n '200,240p;320,370p'`
  - `nl -ba src/prolfquapp/R/R6_AnnotationProcessor.R` with `set_grouping_var` and `process_subject_var` sections
  - `grep -rn "norm_value" src/prolfqua/R src/prolfquapp/R; nl -ba src/prolfqua/R/tidyMS_data_setup.R | sed -n '275,310p'`
  - `nl -ba src/prolfqua/R/LFQDataTransformer.R | sed -n '150,320p;473,560p;560,600p'` and targeted `grep -n` lookups
  - `nl -ba src/prolfquapp/R/R6_DEAReportGenerator.R | sed -n '80,120p;310,330p'`
  - `nl -ba src/prolfquapp/R/R6_AppConfiguration.R | sed -n '170,205p;410,445p'`
  - `nl -ba src/prolfqua/R/tidyMS_null_split.R | sed -n '52,60p'; nl -ba src/prolfqua/R/build_contrast_analysis.R | sed -n '18,23p'; nl -ba src/prolfqua/vignettes/TransformingLFQData.Rmd | sed -n '18,22p'`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua handles technical effects exclusively as a corrected matrix: `transform_lfqdata()` offers per-sample robust scaling, vsn, internal-standard centring and external-calibrant offsets, each returning a new `LFQData` that keeps the uncorrected column, with the effect of every shift on contrasts documented and tested. Run-order drift correction is absent, and batch-as-model-term is only a generic, undocumented-in-this-role capability of the model formula. Three of four criteria pass; the documentation criterion fails because no primary reference is given for the default robscale method or the calibration methods.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | Assumptions documented in detail, but no primary reference for robscale (default) or the calibration methods; vsn's reference appears only in a prolfquapp report vignette. See 1. |
| TEC-UNB-BIOLOGY | ✓ | No group label enters a correction; the corrected matrix's effect on test statistics is documented and asserted in tests; null_split_check() detects residual batch effects. See 2. |
| TEC-PRV-RAW | ✓ | Corrections keep the uncorrected column in the corrected object and leave the input unchanged; prolfquapp exports raw and normalized matrices side by side. See 3. |
| TEC-STD-TEST | ✓ | Tests inject known per-sample shifts and known offsets into simulated data and check removal or exact accounting. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [transform_lfqdata()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97), [ProteinDataPrep$transform_data()](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_ProteinDataPrep.R#L126-L149), [vignette](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L61-L98) |
| technical effects handled as a model term | unclear | [build_contrast_analysis() modelstr](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L18-L21) accepts any formula and a test uses a batch factor, but no documentation frames this as technical-effect correction and the prolfquapp pipeline registers only group/Subject factors |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| calibration check of a correction (null-split) | [null_split_check()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_null_split.R#L52-L59) |

# Details

## 1. TEC-STD-DOC: assumptions documented, primary references mostly missing

The methods of this part live in `transform_lfqdata()` and the `LFQDataTransformer` class. Their assumptions are documented carefully: the "Centring and contrasts" section of the function's roxygen block states what each shift does to contrasts, estimates, standard errors and p-values ([transform_lfqdata.R#L22-L31](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L22-L31)); the vignette tells the user to "select proteins expected to have stable amounts across samples" for `center_to_reference` ([TransformingLFQData.Rmd#L61-L63](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L61-L63)) and makes the caller responsible for the external-calibrant assumption that "the external measurement tracks a multiplicative effect shared by the features in that sample" ([TransformingLFQData.Rmd#L96](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L96)); the vsn method warns when given fewer than two samples ([transform_lfqdata.R#L9-L10](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L9-L10)). Terminology (median, MAD, offsets) is defined in the man page ([transform_lfqdata.Rd#L33-L48](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L33-L48)).

The criterion also requires a primary reference per method (G1.0). None is given for `robscale` — the default method — in either repository: searches of vignettes, man pages, README and the bibliography files find only usage examples, and the package citation ([inst/CITATION](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/inst/CITATION)) is package-level, not method-specific. `center_to_reference` and `subtract_offsets` likewise carry no reference. For `vsn`, the method documentation points only to the function `vsn::justvsn()` ([transform_lfqdata.R#L9](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L9)); the primary reference (Huber et al. 2002, `HuberVSN2002`) appears in prolfquapp's report vignette ([Grp2Analysis_V2_R6.qmd#L267-L268](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L267-L268), [bibliography.bib#L373](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/bibliography.bib#L373)) but not in prolfqua's own documentation of the method. The documented design therefore does not meet "each method is documented with a primary reference".

- [transform_lfqdata() roxygen block](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L1-L53)
- [transform_lfqdata man page](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/man/transform_lfqdata.Rd#L29-L58)
- [TransformingLFQData vignette](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L51-L98)
- [Grp2Analysis report vignette, normalization section](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Grp2Analysis_V2_R6.qmd#L253-L275)
- [prolfqua.bib](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/prolfqua.bib#L33-L34)

## 2. TEC-UNB-BIOLOGY: label-free correction with documented and tested effect on tests

No correction uses group labels. `transform_lfqdata(lfqdata, method, reference, offsets)` has no group argument ([transform_lfqdata.R#L54-L59](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L59)); `robscale`/`vsn` estimate per-sample statistics over all features, `center_to_reference` uses a caller-supplied reference subset, and `subtract_offsets` uses caller-supplied offsets ([LFQDataTransformer.R#L496-L513](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L496-L513), [LFQDataTransformer.R#L572-L583](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L572-L583)).

Where the corrected matrix feeds a test through `build_contrast_analysis()`, the documented design accounts for the correction's influence on test statistics: the "Centring and contrasts" section states that a shift common to all samples changes the average abundance but not the contrast estimates, standard errors or p-values, and that a per-sample shift moves a contrast by the difference of the groups' mean offsets ([transform_lfqdata.R#L22-L31](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L22-L31)). None of the corrections estimates a per-group parameter, so no residual degrees of freedom are consumed by them; the invariance of standard errors and p-values under common shifts is asserted in [test-centring.R#L13-L39](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L13-L39). The documented limitation — a technical shift confounded with group does move the contrast — is stated openly, and `null_split_check()` provides a label-free calibration check that reveals batch effects a normalization left in ([tidyMS_null_split.R#L1-L8](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_null_split.R#L1-L8), [tidyMS_null_split.R#L36-L42](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_null_split.R#L36-L42)). A batch factor could instead be a model term (see the unclear feature), which the linear model accounts for by construction, but that route is not documented for this purpose.

- [transform_lfqdata() signature and methods](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L54-L97)
- [Centring and contrasts section](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L22-L31)
- [test-centring.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L13-L39)
- [null_split_check() documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_null_split.R#L1-L43)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected ones

`transform_lfqdata()` returns a new `LFQData` and leaves its input unchanged ([transform_lfqdata.R#L3-L4](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L3-L4); the transformer clones the input deeply, [LFQDataTransformer.R#L108-L110](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L108-L110)), which the test suite asserts ([test-transform_lfqdata.R#L11-L12](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L11-L12)). Inside the corrected object the uncorrected column is kept alongside the corrected one: `subtract_sample_offsets()` adds `<response>_offset_adjusted` to the existing data frame ([LFQDataTransformer.R#L181-L192](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L181-L192)), `robscale` adds its scaled column to the original long data ([LFQDataTransformer.R#L496-L513](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L496-L513)), the matrix methods join the transformed matrix back onto the original long data ([LFQDataTransformer.R#L342-L367](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L342-L367)), and `center_to_reference_cfg()` keeps the original data and records the transform step with the reference subset's record as input ([LFQDataTransformer.R#L572-L583](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L572-L583), [LFQDataTransformer.R#L232-L236](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L232-L236)).

prolfquapp keeps the raw object explicitly "for reporting" ([R6_DEAnalyse.R#L52-L55](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L52-L55)) and exports both: the XLSX result list contains `raw_abundances_matrix` and `normalized_abundances_matrix` ([R6_DEAReportGenerator.R#L90-L103](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L90-L103)), and the AnnData export carries `rawData` and `transformedData` assays ([R6_DEAReportGenerator.R#L320-L323](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L320-L323)).

- [transform_lfqdata() documentation](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L1-L4)
- [subtract_sample_offsets keeps the original column](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/LFQDataTransformer.R#L173-L192)
- [prolfquapp raw/normalized exports](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAReportGenerator.R#L90-L103)

## 4. TEC-STD-TEST: corrections tested against data with known technical effects

The test suite injects known technical effects into simulated data and checks the corrections against them. [test-variance_explained.R#L133-L146](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-variance_explained.R#L133-L146) adds seeded per-sample log2 shifts ("as from unequal loading") to simulated data and asserts that `robscale` removes them (the median R² of the group factor rises) — a correctness test against data with a known technical effect (G5.4). [test-centring.R#L24-L39](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L24-L39) is a parameter-recovery test of the offset correction: a known common shift must leave estimates and p-values unchanged and a known per-group shift must move the estimate by exactly that difference, both at tolerance 1e-10 (G5.6). [test-transform_lfqdata.R#L28-L54](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L28-L54) checks `subtract_offsets` against the exact expected arithmetic on known offsets, and [test-transform_lfqdata.R#L66-L80](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L66-L80) checks the vsn path and its single-sample fallback. The vignette demonstrates the same known-shift scenario end to end, calibrating the corrected pipeline with `null_split_check()` ([TransformingLFQData.Rmd#L127-L177](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L127-L177)). No test compares against a third-party implementation (G5.4b), which the criterion does not require.

- [test-variance_explained.R, known per-sample shifts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-variance_explained.R#L133-L146)
- [test-centring.R, exact recovery of known offsets](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-centring.R#L24-L39)
- [test-transform_lfqdata.R, offset arithmetic and vsn](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L28-L80)
- [vignette, normalization check with known sample shifts](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/vignettes/TransformingLFQData.Rmd#L123-L177)

# Defects noticed

- prolfquapp's `zipdir_name()` docstring lists `"quantile"` as a data transformation method and uses it in an example ([R6_AppConfiguration.R#L175-L184](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AppConfiguration.R#L175-L184)), but prolfqua's `transform_lfqdata()` does not accept `"quantile"` ([transform_lfqdata.R#L55-L59](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/transform_lfqdata.R#L55-L59)) and a test asserts that it is rejected ([test-transform_lfqdata.R#L63](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-transform_lfqdata.R#L63)). A documented transformation value is therefore not supported by the pipeline it names.

# Not run

- Nothing was installed or executed; all tests and vignettes were read, not run.
- The vsn package's `justvsn()` implementation and its own documentation were not inspected (external dependency).
- The published prolfqua paper (Wolski et al. 2023, cited in `inst/CITATION`) was not available offline; whether it documents robscale as a method could not be checked.
- Whether prolfquapp's end-to-end pipeline would accept a batch factor end to end was not verified; only the annotation-processor code paths were read.