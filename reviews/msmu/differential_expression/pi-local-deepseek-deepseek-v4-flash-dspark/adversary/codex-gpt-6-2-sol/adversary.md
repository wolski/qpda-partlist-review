---
title: "msmu — Differential expression: adversary review"
author: "wolski (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "disputed"
      reason: "The cited assumptions range covers missingness, while the log2 requirement is in a separate citation. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "disputed"
      reason: "The cited fit return has three values and does not include q_value. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "disputed"
      reason: "The cited missingness section omits correction options, and selectable layers can contain imputed inputs. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "disputed"
      reason: "The input history links a hash of DeaResult to the call parameters and input hashes. See 4."
    - criterion: DEA-STD-TEST
      outcome: "disputed"
      reason: "The cited edge-case range shows the too-few-samples case, with low coverage and unknown levels tested elsewhere. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "disputed"
      reason: "The cited fit range omits the df calculation and returns no adjusted q-value. See 6."
  feature_checks:
    - label: "differential-expression testing"
      outcome: "confirmed"
      reason: "The exported run_de entry point executes a condition or contrast comparison. See 7."
    - label: "moderated t-test (limma or equivalent)"
      outcome: "confirmed"
      reason: "The limma fitter uses inmoose squeezeVar and posterior variance to compute moderated t. See 8."
    - label: "linear or mixed-effects models"
      outcome: "confirmed"
      reason: "The limma path fits linear models with optional interaction and covariate terms. See 9."
    - label: "label-permutation test"
      outcome: "confirmed"
      reason: "The permutation engine implements a distinct null-generation method with empirical FDR as its automatic correction. See 10."
  not_run:
    - "Runtime reproduction, tests, examples and builds were not run under the source-only review rules."
    - "The generated docs/reference/tl/run_de.md is absent from the checkout. The source docstring was inspected in its place."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: differential_expression
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (v0.4.5).
- Session read:
  - Read the review skill, part list, template and cited standards. Cloned msmu v0.4.5, checked HEAD and looked up the tag twice using ls-remote. The session supports all three Git commands claimed in the report and also records the tag-only lookup.
  - Opened `docs/how-it-works/dea.md`, `docs/gen_ref_pages.py`, and the DE tutorial notebook as JSON. Searched the README, changelog, navigation, documentation and package source.
  - Opened `msmu/_tools/_dea.py` and its export module, `msmu/_statistics/{_de_base,_limma,_statistics,_permutation,_multiple_test_correction}.py`, and `msmu/{_provenance,_core/_provenance}.py`. The original session opened every file cited for the verdicts.
  - Opened the limma, DE default-engine, edge-case, adjustment, PCA/UMAP/DE, fold-change guidance, permutation Storey and floor, multiple-testing, statistics and fixture test files. Inspected tests as text.
  - Used shell listing, searching and numbered reads, checked the pi version and date, wrote and edited `report.md`, tried Python YAML parsing and then validated with Ruby, reread the report and checked clone status. The Python notebook inspection printed cells as text. The session shows no tool or dependency installation, tool execution, or repository edit.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

Six verdicts were disputed and zero confirmed under the evidence rules, including four with citation-range defects even though their negative conclusions are supported by the wider source. All four feature claims were confirmed, with zero false claims. The original session shows no installation or execution of msmu.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | disputed | The cited assumptions range covers missingness, while the log2 requirement is in a separate citation. See 1. |
| DEA-STD-OUTPUT | ✗ | disputed | The cited fit return has three values and does not include q_value. See 2. |
| DEA-UNB-MULTIPLE | ✓ | disputed | The cited missingness section omits correction options, and selectable layers can contain imputed inputs. See 3. |
| DEA-PRV-INPUT | ✗ | disputed | The input history links a hash of DeaResult to the call parameters and input hashes. See 4. |
| DEA-STD-TEST | ✗ | disputed | The cited edge-case range shows the too-few-samples case, with low coverage and unknown levels tested elsewhere. See 5. |
| DEA-UNC-REPORT | ✗ | disputed | The cited fit range omits the df calculation and returns no adjusted q-value. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | The exported run_de entry point executes a condition or contrast comparison. See 7. |
| moderated t-test (limma or equivalent) | confirmed | The limma fitter uses inmoose squeezeVar and posterior variance to compute moderated t. See 8. |
| linear or mixed-effects models | confirmed | The limma path fits linear models with optional interaction and covariate terms. See 9. |
| label-permutation test | confirmed | The permutation engine implements a distinct null-generation method with empirical FDR as its automatic correction. See 10. |

# Details

## 1. DEA-STD-SPEC: Model specification and assumptions

The signature takes group, interaction and covariate arguments. The means-model design and weights are built internally, and the result carries a contrast label without the design or covariate specification. That supports the negative conclusion under RE4.4. The report's assumptions citation labels lines 26–30 as evidence of log2 input as well as missingness, but those lines cover only coverage and imputation. The log2 requirement is in the separately cited API docstring. RE1.4 also asks for documented and tested consequences of violating input assumptions.

- [Cited missingness section](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)
- [API input assumptions and design arguments](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L364-L394)
- [Returned result and copied fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L127-L147)
- [Internal design and weights](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L110-L187)

## 2. DEA-STD-OUTPUT: Coefficient and observation reporting

