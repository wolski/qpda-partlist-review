---
title: "proteinbatcher — Technical-effect correction: adversary review"
author: "QPDA automated review (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "The package documents the limma workflow but supplies no primary reference for it. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "The documented design fits technical factors alongside condition on the input assay. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "disputed"
      reason: "The pipeline retains imported values but produces no corrected values to keep alongside them. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "The cited tests exercise batch and blocking without checking a known technical effect. See 4."
  feature_checks:
    - label: "technical effects handled as a model term"
      outcome: "confirmed"
      reason: "The exported entry points fit technical covariates and configurable blocks as documented. See 5."
  not_run:
    - "ProteinBatcher, its tests and examples, and vignette rendering were not run under the source-only review rule. Runtime numerical behavior and test pass/fail were therefore unverified."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: technical_effects
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".
>

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Session read:
  - The reviewer read the review skill, part list, report template and general standards. The session records `git init`, shallow `git fetch`, detached `git checkout`, and `git rev-parse HEAD`, which returned the requested SHA. The reviewer used `ls`, `find`, and `wc` to inventory the checkout.
  - The reviewer opened `README.md`, `DESCRIPTION`, `NEWS.md`, `NAMESPACE`, `R/Step2_DE_limma.R`, `R/Step6_Wrapper_Workflow.R`, `R/test_limma_helpers.R`, `R/Wrapper_Imputation_helpers.R`, lines 30–60 of `R/MzTab_reader.R`, `vignettes/Vignette.Rmd`, lines 70–110 of `man/test_limma_customized.Rd`, and the cited ranges of `tests/testthat/test-test_limma_customized.R`, `tests/testthat/test-block_var.R`, and `tests/testthat/test-optional_columns.R`. The session also shows `grep` searches for technical effects, references, and known-effect tests, including selected lines from `tests/testthat/test-run_proteomics_pipeline.R`.
  - The reviewer checked pi and skill repository metadata, wrote and edited `report.md`, and used Python and Ruby for YAML validation. The initial validation attempts failed, and the final Ruby check succeeded after the indentation fix. The session shows source inspection only for ProteinBatcher. The report's test descriptions refer to what the test files exercise.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

Three verdicts are confirmed and one is disputed. The single found feature is confirmed, with zero false feature claims.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | The package documents the limma workflow but supplies no primary reference for it. See 1. |
| TEC-UNB-BIOLOGY | ✓ | confirmed | The documented design fits technical factors alongside condition on the input assay. See 2. |
| TEC-PRV-RAW | ✓ | disputed | The pipeline retains imported values but produces no corrected values to keep alongside them. See 3. |
| TEC-STD-TEST | ✗ | confirmed | The cited tests exercise batch and blocking without checking a known technical effect. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a model term | confirmed | The exported entry points fit technical covariates and configurable blocks as documented. See 5. |

# Details

## 1. TEC-STD-DOC: primary reference missing

The reviewer opened each cited source range. The package description, function help, wrapper documentation, and vignette describe the model and its controls. The limma links point to function help. The vignette explains why its balanced example can estimate the interaction, and the wrapper describes when to use a known blocking factor. Those passages provide some design guidance. The package documentation search found no primary literature reference for the methods, which is sufficient to confirm the negative verdict under the criterion and G1.0 even with that guidance under G1.3.

- [limma help links](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L73-L76)
- [Wrapper documentation for pairing and blocking](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L88-L115)
- [Vignette on balance and estimability](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L192-L218)

## 2. TEC-UNB-BIOLOGY: technical effects enter the inference model

The reviewer opened the entry point, helpers, and wrapper. The documented batch example includes condition and batch in the same model matrix. Pairing adds a replicate term to the supplied formula when needed, and configurable blocking passes a consensus within-block correlation to the fit. The assay goes directly into limma. This satisfies the criterion's explicit model-term option. The example's joint fit supports adjustment for its design, and the cited evidence establishes no guarantee for arbitrary confounded designs.

- [Assay, design and fit](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L163)
- [Design matrix and block-aware fitting](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L66-L95)
- [Wrapper forwarding](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L305-L311)

## 3. TEC-PRV-RAW: no pair of corrected and uncorrected values

The reviewer opened every cited range for this verdict. The direct fitting function appends differential results to row metadata. The wrapper returns the imported, filtered and imputed objects and the fitted effects. The claim that imported data are retained is supported. The criterion explicitly requires uncorrected values alongside corrected values. The model returns statistics and produces no technical-effect-corrected intensity matrix, so the preservation criterion is inapplicable to this design and the affirmative verdict overstates the evidence. Filtering and imputation are separate steps, and the fitted assay comes from the imputed object.

- [Filtering, imputation and differential testing](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L311)
- [Wrapper return list](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L370)
- [Vignette on the returned objects](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L259-L269)
- [Differential results appended to row metadata](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L165-L180)

## 4. TEC-STD-TEST: known technical effects are absent from the assertions

The reviewer opened both cited test files, including the blocking error cases. The extdata test checks output shape and naming, and checks that finite adjusted p-values are in range. The blocking fixture adds a condition offset without adding a block-specific offset or correlation. The p-value-column assertion applies to the donor-block case. The custom batch-block case checks the output class. Searches for other batch-aware fixtures and assertions found pipeline coverage for output structure and plots, with no expected result tied to a known technical effect. The negative verdict is supported under G5.4 and G5.6.

- [Batch interaction test](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L51-L116)
- [Blocking fixture and assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L7-L95)
- [Blocking validation tests](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L100-L145)

## 5. technical effects handled as a model term: documented and reachable

The vignette describes using a batch covariate and choosing which factors enter the model. The function help describes pairing and correlation-aware blocking, and the wrapper documentation names batch as a possible blocking column. All cited implementation ranges support the claim. The wrapper forwards the configuration to the differential-testing function, which builds the design and fits either ordinary or blocked limma to the assay. The annotation requirements called out in the report are inconsistent across the wrapper documentation, vignette, changelog and validator test. That inconsistency does not affect the feature's availability when the model has the relevant annotation.

- [Vignette on batch covariates and model controls](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L144-L169)
- [Function help on pairing and blocking](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L77-L82)
- [Wrapper documentation for the configurable block](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L88-L115)
- [Wrapper call to the differential-testing entry point](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L305-L311)
- [Model matrix and blocked fit](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L66-L95)
- [Changelog on optional columns](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NEWS.md#L5-L16)
- [Validator test with only the four required columns](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-optional_columns.R#L8-L39)

# Not run

- ProteinBatcher, its tests and examples, and vignette rendering were not run under the source-only review rule. Runtime numerical behavior and test pass/fail were therefore unverified.
