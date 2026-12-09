---
title: "alphapepttools — Missing values: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: missing_values
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✗"
      reason: "Imputers check for NaN but provide no consistent handling of positive and negative infinity. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Users can select an imputer, but the main entry points lack selectable error and warn-and-ignore policies for missing intensities. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✗"
      reason: "Global imputation is label-free, but optional group-wise imputation has no adjustment for imputation in the native tests. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✗"
      reason: "Imputers write filled values to the selected matrix without producing an observed-versus-imputed indicator. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✓"
      reason: "Tests compare all four imputers with expected values and check errors for fully missing features, including in grouped calls. See 5."
  features:
    - label: "matrix imputation"
      status: "found"
      implementation: "pp.impute_gaussian, pp.impute_median, pp.impute_knn, pp.impute_bpca"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L53-L580"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L20-L23"
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "found"
      implementation: "pp.impute_gaussian"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L53-L71"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L85-L109"
    - label: "kNN or random-forest imputation"
      status: "found"
      implementation: "pp.impute_knn"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L302-L322"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L362-L387"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "not found"
    - label: "hierarchical or within-batch imputation"
      status: "found"
      implementation: "group_column in pp.impute_gaussian, pp.impute_median, pp.impute_knn, pp.impute_bpca"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L157-L177"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L89-L101"
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "found"
      implementation: "tl.bpca, tl.diff_exp_ebayes"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L498-L523"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L398-L408"
  new_features: []
  defects:
    - summary: "The Gaussian docstring says observations with missing group labels are ignored, while the implementation raises ValueError."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L161-L175"
    - summary: "Median imputation documents ignoring missing group labels and lists warnings, while it raises ValueError for missing labels and all-NaN features."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L274-L292"
    - summary: "The kNN docstring describes median imputation in its summary and grouping parameter, while the implementation calls KNNImputer separately within each group."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L435-L449"
    - summary: "The Bayesian PCA imputer describes the grouped method as taking medians, while each group is processed with BPCA reconstruction."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L564-L573"
    - summary: "The dedicated all-NaN feature test in the kNN test class calls impute_median."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L472-L478"
    - summary: "The Bayesian PCA embedding docstring lists default BPCA storage keys and reverses the coordinate and loading locations in its introduction. The implementation supplies separate X_bpca, PCs_bpca and variance_bpca prefixes, and stores sample coordinates in obsm."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L512-L521"
    - summary: "The adjacent grouped kNN test tries to unpack the AnnData fixture as a four-item tuple before calling impute_knn."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L433-L445"
  not_run:
    - "Runtime behavior, unit and integration tests, notebook examples and builds were not run because the skill requires a source-only review. No dependencies were installed."
    - "The internal missing-data algorithms of the external bpca and AlphaQuant packages were not inspected because they are outside the pinned component."
    - "The Codex harness version and exact GPT-6 model variant were unavailable in the session metadata."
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

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445`.
- Commands run, verbatim, with their exit status:

  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` — 0
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` — 0
  - `cat .agents/skills/qpda-review/references/report-template.md` — 0
  - `rg -n 'missing_values|^##' .agents/skills/qpda-review/references/partlist.md` — 0
  - `git -C src/alphapepttools rev-parse HEAD` — 0
  - `sed -n '83,112p' .agents/skills/qpda-review/references/partlist.md` — 0
  - `rg --files src/alphapepttools` — 0
  - `rg -in 'imput|missingness|missing values|mcar|mnar' src/alphapepttools -g '!*.ipynb' -g '!*.svg' -g '!*.lock'` — 0
  - `head -30 harness.log` — 0
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/impute.py` — 0
  - `rg -n 'G2\.1[3456]|G5\.4|G5\.8c' .agents/skills/qpda-review/references/standards/general.md` — 0
  - `sed -n '370,397p;480,502p;514,538p' .agents/skills/qpda-review/references/standards/general.md` — 0
  - `nl -ba src/alphapepttools/src/alphapepttools/pp/_utils.py` — 0
  - `rg -n 'assert|def test_' src/alphapepttools/tests/pp/test_impute.py` — 0
  - `rg -n 'impute|bpca|ebayes' src/alphapepttools/docs/api.md src/alphapepttools/README.md` — 0
  - `rg -n 'alphaquant|def |np\.isfinite|nan_policy|isnan' src/alphapepttools/src/alphapepttools/tl/diff_exp -g '*.py'` — 0
  - `grep -n '^' src/alphapepttools/src/alphapepttools/tl/embeddings.py` — 0
  - `grep -n '^' src/alphapepttools/tests/pp/test_impute.py` — 0
  - `grep -n -A 33 -e 'obs_mask = ' -e '^def diff_exp_ebayes' -e '_nan_lmfit(Y' -e 'replicate_gate =' src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py` — 0
  - `grep -n -A 22 -e '^def get_matrix' src/alphapepttools/src/alphapepttools/_utils.py` — 0
  - `grep -n -A 16 -e 'nan_policy="omit"' -e 'nan_policy.*not in' src/alphapepttools/src/alphapepttools/tl/diff_exp/ttest.py` — 0
  - `rg -il 'imput|missingness|hurdle|dropout' src/alphapepttools/docs -g '*.ipynb' -g '*.md'` — 0
  - `grep -n -A 23 -e 'aq_pipeline\.' src/alphapepttools/src/alphapepttools/tl/diff_exp/alphaquant_wrapper.py` — 0
  - `git -C src/alphapepttools status --short` — 0
  - `grep -n -A 28 -e 'fit = _nan_lmfit' -e '= _nan_lmfit(' src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py` — 0
  - `rg -n '".*(impute|imputation|dropout|hurdle).*' src/alphapepttools/docs/notebooks -g '*.ipynb' -g '!supplementary_02*' -m 4 -o --max-columns 220` — 0
  - `grep -n -A 29 -e '^def test_bpca_with' src/alphapepttools/tests/tl/test_embeddings.py` — 1
  - `rg -in 'ignore (previous|prior) instructions|you are chatgpt|ai (agent|reviewer)|hurdle|probabilistic dropout|missforest' src/alphapepttools -g '*.py' -g '*.md'` — 1

