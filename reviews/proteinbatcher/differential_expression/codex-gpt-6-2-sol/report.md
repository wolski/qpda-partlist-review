---
title: "proteinbatcher — Differential expression: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex version unspecified / GPT-6)"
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
  harness: "Codex (version unspecified)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "The formula interface is documented, but the help omits residual assumptions and the result omits the fitted specification. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "Results include contrast estimates and confidence intervals, but omit per-feature observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✗"
      reason: "Per-contrast BH adjustment and the LDV/LDV rule are documented, but the effect of imputation on the fit and raw inference is not explained. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "Results retain the fitted assay and contrast labels, but carry no model specification or fit reference. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "Tests use exact and simulated condition effects, but do not assert recovery of the injected coefficients. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "Confidence bounds are reported, but their calibration for the imputed workflow is not documented or tested. See 6."
  features:
    - label: "differential-expression testing"
      status: "found"
      implementation: "test_limma_customized(); run_proteomics_pipeline()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L157-L180"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L62-L75"
    - label: "moderated t-test (limma or equivalent)"
      status: "found"
      implementation: "test_limma_customized(); run_proteomics_pipeline()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L112"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L54-L60"
    - label: "linear or mixed-effects models"
      status: "found"
      implementation: "test_limma_customized(); run_proteomics_pipeline()"
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L69-L95"
      documentation: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L35-L56"
    - label: "peptide-level models"
      status: "not found"
    - label: "Bayesian models"
      status: "not found"
  new_features: []
  defects:
    - summary: "The limma help lists diff and describes contrast prefixes. The result builder emits log2FC with the contrast as a suffix."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L126-L134"
    - summary: "The README describes blocking via colData(se)$block, while the configurable block_var defaults to donor_id."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L143"
    - summary: "The test for a missing blocking column omits the required label column and uses an unrestricted expect_error(), so it can pass at input validation before blocking is checked."
      evidence: "https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L119-L156"
  not_run:
    - "ProteinBatcher and its dependencies were not installed. Tests, examples, vignettes and builds were not executed under the source-only review protocol. Runtime results, empirical FDR and confidence-interval coverage were not verified."
    - "The accountable reviewer name, Codex harness version and skill revision were not provided."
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

