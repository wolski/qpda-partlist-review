---
title: "alphapepttools — Missing values: AI-assisted part review"
author: "qpda-review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "Imputation entry points check for missing values before acting (raise on all-NaN features, skip complete data), reductions are NaN-aware, and detect_special_values/nanlog cover NaN and infinite values. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Impute, ignore and filter routes exist as separate functions, but no function offers a choice of handling, and the ignore route (nan-safe tests) issues no warning as G2.14b requires. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✗"
      reason: "All four imputation functions offer group-aware imputation via `group_column`, but imputed values are not flagged, down-weighted, or propagated in any downstream test. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✗"
      reason: "Imputation writes filled values into `.X` or a layer and records nothing per value; no observed/imputed marking exists anywhere in the imputation code. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✓"
      reason: "All four methods are tested against fixed reference arrays (gaussian with a fixed seed), and the all-NaN-feature edge case is tested to raise for each method, globally and per group. See 5."
  features:
    - label: "matrix imputation"
      status: "found"
      implementation: "at.pp.impute_gaussian, at.pp.impute_median, at.pp.impute_knn, at.pp.impute_bpca"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L75-L184"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L20-L23"
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "found"
      implementation: "at.pp.impute_gaussian (Perseus-style down-shifted normal; std_offset/std_factor tunable)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L20-L72"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L85-L101"
    - label: "kNN or random-forest imputation"
      status: "found"
      implementation: "at.pp.impute_knn (wraps sklearn.impute.KNNImputer)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L302-L322"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L22"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "not found"
    - label: "hierarchical or within-batch imputation"
      status: "found"
      implementation: "group_column argument of at.pp.impute_gaussian, at.pp.impute_median, at.pp.impute_knn, at.pp.impute_bpca (restricts imputation to observations within each level of any categorical obs column, e.g. a batch column)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L164-L177"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L96-L101"
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "found"
      implementation: "at.tl.diff_exp_ebayes (per-feature linear fit on observed values only, per-feature degrees of freedom, inestimable contrasts suppressed)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L119-L230"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L659"
  new_features: []
  defects:
    - summary: "impute_knn's docstring summary line says 'Impute missing values using median imputation', contradicting the kNN behaviour the same docstring and code document."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L360-L364"
  not_run:
    - "Nothing was installed or executed; all tests and notebooks were read, not run (skill ground rule)."
    - "Third-party imputation internals (sklearn.impute.KNNImputer, bpca.BPCA) were not inspected; they are external dependencies outside the repository."
    - "Notebook outputs were assessed as committed in the repository; notebooks were not executed to confirm outputs still reproduce."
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

qpda-review, from local plugin (no repository URL or commit known).

