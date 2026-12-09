---
title: "alphapeptstats — Normalisation: AI-assisted part review"
author: "Wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-08
qpda:
  schema: 1
  kind: review
  tool: alphapeptstats
  part: normalisation
  components:
    - name: alphapeptstats
      repository: https://github.com/MannLabs/alphapeptstats
      version: cfcaf9092a3b45b701d24519ac5be031032f5b06
      commit: cfcaf9092a3b45b701d24519ac5be031032f5b06
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "Only quantile normalization is documented with a primary reference; z-score, linear and VST lack one and no method states its assumptions. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "Normalization operates only on the intensity matrix; group labels are not used. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "The unprocessed matrix is retained as DataSet.rawmat alongside the normalised mat. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✓"
      reason: "Each method is tested against hardcoded expected matrices; quantile uses a fixed random_state. See 4."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: "Preprocess.preprocess(..., normalization=...) dispatching to Preprocess._normalization; GUI selectbox in configure_preprocessing"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L255-L297"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L25-L36"
    - label: median or mean centring
      status: "not found"
    - label: quantile normalisation
      status: "found"
      implementation: "Preprocess._normalization(method='quantile') using sklearn.preprocessing.QuantileTransformer(random_state=0)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L270"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L33"
    - label: variance-stabilising normalisation
      status: "found"
      implementation: "Preprocess._normalization(method='vst') using sklearn MinMaxScaler then PowerTransformer"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L279-L285"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L36"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "not found"
  new_features:
    - label: "L2-norm (vector) normalisation"
      implementation: "Preprocess._linear_normalization (method 'linear' in _normalization)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L237-L251"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L35"
  defects:
    - summary: "The preprocess docstring's normalization parameter lists only 'zscore', 'quantile', 'linear', omitting the supported 'vst' method."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L413"
  not_run:
    - "None. All four criteria and all five feature rows were assessed from the repository's documentation, source and tests."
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

# Skill

