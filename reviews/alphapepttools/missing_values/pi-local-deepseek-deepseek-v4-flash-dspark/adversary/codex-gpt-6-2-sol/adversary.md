---
title: "alphapepttools — Missing values: adversary review"
author: "wolski (AI-assisted, Codex version unknown / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: missing_values
  reviewed_report:
    harness: "pi (version unknown)"
    model: DeepSeek-V4-Flash-DSpark
  harness: "Codex (version unknown)"
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "The imputation entry points check for NaNs but lack an explicit policy for either infinity. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "The public imputation calls offer no missing-data policy switch. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "disputed"
      reason: "The cited eBayes range describes the API and replicate gate but does not show the fit consuming the imputed matrix. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "The write-back stores values without a per-cell provenance mask. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "The suite asserts expected outputs and all-NaN feature errors, including grouped calls. See 5."
  feature_checks:
    - label: "matrix imputation"
      outcome: "false claim"
      reason: "The cited implementation range shows median imputation alone, although the report attributes four methods to it. See 6."
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      outcome: "confirmed"
      reason: "The Gaussian method fills NaNs with draws from a down-shifted distribution. See 7."
    - label: "kNN or random-forest imputation"
      outcome: "confirmed"
      reason: "The helper calls KNNImputer and the docstring describes nearest-neighbour estimation. See 8."
    - label: "hierarchical or within-batch imputation"
      outcome: "false claim"
      reason: "The cited implementation and documentation establish Gaussian grouping alone, although the report lists four methods. See 9."
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      outcome: "false claim"
      reason: "The cited implementation and documentation establish the eBayes fit alone, while the bundled t-test uses NaN omission. See 10."
  not_run:
    - "Runtime behavior and test outcomes were not checked because the skill requires source-only inspection."
    - "Exact Codex build version and deployment model identifier were unavailable in the supplied run metadata."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: alphapepttools