# Method

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (tag v0.5.1)
- Commands run, verbatim, with their exit status (all read-only inspection; `read` tool used for whole-file reads of `pp/impute.py`, `tests/pp/test_impute.py`, `_decorator.py`, `pp/_utils.py`, `pp/transform.py`, `tl/diff_exp/ttest.py`):
  - `ls -R .../skills/qpda-review/references` — 0
  - `ls ./input 2>/dev/null; cat ./input/scope.json 2>/dev/null` — 0
  - `grep -n "missing_values" -A 200 .../references/partlist.md | head -250` — 0
  - `sed -n '70,115p' .../references/partlist.md` — 0
  - `grep -n "G2.13\|G2.14\|G2.15\|G2.16\|G5.4\|G5.8" .../references/standards/general.md` — 0
  - `sed -n '370,400p' .../references/standards/general.md` — 0
  - `sed -n '480,545p' .../references/standards/general.md` — 0
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools 2>&1; git -C src/alphapepttools rev-parse HEAD` — 0
  - `ls src/alphapepttools; ls src/alphapepttools/src/alphapepttools 2>/dev/null` — 0
  - `ls src/alphapepttools/src/alphapepttools/pl src/alphapepttools/src/alphapepttools/tl src/alphapepttools/src/alphapepttools/pp` — 0
  - `grep -rn "imput" src/alphapepttools/src --include="*.py" -il` — 0
  - `cat src/alphapepttools/src/alphapepttools/pp/__init__.py` — 0
  - `grep -rn "impute" src/alphapepttools/docs -l 2>/dev/null; ls src/alphapepttools/docs 2>/dev/null` — 0
  - `grep -n "impute" src/alphapepttools/docs/api.md` — 0
  - `grep -rn "impute" src/alphapepttools/README.md src/alphapepttools/CHANGELOG.md | head -40` — 1 (no matches)
  - `sed -n '1,60p' src/alphapepttools/docs/api.md` — 0
  - `grep -rn "impute" src/alphapepttools/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb | head -20` — 0
  - `grep -rn "impute" src/alphapepttools/tests -l; ls src/alphapepttools/tests` — 0
  - `grep -rn "missing" src/alphapepttools/docs/index.md src/alphapepttools/README.md | head -20` — 1 (no matches)
  - `grep -rn "impute" src/alphapepttools/src/alphapepttools/tl/stats.py src/alphapepttools/src/alphapepttools/tl/diff_exp/ttest.py | head -30` — 0
  - `grep -rn "nan_safe_ttest_ind\|def nan_safe" src/alphapepttools/src/alphapepttools/tl/*.py | head; grep -rn "impute" .../ttest.py .../ebayes.py .../metrics/feature_level.py` — 0
  - `grep -n "filter_data_completeness" -A 60 src/alphapepttools/src/alphapepttools/pp/data.py | head -90` — 0
  - `grep -rn "impute" src/alphapepttools/docs/notebooks/studies/*.ipynb | head; ls src/alphapepttools/tests/integration src/alphapepttools/tests/docs 2>/dev/null` — 0
  - `nl -ba src/alphapepttools/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb | sed -n '860,930p'` — 0
  - `grep -n "impute\|missing" src/alphapepttools/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb | head -30` — 0
  - `sed -n '890,910p' .../tutorial_01_basic_workflow.ipynb; sed -n '1120,1145p' .../study_01_biomarker_csf.ipynb; sed -n '1970,1990p' .../study_01_biomarker_csf.ipynb` — 0
  - `grep -n "nan\|na\b\|missing" src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py | head -30; wc -l .../ebayes.py` — 0
  - `nl -ba src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py | sed -n '119,240p'` — 0
  - `grep -n "def test\|nan\|missing" src/alphapepttools/tests/tl/test_diff_exp.py | head -60` — 0
  - `nl -ba .../ebayes.py | sed -n '300,345p'; grep -n "def diff_exp_ebayes\|missing\|NaN" .../ebayes.py | head -20` — 0
  - `nl -ba src/alphapepttools/tests/tl/test_diff_exp.py | sed -n '30,92p'` — 0
  - `nl -ba src/alphapepttools/tests/tl/test_diff_exp.py | sed -n '650,760p'` — 0
  - `grep -n "_nan_lmfit\|example_data\|example_adata_ebayes\|inestimable\|X5\|all-nan\|all NaN" src/alphapepttools/tests/tl/test_diff_exp.py | head -30` — 0
  - `nl -ba src/alphapepttools/tests/tl/test_diff_exp.py | sed -n '920,1000p'` — 0
  - `grep -n "warn\|logger" src/alphapepttools/src/alphapepttools/tl/utils.py | head; grep -n "def validate_ttest_inputs" -A 40 .../tl/utils.py | head -50` — 0
  - `grep -n "Impute missing values" .../pp/impute.py; grep -n "_raise_on_nan_values\|def _is_data_complete" .../pp/_utils.py; nl -ba src/alphapepttools/docs/api.md | sed -n '1,30p'` — 0
  - `date +%Y-%m-%d; env | grep -i "^PI_" | head` — 0
  - `grep -n "def diff_exp_ttest\|def nan_safe_ttest_ind\|nan_policy\|min_valid_values: int = 2" .../tl/diff_exp/ttest.py | head; grep -n "def filter_data_completeness" .../pp/data.py; grep -n "def detect_special_values\|def nanlog" .../pp/transform.py` — 0
  - `grep -m1 '"version"' .../pi-coding-agent/package.json` — 0
  - `grep -n "def test__impute_nanmedian\|def test__impute_knn\|..." src/alphapepttools/tests/pp/test_impute.py` — 0
  - `nl -ba .../pp/impute.py | sed -n '155,185p'; nl -ba .../pp/impute.py | sed -n '355,365p'; nl -ba .../pp/impute.py | sed -n '430,456p'` — 0
  - `nl -ba .../pp/transform.py | sed -n '17,90p' | tail -15; nl -ba .../pp/_utils.py | sed -n '1,70p' | tail -12; nl -ba .../tl/diff_exp/ttest.py | sed -n '19,95p' | tail -12` — 0
  - `nl -ba .../pp/impute.py | sed -n '20,72p' | tail -20; nl -ba .../pp/impute.py | sed -n '302,322p'; nl -ba .../pp/data.py | sed -n '1048,1060p'` — 0
  - `nl -ba src/alphapepttools/tests/pp/test_impute.py | sed -n '18,46p'; nl -ba ... | sed -n '125,167p'; nl -ba ... | sed -n '260,272p'` — 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools handles missing values through four documented matrix-imputation functions in `alphapepttools.pp` (down-shifted gaussian, median, kNN, BPCA), a missing-value filter with flag/drop actions, and a nan-aware eBayes differential-expression test that fits on observed values without imputing. The methods are checked for missing data and well tested against reference values and all-NaN edge cases, but the tool marks no value as observed or imputed, offers no per-function choice of handling, and its group-aware (group-label-using) imputation is not accounted for anywhere downstream.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Functions check for missing/undefined values and use NaN-aware reductions. See 1. |
| MIS-STD-OPTIONS | ✗ | Handling routes exist but no function offers a choice, and ignoring is silent. See 2. |
| MIS-UNB-LABELS | ✗ | Group-aware imputation is offered but not accounted for in tests. See 3. |
| MIS-PRV-MARK | ✗ | No value is marked as observed or imputed. See 4. |
| MIS-STD-TEST | ✓ | Correctness tests against reference values and all-NaN edge tests exist for every method. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [at.pp.impute_gaussian / impute_median / impute_knn / impute_bpca](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L75-L184), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L20-L23) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [at.pp.impute_gaussian (Perseus-style down-shifted normal)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L20-L72), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L85-L101) |
| kNN or random-forest imputation | found | [at.pp.impute_knn](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L302-L322), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L22) |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | found | [group_column of the four impute functions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L164-L177), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L96-L101) |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | found | [at.tl.diff_exp_ebayes](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L119-L230), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L659) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. MIS-STD-CHECKS: functions check for missing and undefined values

Every imputation entry point checks the data before imputing: it skips complete data (`_is_data_complete`, [impute.py L53-L55](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L53-L55)) and raises a `ValueError` naming the offending features if a feature is entirely NaN (`_raise_on_nan_values`, called at [impute.py L161-L163](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L161-L163), L279, L440, L565; implemented in [_utils.py L25-L67](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/_utils.py#L25-L67)). The statistics used inside imputation are NaN-aware (`np.nanstd`, `np.nanmean` at [impute.py L60-L63](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L60-L63), `np.nanmedian` at L187-L201), and the t-test path passes `nan_policy="omit"` ([ttest.py L85-L91](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L85-L91)), so no base routine with `na.rm = FALSE`-type defaults is fed unchecked data (G2.15).

For undefined values (G2.16), the tool documents `pp.detect_special_values` as an upfront integrity check covering NaN, zero, negative, `+inf` and `-inf` ([transform.py L17-L88](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/transform.py#L17-L88)), and `pp.nanlog` converts invalid values (NaN, zero, negative, ±inf) to NaN with a logged summary ([transform.py L92](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/transform.py#L92)). Pre-processing completeness checking is offered by `pp.filter_data_completeness` ([data.py L1048-L1059](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1048-L1059)). One caveat noted, not verdict-changing: the imputation functions themselves test only for NaN, not for infinite values; infinite-value handling is provided by the separate, documented check/transform functions above.

## 2. MIS-STD-OPTIONS: no per-function choice of handling, and silent ignoring

The tool offers three routes for missing values, but only as separate functions rather than as an option any function exposes: impute (`pp.impute_gaussian/median/knn/bpca`, which always impute and raise on all-NaN features, covering G2.14a and G2.14c in effect), filter (`pp.filter_data_completeness` with `action="flag"|"drop"`, [data.py L1048-L1058](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1048-L1058)), and ignore (`nan_safe_ttest_ind` / `diff_exp_ttest` / `diff_exp_ebayes`, which fit or test on observed values). What is met: the user can choose between these routes, and the imputation and filter routes are explicitly documented in the tutorial workflow ([tutorial_01 L893-L901](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L893-L901)).

What is not met: G2.14 asks functions to provide an option specifying how missing data are handled; no function in this part has such an option (the imputation functions have no error/ignore mode, the tests have no impute mode). And G2.14b asks that ignoring happen with default warnings or messages: `nan_safe_ttest_ind` returns `(nan, nan)` silently when data are insufficient and `diff_exp_ttest` omits NaNs without any warning about the missing values ([ttest.py L19-L91](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L19-L91), [ttest.py L138-L246](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ttest.py#L138-L246)); no warning or message about ignored missing values is issued in that path (`validate_ttest_inputs` only checks group sizes, [utils.py L165-L198](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/utils.py#L165-L198)). Half met → ✗.

## 3. MIS-UNB-LABELS: group-aware imputation without downstream accounting

All four imputation functions accept a `group_column` and, when set, compute imputation statistics separately per group and impute each group's missing values from its own distribution ([impute.py L164-L177](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L164-L177) for gaussian; the same pattern at L279-L297, L442-L449, L565-L578). This is group-label-using imputation: group labels enter the imputation step.

The second half of the criterion requires that the tool then account for this in the test (flagging imputed values, down-weighting them, or propagating their uncertainty). Nothing in the code does so: the imputation functions write the filled values straight into `adata.X` or `adata.layers[layer]` and return, with no mask, flag, or weight recorded ([impute.py L179-L184](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L179-L184)), and the differential-expression functions receive only the filled matrix, so group-aware imputed values enter the tests as if observed. The `impute_knn` docstring even documents the MAR assumption ("Nearest neighbors imputation assumes that the data is missing at random", [impute.py L408-L410](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L408-L410)), but no mechanism in the tool accounts for group-aware imputation in a subsequent test.

## 4. MIS-PRV-MARK: no observed/imputed marking in the output

The criterion requires each value in the output to be marked as observed or imputed. The imputation functions replace NaNs in place (`data[na_row_idxs, i] = ...`, [impute.py L65-L69](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L65-L69)) and store the result in `.X` or a layer with no accompanying mask, `var`/`obs` annotation, or log of which positions were filled ([impute.py L179-L184](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L179-L184); same for median, kNN and BPCA at L295-L297, L451-L454, L576-L578). No test or documentation describes any such marking. Notably, the filtering side of the same toolkit does record provenance per feature (`filter_data_completeness` writes a `var` column when `action="flag"`, [data.py L1055-L1056](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L1055-L1056)), which shows the omission is specific to imputation. The study notebooks keep imputed matrices in separate layers as a workflow-level workaround (e.g. [study_03 L428-L429](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_03_biomarker_skin.ipynb#L428-L429)), but that marks a whole matrix, not individual values.

## 5. MIS-STD-TEST: correctness and edge-case tests for every method

Correctness tests (G5.4): each of the four methods is tested against a fixed reference array computed independently in the test file — median ([test_impute.py L132-L138](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L132-L138)), kNN (L141-L147), gaussian (L150-L156, with the random component fixed at `random_state=42`, satisfying the seed requirement of G5.5), and BPCA (L159-L165); the AnnData-level tests additionally compare grouped imputation against explicitly recomputed per-group references and check `inplace`/`layer` handling. Edge cases (G5.8c): a fixture with an all-NaN feature ([test_impute.py L33-L43](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L33-L43)) is used to test that every imputation method raises a `ValueError` naming the all-NaN feature, both globally and with `group_column` set ([test_impute.py L261-L269](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_impute.py#L261-L269), and the analogous tests at L370, L473, L571); `_raise_on_nan_values` itself is tested at L127-L129. The model-based path is tested too: `_nan_lmfit` recovers exact group means, residual variances and degrees of freedom on a complete feature, and handles an entirely missing condition group by dropping it and marking the resulting contrast inestimable ([test_diff_exp.py L929-L978](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L929-L978)), with the eBayes chain validated against an independent limma reference on complete data (L698-L742).

# Defects noticed

- The docstring summary of `impute_knn` reads "Impute missing values using median imputation", a copy-paste from `impute_median`, contradicting the kNN behaviour documented in the rest of the same docstring and implemented in the code: [impute.py L360-L364](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/impute.py#L360-L364).

# Not run

- Nothing was installed or executed (skill ground rule): the test suite, notebooks and the tool itself were read only; test outcomes and notebook outputs are as committed, not verified.
- Third-party imputation internals (`sklearn.impute.KNNImputer`, `bpca.BPCA`) were not inspected; they lie outside the reviewed repository.
- The runtime effect of the deprecated `copy=` argument was assessed by reading `_decorator.py` only, not by executing it.
- Whether group labels ever reach imputation "by accident" (e.g. through default column choices) was not exhaustively traced; the documented entry points and their signatures were read.