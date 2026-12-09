---
title: "alphapeptstats — normalisation: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "Only quantile carries a reference (Dubois et al. 2022); z-score, linear and VST cite only scikit-learn docs and no method states assumptions. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "The normalization dispatch passes only the method string; _normalization reads only self.mat, not the metadata. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "DataSet stores the unprocessed matrix as self.rawmat at init and preprocess reassigns only self.mat. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "All four methods have tests comparing against hardcoded expected matrices; quantile uses QuantileTransformer(random_state=0). See 4."
  feature_checks:
    - label: choice among several normalisation methods
      outcome: "confirmed"
      reason: "preprocess(..., normalization=...) dispatches four methods and the GUI offers a selectbox with the same options. See 5."
    - label: quantile normalisation
      outcome: "confirmed"
      reason: "Method 'quantile' uses QuantileTransformer(random_state=0) at the cited lines; documented in data_preprocessing.md. See 5."
    - label: variance-stabilising normalisation
      outcome: "confirmed"
      reason: "Method 'vst' uses MinMaxScaler then PowerTransformer at the cited lines; documented in data_preprocessing.md. See 5."
    - label: "L2-norm (vector) normalisation"
      outcome: "confirmed"
      reason: "_linear_normalization divides each sample row by its L2 norm; no existing part row covers it and the label is neutral. See 6."
  not_run:
    - "The tool's tests were not executed; verdicts rest on reading test code at the pinned commit, as required."
    - "The cited GitHub blob URLs were verified against the local clone at the pinned commit, not on github.com."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapeptstats
> Part: normalisation
> Components, each to be cloned at the given version:
> - alphapeptstats: https://github.com/MannLabs/alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Session read: the session shows the reviewer read the qpda-review skill and its references, cloned the repository at the pinned SHA, and read (read-only, no execution of the tool): `nl -ba` of `alphastats/dataset/preprocessing.py`, `docs/data_preprocessing.md`, `tests/test_dataset.py` (lines 120–300), `alphastats/dataset/dataset.py` (lines 1–220, 525–545), `alphastats/dataset/factory.py` (lines 20–60), `alphastats/gui/utils/preprocessing_helper.py` (several ranges), `alphastats/gui/utils/overview_helper.py` (lines 40–60), plus greps for normalisation/robust/centring terms, `docs/functions.rst`, `bibliography.bib`, notebooks and README/HISTORY. No command installed or executed the tool; the only python runs were JSON/YAML checks of its own report and the clone.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdict checks are confirmed and all four checked features (three found, one new) are confirmed; there are no false feature claims. Every evidence range cited by the report shows the claimed code at the pinned commit, and the session shows every cited file was opened by the reviewer. The reviewed report also contains no instruction-like text in the repository material and did not execute the tool.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | Only Quantile has a citation; the other three methods cite no literature and no assumptions are stated. See 1. |
| NRM-UNB-LABELS | ✓ | confirmed | Normalization uses only `self.mat`; metadata/group columns never enter. See 2. |
| NRM-PRV-RAW | ✓ | confirmed | `self.rawmat` holds the unprocessed matrix and is never reassigned by `preprocess`. See 3. |
| NRM-STD-TEST | ✓ | confirmed | Four hardcoded expected-matrix tests plus an invalid-method test; quantile fixes `random_state=0`. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | Dispatch in `_normalization` plus GUI selectbox, both at the cited locations. See 5. |
| quantile normalisation | confirmed | `QuantileTransformer(random_state=0)` on the transposed matrix; documented. See 5. |
| variance-stabilising normalisation | confirmed | `MinMaxScaler` then `PowerTransformer`; documented in the method list. See 5. |
| L2-norm (vector) normalisation (new feature) | confirmed | `_linear_normalization` divides rows by their L2 norm; not covered by any existing row. See 6. |

# Details

## 1. NRM-STD-DOC: no primary references or assumptions for three of four methods

I re-checked the cited ranges. `docs/data_preprocessing.md` lists four methods (lines 29–36); only Quantile carries a reference (Dubois et al. 2022, line 33); Linear Normalization (line 35) and Variance Stabilization Transformation (line 36) are bare bullet names, and Z-Score (line 31) has no citation either. The `preprocess` docstring (lines 383–396) describes zscore, VST and linear only with scikit-learn URL links, no published literature and no assumptions. The GUI help text (`preprocessing_helper.py` lines 94–97) names the four options without references. The criterion requires a primary reference **and** assumptions for each method; the report's ✗ is supported. The one nuance the report did not stress — the Z-Score bullet does state its (distribution-free) behaviour — does not change the verdict, since no assumptions are documented for any method in the sense of applicability conditions.

