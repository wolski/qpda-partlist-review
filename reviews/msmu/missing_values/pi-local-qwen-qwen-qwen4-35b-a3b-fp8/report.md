---
title: "msmu — Missing values: AI-assisted part review"
author: "QPDA part review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: missing_values
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "Documented entry points count, check and propagate missing values explicitly (missingness counters, sparse-aware NaN reads, coverage validators, NaN-aware tests); they never assume absence. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Users can tune coverage filtering, but the tool offers none of the criterion's handling options: no error-on-missing, no ignore-with-warning, no imputation. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "not claimed"
      reason: "msmu never imputes, so imputation cannot use group labels. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "not claimed"
      reason: "msmu produces no imputed values, so there is nothing to mark as observed versus imputed. See 4."
    - criterion: MIS-STD-TEST
      verdict: "not claimed"
      reason: "There is no imputation in the tool, so there is no imputation to test against known values or edge cases. See 5."
  features:
    - label: "matrix imputation"
      status: "not found"
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "not found"
    - label: "kNN or random-forest imputation"
      status: "not found"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "not found"
    - label: "hierarchical or within-batch imputation"
      status: "not found"
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "not found"
  new_features:
    - label: "missingness-ratio filtering (count and drop features by observed-value coverage, optionally per group)"
      implementation: "msmu.pp.calculate_missingness combined with msmu.pp.add_filter / apply_filter"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L35-L115"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116"
    - label: "coverage-gated testing with untestable features flagged (per-feature missingness threshold; NaN p/q retained rather than imputed or dropped)"
      implementation: "run_de(min_pct=...) routed through sufficient_feature_mask / DeaValidator"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L13-L71"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30"
  defects:
    - summary: "pca() docstring says the layer parameter 'Defaults to \"scaled\"' while the signature default is None (no layer)."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_pca.py#L20-L39"
  not_run:
    - "No code was installed or executed, per the review rules: the missingness, DEA and sparse-read behaviours were read from source and test files, not run."
    - "The imputation shown in the Fulcher tutorial (PIMMS) is an external tool's workflow; only its documentation text in this repository was read, not the external imputation itself."
    - "Not every preprocessing function's NaN path was traced line by line (e.g. every normalisation and batch-correction routine); the documented shared sparse-aware read path (to_dense_df) and the main entry points of this part were checked."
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

# Skill

