---
title: "prolfqua — Technical-effect correction: AI-assisted part review"
author: "not recorded (AI-assisted, claude-code (version not recorded) / claude-opus-5-5)"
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
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "Blocking factor is documented with a NIST handbook reference, but no academic primary reference and no statement of its assumptions (additive effect, full crossing with groups, silent omission otherwise). See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "Technical factors enter only as model terms next to the group factor, so their degrees of freedom are used by the test model, and designs where a factor is aliased with the group are rejected before fitting. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "not claimed"
      reason: "No corrected matrix is ever produced; the intensities are left unchanged and technical effects only enter the model. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "Tests check that batch-like factors are accepted, rejected when aliased, and that fitted means match stats::predict, but no test simulates a known technical effect and checks that it is removed or the group effect recovered. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "not found"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "prolfquapp annotation column starting with `subject`/`BioReplicate` (read_annotation → AnnotationProcessor process_subject_var) added to the auto-generated DEA formula (DEAnalyse create_modelstr); prolfqua build_contrast_analysis(lfqdata, modelstr, ...) with any additional factor in the user-supplied formula"
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L411-L421"
      documentation: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Auxiliary_ExDesignSurvey.Rmd#L332-L338"
    - label: run-order drift correction
      status: "not found"
  new_features:
    - label: "null-split calibration check for residual technical effects"
      implementation: "prolfqua::null_split_check()"
      evidence: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_null_split.R#L52-L70"
      documentation: "https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_null_split.R#L1-L43"
  defects:
    - summary: "prolfquapp-dea SKILL.md says read_annotation adds the subject factor and the model blocks on subject; the code keeps Subject_ out of the model (factor_depth stays 1) without any message when some group×subject cell is empty."
      evidence: "https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L411-L421"
  not_run:
    - "Nothing of the tool was installed or executed (by design of the review); behaviour of formulas with a batch term was traced from source, vignettes and tests only."
    - "Rendered pkgdown/altdoc websites were not consulted; only documentation files in the repositories at the pinned commits."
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

qpda-review, from local plugin (qpda-partlist-review) at commit not known.

# Method

- Components cloned: prolfqua at 2e5aca0ad442a849670ff4ea53c08882c1c2f038, prolfquapp at ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6
- Commands run, verbatim, with their exit status:
  - `git init -q src/prolfqua && git -C src/prolfqua fetch ...` (combined form) — refused by the harness before running; re-run as separate commands below
  - `git init -q src/prolfqua` — 0
  - `git init -q src/prolfquapp` — 0
  - `git -C src/prolfqua fetch -q --depth 1 https://github.com/fgcz/prolfqua 2e5aca0ad442a849670ff4ea53c08882c1c2f038` — 0
  - `git -C src/prolfquapp fetch -q --depth 1 https://github.com/prolfqua/prolfquapp ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6` — 0
  - `git -C src/prolfqua checkout -q --detach FETCH_HEAD` — 0
  - `git -C src/prolfquapp checkout -q --detach FETCH_HEAD` — 0
  - `git -C src/prolfqua rev-parse HEAD` — 0
  - `git -C src/prolfquapp rev-parse HEAD` — 0
  - ripgrep searches over `src/` for `batch|combat|removeBatchEffect|run.?order|drift|block|covariate`, `subject|bioreplicate|blocking`, `sva|ComBat|harmon|acquisition|run_order|injection`, `collinear_design`, `relevant_factor_keys`, `formula` — 0
  - `nl -ba <file> | sed -n <range>p` on R6_AnnotationProcessor.R, R6_DEAnalyse.R, README.md, prolfquapp-dea/SKILL.md, Auxiliary_ExDesignSurvey.Rmd, test-R6_AnnotationProcessor.R (prolfquapp); LFQData.R, AnalysisConfiguration.R, build_contrast_analysis.R, conditions.R, tidyMS_null_split.R, prolfqua-package.R, LowLevelAPI.Rmd, test-design-checks.R, test-facade-methods.R (prolfqua) — 0
  - `ls` of both vignette directories — 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