qpda-review, from local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06 (git rev-parse HEAD).
- Commands run, verbatim, with their exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD && git -C src/alphapeptstats rev-parse HEAD` → exit 0 (printed cfcaf9092a3b45b701d24519ac5be031032f5b06)
  - `nl -ba alphastats/dataset/preprocessing.py`, `nl -ba alphastats/dataset/dataset.py`, `nl -ba alphastats/dataset/factory.py`, `nl -ba docs/data_preprocessing.md`, `nl -ba tests/test_dataset.py`, `nl -ba alphastats/gui/utils/preprocessing_helper.py`, `nl -ba alphastats/gui/utils/overview_helper.py`, `nl -ba alphastats/gui/pages_/04_Preprocessing.py` (read-only inspection; all exit 0)
  - `grep -rni "normalis\|normaliz"`, `grep -rni "robustscaler\|robust scal\|median cent\|mean cent\|centering\|centring"` (read-only; all exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

Normalisation in alphapeptstats is a single preprocessing step, `DataSet.preprocess(normalization=...)`, that offers four choices: z-score, quantile, L2-norm ("linear") and variance-stabilising (VST) transformation, selectable in both the Python API and the Streamlit GUI. The feature table is only partly filled: there is a method choice, quantile and variance-stabilising normalisation, but no median/mean centring and no robust scaling. The design is sound on unbiasedness and provenance (group labels never enter; the original matrix is kept), and it is well tested against known values, but the documentation is weak: only quantile normalisation carries a primary reference and none of the methods states its assumptions.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Only quantile normalization is documented with a primary reference (Dubois et al. 2022); z-score, linear and VST lack a primary reference and no method documents its assumptions. See 1. |
| NRM-UNB-LABELS | ✓ | Normalization operates only on the intensity matrix; group labels are not used. See 2. |
| NRM-PRV-RAW | ✓ | The unprocessed matrix is retained as DataSet.rawmat alongside the normalised mat. See 3. |
| NRM-STD-TEST | ✓ | Each method is tested against hardcoded expected matrices; quantile uses a fixed random_state. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [Preprocess.preprocess/_normalization](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L255-L297), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L25-L36) |
| median or mean centring | not found | |
| quantile normalisation | found | [Preprocess._normalization ('quantile')](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L270), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L33) |
| variance-stabilising normalisation | found | [Preprocess._normalization ('vst')](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L279-L285), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L36) |
| robust scaling (e.g. z-score with robust estimators) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| L2-norm (vector) normalisation | [Preprocess._linear_normalization ('linear')](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L237-L251) |

# Details

## 1. NRM-STD-DOC: documentation with primary reference and assumptions

The normalisation methods are documented in the package documentation and in the `preprocess` docstring, but the documentation does not satisfy "each method is documented with a primary reference and its assumptions". The `data_preprocessing.md` page lists the four methods: Z-Score, Quantile, Linear and Variance Stabilization Transformation. Of these, only Quantile Normalization is given a primary reference (Dubois et al., 2022); the others are named without any citation, and no method states its assumptions. The `preprocess` docstring describes Z-score as `StandardScaler`, VST as `PowerTransformer` and Linear as an L2-norm, but points only to scikit-learn documentation links, not to published academic literature, and again states no assumptions. The GUI help text simply names the four options. Because G1.0 asks for a primary reference from published academic literature and the criterion requires each method to have one plus its assumptions, this is ✗.

- [docs/data_preprocessing.md#L25-L36](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L25-L36) — method list; only Quantile has a citation (line 33).
- [preprocessing.py#L383-L396](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L383-L396) — docstring links to sklearn docs, no primary references.
- [preprocessing.py#L255-L256](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L255-L256) — `_normalization` docstring, no assumptions.
- [preprocessing_helper.py#L94-L97](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L94-L97) — GUI help text names methods without references.

## 2. NRM-UNB-LABELS: group labels do not enter normalisation

Normalisation is applied only to the intensity matrix. The `_normalization(self, method)` method takes only the matrix (`self.mat`) and the method name; its body calls scikit-learn scalers on `self.mat.values.transpose()` and never reads `self.metadata` or any group/condition column. The dispatch in `preprocess` calls `self._normalization(method=normalization)` with no group information. There is no within-group scaling, so there is no need to document a consequence for the test. Verdict ✓.

- [preprocessing.py#L255-L297](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L255-L297) — body uses only `self.mat`.
- [preprocessing.py#L454-L456](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L454-L456) — dispatch passes only the method string.
- [dataset.py#L170-L197](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L197) — `preprocess` wrapper forwards only the normalisation string.

## 3. NRM-PRV-RAW: unnormalised values kept alongside normalised ones

The `DataSet` keeps the original matrix in a separate public attribute, `rawmat`, which is never touched by normalisation. `create_matrix_from_rawinput` builds `rawmat` from the raw protein-intensity table and returns it, and `DataSet.__init__` assigns it to `self.rawmat` while `self.mat` holds the working matrix. `preprocess` updates `self.mat` (and metadata/preprocessing info) only, leaving `self.rawmat` as the unprocessed data. `rawmat` is also used by the GUI overview to display the raw matrix. Verdict ✓.

- [factory.py#L46-L51](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L46-L51) — `rawmat` built and returned alongside `mat`.
- [dataset.py#L102-L106](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L102-L106) — `self.rawmat` and `self.mat` both stored.
- [dataset.py#L170-L197](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L197) — `preprocess` assigns to `self.mat` only.
- [overview_helper.py#L46-L53](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/overview_helper.py#L46-L53) — GUI displays `dataset.rawmat`.

## 4. NRM-STD-TEST: methods tested against known results, with fixed seed

Each of the four methods has a correctness test that compares the result against a hardcoded expected matrix, and there is a test that an invalid method raises `ValueError`. The random-dependent method, quantile, fixes its seed in code (`QuantileTransformer(random_state=0)`), while z-score, linear and VST are deterministic. This satisfies G5.4 (correctness against fixed test data) and G5.5 (fixed random seed where random). Verdict ✓.

- [test_dataset.py#L251-L262](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L251-L262) — z-score test against expected matrix.
- [test_dataset.py#L264-L271](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L264-L271) — quantile test against expected matrix.
- [test_dataset.py#L273-L285](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L273-L285) — linear test against expected matrix.
- [test_dataset.py#L287-L298](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L287-L298) — VST test against expected matrix.
- [test_dataset.py#L132-L137](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L132-L137) — invalid method raises.
- [preprocessing.py#L268](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L268) — `QuantileTransformer(random_state=0)`.

# Defects noticed

- The `preprocess` docstring's `normalization` parameter description lists only `"zscore", "quantile", "linear"` and omits the supported `"vst"` method, which is implemented (preprocessing.py lines 279-285) and described elsewhere in the same docstring (lines 385, 392-393) and in the GUI options.
- The class attribute `Preprocess.normalization_methods = ["vst", "zscore", "quantile"]` omits `"linear"`, which is a valid method; the attribute is only referenced in commented-out code, so this is a dead-code inconsistency rather than a documented-behaviour contradiction.

# Not run

- None. All four criteria and all five feature rows of the normalisation part were assessed from the repository's documentation, source and tests; nothing was executed.