qpda-review, from local plugin at `<repository>/skills/qpda-review`.

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (tag v0.4.5; the tag object bb13d348d3b5c53a5d0030fdc69c7203807a2514 is an annotated tag pointing at this commit).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0)
  - `git -C src/msmu rev-parse HEAD` (exit 0)
  - `find src/msmu/msmu src/msmu/tests -type f` (exit 0)
  - `grep -rn -i "imput" ...` over `msmu/`, `docs/`, `README.md`, `CHANGELOG.md` (exit 0/1 as reported per command)
  - `nl -ba` reads of the cited files and line ranges (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu does not impute missing values at all: its documented design is to keep absent cells as `NaN` end-to-end, let users count and filter by missingness, and gate statistical testing on per-feature observed coverage, leaving untestable features with `NaN` p- and q-values. Every imputation feature row of the part is therefore "not found", and the imputation-specific criteria (group-aware imputation, marking imputed values, testing imputation) are "not claimed". Where the tool does act — explicit missingness checks and propagation — the checks criterion is met, but the documented design offers none of the criterion's user-selectable handling options (error, ignore with warning, or impute), only coverage-filtering choices.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Entry points check and propagate missing values explicitly and never assume their absence. See 1. |
| MIS-STD-OPTIONS | ✗ | Users can tune coverage filtering, but no error, ignore-with-warning, or impute option exists. See 2. |
| MIS-UNB-LABELS | not claimed | The tool never imputes, so group labels cannot enter an imputation. See 3. |
| MIS-PRV-MARK | not claimed | No imputed values are produced, so observed/imputed marking does not apply. See 4. |
| MIS-STD-TEST | not claimed | There is no imputation to test against known values or edge cases. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | not found | |
| left-censored imputation (e.g. down-shifted normal, minimum) | not found | |
| kNN or random-forest imputation | not found | |
| missingness-mechanism-specific imputation, chosen per value or per protein | not found | |
| hierarchical or within-batch imputation | not found | |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| missingness-ratio filtering (count and drop features by observed-value coverage, optionally per group) | [msmu.pp.calculate_missingness](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L35-L115) with [pp.add_filter / apply_filter](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116) |
| coverage-gated testing with untestable features flagged | [run_de(min_pct=...) via sufficient_feature_mask / DeaValidator](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L13-L71) |

# Details

## 1. MIS-STD-CHECKS: missing values are checked and propagated, never assumed absent

The part is offered by msmu, though as checking and filtering rather than imputation. `msmu.pp.calculate_missingness` explicitly counts, per feature, the samples without a value (`n_missing`, `missing_ratio`, and `missing_ratio_<level>` per group level), handling both dense NaN cells and un-stored sparse cells, and warns when group labels themselves are missing ([_missingness.py L15-L98](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L15-L98), [documentation, filter.md L100-L116](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)).

The documentation states that every function reading `.X` goes through a sparse-aware path so that "absent cells stay `NaN` and are never read as a measured zero" ([data.md L153-L161](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L153-L161)); the code backs this: `to_dense_df` restores absent cells as NaN instead of the implicit zero of `AnnData.to_df()` ([_blockdiag.py L156-L179](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_blockdiag.py#L156-L179)), summarisation reduces only observed cells with NaN-aware reducers ([_blockdiag.py L196-L250](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_blockdiag.py#L196-L250)), and `run_de` validates per-feature coverage before testing via `sufficient_feature_mask`/`DeaValidator` ([_de_base.py L13-L71](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L13-L71)). The t-tests are hand-written NaN-aware implementations that count non-missing observations and invalidate features with too few observations or undefined statistics ([_statistics.py L92-L140](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_statistics.py#L92-L140)), and the multiple-testing correction skips NaN p-values rather than passing them on ([_multiple_test_correction.py L42-L75](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L42-L75)). The behaviour is tested: dense/sparse missingness counts match, filtering on missingness drops empty features, and low-coverage features get NaN p-values under `min_pct` ([test_preprocessing_missingness.py L54-L90](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L54-L90), [test_tools_limma.py L162-L189](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L162-L189)). This satisfies G2.13 (checks before analysis), G2.15 (NaN-aware routines throughout), and G2.16 (undefined values propagated or features removed, e.g. `pca` drops NaN-bearing features at [\_pca.py L117-L124](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_pca.py#L117-L124)).

- [calculate_missingness](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L35-L115)
- [to_dense_df](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_core/_blockdiag.py#L156-L179)
- [sufficient_feature_mask / DeaValidator](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_de_base.py#L13-L71)
- [Welch test with NaN handling](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_statistics.py#L92-L140)

## 2. MIS-STD-OPTIONS: no user-selectable handling among error, ignore-with-warning, or impute

What the tool offers is user-tunable *exclusion*: `run_de(min_pct=...)` lets the user set the minimum observed fraction required in every compared group, and features below it (or below the estimability floor) are retained in the result with `NaN` p- and q-values ([_dea.py L340-L374](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L374), [dea.md L26-L30](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)); `calculate_missingness` plus `add_filter`/`apply_filter` let the user drop features by missingness before analysis ([filter.md L100-L116](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)).

None of the criterion's three options exists, however. A case-insensitive search for "imput" over the package source returns no implementation: the tool never imputes (G2.14c absent). No entry point offers "error on missing data" as a mode (G2.14a absent — the errors that exist, e.g. `calculate_missingness` on an empty modality or limma raising when zero features pass `min_pct`, are feasibility guards, not a missing-data policy), and no function offers "ignore missing data with default warnings" as a selectable mode (G2.14b absent — the fixed design is NaN propagation with silent exclusion at test time; the only warning found near missing data concerns missing *group labels*, not missing measurements, at [\_missingness.py L83-L91](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L91)). Half of the criterion's spirit (user control over what happens to low-coverage features) is met through filtering; the option set itself is not, so the verdict is ✗.

- [run_de signature and min_pct documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L340-L374)
- ["run_de() does not impute missing values"](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)
- [missingness-filter workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/filter.md#L100-L116)

## 3. MIS-UNB-LABELS: no imputation exists, so group labels cannot enter one

The criterion concerns imputation. `msmu` performs no imputation anywhere in the package (searches for "imput" over `msmu/**.py` return nothing); the only imputation in the repository is an external workflow — a tutorial that imputes with the PIMMS package outside msmu and stores the result in a `.layers["imputed"]` slot ([2024_Fulcher/index.md L12-L18](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L12-L18)). Group labels do enter a missingness step (`calculate_missingness` computes per-level missing ratios), but that is filtering input, not imputation, and the ratios never feed a test. The criterion is therefore "not claimed".

- [calculate_missingness (group ratios are filter input, not imputation)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_missingness.py#L83-L98)
- [tutorial documentation attributing imputation to PIMMS](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/2024_Fulcher/index.md#L12-L18)

## 4. MIS-PRV-MARK: no imputed values are produced, so observed/imputed marking does not apply

Because the tool never imputes, there are no imputed values to mark. What the tool does mark is testability, not provenance of imputation: `run_de` retains every feature at full length and writes `NaN` into `p_value`/`q_value` for features that failed the coverage/estimability check, so untestable features are distinguishable in the output ([_dea.py L372-L374](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L372-L374), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L26-L30)). That is related in spirit but not what this criterion asks; the criterion is "not claimed".

- [run_de: untestable features retain NaN p/q](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L372-L374)
- [correction leaves NaN entries untouched](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_multiple_test_correction.py#L69-L75)

## 5. MIS-STD-TEST: no imputation exists to test

The criterion requires imputation to be tested against known values and edge cases such as all-missing rows or groups. msmu contains no imputation code, hence no such tests. Tests that do exist cover the missingness machinery (counts, filtering, low-coverage flagging — see section 1), but those test checking and filtering, not imputation, which the tool does not claim. Verdict: "not claimed".

- [missingness tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_missingness.py#L54-L90)
- [min_pct tests (NaN for untestable features)](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L162-L189)

# Defects noticed

- The `pca()` docstring states that the `layer` parameter "Defaults to `\"scaled\"`" ([\_pca.py L39](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_pca.py#L39)), while the signature default is `None`, i.e. `.X` ([\_pca.py L20](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_pca.py#L20)). This is a documentation/code contradiction (not specific to this part's verdicts) and does not change any verdict.

# Not run

- No code was installed or executed, per the review rules: the missingness, DEA and sparse-read behaviours were read from source and test files, not run.
- The imputation shown in the Fulcher tutorial (PIMMS) is an external tool's workflow; only its documentation text in this repository was read, not the external imputation itself.
- Not every preprocessing function's NaN path was traced line by line (e.g. every normalisation and batch-correction routine); the documented shared sparse-aware read path (`to_dense_df`) and the main entry points of this part were checked.