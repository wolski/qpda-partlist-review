---
title: "alphapeptstats — Normalisation: adversary review"
author: "qpda adversary harness (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapeptstats
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "Only quantile has a primary reference and assumptions; z-score/linear/vst cite scikit-learn API pages only and the Linear/VST doc bullets are empty. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "_normalization and preprocess take no group information and operate on the intensity matrix only. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "rawmat is set once in __init__ (and reset_preprocessing) while preprocessing rebinds only self.mat. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "Each method asserts a hard-coded expected matrix, invalid methods raise ValueError, and QuantileTransformer pins random_state=0. See 4."
  feature_checks:
    - label: choice among several normalisation methods
      outcome: "confirmed"
      reason: "DataSet.preprocess(normalization=...) and the GUI selectbox both expose zscore/quantile/linear/vst. See 5."
    - label: quantile normalisation
      outcome: "confirmed"
      reason: "The quantile branch applies sklearn QuantileTransformer per sample and is documented at docs L33. See 6."
    - label: variance-stabilising normalisation
      outcome: "confirmed"
      reason: "The vst branch applies MinMaxScaler then PowerTransformer per sample and is documented at docs L36. See 7."
    - label: linear (L2-norm) sample normalisation
      outcome: "confirmed"
      reason: "_linear_normalization sums squares per row and divides by the L2 norm; the label is neutral and not covered by an existing row. See 8."
  not_run:
    - "The hard-coded expected matrices in the normalisation tests were read, not recomputed, so their numerical agreement with scikit-learn outputs was not independently verified."
    - "The Streamlit app was not launched; the GUI selectbox was assessed from source only."
    - "The tutorial notebooks using normalization=\"quantile\" were not re-executed."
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
- Session read: the review session (pi JSONL) shows reads of `alphastats/dataset/preprocessing.py` (L1-120, L230-349, L350-479, L43-46/237-300/363-376/450-460, L377-400), `docs/data_preprocessing.md` (full, L20-45), `alphastats/dataset/dataset.py` (L95-214, L40-95, L1-95, L160-200), `tests/test_dataset.py` (L240-339, L125-145), `alphastats/dataset/factory.py` (L20-55), `alphastats/gui/utils/preprocessing_helper.py` (L215-260), plus grep/`nl` of the repository for "normali", "rawmat", "create_matrix_from_rawinput", "normalization", "Dubois", "Karpievitch", "RobustScaler". No tool code was installed or executed; the only `python3` invocation parses the report's YAML, and `pi --version`/`date` are harness commands.
- Prompt check: passed, from input/prompt_check.txt ("passed: the session's first user message equals the rendered prompt").

# Headline

All four verdicts (NRM-STD-DOC ✗, NRM-UNB-LABELS ✓, NRM-PRV-RAW ✓, NRM-STD-TEST ✓) are confirmed by the code at the pinned commit, and all three found features plus the one new feature are confirmed. No verdict is disputed and there are no false feature claims; the review's one weakness is that its documentation finding (empty Linear/VST bullets, scikit-learn-only references) is accurate but is also exactly what the reviewed report itself flagged, so nothing the report claimed was refuted.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | Only quantile carries a primary reference and assumptions; the Linear and VST bullets are empty and z-score/linear/vst point to scikit-learn API pages. See 1. |
| NRM-UNB-LABELS | ✓ | confirmed | No group label reaches `_normalization`; it reads the intensity matrix only. See 2. |
| NRM-PRV-RAW | ✓ | confirmed | `rawmat` is assigned in `__init__`/`reset_preprocessing` only; preprocessing rebinds `self.mat`. See 3. |
| NRM-STD-TEST | ✓ | confirmed | All four methods assert hard-coded expected matrices, invalid methods raise, and the stochastic quantile transform pins `random_state=0`. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| choice among several normalisation methods | confirmed | `DataSet.preprocess(normalization=...)` and the GUI selectbox expose zscore/quantile/linear/vst. See 5. |
| quantile normalisation | confirmed | `_normalization` applies sklearn `QuantileTransformer` per sample; docs L33 names it. See 6. |
| variance-stabilising normalisation | confirmed | The vst branch applies `MinMaxScaler` then `PowerTransformer` per sample; docs L36 names it. See 7. |
| linear (L2-norm) sample normalisation | confirmed | `_linear_normalization` divides each row by its L2 norm; label is neutral and unmatched by an existing row. See 8. |

# Details

## 1. NRM-STD-DOC: primary references and assumptions

The doc's Normalization section (`docs/data_preprocessing.md`) confirms the report: the Z-score bullet (L31) is a one-line description with no reference; Quantile (L33) states the assumption ("only a small portion of the protein expression varies … the majority of the proteome remains stable") and cites Dubois et al. 2022; Linear Normalization (L35) and Variance Stabilization Transformation (L36) are bare headings with no text. The `Preprocess.preprocess` docstring (preprocessing.py L383-L396) substitutes scikit-learn hyperlinks (StandardScaler, PowerTransformer, normalize) for academic references and states no assumptions. The criterion requires each method to have a primary reference (G1.0) and clarified terminology (G1.3); only quantile meets it, so ✗ is supported.

- [docs/data_preprocessing.md, Normalization section](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L25-L36)
- [Preprocess.preprocess docstring, Normalization paragraph](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L383-L396)

## 2. NRM-UNB-LABELS: group labels do not enter normalisation