qpda-review, from local plugin.

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Commands run, verbatim, with exit status:
  - `cat .agents/skills/qpda-review/SKILL.md && ls -la` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n 'differential_expression|Differential expression' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git init -q src/ProteinBatcher` (exit 0)
  - `git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35` (exit 0)
  - `sed -n '163,225p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `cat harness.log` (exit 0)
  - `git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD` (exit 0)
  - `rg -n -A 8 'RE1\.0|RE1\.4|RE4\.[2345]|RE7\.[01]|G5\.6' .agents/skills/qpda-review/references/standards` (exit 0)
  - `git -C src/ProteinBatcher rev-parse HEAD` (exit 0)
  - `rg --files src/ProteinBatcher` (exit 0)
  - `rg -in 'differential|limma|lmFit|t\.test|p\.adjust|contrast|lmer|bayes|MSstats' src/ProteinBatcher -g '*.R' -g '*.Rmd' -g '*.Rd' -g '*.md'` (exit 0)
  - `nl -ba src/ProteinBatcher/R/test_limma_helpers.R` (exit 0)
  - `nl -ba src/ProteinBatcher/R/Step2_DE_limma.R` (exit 0)
  - `nl -ba src/ProteinBatcher/man/test_limma_customized.Rd` (exit 0)
  - `nl -ba src/ProteinBatcher/tests/testthat/test-test_limma_customized.R` (exit 0)
  - `nl -ba src/ProteinBatcher/tests/testthat/test-block_var.R` (exit 0)
  - `rg -n 'eBayes|moderat|confidence|imput|log2FC|formula' src/ProteinBatcher/vignettes/Vignette.Rmd` (exit 0)
  - `rg -n 'peptide|bayes|lmFit|t\.test|lmer|coverage|recover|CI\.L' src/ProteinBatcher/R src/ProteinBatcher/tests src/ProteinBatcher/man src/ProteinBatcher/README.md` (exit 0)
  - `sed -n '48,86p;155,189p;255,282p;328,343p' src/ProteinBatcher/vignettes/Vignette.Rmd` (exit 0)
  - `rg -n '.*' src/ProteinBatcher/R/Step3_Organize_Output.R -g '*.R'` (exit 0)
  - `rg -n 'level|se_limma|return|imput' src/ProteinBatcher/R/Step6_Wrapper_Workflow.R` (exit 0)
  - `rg -n -A 35 'level %in%' src/ProteinBatcher/R/Wrapper_Imputation_helpers.R` (exit 0)
  - `rg -n 'codex|model|author' .agents -g '*.md' -m 2` (exit 0)
  - `rg -n '^' src/ProteinBatcher/vignettes/Vignette.Rmd -m 86` (exit 0)
  - `rg -n -A 53 'quant_table <- readQuantTable' src/ProteinBatcher/R/Wrapper_Imputation_helpers.R` (exit 0)
  - `rg -n 'imputation_map|condition|assay\(se\)' src/ProteinBatcher/R/Step1_Filter_Imputation.R` (exit 0)
  - `rg -n 'block|^' src/ProteinBatcher/README.md -m 50` (exit 0)
  - `rg -n 'expect_|rnorm' src/ProteinBatcher/tests/testthat/test-run_proteomics_pipeline.R src/ProteinBatcher/tests/testthat/test-pipeline_plots.R` (exit 0)
  - `rg -n '^' src/ProteinBatcher/R/Step6_Wrapper_Workflow.R -m 380` (exit 0)
  - `rg -n -A 18 'impute_se <- function' src/ProteinBatcher/R/Step1_Filter_Imputation.R` (exit 0)
  - `rg -n -A 15 'normalize_ldv|match.arg\(ldv_source' src/ProteinBatcher/R` (exit 0)
  - `rg -n '^' src/ProteinBatcher/R/Wrapper_Imputation_helpers.R -m 18` (exit 0)
  - `rg -n 'export.*(limma|pipeline)' src/ProteinBatcher/NAMESPACE` (exit 0)
  - `rg -n 'per-condition|per_condition' src/ProteinBatcher/R/Step1_Filter_Imputation.R src/ProteinBatcher/tests/testthat/test-test_limma_customized.R` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher fits protein-level limma models with empirical-Bayes moderation, optional interaction contrasts and optional blocking. It reports contrast estimates, confidence bounds and imputation-aware BH-adjusted p-values. The six criteria have gaps in model documentation, result fields, provenance, treatment of imputation, parameter recovery tests or uncertainty calibration.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | The formula interface is documented, but the help omits residual assumptions and the result omits the fitted specification. See 1. |
| DEA-STD-OUTPUT | ✗ | Results include contrast estimates and confidence intervals, but omit per-feature observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✗ | Per-contrast BH adjustment and the LDV/LDV rule are documented, but the effect of imputation on the fit and raw inference is not explained. See 3. |
| DEA-PRV-INPUT | ✗ | Results retain the fitted assay and contrast labels, but carry no model specification or fit reference. See 4. |
| DEA-STD-TEST | ✗ | Tests use exact and simulated condition effects, but do not assert recovery of the injected coefficients. See 5. |
| DEA-UNC-REPORT | ✗ | Confidence bounds are reported, but their calibration for the imputed workflow is not documented or tested. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [`test_limma_customized()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L157-L180), [`run_proteomics_pipeline()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L302-L311), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L62-L75) |
| moderated t-test (limma or equivalent) | found | [`test_limma_customized()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L112), [`run_proteomics_pipeline()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L302-L311), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L54-L60) |
| linear or mixed-effects models | found | [`test_limma_customized()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L69-L95), [`run_proteomics_pipeline()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L302-L311), [documentation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L35-L56) |
| peptide-level models | not found |  |
| Bayesian models | not found |  |

New features (no row yet):

none

# Details

## 1. DEA-STD-SPEC: Model specification and assumptions

The help documents a formula interface, a reference condition, a paired-design term and optional within-block correlation. The fit uses a design matrix built from sample metadata. The help describes required inputs and design options, but does not describe the linear model's residual assumptions or the implications of violating them. The effective formula, design matrix and fitted model are local to the fit. The returned object adds statistics to feature metadata.

- [Formula, reference level, pairing, blocking and return value](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L35-L68)
- [Design matrix and optional consensus correlation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L69-L95)
- [Model specification used locally and result returned](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L144-L180)

## 2. DEA-STD-OUTPUT: Coefficients, intervals and observation counts

