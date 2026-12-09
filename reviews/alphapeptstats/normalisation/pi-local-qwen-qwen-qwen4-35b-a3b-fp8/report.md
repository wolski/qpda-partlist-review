---
title: "alphapeptstats — Normalisation: AI-assisted part review"
author: "qpda review harness (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "Only quantile normalisation carries a primary reference and stated assumptions; z-score, linear and vst cite scikit-learn API pages only, and two of the four doc bullets have no text at all. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "Normalisation reads only the intensity matrix; no group label enters the step. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "The unnormalised matrix is kept untouched in DataSet.rawmat while preprocessing only overwrites DataSet.mat. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✓"
      reason: "All four methods are asserted against hard-coded expected matrices, invalid methods raise, and the only stochastic component pins random_state=0. See 4."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: "DataSet.preprocess(normalization=...); GUI normalisation selectbox"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L255-L297"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L25-L36"
    - label: median or mean centring
      status: "unclear"
      note: "The zscore method standardises each sample (mean centring plus unit-variance scaling) via sklearn StandardScaler, so mean centring is offered only as part of z-score standardisation; there is no standalone centring option and no median centring anywhere in the code."
      implementation: "DataSet.preprocess(normalization=\"zscore\")"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L258-L263"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L31-L31"
    - label: quantile normalisation
      status: "found"
      implementation: "DataSet.preprocess(normalization=\"quantile\") (sklearn QuantileTransformer applied per sample)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L270"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L33-L33"
    - label: variance-stabilising normalisation
      status: "found"
      implementation: "DataSet.preprocess(normalization=\"vst\") (MinMaxScaler then sklearn PowerTransformer per sample)"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L279-L285"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L36-L36"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "not found"
  new_features:
    - label: "linear (L2-norm) sample normalisation"
      implementation: "DataSet.preprocess(normalization=\"linear\") / _linear_normalization"
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L237-L251"
      documentation: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L35-L35"
  defects:
    - summary: "Documentation describes quantile normalisation as matching the intensity distribution across samples (majority of the proteome stable), but the implementation is sklearn's QuantileTransformer with default output_distribution='normal', which maps each sample's values to a standard normal rather than equalising distributions."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L33-L33 vs https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L270"
    - summary: "The linear-normalisation test carries the maintainer comment '!!! normalizes by row and not by feature', flagging that the L2 norm is taken across features per sample; the intended axis of this method is nowhere documented."
      evidence: "https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L273-L277"
  not_run:
    - "No code was installed or executed; the hard-coded expected matrices in the normalisation tests were read, not recomputed or run, so their numerical correctness against scikit-learn outputs was not independently verified."
    - "GUI normalisation selectbox behaviour in the Streamlit app was read from source only; the app was not launched."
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

