---
title: "msmu — Missing values: adversary review"
author: "QPDA adversary review (AI-assisted, Codex version unverified / GPT-6, model ID unverified)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex (version unverified)
  model: GPT-6 (model ID unverified)
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "disputed"
      reason: "The citations show targeted NaN checks, but the coverage validator counts infinities as observed and sum aggregation can yield zero for an all-missing group. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "Coverage thresholds and filtering do not provide the required choice of missing-data policies. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "disputed"
      reason: "The session surfaced the relevant Fulcher tutorial lines in grep output without opening the cited range in a file read. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "Native outputs do not contain imputed intensities requiring per-value provenance. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "The cited tests exercise counting, filtering and test eligibility, with no native imputation to validate. See 5."
  feature_checks:
    - label: "missingness-ratio filtering (count and drop features by observed-value coverage, optionally per group)"
      outcome: "confirmed"
      reason: "The implementation records overall and group-specific ratios that the documented filter workflow can use. See 6."
    - label: "coverage-gated testing with untestable features flagged (per-feature missingness threshold; NaN p/q retained rather than imputed or dropped)"
      outcome: "false claim"
      reason: "The cited implementation range shows eligibility masking only. The result assembly that supports the NaN p/q claim is elsewhere. See 7."
  not_run:
    - "msmu, its dependencies, tests, scripts, examples and builds were not installed or executed. This was a static review."
    - "The adversary run did not expose a verifiable Codex version or exact model ID."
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

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (`v0.4.5`).
- Session read: The pi session opened the review skill and report template, used `sed` and `grep` on the part list and G2 standards, cloned msmu, and checked HEAD. It used `find`, `ls`, `grep`, `head`, `sed` and `nl` to inspect the README, missingness, sparse reads and aggregation, DEA validation and entry points, Welch statistics, p-value correction, PCA, correlation, fold-change thresholds, export, package exports, the filtering and DEA guides, the data guide, and the missingness and limma tests. The Fulcher index appeared only in recursive grep output. The reviewer checked the pi version and date, wrote and edited only the report, ran two Python checks on the report (the PyYAML import failed and the fallback checked text), checked pinned links, and confirmed a clean checkout with Git. The report's abbreviated command list describes checks the session shows, although several were run in pipelines or compound commands.
- Prompt check: passed. “passed: the session's first user message equals the rendered prompt”

# Headline

Three verdicts were confirmed and two were disputed. One of two proposed features was marked a false claim because its implementation citation does not show the result behavior it claims. The original session shows no installation or execution of msmu.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | disputed | The citations show targeted NaN checks, but the coverage validator counts infinities as observed and sum aggregation can yield zero for an all-missing group. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | Coverage thresholds and filtering do not provide the required choice of missing-data policies. See 2. |
| MIS-UNB-LABELS | not claimed | disputed | The session surfaced the relevant Fulcher tutorial lines in grep output without opening the cited range in a file read. See 3. |
| MIS-PRV-MARK | not claimed | confirmed | Native outputs do not contain imputed intensities requiring per-value provenance. See 4. |
| MIS-STD-TEST | not claimed | confirmed | The cited tests exercise counting, filtering and test eligibility, with no native imputation to validate. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| missingness-ratio filtering (count and drop features by observed-value coverage, optionally per group) | confirmed | The implementation records overall and group-specific ratios that the documented filter workflow can use. See 6. |
| coverage-gated testing with untestable features flagged (per-feature missingness threshold; NaN p/q retained rather than imputed or dropped) | false claim | The cited implementation range shows eligibility masking only. The result assembly that supports the NaN p/q claim is elsewhere. See 7. |

# Details

## 1. MIS-STD-CHECKS: NaN checks have narrower coverage than claimed

The review's citations support explicit NaN handling in several entry points. The missingness code counts dense NaNs and unstored sparse cells, sparse reads restore NaNs, and the missingness tests assert matching counts and feature filtering. Welch counts non-NaN observations, p-value adjustment masks NaN inputs, PCA drops columns containing NaNs, and the limma tests assert NaN p-values below the coverage threshold.

The cited DEA coverage predicate is `~np.isnan`, so both positive and negative infinity count toward coverage despite G2.16 expressly including them as undefined. The cited sum reducer explicitly returns zero for a group with no observed value in a sample. Its documented aggregation convention contradicts the report's blanket end-to-end NaN claim. These conclusions follow directly from the cited design and code.