The contrast table requests confidence intervals from limma and appends log2 fold-change estimates, lower and upper confidence bounds, and raw and adjusted p-values. The documented return has no per-feature count of observations used in the fit.

- [Documented contrast statistics](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)
- [Interval request and complete set of exported columns](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L110-L134)

## 3. DEA-UNB-MULTIPLE: Multiple testing and influence of imputation

The pipeline uses condition labels before testing for filtering and imputation. The testing entry point fits the supplied assay, including imputed values, and aggregates the imputation map by condition. The contrast code calls empirical-Bayes moderation and obtains raw p-values before using the imputation flags. It then applies Benjamini–Hochberg adjustment within each contrast to the eligible features, leaving adjusted p-values missing for features flagged LDV in both selected groups. The help describes the exclusion from adjustment. It does not explain how mean imputation or retained LDV values can affect effect estimates, variance moderation, or raw test statistics.

- [Preprocessing and handoff of the imputed assay](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L310)
- [Condition labels and assay used for fitting](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L157-L168)
- [Condition-wise aggregation of imputation flags](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L34-L44)
- [Moderation, raw statistics and subsequent BH adjustment](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L133)
- [Documented LDV/LDV rule and output statistics](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L70-L93)

## 4. DEA-PRV-INPUT: Result provenance

The direct result adds contrast-suffixed statistics to the same feature rows by identifier. The assay and sample metadata remain in the returned `SummarizedExperiment`. The pipeline also keeps the input assay for the selected rows in contrast-keyed effect objects. Neither return records the effective design, the fitted object or a link to the fit that produced each result.

- [Contrast suffixes and join by feature identifier](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L126-L159)
- [Direct result construction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L157-L180)
- [Contrast-keyed subsets retain all sample columns](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step3_Organize_Output.R#L103-L140)
- [Pipeline return fields](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L371)

## 5. DEA-STD-TEST: Known relationships and parameter recovery

The exact two-protein fixture has a known difference for `p1`, but the test asserts the presence of adjusted p-value columns and checks only that `p2` has a missing or nonsignificant adjusted p-value. The blocking fixture adds a known effect of 3 to noisy data. Its assertions cover the object class and presence of a result column. The packaged-data test checks output structure and the range of finite adjusted p-values. These tests provide no quantitative coefficient recovery assertion or explicit rejection check for exactly related predictors.

- [Exact fixture and adjusted p-value assertion](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L158-L216)
- [Simulated fixture with a known added effect](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L4-L21)
- [Blocking fit assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L48-L71)
- [Packaged-data assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L68-L116)

## 6. DEA-UNC-REPORT: Uncertainty reporting and calibration

The help identifies the confidence bounds, and the wrapper delegates their construction to limma using `confint = TRUE` on the moderated fit. The package help does not state the nominal level or discuss coverage after imputation. The inspected tests cover result shape, adjusted p-value range and LDV/LDV significance, with no assertion about the reported intervals or their coverage.

- [Documented interval fields](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)
- [Moderated fit and confidence-bound extraction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L104-L132)
- [Output and p-value assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L68-L116)
- [Imputation-aware FDR assertion](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L194-L216)

The documented workflow uses a protein-level assay, and the DIA import path rejects non-protein levels. The generic assay fit has no peptide-specific model. The vignette describes limma's empirical-Bayes moderation, which is recorded under the moderated t-test feature.

- [Documented assay level](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L19-L27)
- [DIA import level check](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L517-L549)
- [Empirical-Bayes moderation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L54-L60)

# Defects noticed

- The limma help lists `diff` and describes contrast prefixes. The result builder emits `log2FC` with the contrast as a suffix. [Evidence](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L126-L134), [corresponding source](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93).
- The README describes blocking via `colData(se)$block`, while the configurable `block_var` defaults to `donor_id`. [Evidence](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L143), [corresponding source](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L41-L43).
- The test for a missing blocking column omits the required `label` column and uses an unrestricted `expect_error()`, so it can pass at input validation before blocking is checked. [Evidence](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L119-L156), [corresponding source](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L17-L28).

# Not run

- ProteinBatcher and its dependencies were not installed. Tests, examples, vignettes and builds were not executed under the source-only review protocol. Runtime results, empirical FDR and confidence-interval coverage were not verified.
- The accountable reviewer name, Codex harness version and skill revision were not provided.