`_normalization(self, method: str)` (preprocessing.py L255-L297) reads only `self.mat`; none of the four branches receives metadata, conditions or contrasts. The `Preprocess.preprocess` signature (L363-L376) exposes only boolean/string preprocessing flags and no group parameter; metadata enters only `subset` (sample matching) and `batch_correction` (a different part). The GUI widget (preprocessing_helper.py L228-L230) is a plain selectbox over `[None, "zscore", "quantile", "vst", "linear"]` with no group awareness. The criterion is met.

- [`Preprocess._normalization`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L255-L297)
- [`Preprocess.preprocess` signature](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L363-L376)
- [GUI normalisation selectbox](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L228-L230)

## 3. NRM-PRV-RAW: unnormalised values are kept

`DataSet.__init__` (dataset.py L102-L106) stores both `self.rawmat` and `self.mat` from `_get_init_dataset`, which calls `DataSetFactory.create_matrix_from_rawinput`; that factory returns `rawmat, rawmat` (factory.py L46-L51). `Preprocess._normalization` rebinds only `self.mat` (preprocessing.py L293-L295) and records the method in `preprocessing_info` (L297). A grep for `rawmat` across `alphastats/` shows the only other writer is `reset_preprocessing` (dataset.py L203), which rebuilds both. Unnormalised values are retained for the object's lifetime, so ✓ is supported. The report's aside that `rawmat` is absent from the class docstring's attribute list (dataset.py L64-L67) is also accurate.

- [`DataSet.__init__` attribute storage](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L102-L106)
- [`DataSetFactory.create_matrix_from_rawinput`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L51)
- [`_normalization` writes only self.mat and records the method](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L293-L297)

## 4. NRM-STD-TEST: methods tested against known results

`tests/test_dataset.py` has z-score (L251-L262), quantile (L264-L271), linear (L273-L285) and vst (L287-L298), each setting a fixed 3x3 input and asserting an expected matrix with `pd._testing.assert_frame_equal` (vst compares `.round(2)`). The invalid-method test (L132-L137) asserts `ValueError`, matching the `raise ValueError` branch (preprocessing.py L287-L291). Of the sklearn components, only `QuantileTransformer` is stochastic and the code pins `random_state=0` (preprocessing.py L268), satisfying G5.5; the other transforms (StandardScaler, MinMaxScaler, PowerTransformer) are deterministic. The tests were read, not run, so the expected values were not independently verified (see Not run), but the criterion is met as designed.

- [Normalisation correctness tests](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L251-L298)
- [Invalid-method test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L132-L137)
- [`QuantileTransformer(random_state=0)`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L270)

## 5. Feature: choice among several normalisation methods

`_normalization` (preprocessing.py L255-L297) implements four branches — zscore, quantile, linear, vst — and raises `ValueError` otherwise; `DataSet.preprocess` exposes `normalization=...` (dataset.py L170-L198) and the GUI selectbox offers the same four plus `None` (preprocessing_helper.py L228-L230). The feature exists and does what the label says. Note the class attribute `normalization_methods = ["vst", "zscore", "quantile"]` (preprocessing.py L45) omits "linear", but it is only referenced in a commented-out line (L305) and is not a constraint on the actual branch set.

- [`_normalization` branches](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L255-L297)
- [GUI normalisation selectbox](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L228-L230)

## 6. Feature: quantile normalisation

The quantile branch (preprocessing.py L267-L270) uses `sklearn.preprocessing.QuantileTransformer(random_state=0)` on `self.mat.values.transpose()` then transposes back, i.e. per sample. Docs L33 names "Quantile Normalization" and states its assumption and reference. The feature exists and matches the label.

- [`_normalization`, quantile branch](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L270)
- [docs/data_preprocessing.md L33](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L33-L33)

## 7. Feature: variance-stabilising normalisation

The vst branch (preprocessing.py L279-L285) applies `MinMaxScaler` then `PowerTransformer` on the transposed matrix and transposes back, i.e. per sample. Docs L36 names "Variance Stabilization Transformation". The feature exists and matches the label, though the docs bullet carries no description (as the report notes).

- [`_normalization`, vst branch](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L279-L285)
- [docs/data_preprocessing.md L36](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L36-L36)

## 8. New feature: linear (L2-norm) sample normalisation

`_linear_normalization` (preprocessing.py L237-L251) computes `square_sum_per_row = dataframe.pow(2).sum(axis=1, skipna=True)`, takes `np.sqrt`, and divides each row by the L2 norm (`dataframe.div(l2_norms.replace(0, 1), axis=0)`), i.e. per sample across features. `_normalization` routes `method == "linear"` to it (L272-L273). The label is neutral and descriptive, and no existing partlist row ("choice among several normalisation methods", "median or mean centring", "quantile normalisation", "variance-stabilising normalisation", "robust scaling") covers it, so it is not a duplicate. Docs L35 names "Linear Normalization" but the bullet is empty, so the documentation link only names the method; the implementation and label still match.

- [`_linear_normalization`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L237-L251)
- [docs/data_preprocessing.md L35](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L35-L35)

# Not run

- The hard-coded expected matrices in the normalisation tests were read, not recomputed, so their numerical agreement with scikit-learn outputs was not independently verified.
- The Streamlit app was not launched; the GUI normalisation selectbox was assessed from source only.
- The tutorial notebooks using `normalization="quantile"` were not re-executed; their outputs were not checked.
- The two "defects noticed" in the report (quantile docs-vs-implementation mismatch; the maintainer's `# !!! normalizes by row and not by feature` comment) were noted but not re-adjudicated, as they are defects rather than verdicts or feature findings.