qpda-review, local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: alphapeptstats at cfcaf9092a3b45b701d24519ac5be031032f5b06
- Commands run, verbatim, with their exit status:
  - `git init -q src/alphapeptstats && git -C src/alphapeptstats fetch -q --depth 1 https://github.com/MannLabs/alphapeptstats cfcaf9092a3b45b701d24519ac5be031032f5b06 && git -C src/alphapeptstats checkout -q --detach FETCH_HEAD && git -C src/alphapeptstats rev-parse HEAD` (exit 0, HEAD = cfcaf9092a3b45b701d24519ac5be031032f5b06)
  - `grep -rin "normali" src/alphapeptstats --include="*.py" --include="*.md" --include="*.yml" --include="*.yaml" -l` (exit 0)
  - `nl -ba` / `grep -n` reads of `alphastats/dataset/preprocessing.py`, `alphastats/dataset/dataset.py`, `alphastats/dataset/factory.py`, `tests/test_dataset.py`, `docs/data_preprocessing.md`, `alphastats/gui/utils/preprocessing_helper.py`, `docs/` listing, `nbs/` grep, `date +%Y-%m-%d` (all exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapeptstats offers four sample-wise normalisation choices (z-score, quantile, linear L2, vst) through `DataSet.preprocess(normalization=...)` and the Streamlit GUI, and the part is otherwise in good shape: normalisation never touches group labels, the unnormalised matrix is retained in `DataSet.rawmat`, and every method has a test asserting a hard-coded expected matrix. The weak point is documentation: only quantile normalisation gets a primary reference and stated assumptions, while the other three methods point at scikit-learn API pages, and two of the four documentation bullets are empty; the quantile implementation (sklearn `QuantileTransformer` with default normal output) also does not do what the documentation says quantile normalisation does.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Only quantile has a primary reference and assumptions; z-score/linear/vst cite sklearn docs only, and the Linear and VST doc bullets carry no text. See 1. |
| NRM-UNB-LABELS | ✓ | No group label enters `_normalization`; it operates on the intensity matrix only. See 2. |
| NRM-PRV-RAW | ✓ | `DataSet.rawmat` keeps the unnormalised matrix; preprocessing only rebinds `DataSet.mat`. See 3. |
| NRM-STD-TEST | ✓ | Each method is asserted against a known expected matrix; invalid methods raise; the stochastic method pins `random_state=0`. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`DataSet.preprocess(normalization=...)`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L255-L297), [`Preprocess.preprocess`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L170-L198), [GUI selectbox](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L228-L230), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L25-L36) |
| median or mean centring | unclear | Mean centring is offered only inside z-score standardisation ([`_normalization`, zscore branch](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L258-L263)); no standalone centring and no median centring exist, so the row is only partly matched. |
| quantile normalisation | found | [`_normalization`, quantile branch](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L270), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L33-L33) |
| variance-stabilising normalisation | found | [`_normalization`, vst branch](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L279-L285), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L36-L36) |
| robust scaling (e.g. z-score with robust estimators) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| linear (L2-norm) sample normalisation | [`_linear_normalization`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L237-L251), [documentation](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L35-L35) |

# Details

## 1. NRM-STD-DOC: primary references and assumptions per method

The tool documents its normalisation methods in `docs/data_preprocessing.md` and in the `Preprocess.preprocess` docstring. Only the quantile entry meets G1.0/G1.3: it states the method's assumption ("only a small portion of the protein expression varies … the majority of the proteome remains stable") and cites a primary reference (Dubois et al. 2022, L33). The Z-score entry (L31) gives a one-line description but no reference; the Linear Normalization (L35) and Variance Stabilization Transformation (L36) bullets are empty — no description, no reference, no assumptions. The docstring (preprocessing.py L383-L396) substitutes scikit-learn API hyperlinks (StandardScaler, PowerTransformer, normalize) for primary literature; those are library documentation, not published academic references, and no assumptions (e.g. for PowerTransformer/Yeo-Johnson or for the L2 scaling) are stated anywhere. Since the tool claims this part but documents only one of its four methods to the standard, the verdict is ✗.

- [docs/data_preprocessing.md, Normalization section](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L25-L36)
- [Preprocess.preprocess docstring, Normalization paragraph](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L383-L396)

## 2. NRM-UNB-LABELS: group labels do not enter normalisation

`_normalization` takes only the method string and reads `self.mat`, the intensity matrix; none of the four branches receives metadata, conditions or contrasts (preprocessing.py L255-L297). The user-facing `Preprocess.preprocess` signature (L363-L376) passes no group information to normalisation either; metadata enters only `subset` (sample matching) and `batch_correction` (a different part). The GUI normalisation widget is likewise a plain selectbox over method names with no group-awareness. Normalisation therefore cannot use group labels, and there is no within-group scaling variant to document consequences for. The criterion is met.

