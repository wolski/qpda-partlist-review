---
title: "alphapepttools — Missing values: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: missing_values
  reviewed_report:
    harness: "pi 1.8.0"
    model: "Qwen/Qwen4-35B-A3B-FP8"
  harness: "Codex version unavailable"
  model: "GPT-6"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "disputed"
      reason: "The imputation entry points check for NaNs but do not check for infinities. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "disputed"
      reason: "The cited t-test helper documents a configurable NaN policy. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "Grouped imputation records no per-entry information for downstream tests. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "The imputation output carries no observed or imputed marker for each value. See 4."
    - criterion: MIS-STD-TEST
      outcome: "disputed"
      reason: "The cited global and grouped kNN edge test calls median imputation. See 5."
  feature_checks:
    - label: "hierarchical or within-batch imputation"
      outcome: "false claim"
      reason: "The cited implementation and documentation show grouping for Gaussian imputation alone. See 6."
    - label: "kNN or random-forest imputation"
      outcome: "confirmed"
      reason: "The public kNN method calls the documented nearest-neighbor implementation. See 7."
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      outcome: "confirmed"
      reason: "Gaussian imputation fills missing values from a down-shifted normal distribution. See 8."
    - label: "matrix imputation"
      outcome: "false claim"
      reason: "The cited implementation range shows one of the four claimed entry points. See 9."
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      outcome: "confirmed"
      reason: "The eBayes path fits observed values with feature-specific degrees of freedom. See 10."
  not_run:
    - "Test outcomes, notebook outputs and runtime behavior were not checked because the skill requires source-only inspection."
    - "Third-party sklearn, BPCA and inmoose internals were outside the pinned component."
    - "The Codex harness version and full model ID were not exposed in this session."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: missing_values
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (v0.5.1).
- Session read: the reviewer read the review skill and template and searched the part list and standards. The session shows the pinned clone, revision check and final repository status check. It shows full reads of `pp/impute.py`, `pp/_utils.py`, `pp/transform.py`, `_decorator.py`, `tl/diff_exp/ttest.py` and `tests/pp/test_impute.py`, plus `cat` of `pp/__init__.py`. Searches and excerpts covered `pp/data.py`, `tl/utils.py`, `tl/diff_exp/ebayes.py`, `tests/tl/test_diff_exp.py`, the API index, README, changelog, docs index and tutorial and study notebooks. The studies grep returned both cited skin notebook lines. The reviewer wrote and edited `report.md`, queried harness metadata, checked language interpreters, and validated the report YAML with Ruby after earlier parser attempts failed. The session also shows an eBayes docstring read and a Gaussian docstring read omitted from the report's command list.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts are confirmed and three are disputed. Two feature claims have incomplete implementation citations for the four methods they name, and the other three are confirmed. The session shows no installation or execution of alphapepttools.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✓ | disputed | The imputation entry points check for NaNs but do not check for infinities. See 1. |
| MIS-STD-OPTIONS | ✗ | disputed | The cited t-test helper documents a configurable NaN policy. See 2. |
| MIS-UNB-LABELS | ✗ | confirmed | Grouped imputation records no per-entry information for downstream tests. See 3. |
| MIS-PRV-MARK | ✗ | confirmed | The imputation output carries no observed or imputed marker for each value. See 4. |
| MIS-STD-TEST | ✓ | disputed | The cited global and grouped kNN edge test calls median imputation. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| hierarchical or within-batch imputation | false claim | The cited implementation and documentation show grouping for Gaussian imputation alone. See 6. |
| kNN or random-forest imputation | confirmed | The public kNN method calls the documented nearest-neighbor implementation. See 7. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | Gaussian imputation fills missing values from a down-shifted normal distribution. See 8. |
| matrix imputation | false claim | The cited implementation range shows one of the four claimed entry points. See 9. |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | confirmed | The eBayes path fits observed values with feature-specific degrees of freedom. See 10. |

# Details

## 1. MIS-STD-CHECKS: NaN checks leave infinities unchecked

G2.13 and G2.15 are supported on the imputation path by explicit NaN checks and NaN-aware reductions. G2.16 also covers infinite inputs. The completeness helper only calls `np.isnan`, and Gaussian imputation reaches the reductions without an infinity check. The separate transforms cover infinities when explicitly called. The report's `nanlog` anchor points to the declaration, with the actual masking and replacement at lines 182–190.

