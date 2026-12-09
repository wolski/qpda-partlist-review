---
title: "msdap — Technical-effect correction: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unreported / GPT-6)"
date: 2026-12-08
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "Method references and examples are provided, but assumptions for batch adjustment are incomplete. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "Joint fitting preserves the condition contrast, but MSqRob and MSqRobSum can fall back to a fit without the requested batch term. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "not claimed"
      reason: "Technical effects are fitted in the model, so no technically corrected matrix is produced. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "The reviewed tests do not assert recovery of a known technical effect. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "not found"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "add_contrast(colname_additional_variables) or setup_contrasts(random_variables), followed by dea(); limma_wrapper(model_matrix, limma_block_variable)"
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L255-L267"
      documentation: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/add_contrast.Rd#L42-L44"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects:
    - summary: "The user guide describes batch as a random effect for eBayes and DEqMS, but both fit the additional variable as a fixed design term."
      evidence: "https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L127-L144"
  not_run:
    - "Runtime behavior, test outcomes, and dependency internals were not checked. The skill restricts the review to source in the pinned checkout."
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

qpda-review, from local plugin.

# Method

- Components cloned: msdap at `8af39053b3b0df82601ee63d75eda275b7cedf6a`.
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/msdap` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 70 'id: technical_effects' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/msdap fetch -q --depth 1 https://github.com/ftwkoopmans/msdap 8af39053b3b0df82601ee63d75eda275b7cedf6a` (exit 0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/msdap checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '60,69p;110,120p;484,512p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/msdap rev-parse HEAD` (exit 0)
  - `ls -a src/msdap` (exit 0)
  - `rg -il 'batch|run.order|drift|covariat|blocking|combat' src/msdap -g '*.R' -g '*.Rmd' -g '*.md' -g '*.Rd'` (exit 0)
  - `rg --files src/msdap/tests` (exit 0)
  - `rg --files .agents/skills/qpda-review` (exit 0)
  - `rg -n -i 'batch|run.order|drift|covariat|combat' src/msdap/R src/msdap/man src/msdap/doc -g '*.R' -g '*.Rmd' -g '*.Rd'` (exit 0)
  - `rg -n -i 'batch|run.order|drift|covariat|combat|expect_|simulate' src/msdap/tests` (exit 0)
  - `rg -n -i 'batch|run.order|drift|covariat|combat' src/msdap/README.md src/msdap/examples src/msdap/inst -g '*.R' -g '*.Rmd' -g '*.md'` (exit 0)
  - `sed -n '145,172{=;p;}' src/msdap/doc/userguide.Rmd` (exit 0)
  - `grep -n '^' src/msdap/doc/custom_limma.Rmd` (exit 0)
  - `rg -n 'additional_variables|lmer|duplicateCorrelation|lmFit|model.matrix|rank|formula' src/msdap/R/stats_differential_abundance.R src/msdap/R/dea.R src/msdap/R/sample_metadata.R` (exit 0)
  - `rg -n 'removeBatchEffect|limma|customformula' src/msdap/NAMESPACE src/msdap/README.md src/msdap/doc/userguide.Rmd` (exit 0)
  - `grep -n '^' src/msdap/tests/testthat/test_dea_reproducibility.R` (exit 0)
  - `sed -n '710,805{=;p;}' src/msdap/R/sample_metadata.R` (exit 0)
  - `sed -n '394,474{=;p;};532,545{=;p;};612,653{=;p;}' src/msdap/R/stats_differential_abundance.R` (exit 0)
  - `sed -n '1,42{=;p;}' src/msdap/man/dea_algorithms.Rd` (exit 0)
  - `sed -n '83,118{=;p;}' src/msdap/tests/testthat/test_pipeline-vs-msqrob.R` (exit 0)
  - `rg -n -i 'limpa|10\.1093|smyth|confound|estimated|categorical' src/msdap/doc/intro.Rmd src/msdap/R/dea.R src/msdap/man/add_contrast.Rd src/msdap/README.md` (exit 0)
  - `rg -n 'de_msqrob_customformula|setup_contrasts|add_contrast' src/msdap/NAMESPACE` (exit 0)
  - `sed -n '251,269{=;p;}' src/msdap/R/dea.R` (exit 0)
  - `sed -n '37,46{=;p;}' src/msdap/man/add_contrast.Rd` (exit 0)
  - `sed -n '909,939{=;p;}' src/msdap/R/sample_metadata.R` (exit 0)
  - `sed -n '55,83{=;p;}' src/msdap/tests/testthat/test_pipeline-vs-msqrob.R` (exit 0)
  - `rg -n -i 'removebatcheffect|combat|run.order|injection.order|drift|ruv' src/msdap -g '*.R' -g '*.md' -g '*.Rmd' -g '*.Rd' -g '!**/images/**'` (exit 1)
  - `sed -n '127,144{=;p;};178,201{=;p;}' src/msdap/R/stats_differential_abundance.R` (exit 0)
  - `git -C src/msdap status --short` (exit 0)
  - `ls -l report.md` (exit 0)
  - `ruby -ryaml -e 'review = YAML.safe_load(File.read("report.md").split(/^---\s*$/)[1], permitted_classes: [Date]).fetch("qpda"); abort unless review.fetch("features").size == 3 && review.fetch("verdicts").size == 4' -rdate` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

MS-DAP accounts for batch through regression terms in differential abundance analysis. Matrix-level correction and a dedicated run-order drift method were not found. The review found gaps in the documentation of assumptions, batch retention in fallback fits, and testing against a known effect.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | Method references and examples are provided, but assumptions for batch adjustment are incomplete. See 1. |
| TEC-UNB-BIOLOGY | ✗ | Joint fitting preserves the condition contrast, but MSqRob and MSqRobSum can fall back to a fit without the requested batch term. See 2. |
| TEC-PRV-RAW | not claimed | Technical effects are fitted in the model, so no technically corrected matrix is produced. See 3. |
| TEC-STD-TEST | ✗ | The reviewed tests do not assert recovery of a known technical effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | not found | |
| technical effects handled as a model term | found | [`add_contrast()` / `setup_contrasts()` with `dea()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L255-L267), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/add_contrast.Rd#L42-L44). [`limma_wrapper()`](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L620-L632), [documentation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.Rmd#L138-L160). |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |

None.

# Details

## 1. TEC-STD-DOC: References and assumptions

The algorithm help cites limma, DEqMS, MSqRob, MSqRobSum and limpa. The custom limma vignette illustrates a fixed block term and points to the limma user guide. The batch guidance shows how to supply a cohort column but leaves out the conditions under which batch and biological effects can be estimated separately. The MSqRob source describes the fallback order, while the user-facing batch guidance gives no account of how the fallback affects interpretation of an adjusted contrast.

- [Algorithm references](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/man/dea_algorithms.Rd#L12-L27)
- [Batch guidance](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.Rmd#L152-L161)
- [Limma guide reference](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.Rmd#L25-L31)
- [Fixed block example](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.Rmd#L119-L160)
- [MSqRob fallback](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L413-L439)

## 2. TEC-UNB-BIOLOGY: Joint modelling and fallback

`add_contrast()` encodes the biological comparison as `condition` and includes the requested metadata in the same design matrix. It rejects an additional variable that is constant within both conditions, covering the simple case of a batch variable fully confounded with condition. The regression paths using the full design estimate the biological contrast and technical term in the same fit. The custom limma path can also estimate a common within-block correlation and pass it into the fit before evaluating contrasts.

The MSqRob and MSqRobSum design explicitly uses a condition-only formula as the last fallback. Thus the batch term is optional even after the user requests it. The returned per-protein statistics omit which formula was used, so users cannot identify unadjusted fallback results from that table.

- [Condition encoding and covariate check](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L730-L750)
- [Stored design and biological coefficient](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L784-L799)
- [Model dispatch](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/dea.R#L255-L267)
- [Custom limma fitting](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L620-L632)
- [MSqRob and MSqRobSum formulas and returned statistics](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L421-L472)

## 3. TEC-PRV-RAW: Raw and corrected values

The documented adjustment enters the differential abundance model. The custom limma wrapper fits the supplied matrix and returns contrast statistics or the fit object. No paired corrected intensity matrix is produced by this adjustment, so retaining raw intensities alongside technically corrected intensities is outside the capability offered here. The introduction describes acquisition order as sample metadata for QC.

- [Batch adjustment guidance](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.Rmd#L152-L161)
- [Fit and return values](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L620-L652)
- [Acquisition order and QC](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/intro.Rmd#L146-L146)

## 4. TEC-STD-TEST: Known technical effects

The MSqRob comparison test sets up a simple A/B contrast without a batch term and checks agreement for fold changes and p-values. The DEA reproducibility test compares repeated outputs. The custom limma vignette's validation also checks simple A/B equivalence. The blocked examples show how to specify models, with no assertion that the adjustment recovers an expected contrast in the presence of a known technical effect.

- [Comparison test setup](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L55-L77)
- [Comparison assertions](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_pipeline-vs-msqrob.R#L111-L117)
- [Reproducibility checks](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/tests/testthat/test_dea_reproducibility.R#L6-L28)
- [Blocked example](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.Rmd#L138-L165)
- [Vignette validation](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/custom_limma.Rmd#L254-L272)

# Defects noticed

- The user guide describes the batch variable as random for eBayes and DEqMS. Both receive the model matrix and call `lmFit()` with the batch columns as fixed effects. [User guide](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/doc/userguide.Rmd#L152-L161), [design matrix](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/sample_metadata.R#L784-L799), [eBayes fit](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L127-L144), [DEqMS fit](https://github.com/ftwkoopmans/msdap/blob/8af39053b3b0df82601ee63d75eda275b7cedf6a/R/stats_differential_abundance.R#L178-L201).

# Not run

- Runtime behavior, test outcomes, and dependency internals were not checked. The skill restricts the review to source in the pinned checkout. Harness version and accountable human author were not supplied.