The public result exposes a limma contrast coefficient and coverage percentages. The report's fit citation attributes a q-value to the function returning the coefficient, moderated t and p-value. The caller computes the q-value separately. The negative conclusion on standard errors, intervals and observation counts is supported by the public output, and the distinction between counts and percentages follows directly from the coverage calculation.

- [Cited fit return](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L244-L250)
- [Adjusted value assembled in the caller](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L280-L300)
- [Public result columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L149-L162)
- [Coverage calculation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_statistics.py#L253-L256)
- [Documented output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L112-L124)

## 3. DEA-UNB-MULTIPLE: Correction and imputed inputs

Both engines implement the documented multiple-testing options. Standard corrections run on available p-values and permutation can use an empirical null. The report cites lines 26–30 for the options, which are documented at lines 45–62. The no-imputation statement describes what run_de does internally. The same API reads a caller-selected layer, and the data model explicitly permits imputed layers. The Fulcher tutorial avoids those values for its DE analysis, but the cited documentation does not describe their influence on test statistics if such a layer is supplied.

- [Layer selection and missing-value policy](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L7-L30)
- [Correction options and defaults](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L45-L62)
- [Empirical FDR](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L64-L72)
- [Standard and empirical implementations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L41-L73)
- [Empirical calculation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L213-L259)
- [Imputed layers in the data model](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L31-L36)
- [Tutorial handling of imputation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L9-L18)

## 4. DEA-PRV-INPUT: Result identity in provenance

The cited decorator code creates a return/DeaResult output entity from vars(result) and stores it alongside the parameter and input information in the same event. The repository test checks that the recorded output hash matches the returned result. This provides a content-based association when hashing is enabled, even though the result carries no history pointer and the log does not embed the input matrix or the fitted design. The report's categorical conclusion misses the association in its own cited code.

- [Public entry point and decorator](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L357)
- [Parameters and input entities](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L570-L585)
- [Output reference and history storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_provenance.py#L646-L666)
- [Test of result identity](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_provenance.py#L306-L315)
- [Hashing defaults and limits](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/provenance.md#L12-L35)

## 5. DEA-STD-TEST: What the tests assert

The golden tests check R parity on embedded data and the correction test checks R p.adjust parity. The cited edge-case range asserts behavior with one control sample, then begins a permutation test. It does not show the claimed low-coverage and unknown-level checks, which are in the limma tests. A separate limma assertion checks the direction of an injected signal and sign reversal, but it does not assert recovery of an injected magnitude. The design tests assert exact contrast weights without fitting a noiseless response. I found no test demonstrating the full parameter-recovery or noiseless-fit coverage described by the criterion.

- [R parity](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L76-L97)
- [Correction parity](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_statistics_multiple_test_correction.py#L140-L144)
- [Cited edge-case range](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_dea_edge_cases.py#L25-L42)
- [Contrast construction and direction check](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L102-L131)
- [Unknown-level and coverage checks](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L134-L170)

## 6. DEA-UNC-REPORT: Uncertainty exposed to callers

The negative conclusion is supported by the result schema and the documented output table. The cited fit range uses df_total but its computation is immediately above that range. The range returns the effect, moderated statistic and raw p-value, while adjustment occurs in fit_limma. The coverage percentages and fold-change guidance thresholds do not provide coefficient uncertainty.

- [Degrees of freedom and standard error](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L235-L250)
- [Returned adjusted values](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L285-L300)
- [Result fields and table](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L127-L162)
- [Documented result columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L114-L122)

## 7. differential-expression testing: Public entry point

The package exposes _tools as tl and exports run_de there. The cited entry point selects the engine, validates its inputs, fits the comparison and returns a DeaResult. The guide describes the same comparison and input selection.

- [Public namespace](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/__init__.py#L6-L12)
- [Function export](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/__init__.py#L1-L23)
- [Public implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L460)
- [User guide](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L1-L9)

## 8. moderated t-test (limma or equivalent): Moderated contrast statistic

The cited fitter calls lmFit and contrasts_fit, moderates residual variance with squeezeVar, and divides the coefficient by its moderated standard error. The guide identifies this as empirical-Bayes moderated t, and fit_limma calls the cited fitter on estimable features.

- [Moderated fit](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L213-L250)
- [Fit dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L280-L289)
- [Documented engine](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L34-L41)

## 9. linear or mixed-effects models: Linear contrast design

The cited design builder constructs cell means and signed contrast weights and adds covariate columns. The fit consumes the constructed design with lmFit, and the guide explains interaction and adjustment. The linear-model branch satisfies the feature row.

- [Design construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L110-L187)
- [Actual linear fit](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L219-L233)
- [Documented design options](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L78)

## 10. label-permutation test: Label-permutation engine

The cited engine passes the chosen statistic, resampling budget and correction to PermutationTest. The guide documents label rearrangement and the automatic empirical correction. The neutral label identifies a specific inference procedure, distinct from the general differential-expression feature and from moderated t, linear/mixed models, peptide-level models and Bayesian models.

- [Engine implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L168-L243)
- [Permutation correction dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_permutation.py#L195-L215)
- [Methods and resampling documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L38-L43)
- [Correction defaults](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L45-L55)

# Not run

- Runtime reproduction, tests, examples and builds were not run under the source-only review rules.
- The generated docs/reference/tl/run_de.md is absent from the checkout. The source docstring was inspected in its place.