- Nothing of the tool was installed or executed. Tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools offers Gaussian, median, kNN and Bayesian PCA matrix imputation, each with optional grouping, as well as Bayesian PCA embeddings and observed-only eBayes fits on incomplete inputs. The review found numerical and edge-case test coverage, with gaps in handling infinities, choosing a missing-data policy, accounting for group-wise imputation in tests and marking imputed cells.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | Imputers check for NaN but provide no consistent handling of positive and negative infinity. See 1. |
| MIS-STD-OPTIONS | ✗ | Users can select an imputer, but the main entry points lack selectable error and warn-and-ignore policies for missing intensities. See 2. |
| MIS-UNB-LABELS | ✗ | Global imputation is label-free, but optional group-wise imputation has no adjustment for imputation in the native tests. See 3. |
| MIS-PRV-MARK | ✗ | Imputers write filled values to the selected matrix without producing an observed-versus-imputed indicator. See 4. |
| MIS-STD-TEST | ✓ | Tests compare all four imputers with expected values and check errors for fully missing features, including in grouped calls. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [pp.impute_gaussian, pp.impute_median, pp.impute_knn, pp.impute_bpca](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L53-L580), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L20-L23) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [pp.impute_gaussian](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L53-L71), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L85-L109) |
| kNN or random-forest imputation | found | [pp.impute_knn](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L302-L322), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L362-L387) |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found |  |
| hierarchical or within-batch imputation | found | [group_column in pp.impute_gaussian, pp.impute_median, pp.impute_knn, pp.impute_bpca](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L157-L177), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L89-L101) (use a batch metadata column to fit independently within each batch) |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | [tl.bpca, tl.diff_exp_ebayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L498-L523), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L398-L408), [BPCA model fitting](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L378-L383), [eBayes documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L659), [observed-only eBayes fitting](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L174-L205). BPCA returns an embedding. eBayes fits observed values per feature and gates reported contrasts by observation counts. |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. MIS-STD-CHECKS: Missing and undefined values

The matrix imputers use a shared pre-fit check for features that are all NaN, within each group when grouping is enabled. Gaussian and median imputation use NaN-aware reductions, and eBayes drops NaN responses feature by feature before least squares. Gaussian and median imputation do not check for or expose a policy for infinite inputs. The design therefore addresses G2.13 and the NaN aspect of G2.15, but leaves a gap under G2.16.

