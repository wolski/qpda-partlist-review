---
title: "normalyzerde — Differential expression: AI-assisted part review"
author: "Unspecified (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: normalyzerde
  part: differential_expression
  components:
    - name: NormalyzerDE
      repository: https://github.com/ComputationalProteomics/NormalyzerDE
      version: 172959e0bd190b656dd78f94e7cf3799df61f06d
      commit: 172959e0bd190b656dd78f94e7cf3799df61f06d
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "✗"
      reason: "The interface documents design fields and method choices but omits a formula interface, full assumptions and a returned model specification. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "✗"
      reason: "Results include contrast log2 fold changes but omit coefficient uncertainty and per-feature observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "✓"
      reason: "Benjamini–Hochberg adjustment is documented and applied per contrast, and the DE workflow does not impute. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "✗"
      reason: "The output links contrast results to expression rows but does not retain the fitted model or method identifier. See 4."
    - criterion: DEA-STD-TEST
      verdict: "✗"
      reason: "Welch checks known mean differences, while limma checks fixture outputs without exact or simulated coefficient recovery. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "✗"
      reason: "The documented output reports p-values and effect estimates without standard errors, degrees of freedom or confidence intervals. See 6."
  features:
    - label: differential-expression testing
      status: "found"
      implementation: "normalyzerDE(), calculateContrasts()"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L301-L316"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L80-L99"
    - label: moderated t-test (limma or equivalent)
      status: "found"
      implementation: "normalyzerDE(), calculateContrasts() (type = \"limma\" or \"limma_intensity\")"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L300-L316"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L46-L48"
    - label: linear or mixed-effects models
      status: "found"
      implementation: "normalyzerDE(), calculateContrasts() (limma fixed-effects model, optional batchCol)"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L250-L261"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L38-L55"
    - label: peptide-level models
      status: "not found"
    - label: Bayesian models
      status: "not found"
  new_features:
    - label: Welch two-sample t-test
      implementation: "normalyzerDE(), calculateContrasts() (type = \"welch\")"
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L415"
      documentation: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L46-L48"
  defects:
    - summary: "The vignette abstract lists ANOVA as a differential-expression option, but the documented pairwise entry point offers Welch and two limma modes."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L294-L320"
    - summary: "The documented batch option assigns a factor to an S4 slot declared numeric."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L221-L230"
    - summary: "The class source documents filteredDataMat, filteringContrast and contrasts as slots, but its declaration omits them and declares comparisons instead."
      evidence: "https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L8-L37"
  not_run:
    - "Package installation, examples, tests, and runtime output checks were not run under the skill’s source-only review rule."
    - "Calibration of uncertainty and runtime effects of the observed source discrepancies were not checked by execution."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: normalyzerde