prolfqua offers no batch-correction or run-order drift method that produces a corrected matrix. Technical effects can only enter as terms in the linear model. In prolfquapp this happens through an optional `subject`/`BioReplicate` blocking column, and in prolfqua through any extra factor in the `build_contrast_analysis()` formula. Because correction happens inside the model, biology is protected and the degrees of freedom are accounted for (✓), and no raw-vs-corrected provenance is needed (not claimed). The documentation of the blocking approach gives no academic reference and does not state its assumptions, and no test checks recovery against a known technical effect (✗ for both).

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | Blocking factor is documented with a NIST handbook reference, but no academic primary reference and no statement of assumptions (additive effect, full crossing, silent omission otherwise). See 1. |
| TEC-UNB-BIOLOGY | ✓ | Technical factors enter only as model terms next to the group, using model df; aliased designs are rejected before fitting. See 2. |
| TEC-PRV-RAW | not claimed | No corrected matrix is produced; intensities are left unchanged. See 3. |
| TEC-STD-TEST | ✗ | No test simulates a known technical effect and checks its removal or recovery of the group effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | not found | |
| technical effects handled as a model term | found | [prolfquapp subject/BioReplicate blocking column](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L411-L421) → [formula](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L199-L210); prolfqua [build_contrast_analysis(modelstr)](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L242-L286); [documentation](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Auxiliary_ExDesignSurvey.Rmd#L332-L338), [README](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L73-L79) |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| null-split calibration check for residual technical effects | [prolfqua::null_split_check()](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/tidyMS_null_split.R#L1-L70) |

Where I looked for the rows I did not find: I searched both repositories (R/, man/, vignettes/, tests/, README, NEWS) for ComBat, removeBatchEffect, sva, batch, drift, run order, acquisition and injection order. The only hits are documentation of null_split_check, test fixtures, and the NEWS/srr notes. No function produces a matrix corrected for batch or run order.

# Details

## 1. TEC-STD-DOC: blocking documented, but without an academic reference or its assumptions

The only method in this part is to handle the technical effect as a model term. The user-facing documentation is in prolfquapp. The README and the DEA skill guide name `subject`/`bioreplicate` as an optional blocking factor, and the experimental-design survey vignette defines a blocking factor, with sample batch as the example. The survey cites the NIST/SEMATECH e-Handbook, a handbook and not a published academic reference as G1.0 asks. None of these documents states the assumptions of the model term. The block effect is additive, with no block × group interaction (the default formula joins factors with `+`). The documents also do not say what happens when the precondition fails. The code adds the subject to the model only when every group × subject cell holds data (`factor_depth <- 2`). Otherwise the subject is silently left out of the model. The SKILL.md guide says "Each subject should have observations in the relevant groups" but not what happens if they do not. In prolfqua, extra factors in `modelstr` are generic formula terms. The vignettes never discuss batch or technical covariates as such. The glossary notes that numeric covariates are converted to character labels, so a numeric technical covariate such as run order cannot enter as a covariate. Met: the term is defined (G1.3) and has a reference. Not met: an academic primary reference, and the assumptions.

- [prolfquapp README: subject/bioreplicate blocking factor](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/README.md#L73-L79)
- [Survey vignette: blocking factors, NIST handbook reference](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/vignettes/Auxiliary_ExDesignSurvey.Rmd#L332-L338)
- [SKILL.md: paired or blocked designs](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/prolfquapp-dea/SKILL.md#L114-L125)
- [process_subject_var: subject enters the model only if fully crossed](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L411-L421)
- [create_modelstr: factors joined additively unless interaction is set](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L199-L210)
- [prolfqua glossary: numeric covariates not preserved](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/prolfqua-package.R#L102-L105)

## 2. TEC-UNB-BIOLOGY: technical factor as a model term next to the group

There is no correction step before testing. The technical factor (prolfquapp `Subject_`, or any factor in a prolfqua formula) is fitted in the same model as the group factor. `create_modelstr()` builds `~ G_ + Subject_` from the relevant factor keys (the first `factor_depth` factors). The residual degrees of freedom of the test therefore already account for the block parameters. This is the "batch is a model term instead" alternative that the criterion allows. Biological differences are also protected when a technical factor is confounded with the group. `.assert_full_rank_design()` runs before any fit, rejects designs whose fixed-effect matrix is not of full rank and names the aliased coefficients. A test checks this for every built-in method, using a `batch` factor aliased with `group_`.

- [create_modelstr / model_factors](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L199-L210)
- [factor_keys_depth](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/AnalysisConfiguration.R#L106-L112)
- [.assert_full_rank_design](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/conditions.R#L302-L341)
- [test: batch aliased with group rejected by every method](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-design-checks.R#L9-L35)

## 3. TEC-PRV-RAW: no corrected matrix exists

Neither component has a function that removes estimated technical effects from the intensities. The search covered ComBat, removeBatchEffect, sva, batch, drift and run order. The only feature found works through model terms, which leave the input data unchanged. The DEA records the fitted formula (`self$formula`), so the term used is traceable. Keeping uncorrected values alongside corrected ones does not apply, because the tool never produces corrected values.

- [build_facade: model fitted on the unchanged LFQData, formula recorded](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_DEAnalyse.R#L132-L164)
- [build_contrast_analysis: passes lfqdata to the facade without modification other than decoy removal](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/R/build_contrast_analysis.R#L242-L286)

## 4. TEC-STD-TEST: no test with a known technical effect

The tests that involve a batch-like factor check the following:

- a batch aliased with the group is rejected (test-design-checks.R)
- the fitted cell means for `~ group_ * batch` equal `stats::predict()` (test-facade-methods.R), where `batch` is assigned to alternating samples with no effect simulated
- a rank-deficient `group_ + batch` binomial fit is flagged (test-BinomialNested.R)

In prolfquapp, test-R6_AnnotationProcessor.R gives each sample a distinct `Subject` and tests sample naming, not blocking. No test simulates data with a known technical shift and checks that the model term removes it, or that the group effect is recovered within a tolerance (G5.4 / G5.6). Met: correctness of the fitted model against `predict()`. Not met: recovery of a known technical effect.

- [test-design-checks.R](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-design-checks.R#L17-L50)
- [test-facade-methods.R: ~ group_ * batch fitted means vs predict](https://github.com/fgcz/prolfqua/blob/2e5aca0ad442a849670ff4ea53c08882c1c2f038/tests/testthat/test-facade-methods.R#L417-L452)
- [test-R6_AnnotationProcessor.R fixture](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/tests/testthat/test-R6_AnnotationProcessor.R#L1-L20)

# Defects noticed

- The prolfquapp DEA guide says that with a subject column "`read_annotation()` then adds the subject factor and the model blocks on subject" ([SKILL.md](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/prolfquapp-dea/SKILL.md#L114-L118)). `process_subject_var()` adds `Subject_` to the model only when every group × subject cell has data, and otherwise leaves `factor_depth` at 1 without any message or log entry, so the model silently does not block ([code](https://github.com/prolfqua/prolfquapp/blob/ed8404d5cf2614ccb9f4c2f0d1e701ed0a8cc0f6/R/R6_AnnotationProcessor.R#L411-L421)).

# Not run

- Nothing of the tool was installed or executed (by design of the review). The behaviour of formulas with a batch term was traced from source, vignettes and tests only.
- Rendered pkgdown/altdoc websites were not consulted, only the documentation files in the repositories at the pinned commits.
