---
title: "proteinbatcher — Differential expression: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "The formula is documented and used for fitting, but the returned results omit the model specification. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "The result contains contrast coefficients and interval bounds but supplies no per-feature observation count. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "disputed"
      reason: "The cited documentation explains imputation’s effect on BH adjustment but leaves its influence on the underlying test statistics undocumented. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "The assay and contrast label travel with the results, while the fitted model specification is absent. See 4."
    - criterion: DEA-STD-TEST
      outcome: "confirmed"
      reason: "The noiseless LDV fixture checks an adjustment outcome and contains no assertion that recovers the known coefficient. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "confirmed"
      reason: "Interval bounds are returned and named in the help, which gives neither their confidence level nor their calibration. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "The documented entry point fits and tests user-specified abundance contrasts and is called by the pipeline. See 7."
    - label: moderated t-test (limma or equivalent)
      outcome: "confirmed"
      reason: "The contrast helper applies limma empirical-Bayes moderation before extracting results for each contrast. See 8."
    - label: linear or mixed-effects models
      outcome: "confirmed"
      reason: "The assay is fitted with limma linear models, with an optional within-block correlation estimate. See 9."
    - label: imputation-aware multiple-testing correction
      outcome: "confirmed"
      reason: "The helper applies BH to the retained per-contrast family after excluding LDV/LDV rows. See 10."
  not_run:
    - "ProteinBatcher and its dependencies were not installed or executed. Runtime results, test outcomes, interval coverage and achieved FDR were not checked."
    - "The dependency’s exact topTable output schema and interval defaults were not checked. The review used the columns copied into ProteinBatcher’s own result."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteinbatcher
> Part: differential_expression
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Session read:
  - The reviewer opened the review skill, part list, report template, and regression and general standards.
  - The shell initialized, fetched and checked out ProteinBatcher, verified HEAD, listed repository and test directories, and checked the remote, latest commit and working tree status.
  - Repository reads included `DESCRIPTION`, `README.md`, `NAMESPACE`, `NEWS.md`, `vignettes/Vignette.Rmd`, `man/test_limma_customized.Rd` and lines 100–220 of `man/run_proteomics_pipeline.Rd`. Source reads included `R/Step2_DE_limma.R`, `R/test_limma_helpers.R`, `R/Step6_Wrapper_Workflow.R`, `R/Step3_Organize_Output.R` and `R/Volcano_helpers.R`.
  - Test source reads under `tests/testthat` covered `test-test_limma_customized.R`, `test-block_var.R`, `test-.pp_organize_effects.R`, `test-optional_columns.R`, `test-run_proteomics_pipeline.R` and `test-pipeline_plots.R`. Searches covered assumptions, formula and metadata, and distribution and moderation terms. Successful command outputs include every report-cited range.
  - The reviewer inspected the harness environment, version and date, wrote and reread `report.md`, and checked its links and file presence. Python YAML validation failed because PyYAML was absent, and Ruby YAML validation succeeded. The recorded actions corroborate the report’s claimed source inspections and Git commands.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Five verdicts are confirmed and one is disputed. All four feature claims are confirmed, with zero false claims. The session shows no installation or execution of ProteinBatcher.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | The formula is documented and used for fitting, but the returned results omit the model specification. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | The result contains contrast coefficients and interval bounds but supplies no per-feature observation count. See 2. |
| DEA-UNB-MULTIPLE | ✓ | disputed | The cited documentation explains imputation’s effect on BH adjustment but leaves its influence on the underlying test statistics undocumented. See 3. |
| DEA-PRV-INPUT | ✗ | confirmed | The assay and contrast label travel with the results, while the fitted model specification is absent. See 4. |
| DEA-STD-TEST | ✗ | confirmed | The noiseless LDV fixture checks an adjustment outcome and contains no assertion that recovers the known coefficient. See 5. |
| DEA-UNC-REPORT | ✗ | confirmed | Interval bounds are returned and named in the help, which gives neither their confidence level nor their calibration. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | The documented entry point fits and tests user-specified abundance contrasts and is called by the pipeline. See 7. |
| moderated t-test (limma or equivalent) | confirmed | The contrast helper applies limma empirical-Bayes moderation before extracting results for each contrast. See 8. |
| linear or mixed-effects models | confirmed | The assay is fitted with limma linear models, with an optional within-block correlation estimate. See 9. |
| imputation-aware multiple-testing correction | confirmed | The helper applies BH to the retained per-contrast family after excluding LDV/LDV rows. See 10. |

# Details

## 1. DEA-STD-SPEC: Model specification and assumptions

The formula interface satisfies RE1.0. The help describes the expected condition column, releveling and optional pairing. Those input requirements do not explain the statistical assumptions or the consequences of violating them under RE1.4. The low-level function returns the input object with augmented row data, and the wrapper returns assays and organized effects without a model specification (RE4.4). The vignette passage names the modelling and moderation methods. The session contains all six cited ranges.

- [Formula argument](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L35-L39)
- [Formula, fit and return](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L181)
- [Wrapper return](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L361-L371)
- [Modelling overview](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L56-L60)

## 2. DEA-STD-OUTPUT: Observation counts

