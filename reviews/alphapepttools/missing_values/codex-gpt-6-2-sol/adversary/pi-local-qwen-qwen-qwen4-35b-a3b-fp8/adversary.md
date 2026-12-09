---
title: "alphapepttools — Missing values: adversary review"
author: "pi adversary reviewer (AI-assisted, pi version not recorded / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: missing_values
  reviewed_report:
    harness: Codex
    model: GPT-6
  harness: pi (version not recorded)
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: MIS-STD-CHECKS
      outcome: "confirmed"
      reason: "The imputation path checks only for NaN (np.isnan-based guards and reductions) and no inf handling exists in it. See 1."
    - criterion: MIS-STD-OPTIONS
      outcome: "confirmed"
      reason: "The four impute entry points expose no parameter to error on or ignore-with-warning missing intensities; they only impute or raise on all-NaN features. See 2."
    - criterion: MIS-UNB-LABELS
      outcome: "confirmed"
      reason: "Group-wise imputation via group_column exists, and neither the eBayes nor the native t-test path flags, down-weights or propagates uncertainty for imputed values. See 3."
    - criterion: MIS-PRV-MARK
      outcome: "confirmed"
      reason: "All four imputers write filled values into adata.X or a layer and store no per-cell observed-versus-imputed mask anywhere. See 4."
    - criterion: MIS-STD-TEST
      outcome: "confirmed"
      reason: "All four imputers are compared with fixed reference arrays, and all-NaN-feature errors are asserted through public entry points including grouped calls for Gaussian, median and BPCA. See 5."
  feature_checks:
    - label: "matrix imputation"
      outcome: "confirmed"
      reason: "pp.impute_gaussian, pp.impute_median, pp.impute_knn and pp.impute_bpca exist and fill missing matrix entries; api.md lists all four. See 6."
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      outcome: "confirmed"
      reason: "pp.impute_gaussian samples from a distribution centred std_offset standard deviations below the feature mean, a down-shifted normal for low-abundance values. See 7."
    - label: "kNN or random-forest imputation"
      outcome: "confirmed"
      reason: "pp.impute_knn wraps sklearn.impute.KNNImputer and estimates missing values from the k nearest observations. See 8."
    - label: "hierarchical or within-batch imputation"
      outcome: "confirmed"
      reason: "All four imputers accept group_column and restrict imputation to samples within each group, which realises within-batch imputation when a batch column is passed. See 9."
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      outcome: "confirmed"
      reason: "tl.bpca fits a probabilistic model that explicitly supports missing values and returns an embedding without filling a matrix, and tl.diff_exp_ebayes fits observed values per feature and gates contrasts by observation counts. See 10."
  not_run:
    - "No tool code, tests, scripts or builds were run; verification was source-only per the skill's ground rules."
    - "The report's defect entry \"missingness-mechanism-specific imputation, chosen per value or per protein\" has status \"not found\" and was not checked, per the skill."
    - "The Defects noticed list of the report was not re-verified; the skill scopes checks to verdicts and found features."
    - "Internal missing-data algorithms of the external bpca and AlphaQuant packages were not inspected; they are outside the pinned component."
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

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (tag v0.5.1)
- Session read: the session is a Codex session (cli_version 0.174.0). It cloned v0.5.1, read the review skill and standards, then read only source: full files `pp/impute.py`, `pp/_utils.py`, `tests/pp/test_impute.py`, `tl/embeddings.py` (via `nl -ba` or `grep -n '^'`), targeted greps with context on `tl/diff_exp/ebayes.py`, `tl/diff_exp/ttest.py`, `tl/diff_exp/alphaquant_wrapper.py`, `_utils.py` (`get_matrix`), `docs/api.md` and `README.md`, plus repo-wide `rg` searches for imputation/missingness/hurdle/dropout terms and for prompt-injection text. No installation or execution of the tool occurred; every file cited as evidence in the report was opened by the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All five verdicts are confirmed and all five found features are confirmed; no false feature claims were found. The review's evidence links all resolve at the pinned commit and were all opened by the review session, and the session shows no execution of the tool and no injected instructions in the repository text.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| MIS-STD-CHECKS | ✗ | confirmed | The imputation path checks only for NaN; no inf handling exists in it. See 1. |
| MIS-STD-OPTIONS | ✗ | confirmed | No impute entry point offers error or warn-and-ignore policies for missing intensities. See 2. |
| MIS-UNB-LABELS | ✗ | confirmed | Group-wise imputation exists but downstream tests do not account for imputed values. See 3. |
| MIS-PRV-MARK | ✗ | confirmed | Imputers write filled values with no observed-versus-imputed indicator. See 4. |
| MIS-STD-TEST | ✓ | confirmed | Correctness tests against references and grouped all-NaN error tests exist for the imputers. See 5. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| matrix imputation | confirmed | The four public impute functions exist and fill matrix entries; documented in api.md. See 6. |
| left-censored imputation (e.g. down-shifted normal, minimum) | confirmed | pp.impute_gaussian implements a down-shifted normal. See 7. |
| kNN or random-forest imputation | confirmed | pp.impute_knn wraps sklearn KNNImputer. See 8. |
| hierarchical or within-batch imputation | confirmed | group_column restricts imputation within groups in all four imputers. See 9. |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | confirmed | tl.bpca and tl.diff_exp_ebayes handle unobserved values in the model without filling a matrix. See 10. |