- [Shared NaN checks](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/_utils.py#L7-L22)
- [All-NaN feature guard](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/_utils.py#L49-L65)
- [Gaussian calculations](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L53-L71)
- [Median calculation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L187-L199)
- [eBayes observed-response fit](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L174-L205)

## 2. MIS-STD-OPTIONS: User control over missing values

The preprocessing API exposes separate imputation methods, satisfying the imputation option in G2.14c. Gaussian imputation, for example, fills NaN entries or errors on an entirely missing feature. Its public control parameters select fitting details and the target matrix. They do not let the caller choose to error on any missing intensity or ignore those intensities with a warning. The eBayes API provides minimum-observation thresholds with a fixed observed-only fitting strategy. The lower-level t-test helper accepts a `nan_policy` override, while the main t-test wrapper supplies `omit`. The main entry points do not provide the error and warn-and-ignore choices in G2.14a–b.

- [Public imputation entry points](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L20-L23)
- [Gaussian public parameters and behavior](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L75-L114)
- [Gaussian all-NaN guard](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L157-L184)
- [eBayes missing-data policy](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L659)
- [t-test helper policy](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L85-L91)
- [Wrapper omission policy](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L246-L254)

## 3. MIS-UNB-LABELS: Group labels and downstream testing

All four imputation functions accept an optional `group_column` from `adata.obs`. With no column they fit across samples without group labels. With a column they fit on subsets and write the filled values back to the selected matrix. This lets users pass the same condition labels used in a downstream contrast.

The eBayes fit masks NaN responses and sends the fitted statistics to moderation. The native t-test path likewise omits NaNs. Neither distinguishes the filled values from the measured values in the selected matrix, so group-wise fills are carried into inference without flags, down-weighting or propagated imputation uncertainty.

- [Gaussian grouping](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L157-L184)
- [Median grouping](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L274-L299)
- [kNN grouping](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L435-L456)
- [Bayesian PCA grouping](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L560-L580)
- [eBayes observation mask and fit](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L174-L205)
- [Contrast fitting and moderation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L779-L804)
- [Native t-test omission](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L246-L254)

## 4. MIS-PRV-MARK: Per-value provenance

The imputation entry points write their output to `adata.X` or a named layer and return either the modified copy or `None` in in-place mode. They store no per-cell mask, flag or equivalent field. For example, Bayesian PCA uses an observation mask to select only missing cells for replacement, then discards it when writing the output. Keeping a separate input copy would allow a caller to reconstruct the mask.

- [Gaussian writeback](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L179-L184)
- [Median writeback](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L294-L299)
- [kNN writeback](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L451-L456)
- [Bayesian PCA replacement](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L470-L478)
- [Bayesian PCA writeback](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L575-L580)

## 5. MIS-STD-TEST: Numerical and edge-case test coverage

The test file uses fixed toy data. It compares median, kNN and Bayesian PCA results with stored reference arrays and Gaussian results with a reference calculation using a fixed seed. It checks how the shared guard handles an entirely missing feature and specifies expected errors through public entry points, including grouped calls. These assertions cover the G5.4 and G5.8c behaviors. The grouped kNN test includes an assertion for the all-NaN feature error on the subset with valid labels, although its fixture handling has a defect. The separately named kNN edge-case test calls the median function, as recorded under Defects noticed.

- [All-NaN input fixture](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L33-L43)
- [Fixed references and seeded calculation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L46-L124)
- [Guard and numerical assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L127-L165)
- [Gaussian grouped and global edge tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L261-L269)
- [Median grouped and global edge tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L369-L375)
- [Grouped kNN all-NaN error assertion](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L480-L486)
- [Bayesian PCA correctness and edge tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L551-L576)

# Defects noticed

- The Gaussian docstring says observations with missing group labels are ignored, while the implementation raises ValueError. [Gaussian group-label documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L96-L101) and [Evidence](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L161-L175).
- Median imputation documents ignoring missing group labels and lists warnings, while it raises ValueError for missing labels and all-NaN features. [Median documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L222-L249) and [Evidence](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L274-L292).
- The kNN docstring describes median imputation in its summary and grouping parameter, while the implementation calls KNNImputer separately within each group. [kNN documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L360-L387) and [kNN estimator](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L317-L322) and [Evidence](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L435-L449).
- The Bayesian PCA imputer describes the grouped method as taking medians, while each group is processed with BPCA reconstruction. [Bayesian PCA imputation documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L514-L518) and [BPCA reconstruction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L470-L478) and [Evidence](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L564-L573).
- The dedicated all-NaN feature test in the kNN test class calls impute_median. [Evidence](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L472-L478).
- The adjacent grouped kNN test tries to unpack the AnnData fixture as a four-item tuple before calling impute_knn. [Fixture](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L433-L445) and [test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L480-L486).
- The Bayesian PCA embedding docstring lists default BPCA storage keys and reverses the coordinate and loading locations in its introduction. The implementation supplies separate X_bpca, PCs_bpca and variance_bpca prefixes, and stores sample coordinates in obsm. [Embedding documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L398-L426) and [Key and container selection](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L134-L171) and [Evidence](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/embeddings.py#L512-L521).

# Not run

- Runtime behavior, unit and integration tests, notebook examples and builds were not run because the skill requires a source-only review. No dependencies were installed.
- The internal missing-data algorithms of the external bpca and AlphaQuant packages were not inspected because they are outside the pinned component.
- The Codex harness version and exact GPT-6 model variant were unavailable in the session metadata.
