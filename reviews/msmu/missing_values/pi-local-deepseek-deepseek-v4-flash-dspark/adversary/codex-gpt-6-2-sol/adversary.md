---
title: "msmu — Missing values: adversary review"
author: "Automated reviewer (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "Counting, coverage checks, and observed-value fits do not implement an imputation or missingness model. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "The preprocessing API and DE guide show no error, ignore, or impute selector for an in-scope method. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "Group labels drive missingness ratios for filtering and there is no group-aware imputation. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "Layer storage accepts an externally imputed matrix and msmu provides no per-value imputation marking. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "The cited tests assert missingness counts and untestable DE output, and the suite has no msmu imputation tests. See 5."
  feature_checks: []
  not_run:
    - "Runtime behavior and test outcomes were not checked because the review is read-only."
    - "Generated API-reference pages were not checked because they are absent from the checkout and require a documentation build."
    - "The Codex harness version and exact serving model identifier were not exposed. The header uses the available harness and model-family names."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: missing_values
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag `v0.4.5`).
- Session read: The pi log shows the clone, commit and worktree checks, directory listings, and source searches for imputation, missingness, and alternative method names. It shows reads of the review skill, part list, standards and template, the README and changelog, the package and preprocessing exports, `_missingness.py`, `_de_base.py`, `_dea.py`, the tools exports, the DE, filter and data guides, the Fulcher tutorial index and the opening of its imputation notebook, both cited test files, and the finished report. The reviewer also checked harness metadata. The report-only Python YAML parse failed because PyYAML was unavailable, and a follow-up structural check succeeded. The session supports the clone, inspection and clean-worktree claims and shows no msmu installation, execution, or repository edits.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

All five verdicts are confirmed, with zero disputed and zero false feature claims. Every cited evidence file was opened by the reviewer, and the report lists no found or new features.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | not claimed | confirmed | Counting, coverage checks, and observed-value fits do not implement an imputation or missingness model. See 1. |
| MIS-STD-OPTIONS | not claimed | confirmed | The preprocessing API and DE guide show no error, ignore, or impute selector for an in-scope method. See 2. |
| MIS-UNB-LABELS | not claimed | confirmed | Group labels drive missingness ratios for filtering and there is no group-aware imputation. See 3. |
| MIS-PRV-MARK | not claimed | confirmed | Layer storage accepts an externally imputed matrix and msmu provides no per-value imputation marking. See 4. |
| MIS-STD-TEST | not claimed | confirmed | The cited tests assert missingness counts and untestable DE output, and the suite has no msmu imputation tests. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. MIS-STD-CHECKS: eligibility and observed-value fits

The part covers matrix imputation or accounting for unobserved values within a statistical model. Under G2.13, G2.15 and G2.16, the report leaves the criterion unclaimed for that scope. The missingness function writes feature metadata. DE counts observed values to determine eligibility, and the limma wrapper passes the eligible matrix to a fit over observed measurements. The fit uses condition and optional covariates, with no term for the unobserved measurements or their missingness mechanism. Median polish likewise summarizes observed intensities. The sum aggregation assigns zero as the total for an empty group, which is an aggregate on a different feature axis.

- [DE eligibility and NaN results](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)
- [Missingness counts and metadata writes](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L35-L115)
- [Coverage mask](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L13-L48)
- [Limma observed-design checks and fit](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L192-L226)
- [Median polish over observed residuals](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_summarisation.py#L267-L306)
- [Empty sum aggregation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_blockdiag.py#L231-L250)

## 2. MIS-STD-OPTIONS: API controls

G2.14 and G2.14a–c describe a user choice among error, warning and omission, or imputation. The public preprocessing exports include a missingness counter. The DE guide documents `min_pct` as an eligibility threshold. The public interfaces inspected support the report's unclaimed verdict within this part.

- [Preprocessing exports](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/__init__.py#L17-L36)
- [DE threshold and output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)

## 3. MIS-UNB-LABELS: per-group counts

The implementation uses `group_obs` to identify group members and compute their missingness ratios. The filter guide then uses the resulting metadata to subset features. This path supplies no group-dependent replacement intensities to a test.

- [Per-group observed counts](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L98)
- [Missingness filtering workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L115)

## 4. MIS-PRV-MARK: external imputation

The data guide describes matrix storage in `.layers`. The Fulcher tutorial identifies PIMMS as the source of the `imputed` layer and uses observed protein measurements for differential expression and the external MOFA model. Storing the PIMMS output in a named layer is matrix-level storage. The reviewed msmu paths produce no per-cell imputation indicator.

- [Layer storage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L35-L35)
- [PIMMS output and downstream matrix choices](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L9-L18)

## 5. MIS-STD-TEST: counting and test eligibility

The missingness test asserts counts, group ratios and decoy metadata. Its dense and sparse parametrization is at lines 53–56, just before the report's cited range. The DE test uses finite input with only one control sample and explicitly asserts NaN p-values for the untestable comparison. These assertions support the report's description of the behaviors being tested. The test search found no msmu imputation correctness or all-missing imputation case under G5.4 and G5.8c.

- [Missingness count and filtering assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L57-L80)
- [Dense and sparse parametrization](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L53-L56)
- [Insufficient-sample DE assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_dea_edge_cases.py#L22-L38)

# Not run

- Runtime behavior and test outcomes were not checked because the review is read-only.
- Generated API-reference pages were not checked because they are absent from the checkout and require a documentation build.
- The Codex harness version and exact serving model identifier were not exposed. The header uses the available harness and model-family names.