- [Gaussian precheck and reductions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L53-L69)
- [NaN-only completeness predicate](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/_utils.py#L7-L22)
- [Special-value detection](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/transform.py#L75-L88)
- [Log transform and masking](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/transform.py#L182-L190)

## 2. MIS-STD-OPTIONS: The helper offers a handling option

The session read the helper in full. Its docstring offers `nan_policy` via keyword arguments, and its implementation sets `omit` only as the default. The public `diff_exp_ttest` wrapper fixes that policy to `omit` and issues no missingness warning. The eBayes entry point also exposes minimum-observation settings that control reporting of results. The negative verdict could still be supported by the absence of the full G2.14 choices and a default omission warning, but the report's blanket claim about options is contradicted by its own evidence. The cited tutorial lines show filtering.

- [Documented override](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L19-L43)
- [Helper default](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L72-L91)
- [Public wrapper hard-codes omission](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L238-L248)
- [eBayes observation thresholds](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L659)
- [Tutorial filtering example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L893-L901)

## 3. MIS-UNB-LABELS: Group labels enter imputation without downstream accounting

Each imputer can subset samples by an observation column before filling values. The outputs store the filled matrix, and the cited differential-expression paths use the selected matrix directly. The kNN `weights` option controls how neighbors contribute to an estimate during imputation. The downstream tests receive no imputation-specific weights or flags.

- [Gaussian grouping and assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L161-L184)
- [Median grouping and assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L278-L299)
- [kNN grouping and assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L439-L456)
- [BPCA grouping and assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L564-L580)
- [T-test matrix selection](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L207-L224)
- [eBayes matrix selection and observed mask](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L158-L176)

## 4. MIS-PRV-MARK: Matrix assignment preserves no per-value provenance

All four entry points assign the result to `.X` or a layer. The study notebook names an imputed layer, and its exact cited lines appeared in the session's grep output. That assignment identifies the matrix as a whole. The completeness flag describes whether each feature passes a threshold, while this criterion requires an observed/imputed indicator per cell. The report's completeness citation shows the flag arguments, with the semantics explained later in the function docstring.

- [Gaussian replacement and return](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L161-L184)
- [Median matrix assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L294-L299)
- [kNN matrix assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L451-L456)
- [BPCA matrix assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L575-L580)
- [Study's named imputed layer](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_03_biomarker_skin.ipynb#L428-L429)
- [Feature-level completeness flag](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1101-L1114)

## 5. MIS-STD-TEST: The kNN edge-test evidence calls a different method

The four reference-array assertions are present. The test at lines 472–478 runs `impute_median` for both parameter values. The nearby direct kNN test covers one grouped call with missing group metadata and an all-missing feature. It does not establish the claimed global and grouped pair. The cited eBayes fit assertion checks a missing coefficient, residual statistics and covariance. Contrast suppression occurs in a later implementation step.

- [Reference array assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L132-L165)
- [Parameterized median call and direct grouped kNN call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L472-L486)
- [eBayes fit assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L965-L978)
- [Contrast suppression](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L320-L334)

## 6. hierarchical or within-batch imputation: The four-method attribution exceeds the cited evidence

The cited Gaussian code and docstring demonstrate that a batch column can restrict Gaussian imputation to within-batch observations. The report attributes the cited implementation to four entry points. Median, kNN and BPCA grouping do exist, at different ranges in the same file. The outcome reflects the report's four-method evidence citation.

- [Cited Gaussian group parameter](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L96-L101)
- [Cited Gaussian grouping loop](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L164-L177)
- [Median grouping](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L281-L292)
- [kNN grouping](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L442-L449)
- [BPCA grouping](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L567-L573)

## 7. kNN or random-forest imputation: The public wrapper reaches KNNImputer

The API page lists `pp.impute_knn`. The public function calls a helper that constructs `KNNImputer` and returns `fit_transform(data)`. The report correctly identified the misleading median wording at the start of the public docstring. The rest of the docstring describes estimating values from neighbors.

- [API entry](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L22)
- [kNN helper](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L302-L322)
- [Public docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L360-L364)
- [Public call path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L435-L449)

## 8. left-censored imputation (e.g. down-shifted normal, minimum): Sampling from a down-shifted normal

The helper computes feature-wise means and standard deviations while omitting NaNs, shifts the mean down by the configured number of standard deviations, and fills missing entries by sampling. The public docstring describes the shifted distribution, and the public entry point forwards the parameters.

- [Gaussian implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L20-L72)
- [Public documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L85-L101)
- [Public call path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L159-L177)

## 9. matrix imputation: The four-method attribution exceeds the cited evidence

The cited API index lists all four functions. The implementation citation ends at the Gaussian return and supports matrix imputation through that method. The other three named implementations are real and appear later in the file. The outcome reflects the incomplete implementation citation for the four-method claim.

- [API index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L20-L23)
- [Cited Gaussian entry point](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L75-L184)
- [Median implementation path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L274-L299)
- [kNN implementation path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L435-L456)
- [BPCA implementation path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L560-L580)

## 10. model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout): Observed-value fitting inside eBayes

The part list covers accounting for unobserved values inside a statistical model without pre-filling the matrix. The documented public entry point calls a linear fit that subsets observations per feature, derives residual degrees of freedom from those observations, and leaves missing coefficients for empty conditions. The contrast code suppresses contrasts that require those coefficients. The hurdle and dropout examples are examples of the feature category.

- [Documented no-imputation fit](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L659)
- [Observed-only linear fitting](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L168-L222)
- [Calling the fit from the public entry point](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L775-L796)
- [Inestimable contrasts](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L320-L334)

# Not run

- Test outcomes, notebook outputs and runtime behavior were not checked because the skill requires source-only inspection.
- Third-party sklearn, BPCA and inmoose internals were outside the pinned component.
- The Codex harness version and full model ID were not exposed in this session.