- [`Preprocess._normalization`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L255-L297)
- [`Preprocess.preprocess` signature](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L363-L376)
- [GUI normalisation selectbox](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/gui/utils/preprocessing_helper.py#L228-L230)

## 3. NRM-PRV-RAW: unnormalised values are kept alongside normalised ones

`DataSet.__init__` stores the matrix built from the raw input twice: `self.rawmat` and `self.mat` (dataset.py L102-L106), and `DataSetFactory.create_matrix_from_rawinput` returns the same freshly built matrix for both (factory.py L46-L51). Normalisation only rebinds `self.mat` (`_normalization`, preprocessing.py L293-L295) and never touches `self.rawmat`; the only other writer of `rawmat` is `reset_preprocessing`, which rebuilds both from scratch (dataset.py L200-L206). The class also keeps `self.rawinput`, the untouched loaded table (dataset.py L77-L79). Unnormalised values are thus retained alongside normalised ones for the lifetime of the object; the chosen method is additionally recorded in `preprocessing_info` under the `NORMALIZATION` key (preprocessing.py L297). The criterion is met. Note that `rawmat` is not mentioned in the `DataSet` class docstring's attribute list (dataset.py L64-L67), which lists only `rawinput`, `mat` and `metadata`.

- [`DataSet.__init__` attribute storage](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/dataset.py#L102-L106)
- [`DataSetFactory.create_matrix_from_rawinput`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/factory.py#L28-L51)
- [`_normalization` writes only self.mat and records the method](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L293-L297)

## 4. NRM-STD-TEST: methods tested against known results

Each normalisation method has a unit test that fixes the input matrix and asserts an exact expected output matrix with `pd._testing.assert_frame_equal`: z-score (test_dataset.py L251-L262), quantile (L264-L271), linear (L273-L285) and vst (L287-L298); an invalid method string must raise `ValueError` (L132-L137), matching the `raise ValueError` branch in `_normalization` (preprocessing.py L287-L291). Of the sklearn components used, only `QuantileTransformer` has a stochastic element (sub-sampling of quantiles), and the code pins `random_state=0` (preprocessing.py L268), satisfying G5.5; the other transforms are deterministic. The tests were read, not run, so the expected values themselves were not independently verified (see Not run). The criterion is met as designed.

- [Normalisation correctness tests](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L251-L298)
- [Invalid-method test](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L132-L137)
- [`QuantileTransformer(random_state=0)`](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L270)

# Defects noticed

- The documentation describes quantile normalisation as "adjusting the distribution of protein intensities for each sample" under the assumption that most of the proteome is stable ([docs/data_preprocessing.md L33](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/docs/data_preprocessing.md#L33-L33)), but the implementation calls sklearn's `QuantileTransformer` with its default `output_distribution="normal"` ([preprocessing.py L267-L270](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L267-L270)), which maps each sample's intensities onto a standard normal distribution rather than equalising the sample distributions to a common reference; the test's expected output (a 0/1 rank-style matrix, [test_dataset.py L264-L271](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L264-L271)) confirms the transform, not classical quantile normalisation.
- The linear-normalisation test carries the maintainer comment `# !!! normalizes by row and not by feature` ([test_dataset.py L273-L277](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/tests/test_dataset.py#L273-L277)): `_linear_normalization` sums squares along `axis=1` and divides each row by its L2 norm ([preprocessing.py L247-L251](https://github.com/MannLabs/alphapeptstats/blob/cfcaf9092a3b45b701d24519ac5be031032f5b06/alphastats/dataset/preprocessing.py#L247-L251)), i.e. per sample across features; whether that is the intended direction is nowhere documented and the test author flags it as suspicious.

# Not run

- No code was installed or executed; the hard-coded expected matrices in the normalisation tests were read, not recomputed, so their numerical agreement with scikit-learn outputs was not independently verified.
- The Streamlit GUI was not launched; the normalisation selectbox was assessed from source only.
- The tutorial notebooks (`nbs/getting_started.ipynb`, `nbs/liu_2019.ipynb`) use `normalization="quantile"`; their executed outputs were not re-executed or checked.