> Part: missing_values
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (`v0.5.1)).
- Session read: The reviewer opened the review skill, part list, report template and general standards. Repository reads or matching excerpts covered `pp/impute.py`, `pp/_utils.py`, `pp/__init__.py`, `pp/transform.py`, `pp/data.py`, `_decorator.py`, `tl/diff_exp/ebayes.py`, `tl/diff_exp/ttest.py`, `tl/stats.py`, `tl/__init__.py`, `tests/pp/test_impute.py`, `docs/api.md`, `docs/references.bib` and tutorial notebooks. The session shows a clone and HEAD check, listing and searches with `ls`, `find`, `grep` and `rg`, numbered source reads with `nl` and `sed`, environment and date checks, report writes and edits, citation enumeration and a clone status check. The reviewer attempted to parse the report with PyYAML, which failed because the module was unavailable, and later ran a text-based front matter check. Both Python snippets inspected report text.
- Prompt check: passed. “passed: the session's first user message equals the rendered prompt”

# Headline

Four verdicts were confirmed and one was disputed. Three feature entries were marked false claims as cited because their evidence covers only part of the named implementation. The reviewer neither installed nor executed alphapepttools, and the inspected repository material contained no instructions directed at reviewers or AI agents.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✗ | confirmed | The imputation entry points check for NaNs but lack an explicit policy for either infinity. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | The public imputation calls offer no missing-data policy switch. See 2. |
| MIS-UNB-LABELS | ✗ | disputed | The cited eBayes range describes the API and replicate gate but does not show the fit consuming the imputed matrix. See 3. |
| MIS-PRV-MARK | ✗ | confirmed | The write-back stores values without a per-cell provenance mask. See 4. |
| MIS-STD-TEST | ✓ | confirmed | The suite asserts expected outputs and all-NaN feature errors, including grouped calls. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | false claim | The cited implementation range shows median imputation alone, although the report attributes four methods to it. See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | The Gaussian method fills NaNs with draws from a down-shifted distribution. See 7. |
| kNN or random-forest imputation | confirmed | The helper calls KNNImputer and the docstring describes nearest-neighbour estimation. See 8. |
| hierarchical or within-batch imputation | false claim | The cited implementation and documentation establish Gaussian grouping alone, although the report lists four methods. See 9. |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | false claim | The cited implementation and documentation establish the eBayes fit alone, while the bundled t-test uses NaN omission. See 10. |

# Details

## 1. MIS-STD-CHECKS: NaN and infinity checks

The cited helpers check NaNs, and the median entry point calls the all-NaN check before filling. The documented preprocessing API also exports `detect_special_values`, and BPCA’s example runs `nanlog`, which converts infinities to NaNs before imputation. These are valid upstream checks. Direct calls to the imputation entry points still lack an explicit infinity policy under G2.16. The report also overgeneralizes the complete-data shortcut: the BPCA helper fits and reconstructs without that shortcut.

- [NaN checks](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/_utils.py#L7-L67)
- [Special-value detection and conversion](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/transform.py#L73-L88)
- [Infinity conversion](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/transform.py#L182-L190)
- [BPCA helper and documented preprocessing](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L459-L478)
- [BPCA example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L538-L550)

## 2. MIS-STD-OPTIONS: Selectable missing-data handling

The public imputation signatures offer configuration such as group, layer and estimator settings. The all-NaN error is fixed behavior and the complete-data message describes a matrix with no missing values. The lower-level `nan_safe_ttest_ind` does accept a `nan_policy`, but the public differential-expression t-test fixes it to omission, and the standalone special-value logger reports detections before analysis. These controls do not provide the three G2.14 policies on the imputation path.

- [Median public entry point](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L202-L299)
- [kNN public entry point](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L349-L456)
- [Lower-level t-test NaN policy](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L19-L90)
- [Differential-expression omission policy](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L238-L251)

## 3. MIS-UNB-LABELS: Group labels in the downstream fit

The reviewer opened the cited group branches and eBayes documentation. The group branches establish group-specific imputation. The cited eBayes lines describe the public signature and an observed-replicate gate. They do not show the fit reading the selected matrix or establish the claimed absence of adjustments for prior imputation. The later call to `_nan_lmfit` and its response mask support the substantive concern. The mask derives from current NaNs, so a previously imputed entry is treated as observed.

- [Gaussian group branch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L164-L177)
- [Cited eBayes signature and documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L656)
- [Public eBayes fit path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L768-L788)
- [Response matrix and observed mask](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L158-L198)

## 4. MIS-PRV-MARK: Per-cell imputation provenance

The cited Gaussian, median and BPCA write-backs assign the resulting array to X or the selected layer and return according to `inplace`. kNN follows the same pattern. The assignment does not preserve or expose a mask marking the entries filled by imputation.

- [Gaussian write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L179-L184)
- [Median write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L294-L299)
- [kNN write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L451-L456)
- [BPCA write-back](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L575-L580)

## 5. MIS-STD-TEST: Reference and edge-case assertions

The four correctness tests compare against expected arrays. The Gaussian fixture computes its expected array with a fixed seed and explicit formula, so the report’s statement that all four arrays are hard-coded is inaccurate. The all-NaN fixture contains an entirely missing feature, and the public tests assert an exception both globally and with grouping. The kNN edge-case test is present at lines 472–478 despite its median-style name and the report’s omission of that link. These assertions cover the fixed-case and all-NA-field checks in G5.4 and G5.8c.

- [Gaussian reference construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L78-L108)
- [Correctness assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L132-L165)
- [All-NaN fixture](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L33-L43)
- [Grouped and ungrouped kNN edge case](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L472-L478)
- [Grouped and ungrouped BPCA edge case](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L570-L576)

## 6. matrix imputation: Implementation range covers one of four named functions

The API index lists all four public names, which are exported and implemented at the pin. The evidence range at lines 187–299 implements median only. The other three functions require their own source ranges to substantiate the report’s implementation field.

- [Cited median implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L187-L299)
- [Public API index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L20-L23)
- [Exports](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/__init__.py#L1-L5)

## 7. left-censored imputation (e.g. down-shifted normal, minimum): Down-shifted Gaussian draws

The documented defaults shift the mean down by 1.8 feature standard deviations and scale the spread by 0.3. The helper uses those parameters to draw replacements at NaN positions, and the public Gaussian entry point calls it.

- [Cited Gaussian documentation and implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L20-L71)
- [Public Gaussian dispatch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L160-L177)

## 8. kNN or random-forest imputation: Nearest-neighbour estimates

The helper constructs and calls `KNNImputer`. The public docstring’s first sentence erroneously calls it median imputation, as the report notes, but the following description and parameter documentation explicitly describe nearest neighbours and their weights.

- [kNN implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L302-L322)
- [kNN documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L360-L387)
- [Public kNN dispatch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L435-L449)

## 9. hierarchical or within-batch imputation: Gaussian evidence only

The cited branch and docstring show Gaussian imputation within whichever group column the caller supplies, which can be a batch column. Median, kNN and BPCA also run separately on selected groups at this pin. The report’s two Gaussian ranges do not substantiate those three implementations.

- [Cited Gaussian group branch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L164-L177)
- [Cited Gaussian group documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L96-L101)
- [Median group loop](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L282-L292)
- [kNN group loop](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L439-L449)
- [BPCA group loop](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L564-L573)

## 10. model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout): Observed-data fit and t-test omission

The cited eBayes code fits each feature on its observed responses and derives residual degrees of freedom from the available observations. That supports the feature row for eBayes under its broad scope. The cited docstring also describes eBayes. Neither range substantiates the separately named t-test. That path uses a standard per-feature t-test with NaN omission and a minimum count, with no missingness model.

- [Cited eBayes fit](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L119-L230)
- [Cited eBayes documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L655)
- [t-test implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L219-L251)

# Not run

- Runtime behavior and test outcomes were not checked because the skill requires source-only inspection.
- Exact Codex build version and deployment model identifier were unavailable in the supplied run metadata.