- [DEA coverage predicate](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L13-L48)
- [Sparse-aware reads and aggregation convention](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_blockdiag.py#L156-L250)
- [Missingness and filtering assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L54-L90)
- [Limma coverage assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L162-L189)

## 2. MIS-STD-OPTIONS: coverage thresholds and fixed policies

The public DEA API changes which features qualify under `min_pct` and can read a layer provided by the caller. The filtering workflow drops features by their observed coverage. Limma raises when no feature qualifies, as a feasibility guard. The documented paths and searches for alternate implementations did not reveal the G2.14 choice of error, ignore with a warning, and impute. The report's statement about warnings was too broad. GIS batch correction warns when features have no observed reference in any batch and makes them NaN, as a fixed rule within that method.

- [DEA arguments and coverage policy](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L374)
- [Limma guard when no feature qualifies](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L297-L317)
- [Missingness filter workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)
- [GIS missing-reference warning](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L175-L201)

## 3. MIS-UNB-LABELS: cited tutorial was never opened directly

The pinned tutorial attributes intensity filling to PIMMS and uses the resulting layer for WNN. The pi session's recursive search printed lines 12 and 18, which support this attribution. It never opened the cited tutorial file in a file read or inspected the cited range as a range. The verdict is disputed under the skill's evidence-opening rule. Independent inspection agrees with the underlying package-scope conclusion. Group labels in `calculate_missingness` produce per-group coverage columns for filtering.

- [Fulcher workflow and external imputation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L9-L18)
- [Group-specific coverage columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L101)

## 4. MIS-PRV-MARK: testability flags and imputation provenance

The DEA guide explicitly describes keeping untestable feature rows with NaN p/q values. The API docstring specifies that behavior and the correction code keeps NaN positions in the result. The package can consume intensities from a caller-provided layer, while the native workflow creates no imputed values to mark.

- [DEA missing-value policy](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)
- [DEA layer and coverage arguments](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L364-L374)
- [NaN-preserving p-value adjustment](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L69-L75)

## 5. MIS-STD-TEST: tests exercise missingness checks and coverage

The missingness assertions cover expected counts, grouped ratios and the removal of an empty feature. The limma assertions check how observed sample coverage changes p-value availability. Neither tests an imputation algorithm against a reference or an all-missing edge case under G5.4 or G5.8c. The package and test searches did not surface native imputation to which those tests would apply.

- [Expected counts and filtering test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L54-L90)
- [Tests of default and stricter coverage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L162-L189)

## 6. missingness-ratio filtering (count and drop features by observed-value coverage, optionally per group): documented workflow

The cited function writes total missing counts, overall fractions and optional group-specific fractions to feature metadata. The guide shows adding and applying a threshold filter, and `add_filter` reads the chosen feature-metadata column. A test asserts that the workflow removes an empty feature. The label describes a user-visible filtering capability and none of the six existing Missing values rows covers it.

- [Missingness annotation and public workflow example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L35-L115)
- [Missingness workflow documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)
- [Feature-filter input and mask construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_filter.py#L65-L119)
- [Filter result assertion](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L76-L81)

## 7. coverage-gated testing with untestable features flagged (per-feature missingness threshold; NaN p/q retained rather than imputed or dropped): incomplete implementation citation

The cited `_de_base.py` range computes a Boolean coverage mask and checks sample counts. It stops before any p/q result handling. The guide does describe the retention behavior, and `fit_limma` independently confirms it on successful runs by allocating full-length NaN arrays and writing fitted values only at eligible positions. The all-ineligible limma case raises before returning results. The false-claim outcome applies to the evidence range as submitted. The feature wording is descriptive, and the existing model-based handling row concerns modeling unobserved measurements, which this eligibility filter does not do.

- [Reported evidence for eligibility masking](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L13-L71)
- [Documentation for eligibility and retained rows](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)
- [Guard for zero eligible features](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L297-L322)
- [Actual full-length result assembly](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L276-L298)

# Not run

- msmu, its dependencies, tests, scripts, examples and builds were not installed or executed. This was a static review.
- The adversary run did not expose a verifiable Codex version or exact model ID.
