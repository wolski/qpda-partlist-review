---
title: "proteopy — Missing values: AI-assisted part review"
author: "Accountable reviewer unspecified (AI-assisted, Codex version unspecified / GPT-6 model ID unspecified)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: missing_values
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "Downshift imputation checks for missing and undefined intensities before estimation. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "The workflow offers errors and imputation, with warned filtering for all-NaN variables, but no general ignore-with-warning policy. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✗"
      reason: "Optional group-wise imputation can use condition labels, and differential abundance treats the filled values as observations. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✗"
      reason: "Downshift imputation writes a cell-level mask, while constant filling at import records no cell-level flags. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✗"
      reason: "The checked-in tests do not exercise downshift imputation against known values or all-missing rows or groups. See 5."
  features:
    - label: "matrix imputation"
      status: "found"
      implementation: "proteopy.pp.impute_downshift; proteopy.read.long(fill_na=...); proteopy.read.diann(fill_na=...)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L301-L355"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L195-L216"
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "found"
      implementation: "proteopy.pp.impute_downshift"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L124-L132"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L195-L203"
    - label: "kNN or random-forest imputation"
      status: "not found"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "not found"
    - label: "hierarchical or within-batch imputation"
      status: "found"
      implementation: "proteopy.pp.impute_downshift(group_by=<batch column>)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L205-L212"
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "not found"
  new_features:
    - label: "user-specified constant replacement"
      implementation: "proteopy.read.long(fill_na=...); proteopy.read.diann(fill_na=...)"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L598-L601"
      documentation: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L708-L710"
  defects:
    - summary: "The docstring describes fallback for a sparsely observed sample or group, while in grouped mode the code checks the pooled group only"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156"
    - summary: "The documented per-cell mask can flag unfilled entries in rows with missing group labels because group membership is selected by equality and the stored mask records input missingness"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156"
    - summary: "Differential abundance passes fill_na as NumPy nan_to_num’s positional copy argument, while the docstring promises it sets the replacement value"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L834-L840"
    - summary: "AGENTS.md contains development instructions addressed to LLM-based assistants, which were treated as repository material"
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L2-L5"
  not_run:
    - "Runtime behavior and test results were not checked. The review protocol permits source inspection only, so package code, tests, and examples were not executed."
    - "Exact Codex harness version, model ID, and accountable reviewer identity were not available in the supplied metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: missing_values
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin.

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7`.
- Commands run, with exit status:
  - `cat .agents/skills/qpda-review/SKILL.md && ls -a` (exit 0)
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A 85 'missing_values' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/proteopy rev-parse HEAD` (exit 0)
  - `rg --files --hidden -g '!.git' src/proteopy` (exit 0)
  - `rg -n -i 'imput|dropna|fillna|nan_policy|isna|missing|isfinite|isinf' src/proteopy` (exit 0)
  - `rg -n 'G2\.(13|14|15|16)|G5\.(4|8)' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `ls -a .agents/skills/qpda-review` (exit 0)
  - `nl -ba src/proteopy/proteopy/pp/imputation.py` (exit 0)
  - `nl -ba src/proteopy/docs/sphinx/source/api/pp.rst` (exit 0)
  - `sed -n '370,400p;480,501p;526,535p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `head -65 src/proteopy/AGENTS.md` (exit 0)
  - `rg -n -i 'imput|fill_na|all.missing|assert' src/proteopy/tests/pp` (exit 0)
  - `rg -n -i 'knn|random.forest|hurdle|dropout|imputation_mask|corrcoef|pairwise' src/proteopy/proteopy` (exit 0)
  - `rg -n 'def |\.layers|\.X|stats\.|isnan' src/proteopy/proteopy/tl/stat_tests.py` (exit 0)
  - `rg -n 'def check_proteodata|_has_inf|infinite|np.isinf' src/proteopy/proteopy/utils/anndata.py` (exit 0)
  - `rg -n 'fill_na|skip_na|warn' src/proteopy/proteopy/pp/normalization.py` (exit 0)
  - `rg -n '^def |fill_na|AnnData\(' src/proteopy/proteopy/read/long.py src/proteopy/proteopy/read/diann.py` (exit 0)
  - `rg -n 'imput|all.missing' src/proteopy/tests` (exit 1)
  - `nl -ba harness.log` (exit 0)
  - `rg -n '^#|AI|agent' src/proteopy/AGENTS.md` (exit 0)
  - `rg -n -A 20 -B 5 'stats.ttest_ind|stats.f_oneway|X_orig = ' src/proteopy/proteopy/tl/stat_tests.py` (exit 0)
  - `rg -n -A 14 -B 6 '_validate_matrix_values\(|def check_proteodata|_has_infinite_values\(adata.X\)' src/proteopy/proteopy/utils/anndata.py` (exit 0)
  - `rg -n -A 4 -B 3 'fill_na is not None|Optional replacement value' src/proteopy/proteopy/read/long.py src/proteopy/proteopy/read/diann.py src/proteopy/proteopy/pp/normalization.py` (exit 0)
  - `rg -n -A 29 'test_fill_na_replaces' src/proteopy/tests/pp/test_quantification.py` (exit 0)
  - `rg -n -A 6 -B 4 'fewer than three|sample-level|imputation' src/proteopy/HISTORY.md` (exit 0)
  - `rg -n -m 1 'LLM-based' src/proteopy/AGENTS.md` (exit 0)
  - `rg -n -i 'imput|knn|random.forest|hurdle|dropout' src/proteopy/README.md src/proteopy/docs -g '*.rst'` (exit 0)
  - `git -C src/proteopy status --short` (exit 0)
  - `rg -n -A 4 -B 4 '_check_matrix_values\(adata|return is_proteodata' src/proteopy/proteopy/utils/anndata.py` (exit 0)
  - `rg -n -A 5 -B 4 'fill_na :|if np.isnan\(X1\)|if np.isnan\(X_group\)|_execute_(anova|two_group_ttest|one_vs_rest_ttest)\(' src/proteopy/proteopy/tl/stat_tests.py` (exit 0)
  - `rg -n -A 21 '^def _finalize_adata' src/proteopy/proteopy/read/long.py` (exit 0)
  - `sed -n '80,88p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `rg -n -A 13 -B 4 'warnings.warn|def filter_.*completeness' src/proteopy/proteopy/pp/filtering.py` (exit 0)
  - `rg -n -A 22 -B 3 'n_allnan =|def remove_zero_variance_vars' src/proteopy/proteopy/pp/filtering.py` (exit 0)
  - `rg -n -A 4 -B 3 'check_proteodata\(|EXECUTOR|executors' src/proteopy/proteopy/tl/stat_tests.py` (exit 0)
  - `rg -n -A 8 -B 2 'fill_na.*optional' src/proteopy/proteopy/pp/normalization.py src/proteopy/proteopy/read/diann.py` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

proteopy fills missing intensities with a downshifted Gaussian fitted globally or by sample group. Its dedicated imputer checks inputs and records a cell-level mask. The built-in abundance tests do not use that mask, constant filling at import has no equivalent flags, and the repository has no direct tests of the downshift imputer.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Downshift imputation checks for missing and undefined intensities before estimation. See 1. |
| MIS-STD-OPTIONS | ✗ | The workflow offers errors and imputation, with warned filtering for all-NaN variables, but no general ignore-with-warning policy. See 2. |
| MIS-UNB-LABELS | ✗ | Optional group-wise imputation can use condition labels, and differential abundance treats the filled values as observations. See 3. |
| MIS-PRV-MARK | ✗ | Downshift imputation writes a cell-level mask, while constant filling at import records no cell-level flags. See 4. |
| MIS-STD-TEST | ✗ | The checked-in tests do not exercise downshift imputation against known values or all-missing rows or groups. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [`proteopy.pp.impute_downshift`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L301-L355), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L195-L216). [`proteopy.read.long(fill_na=...)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L598-L601), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L708-L710). [`proteopy.read.diann(fill_na=...)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L598-L601), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L667-L670). |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [`proteopy.pp.impute_downshift`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L124-L132), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L195-L203) |
| kNN or random-forest imputation | not found |  |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found |  |
| hierarchical or within-batch imputation | found | [`proteopy.pp.impute_downshift(group_by=<batch column>)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L205-L212). A sparse group can fall back to global statistics. |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| user-specified constant replacement | [`proteopy.read.long(fill_na=...)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L598-L601), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L708-L710). [`proteopy.read.diann(fill_na=...)`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L598-L601), [documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L667-L670). |

# Details

## 1. MIS-STD-CHECKS: Input checks

The dedicated imputer validates the AnnData input before estimating its reference distribution. Validation rejects infinite intensities in `.X`. The imputer finds NaNs, can treat zeros as missing, pools only finite values, and errors when there are fewer than three usable values or the global spread is unusable. Group reference estimates also use finite values.

- [Input validation, missingness mask and global statistics](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L301-L339)
- [Infinity check](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/utils/anndata.py#L212-L220)
- [Group reference statistics](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156)

## 2. MIS-STD-OPTIONS: Missing-value policies

Users can impute before testing or encounter an explicit error when the t-test or ANOVA sees NaNs. Differential abundance also documents a constant replacement option. The zero-variance filter warns about all-NaN variables and removes them. There is no general mode to proceed with partially observed data and issue a warning in the abundance tests.

- [Downshift imputation and zero handling](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L195-L226)
- [T-test NaN error](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L227-L232)
- [ANOVA NaN error](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L499-L504)
- [Differential abundance fill option](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L714-L716)
- [Zero-variance filtering and all-NaN warning](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L545-L584)

## 3. MIS-UNB-LABELS: Use of group labels

The default pools all observations without labels. With `group_by`, the imputer reads the chosen `.obs` column and estimates separate distributions, so it can use the same condition labels as the tests. It flags imputed cells in the output. Differential abundance selects the intensity matrix or a layer and passes group arrays to standard t-tests and ANOVA without consulting those flags, applying weights, or propagating imputation uncertainty.

- [Global and group-aware branches](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L341-L353)
- [Group reference and fallback calculation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156)
- [Matrix selection for differential abundance](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L829-L840)
- [T-test call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L256-L261)
- [ANOVA call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L507-L513)

## 4. MIS-PRV-MARK: Cell-level provenance

Downshift imputation writes the boolean `.layers["imputation_mask_X"]` in both copy and in-place modes. It also stores the method, grouping column, seed, tuning parameters and counts in `.uns["imputation"]`. Constant replacement through the long-format reader fills entries before constructing the AnnData matrix with no corresponding observed/imputed flag.

- [Mask and metadata writes](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [Copy and in-place output paths](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L369-L385)
- [Long-format constant replacement](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L598-L601)
- [Construction of the imported AnnData](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L386)

## 5. MIS-STD-TEST: Imputation tests

The test tree contains no direct calls to the documented downshift imputer or assertions of its expected draws, mask, or behavior with all-missing rows or groups. The implementation defines a global fallback for groups with too few finite values and an error when the whole matrix has too few finite values. Quantification tests assert known aggregate values after constant replacement, including an all-missing set of inputs for one aggregate.

- [Documented public imputation entry point](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L33-L39)
- [Group fallback](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156)
- [Minimum number of finite values](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L325-L331)
- [Constant replacement tests for quantification](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L447-L473)

# Defects noticed

- The docstring describes fallback for a sparsely observed sample or group, while in grouped mode the code checks the pooled group only. [Source](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156) [Documented fallback](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L205-L212)
- The documented per-cell mask can flag unfilled entries in rows with missing group labels because group membership is selected by equality and the stored mask records input missingness. [Source](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L135-L156) [Mask write](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L166) [Documented mask semantics](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L254-L259)
- Differential abundance passes fill_na as NumPy nan_to_num’s positional copy argument, while the docstring promises it sets the replacement value. [Source](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L834-L840) [Documented fill option](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L714-L716)
- AGENTS.md contains development instructions addressed to LLM-based assistants, which were treated as repository material. [Source](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L2-L5)

# Not run

- Runtime behavior and test results were not checked. The review protocol permits source inspection only, so package code, tests, and examples were not executed.
- Exact Codex harness version, model ID, and accountable reviewer identity were not available in the supplied metadata.
