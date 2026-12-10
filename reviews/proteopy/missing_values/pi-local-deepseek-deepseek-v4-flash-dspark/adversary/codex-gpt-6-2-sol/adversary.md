---
title: "proteopy — Missing values: adversary review"
author: "Codex (AI-assisted, Codex version unknown / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: missing_values
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex (version unknown)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "The imputer detects missing values, rejects infinite input, and estimates distributions from finite observations. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "The documented imputer lacks a selectable error or ignore-with-warning policy for missing entries. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "disputed"
      reason: "The differential-abundance test does not use the imputation flags or otherwise account for label-aware imputation. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "The documented output stores a matrix-shaped Boolean mask for observed and imputed positions. See 4."
    - criterion: MIS-STD-TEST
      outcome: "disputed"
      reason: "The cited import lines do not establish absence of imputation coverage, although the test-tree search supports the negative verdict. See 5."
  feature_checks:
    - label: "matrix imputation"
      outcome: "confirmed"
      reason: "The public imputer fills missing matrix entries and writes the result to `.X`. See 6."
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      outcome: "confirmed"
      reason: "The sampler draws from the documented downshifted Gaussian to model below-detection intensities. See 7."
  not_run:
    - "Codex harness version could not be verified from the available session metadata."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: missing_values
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7
- Session read: the reviewer opened the review skill, part list, template and general standards, then read `README.md`, `docs/sphinx/source/api/pp.rst`, the Karayel 2020 tutorial notebook, `proteopy/pp/__init__.py`, `proteopy/pp/imputation.py`, `proteopy/utils/anndata.py`, `proteopy/utils/array.py`, `proteopy/tl/stat_tests.py`, `proteopy/pl/intensities.py` and lines 1–12 of both `tests/pp/test_filtering.py` and `tests/pp/test_quantification.py`. The session shows clone and HEAD verification, directory listings and file inventories, searches of source, tests, docs, standards and `AGENTS.md`, numbered excerpts, harness and version checks, report write and edit calls, YAML validation attempts and a clean repository status check. It contains equivalent searches for the two `grep` commands quoted in the report, with different arguments or stderr redirection. It shows no installation or execution of ProteoPy.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Three verdicts are confirmed and two are disputed. Both reported features are confirmed, with zero false feature claims. The repository contains an `AGENTS.md` addressed in part to LLM-based assistants, which was treated as source material during this audit.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | confirmed | The imputer detects missing values, rejects infinite input, and estimates distributions from finite observations. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | The documented imputer lacks a selectable error or ignore-with-warning policy for missing entries. See 2. |
| MIS-UNB-LABELS | ✓ | disputed | The differential-abundance test does not use the imputation flags or otherwise account for label-aware imputation. See 3. |
| MIS-PRV-MARK | ✓ | confirmed | The documented output stores a matrix-shaped Boolean mask for observed and imputed positions. See 4. |
| MIS-STD-TEST | ✗ | disputed | The cited import lines do not establish absence of imputation coverage, although the test-tree search supports the negative verdict. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | The public imputer fills missing matrix entries and writes the result to `.X`. See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | The sampler draws from the documented downshifted Gaussian to model below-detection intensities. See 7. |

# Details

## 1. MIS-STD-CHECKS: missing and undefined inputs

The cited ranges were opened in the review session. The public imputer masks missing values and derives global and per-group estimates from finite observations. The log-transform heuristic also filters for finite values. The report describes infinity conversion in the working array, but input validation rejects infinities in `.X` before that conversion. Both paths support the criterion's check for undefined values.

- [Initial validation and finite-only summary statistics](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L301-L339)
- [Per-group finite-value filtering](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L140-L151)
- [Log-transform heuristic](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/array.py#L22-L37)

## 2. MIS-STD-OPTIONS: missing-data policy

The reviewer opened both cited ranges. The API lists `impute_downshift` under Imputation, and its parameters govern how it fills missing entries. The documented errors concern invalid inputs or inadequate data for estimating the distribution. The matrix t-test's NaN rejection and quantification's `skip_na` and `fill_na` settings serve those operations. The imputation entry point offers no missing-value policy switch.

- [Imputation API listing](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L33-L39)
- [Public imputation parameters](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L184-L193)
- [Documented validation errors](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L264-L273)

## 3. MIS-UNB-LABELS: accounting for group-aware imputation in the test

The reviewer opened the cited group helper, metadata writer and plotting code. The public entry point supplies `adata.obs[group_by]` to the group helper, which estimates the sampling distribution from observations with that label when possible. The histogram uses the flags for display. The differential-abundance implementation rejects NaNs and passes the resulting group arrays directly to the t-test. The criterion requires accounting for the label-aware imputation in the test itself.

- [Group-aware imputation call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L344-L353)
- [Mask and group metadata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [Histogram mask lookup](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1072-L1085)
- [Differential-abundance validation and t-test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L226-L261)

## 4. MIS-PRV-MARK: value-level provenance

The reviewer opened both cited ranges. The documented output contains a Boolean mask marking imputed positions. Both the in-place and copy paths store the mask aligned with the returned or updated matrix.

- [Boolean mask storage](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L163-L166)
- [Documented output fields](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L256-L259)
- [Copy and in-place output paths](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L369-L385)

## 5. MIS-STD-TEST: cited coverage evidence

The reviewer opened both cited files at lines 1–12. The cited lines 1–9 show imports for filtering and quantification. They cannot establish which tests exist or which behaviors the suite covers. The session's directory listing and test-tree search support the underlying observation, and a fresh search for imputation, downshift and Perseus terms found no test matches. The verdict is disputed because its cited ranges do not support the claim.

- [Filtering-test imports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L1-L9)
- [Quantification-test imports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L9)

## 6. matrix imputation: replacement in the quantification matrix

The cited code dispatches to the global or group-specific imputation helper. The helper writes draws at masked positions, and the public entry point assigns the resulting matrix to `.X`. The cited docstring describes replacement of NaNs and optional replacement of zeros.

- [Documented replacement behavior](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L195-L218)
- [Matrix imputation dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L341-L355)
- [Assignment to the output matrix](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L369-L385)

## 7. left-censored imputation (e.g. down-shifted normal, minimum): downshifted Gaussian

The documented below-detection method matches the feature row. The cited sampler centers the Gaussian at the observed median minus the downshift times the standard deviation and scales its width by the reference standard deviation, with a numerical floor.

- [Below-detection imputation documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L197-L200)
- [Gaussian sampler](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L124-L132)

# Not run

- Codex harness version could not be verified from the available session metadata.