The output block copies `logFC` as `log2FC` and copies the interval bounds, satisfying the result-content requirements of RE4.2 and RE4.3. It supplies no observation count or equivalent accessor under RE4.5. The help lists the fold-change estimate as `diff`. The volcano exporter selects fold change, a transformed p-value and significance. Both cited ranges and the export helper appear in the session output.

- [Returned columns](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L128-L134)
- [Documented result fields](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)
- [Volcano export fields](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Volcano_helpers.R#L101-L111)

## 3. DEA-UNB-MULTIPLE: Multiple testing and imputation

The README and help describe the risk of artificial significance for LDV/LDV and the decision to exclude those rows from BH. Both passages were opened. The code fits the imputed assay, moderates the contrasts, and extracts raw p-values before applying the imputation mask to the adjustment. It continues to return the resulting fold change, interval and raw p-value. The positive verdict establishes the multiple-testing requirement. The second requirement asks for documentation of imputation’s influence on the test statistics themselves, and the cited material describes the downstream significance decision without explaining the influence on the limma statistics.

- [Documented BH policy](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L33-L36)
- [Help on the exclusion](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L70-L75)
- [Assay passed to the fit](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L157-L169)
- [Moderation, raw inference and BH adjustment](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L134)

## 4. DEA-PRV-INPUT: Model, contrast and input provenance

The shared container preserves the feature’s input assay row and the output column names encode the contrast. The wrapper’s organized results also select rows from the fitted container and preserve their assays. Neither path records the effective design or fitted model, so the result lacks the required link to the model. The session contains both cited ranges.

- [Result names](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L126-L134)
- [Input assay and returned object](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L159-L180)
- [Effect object slicing](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step3_Organize_Output.R#L103-L118)

## 5. DEA-STD-TEST: Parameter recovery

RE7.0 and RE7.1 concern exact relationships, and G5.6 concerns recovery of known parameters. The report’s cited tests were opened. Its wording about noiseless tests is too broad: the LDV fixture supplies exact group levels and a known contrast for `p1`. Its assertions concern the presence of an adjusted-p column and the adjusted result for `p2`. No assertion checks the known `p1` coefficient. The extdata, blocking and pipeline cases exercise structure or errors, and the effect organization tests use prefilled statistics. The lack of a recovery assertion supports the negative verdict.

- [Extdata assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L57-L117)
- [Noiseless fixture and assertions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-test_limma_customized.R#L158-L216)
- [Blocking errors](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-block_var.R#L100-L145)

## 6. DEA-UNC-REPORT: Uncertainty reporting

Both cited ranges were opened. The implementation requests intervals from limma after empirical-Bayes moderation and returns their endpoints. The help labels the bounds and leaves their confidence level and construction unspecified. The vignette names moderation but does not explain its connection to interval calibration. The result omits standard errors and degrees of freedom. The calibration and documentation gap sustains the negative verdict on its own.

- [Moderation and interval extraction](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L104-L134)
- [Documented interval fields](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L84-L93)

## 7. differential-expression testing: Differential testing entry point

The cited implementation fits the assay and writes the main and optional interaction results to row data. The help describes those same operations. The wrapper calls the function with its formula and contrasts.

- [Testing entry point](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step2_DE_limma.R#L138-L181)
- [Help description](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/test_limma_customized.Rd#L62-L69)
- [Pipeline call](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L302-L311)

## 8. moderated t-test (limma or equivalent): Empirical-Bayes moderation

The helper applies `eBayes` to the contrast fit and calls `topTable` for each named coefficient. The vignette identifies limma empirical-Bayes moderation as part of ProteinBatcher’s design.

- [Moderated contrast fit](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L144)
- [Vignette description](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L58-L60)

## 9. linear or mixed-effects models: Linear model fitting

The caller builds the design and invokes `.tl_fit_limma()`. The cited helper uses `lmFit` both with and without a block correlation estimated by `duplicateCorrelation`. The vignette documents these linear and correlation-aware models. Linear modelling satisfies the feature row.

- [Model helper](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L95)
- [Vignette description](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L56-L60)

## 10. imputation-aware multiple-testing correction: Imputation-aware BH family

The adjustment starts with missing values and fills BH-adjusted results only for retained rows. A condition receives the LDV label when any sample in it was marked LDV for the feature. The README explicitly describes the exclusion rule. The proposed label is neutral and describes a specific adjustment policy beyond the five differential-expression feature rows, which cover testing and model types.

- [Condition-level imputation labels](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L31-L45)
- [Adjustment implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L100-L124)
- [README description](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L36)

The report’s existing README discrepancy is supported. The README names a fixed `block` column, while the model helper uses the caller’s `block_var` with a default of `donor_id`. The release notes describe that change.

- [README blocking claim](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L41-L43)
- [Blocking implementation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L79-L95)
- [Release notes](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NEWS.md#L11-L16)

# Not run

- ProteinBatcher and its dependencies were not installed or executed. Runtime results, test outcomes, interval coverage and achieved FDR were not checked.
- The dependency’s exact topTable output schema and interval defaults were not checked. The review used the columns copied into ProteinBatcher’s own result.