# Details

## 1. MIS-STD-CHECKS: NaN-only checks, no infinity handling

Verified at the pinned commit: the shared guards `_is_data_complete` and `_raise_on_nan_values` use `np.isnan` / `pd.isna` exclusively, and the imputation kernels use `np.isnan`, `np.nanstd`, `np.nanmean` and `np.nanmedian`. A repo-wide search for `isfinite`/`isinf` in `pp/` and `tl/diff_exp/` found no infinity check in the imputation path (the only `np.isfinite` use is on moderated variances in `ebayes.py`, not an input check). `pp.detect_special_values` can detect infinities but is a separate detection utility, not part of the imputation entry points, so the report's ✗ against G2.16 stands. All cited evidence lines show what the report says.

- [Shared NaN checks](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/_utils.py#L7-L22)
- [All-NaN feature guard](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/_utils.py#L49-L65)
- [Gaussian calculations](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L53-L71)

## 2. MIS-STD-OPTIONS: no error or warn-and-ignore policy in the impute entry points

Verified: the public signatures of `impute_gaussian`, `impute_median`, `impute_knn` and `impute_bpca` (impute.py L75-L114, L203-L231, L350-L387, L482-L523) contain no parameter selecting a missing-data policy; the only failure behaviour is a fixed `ValueError` on all-NaN features or NaN group labels. The report correctly notes that the t-test helper defaults `nan_policy` to `"omit"` while allowing override (ttest.py L85-L91) and that the wrapper hard-codes `nan_policy="omit"` (ttest.py L246-L254). `pp.filter_data_completeness` offers flag/drop filtering but is not a missing-value policy on the imputation entry points, so G2.14a–b remain unsatisfied and the ✗ stands.

- [Public imputation entry points](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L20-L23)
- [Gaussian public parameters](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L75-L114)
- [t-test helper policy](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L85-L91)

## 3. MIS-UNB-LABELS: group-wise imputation not accounted for downstream

Verified: all four imputers accept `group_column` and impute per group (impute.py L157-L184, L274-L299, L435-L456, L560-L580). In the downstream paths, `_nan_lmfit` masks NaN responses per feature (ebayes.py L174-L205) and `diff_exp_ebayes` sends fitted statistics to moderation without any flag for imputed cells (ebayes.py L779-L804); the native t-test path likewise omits NaNs (ttest.py L246-L254). Nothing distinguishes filled from measured values, so the criterion's requirement that group-aware imputation be accounted for in the test is unmet and the ✗ stands. The cited lines all show the claimed code.

- [Gaussian grouping](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L157-L184)
- [eBayes observation mask and fit](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L174-L205)
- [Contrast fitting and moderation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L779-L804)

## 4. MIS-PRV-MARK: no observed-versus-imputed indicator

Verified: each imputer ends by assigning the filled array back to `adata.X` or `adata.layers[layer]` (impute.py L179-L184, L294-L299, L451-L456, L575-L580), and `_impute_bpca` builds and discards its NaN mask inside the replacement step (L470-L478). A search of `pp/` and `tl/embeddings.py` for any stored mask or observed/imputed indicator found none. The ✗ against the per-value provenance requirement stands; the cited writeback lines match the report's description.

- [Gaussian writeback](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L179-L184)
- [Bayesian PCA replacement](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L470-L478)
- [Bayesian PCA writeback](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L575-L580)

## 5. MIS-STD-TEST: correctness and edge-case coverage exists

Verified: unit tests compare `_impute_nanmedian`, `_impute_knn`, `_impute_gaussian` and `_impute_bpca` against fixed reference arrays (test_impute.py L127-L165), with a seeded Gaussian reference (L78-L108), and the AnnData-level tests assert the same references including grouped fits. All-NaN-feature errors are asserted through the public entry points parametrised over `group_column` in `None` and `"sample_group"` for Gaussian (L261-L269), median (L369-L375) and BPCA (L570-L576). The report's ✓ rests on this coverage; the broken kNN edge test (which calls `impute_median`, L472-L478) and the fixture-unpacking defect in the grouped kNN test (L480-L486) are disclosed by the report itself as defects and do not remove the coverage of the other three imputers and the shared guard. The cited lines show the claimed assertions.

- [Guard and numerical assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L127-L165)
- [Gaussian grouped and global edge tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L261-L269)
- [Bayesian PCA correctness and edge tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L551-L576)

## 6. matrix imputation: four public impute functions exist

Verified: `impute_gaussian`, `impute_median`, `impute_knn` and `impute_bpca` are defined in `pp/impute.py` within the cited range L53-L580 and are exported through `docs/api.md` L20-L23. Each fills missing entries in `adata.X` or a named layer. The implementation, evidence and documentation links all support the label.

- [Imputation implementations](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L53-L580)
- [API documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L20-L23)

## 7. left-censored imputation: down-shifted normal in impute_gaussian

Verified: `_impute_gaussian` centres the sampling distribution at `mean - std_offset * std` (default shift 1.8 standard deviations below the feature mean) with standard deviation `std_factor * std`, explicitly mirroring Perseus-style low-abundance imputation (impute.py L53-L71), and the public docstring at L85-L109 describes this downshifted distribution. The cited lines show the claimed method; the label's "down-shifted normal" example matches.

- [Down-shifted gaussian calculation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L53-L71)
- [Public docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L85-L109)

## 8. kNN imputation: sklearn KNNImputer wrapper

Verified: `_impute_knn` instantiates `sklearn.impute.KNNImputer` with `n_neighbors` and `weights` and calls `fit_transform` (impute.py L302-L322); `impute_knn` exposes these parameters and documents replacement "based on non-missing values in the k nearest observations" (L362-L387). No random-forest imputer exists, but the label is a disjunction and the kNN branch is fully implemented. Confirmed.

- [kNN estimator](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L302-L322)
- [kNN public documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L362-L387)

## 9. hierarchical or within-batch imputation: group_column

Verified: all four imputers accept `group_column`, group `adata.obs` by it, and impute each group's subset independently (e.g. Gaussian at impute.py L157-L177; docstring at L89-L101 describes group-wise fits). Passing a batch metadata column therefore restricts imputation to observations within the same batch, which satisfies the "within-batch" branch of the feature-row scope; no batch hierarchy is offered, but the label is a disjunction. Confirmed.

- [Gaussian grouping implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L157-L177)
- [Group-wise documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L89-L101)

## 10. model-based handling without an imputed matrix: tl.bpca and tl.diff_exp_ebayes

Verified: `tl.bpca` fits the external `BPCA` model on the data and returns latent coordinates, loadings and variance without writing any imputed matrix (embeddings.py L498-L523); its docstring states it is a "Bayesian implementation of PCA that explicitly supports missing values" (L398-L408). `tl.diff_exp_ebayes` documents that it "handles missing values without imputation", fits each feature on its observed responses, and suppresses contrasts unless both conditions meet minimum observation counts (ebayes.py L638-L659, L174-L205). Both cited implementations exist and do what the label says.

- [BPCA embedding implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L498-L523)
- [BPCA docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L398-L408)
- [eBayes missing-data documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L659)

# Not run

- No tool code, tests, scripts, examples or builds were run; all verification was source-only, per the skill's ground rules.
- The report's feature entry "missingness-mechanism-specific imputation, chosen per value or per protein" has status "not found" and was not checked, per the skill.
- The report's Defects noticed list was not re-verified; the skill scopes checks to verdicts and found features.
- The internal missing-data algorithms of the external `bpca` and AlphaQuant packages were not inspected; they are outside the pinned component.