> Part: differential_expression
> Components, each to be cloned at the given version:
> - NormalyzerDE: https://github.com/ComputationalProteomics/NormalyzerDE at 172959e0bd190b656dd78f94e7cf3799df61f06d
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: NormalyzerDE at `172959e0bd190b656dd78f94e7cf3799df61f06d`.
- Commands run, with exit status:
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `git init -q src/NormalyzerDE` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 95 'id: differential_expression' .agents/skills/qpda-review/references/partlist.yaml` (exit 0)
  - `git -C src/NormalyzerDE fetch -q --depth 1 https://github.com/ComputationalProteomics/NormalyzerDE 172959e0bd190b656dd78f94e7cf3799df61f06d` (exit 0)
  - `rg -n -A 6 'RE(1\.[04]|4\.[2345]|7\.[01])|G5\.6' .agents/skills/qpda-review/references/standards` (exit 0)
  - `head -25 harness.log` (exit 0)
  - `git -C src/NormalyzerDE checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/NormalyzerDE rev-parse HEAD` (exit 0)
  - `rg --files src/NormalyzerDE` (exit 0)
  - `rg -in 'limma|welch|anova|bayes|imput|peptide.level|differential expression' src/NormalyzerDE -g '*.R' -g '*.Rd' -g '*.Rmd' -g '*.md'` (exit 0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerStatistics.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/NormalyzerDE.R` (exit 0)
  - `nl -ba src/NormalyzerDE/R/calculateStatistics.R` (exit 0)
  - `nl -ba src/NormalyzerDE/tests/testthat/test_calculateStatistics.R` (exit 0)
  - `nl -ba src/NormalyzerDE/man/normalyzerDE.Rd` (exit 0)
  - `nl -ba src/NormalyzerDE/vignettes/vignette.Rmd` (exit 0)
  - `nl -ba src/NormalyzerDE/NAMESPACE` (exit 0)
  - `nl -ba src/NormalyzerDE/README.md` (exit 0)
  - `git -C src/NormalyzerDE status --short` (exit 0)
  - `rg -n -i 'peptid|imput|uncertainty|confidence interval|p.adjust|end.to.end|normalyzerDE\(' src/NormalyzerDE/vignettes src/NormalyzerDE/tests src/NormalyzerDE/README.md` (exit 0)
  - `rg -n -A 33 '^filterLowRep <-|^getRowNAFilterContrast <-' src/NormalyzerDE/R/utils.R` (exit 0)
  - `rg -n -A 48 '^calculateANOVAPValues <-' src/NormalyzerDE/R/analyzeResults.R` (exit 0)
  - `rg -n 'includeAnovaP|writeNormalizedDatasets' src/NormalyzerDE/R/NormalyzerDE.R` (exit 0)
  - `nl -ba src/NormalyzerDE/man/calculateContrasts.Rd` (exit 0)
  - `codex --version` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

NormalyzerDE tests pairwise contrasts with limma moderated tests or Welch tests and reports log2 fold changes with Benjamini–Hochberg adjusted p-values. The review found gaps in model and input provenance, coefficient uncertainty and observation counts, and tests of parameter recovery for limma.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | ✗ | The interface documents design fields and method choices but omits a formula interface, full assumptions and a returned model specification. See 1. |
| DEA-STD-OUTPUT | ✗ | Results include contrast log2 fold changes but omit coefficient uncertainty and per-feature observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✓ | Benjamini–Hochberg adjustment is documented and applied per contrast, and the DE workflow does not impute. See 3. |
| DEA-PRV-INPUT | ✗ | The output links contrast results to expression rows but does not retain the fitted model or method identifier. See 4. |
| DEA-STD-TEST | ✗ | Welch checks known mean differences, while limma checks fixture outputs without exact or simulated coefficient recovery. See 5. |
| DEA-UNC-REPORT | ✗ | The documented output reports p-values and effect estimates without standard errors, degrees of freedom or confidence intervals. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | found | [normalyzerDE(), calculateContrasts()](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L301-L316), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L80-L99) |
| moderated t-test (limma or equivalent) | found | [normalyzerDE(), calculateContrasts() (type = "limma" or "limma_intensity")](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L300-L316), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L46-L48) |
| linear or mixed-effects models | found | [normalyzerDE(), calculateContrasts() (limma fixed-effects model, optional batchCol)](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L250-L261), [documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L38-L55) |
| peptide-level models | not found | |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| Welch two-sample t-test | [normalyzerDE(), calculateContrasts() (type = "welch")](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L415) |

# Details

## 1. DEA-STD-SPEC: Model specification

The help describes condition contrasts, optional batch adjustment, log transformation and the choice of test. The limma formulas are constructed internally as `~0 + Variable` and `~0 + Variable + Batch` using factor-coded conditions and batches. Users supply design columns and contrast strings. The help provides no formula interface or rationale for its omission and does not describe the full model assumptions or the consequences of violating them. The statistics object and exported results do not retain the fitted formula or design matrix (RE1.0, RE1.4, RE4.4).

- [Documented options](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L31-L61)
- [Internal model formulas](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L368-L385)
- [Statistics object fields](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L37)
- [Export path](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L301-L316)

The row-wise fit works on a generic expression matrix. The reviewed DE interfaces specify no peptide-specific model or peptide-to-protein structure. Empirical Bayes variance moderation is recorded under the moderated t-test row.

- [Inputs](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L31-L61)
- [Empirical Bayes variance moderation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L418-L433)

## 2. DEA-STD-OUTPUT: Coefficient and observation summaries

`calculateContrasts()` retains raw and adjusted p-values, average expression and log2 fold changes. The latter are the limma contrast coefficients or the difference in group means for Welch. The object and exported table omit standard errors, confidence intervals and per-feature observation counts (RE4.2, RE4.3, RE4.5). `leastRepCount` is an input filter threshold.

- [Welch and limma summaries](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L433)
- [Stored result measures](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L322-L333)
- [Table construction](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L109)

## 3. DEA-UNB-MULTIPLE: Multiplicity and missing values

The help identifies the adjustment as Benjamini–Hochberg. Within each contrast, Welch explicitly applies `p.adjust(..., method="BH")` across features and limma uses the default adjustment in `topTable()` and retains `adj.P.Val`. The contrast loop performs these adjustments separately. Condition labels enter the replicate filter before testing, with condition–batch combinations used when a batch is supplied. The filter counts existing nonmissing values and subsets rows. Welch requires two nonmissing observations per side and limma receives the filtered matrix. Optional technical-replicate averaging uses available values. There is no imputation in the DE workflow, and its entry points accept no mask identifying externally imputed values.

- [Adjustment documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/normalyzerDE.Rd#L65-L69)
- [Condition-aware filtering and fit](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L216-L260)
- [Replicate count implementation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/utils.R#L186-L203)
- [Per-contrast dispatch](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L268-L325)
- [P-value adjustments](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L433)
- [Technical-replicate averaging](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L32-L60)

## 4. DEA-PRV-INPUT: Result provenance

The stepwise object retains the expression matrix and sample design, and `calculateContrasts()` stores the comparisons and results keyed by contrast. The TSV combines annotations, contrast-labelled result columns and the expression values used as input to the testing stage. Neither output records `type`, the fitted model or design matrix, or the filter settings needed to reconstruct which rows were submitted to the fit. The TSV also omits the sample design.

- [Stored data and design](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L65)
- [Contrast registration](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L218-L238)
- [Result keys](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L322-L333)
- [TSV assembly](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L79-L109)
- [Pipeline export](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerDE.R#L296-L316)

## 5. DEA-STD-TEST: Parameter recovery tests

The constructed Welch fixture checks expected group-mean differences and p-values, including an undefined p-value for a constant row. The limma tests with and without batch adjustment fit package example data and compare fold changes and average expression against fixed reference outputs. The limma p-value and adjusted p-value checks are commented out in both cases. The limma fixtures do not exercise recovery under a known generating model or exact predictor–response relationship, leaving the model-test criterion unmet (RE7.0, RE7.1, G5.6).

- [Constructed Welch test](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L207-L229)
- [Limma example-data fixture and assertions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L231-L272)
- [Batch-adjusted limma fixture and assertions](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/tests/testthat/test_calculateStatistics.R#L274-L316)

## 6. DEA-UNC-REPORT: Uncertainty reporting

The user-facing output documents and exports raw and adjusted p-values, log2 fold changes and average expression. Welch extracts a p-value from `t.test()` and limma extracts selected `topTable()` columns. The output does not expose standard errors, degrees of freedom or confidence intervals, and the reviewed documentation and tests provide no calibration for such reported measures.

- [Documented table fields](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L63-L72)
- [Test outputs selected for storage](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L388-L433)
- [Result table construction](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/calculateStatistics.R#L94-L109)

# Defects noticed

- The vignette abstract lists ANOVA as a differential-expression option, but the documented pairwise entry point offers Welch and two limma modes. [Source](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L294-L320), [Declaration or documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/vignettes/vignette.Rmd#L5-L7)
- The documented batch option assigns a factor to an S4 slot declared numeric. [Source](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L221-L230), [Declaration or documentation](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L22-L37), [Documented batch example](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/man/calculateContrasts.Rd#L49-L61)
- The class source documents filteredDataMat, filteringContrast and contrasts as slots, but its declaration omits them and declares comparisons instead. [Source](https://github.com/ComputationalProteomics/NormalyzerDE/blob/172959e0bd190b656dd78f94e7cf3799df61f06d/R/NormalyzerStatistics.R#L8-L37)

# Not run

- Package installation, examples, tests, and runtime output checks were not run under the skill’s source-only review rule.
- Calibration of uncertainty and runtime effects of the observed source discrepancies were not checked by execution.