- [docs/data_preprocessing.md L25–L36](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L25-L36)
- [preprocessing.py L383–L396](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L383-L396)
- [preprocessing_helper.py L94–L97](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L94-L97)

## 2. NRM-UNB-LABELS: labels do not enter normalization

`preprocess` calls `self._normalization(method=normalization)` (lines 454–455) passing only the method string; `_normalization` (lines 255–297) fits sklearn scalers on `self.mat.values.transpose()` and never touches `self.metadata`. I also checked the nearby `batch_correction` (lines 341–361), which does read metadata but is a separate ComBat step, not the documented normalization path, and is dead in `preprocess` (the `batch` kwarg is only accepted, not used). The ✓ is supported.

- [preprocessing.py L255–L297](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L255-L297)
- [preprocessing.py L454–L456](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L454-L456)
- [dataset.py L170–L197](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L197)

## 3. NRM-PRV-RAW: raw matrix retained

`create_matrix_from_rawinput` builds `rawmat` and returns it (factory.py lines 46–51); `DataSet.__init__` stores it as `self.rawmat` (dataset.py lines 102–106) while `Preprocess` receives only `self.mat` (lines 160–168); `DataSet.preprocess` reassigns only `self.mat`, `self.metadata`, `self.preprocessing_info` (lines 184–197). `self.rawmat` is never reassigned after init — I grepped every `rawmat` occurrence in dataset.py and found no writes. The GUI overview displays `dataset.rawmat` (overview_helper.py lines 46–53). The ✓ is supported.

- [factory.py L46–L51](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L46-L51)
- [dataset.py L102–L106](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L102-L106)
- [dataset.py L170–L197](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L197)
- [overview_helper.py L46–L53](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/overview_helper.py#L46-L53)

## 4. NRM-STD-TEST: hardcoded expected matrices, fixed seed

`tests/test_dataset.py` contains `test_preprocess_normalize_zscore` (L251–L262), `..._quantile` (L264–L271), `..._linear` (L273–L285), `..._vst` (L287–L298), each building an expected `pd.DataFrame` and asserting frame equality (VST compares rounded values), plus `test_preprocess_normalization_invalid_method` (L132–L137) asserting `ValueError`. Quantile fixes its randomness in code: `QuantileTransformer(random_state=0)` at preprocessing.py line 268. The ✓ is supported.

- [test_dataset.py L251–L298](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L251-L298)
- [test_dataset.py L132–L137](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L132-L137)
- [preprocessing.py L268](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L268)

## 5. Found features: method choice, quantile, VST

The dispatch `_normalization(self, method)` handles `zscore`, `quantile`, `linear`, `vst` and raises `ValueError` otherwise (preprocessing.py L255–L291); the entry point is `Preprocess.preprocess(..., normalization=...)` reached via `DataSet.preprocess`. The GUI offers `st.selectbox("Normalization", options=[None, "zscore", "quantile", "vst", "linear"])` (preprocessing_helper.py L228–L230). Quantile is `QuantileTransformer(random_state=0)` (L267–L270) and VST is `MinMaxScaler` then `PowerTransformer` (L279–L285), both matching the cited evidence lines and the docs page. The evidence and documentation links open exactly the claimed code. All three confirmed.

- [preprocessing.py L255–L297](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L255-L297)
- [preprocessing_helper.py L228–L230](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L228-L230)

I also re-checked the two "not found" rows (not part of the mandatory feature checks): a repo-wide grep for robust scaler, median/mean centring and centering/centring terms in `alphastats`, `docs` and `tests` returns nothing, so those absences are accurate.

## 6. New feature: L2-norm (vector) normalisation

`_linear_normalization` (preprocessing.py L237–L251) computes the per-row (per-sample) L2 norm, `sqrt(sum(x**2))` with `skipna=True`, and divides each row by it (zeros mapped to 1); it is dispatched as method `"linear"` at L272–L273. The docs list "Linear Normalization" (data_preprocessing.md L35) and the docstring describes linear as using the L2 norm (L387, L396). The label is neutral, and no existing feature row of the normalisation part covers row-wise vector normalisation (quantile aligns distributions, not vectors), so it is not a duplicate. Confirmed.

- [preprocessing.py L237–L251](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L237-L251)
- [docs/data_preprocessing.md L35](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L35)

The report's Defects noticed entries also verify: the docstring's `normalization` parameter (L413) omits `"vst"`, and `normalization_methods = ["vst", "zscore", "quantile"]` (L45) omits `"linear"` and is referenced only in commented-out code (L305).

# Not run

- The tool's tests were not executed; verdicts rest on reading test code at the pinned commit, as required.
- The cited GitHub blob URLs were verified against the local clone at the pinned commit, not on github.com.