---
title: "alphapepttools — Normalisation: AI-assisted part review"
author: "QPDA review harness (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: normalisation
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "IRS is documented with primary references and its assumptions, but the main `normalize` strategies and `scale_and_center` carry no primary reference. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✗"
      reason: "Group labels enter normalisation (`group_column` in `normalize`, required `group_column` in `irs`); the batch rationale is documented, but no consequence for downstream testing is documented anywhere. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "The AnnData layer design plus the documented examples and TMT tutorial keep unnormalised values alongside normalised ones, though retention relies on the user targeting a layer. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✓"
      reason: "Both normalisation strategies, group-wise normalisation, IRS and the robust scaler are tested against fixed, hand-computed expected results; all methods are deterministic, so no seed is needed. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "found"
      implementation: "alphapepttools.pp.normalize (strategy `total_mean`/`total_median`), alphapepttools.pp.irs, alphapepttools.pp.scale_and_center (scaler `standard`/`robust`)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L126-L134"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L12-L19"
    - label: "median or mean centring"
      status: "found"
      implementation: "alphapepttools.pp.normalize with strategy `total_mean` / `total_median` (scales each sample so its total intensity equals the mean/median of the sample totals)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L126-L149"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L420-L433"
    - label: "quantile normalisation"
      status: "not found"
    - label: "variance-stabilising normalisation"
      status: "not found"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "found"
      implementation: "alphapepttools.pp.scale_and_center with scaler `robust` (sklearn RobustScaler: median centre, interquartile-range scaling, per feature)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L902-L908"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L828-L845"
  new_features:
    - label: "internal reference scaling (IRS)"
      implementation: "alphapepttools.pp.irs"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L247-L359"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L600-L627"
  defects:
    - summary: "Docstrings of the low-level normalisation functions say 'NaN-values are interpreted as zero-values', but the normalised output keeps NaN entries; only the per-sample totals treat NaN as zero (the tests assert NaNs are preserved)."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L37-L38 and https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L39-L49"
  not_run:
    - "Expected values in the correctness tests (tests/pp/test_norm.py, tests/pp/test_data.py) were read but not recomputed; the tool was never installed or executed."
    - "Study notebooks (docs/notebooks/studies/) were only searched by grep for normalisation calls, not read end to end."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: normalisation
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (`<repository>/skills/qpda-review`).

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1).
- Commands run, verbatim, with their exit status (all exit 0):
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools`
  - `git -C src/alphapepttools rev-parse HEAD && ls src/alphapepttools`
  - `find src/alphapepttools/src -type f -name "*.py" | head -60; echo ---; ls src/alphapepttools/tests`
  - `grep -rn -i "normaliz" src/alphapepttools --include="*.py" -l`
  - `grep -rn -i -E "quantile|z-score|zscore|variance.?stab" src/alphapepttools/src src/alphapepttools/tests src/alphapepttools/docs/notebooks/tutorials src/alphapepttools/docs/*.md`
  - `grep -rn -i "normaliz" src/alphapepttools/docs --include="*.md"`
  - `grep -rln -i "normaliz\|irs\|scale_and_center" src/alphapepttools/docs/notebooks --include="*.ipynb"`
  - `nl -ba` reads of `src/alphapepttools/src/alphapepttools/pp/norm.py`, `src/alphapepttools/src/alphapepttools/pp/data.py`, `src/alphapepttools/tests/pp/test_norm.py`, `src/alphapepttools/tests/pp/test_data.py`, `src/alphapepttools/docs/api.md`, `src/alphapepttools/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb`
  - `grep -n -i "normaliz\|irs(" src/alphapepttools/docs/notebooks/tutorials/*.ipynb`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools offers sample-wise normalisation through `pp.normalize` (total-intensity scaling to the mean or median of sample totals, optionally group-wise), `pp.irs` (internal reference scaling for isobaric labelling), and per-feature `pp.scale_and_center` (standard or robust scaler). The part is well covered in code and tested against fixed expected results, and the documented TMT workflow keeps raw layers alongside normalised ones; the gaps are documentation-side: the main normalisation strategies lack primary references, and the use of group labels in normalisation is not accompanied by any documented consequence for downstream testing.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | IRS is documented with primary references and assumptions, but `normalize` and `scale_and_center` have no primary reference. See 1. |
| NRM-UNB-LABELS | ✗ | Group labels enter normalisation via `group_column`; the batch rationale is documented, but the consequence for testing is not. See 2. |
| NRM-PRV-RAW | ✓ | Layer design plus documented examples/tutorial keep unnormalised values alongside normalised ones. See 3. |
| NRM-STD-TEST | ✓ | All methods are tested against fixed expected results; methods are deterministic, so no seed applies. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`pp.normalize` (strategy `total_mean`/`total_median`), `pp.irs`, `pp.scale_and_center` (scaler `standard`/`robust`)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L126-L134), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L12-L19) |
| median or mean centring | found | [`pp.normalize` strategies `total_mean`/`total_median`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L126-L149), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L420-L433) |
| quantile normalisation | not found | |
| variance-stabilising normalisation | not found | |
| robust scaling (e.g. z-score with robust estimators) | found | [`pp.scale_and_center(scaler="robust")`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L902-L908), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L828-L845) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| internal reference scaling (IRS) | [`pp.irs`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L247-L359) |

# Details

## 1. NRM-STD-DOC: primary references and assumptions per method

The criterion asks that each method be documented with a primary reference and its assumptions (G1.0, G1.3).

`pp.irs` meets this: its docstring states the method ("rescaled so its reference profile matches the geometric mean of reference profiles taken across all runs"), lists Plubell et al. 2017 as a primary reference plus the Wilmarth validation site, and the tutorial states the assumption ("a sample present in every plex should yield the same measurement each time"). `pp.scale_and_center` documents both scalers precisely (mean/median centre, std/IQR scaling) in its docstring, though without a literature reference (it delegates to scikit-learn's `StandardScaler`/`RobustScaler`).

`pp.normalize`, the tool's main sample-wise normalisation, does not: its docstring describes the two strategies in prose and the tutorial gives the scaling formula, but no primary reference is given for total-intensity/sample-loading scaling anywhere in the docstring, `docs/api.md` or the tutorial (the tutorial's reference list covers only the IRS context, Huang 2020 and Plubell 2017). Assumptions for `normalize` are also only implicit ("equal total protein amount" is mentioned in the tutorial's rationale for group-wise use). Because the main method lacks a primary reference, the criterion is not met overall.

- [normalize docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L135-L165)
- [irs docstring with references](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L257-L299)
- [scale_and_center docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/data.py#L822-L854)
- [Tutorial reference list](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L20-L36)

## 2. NRM-UNB-LABELS: group labels in normalisation

Group labels do enter this part. `normalize` accepts `group_column` and, when set, computes the normalisation statistics separately within each group (norm.py L218-L233); `irs` requires a `group_column` defining the runs and optionally a `reference_column` marking reference channels. The tool documents the rationale: the docstring says group-wise normalisation "is useful when working with data from different batches with different intensity distributions" (norm.py L150-L154), and the tutorial explains that "the assumption of equal total protein amount is only justified within a plex ... We therefore apply this normalization group-wise" (tutorial_05 L431).

However, nothing in the docstrings, `docs/api.md` or tutorials documents the consequence of using group-wise normalisation for a downstream test — for instance that normalising within biological groups would remove between-group differences, or that `group_column` must be a technical factor for downstream group comparisons to remain valid. `group_column` is an arbitrary `obs` column with no restriction or warning against passing a condition/contrast column. The tool therefore uses group labels but does not document the consequence for the test; the criterion is not met.

- [normalize group_column parameter docs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L150-L154)
- [normalize group-wise body](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L218-L233)
- [irs signature and group_column docs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L247-L282)
- [Tutorial rationale for group-wise normalisation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L420-L433)

## 3. NRM-PRV-RAW: unnormalised values kept alongside normalised

The AnnData container's layer mechanism is used throughout this part: every normalisation function takes a `layer` argument and writes its result into that layer or into `X` (norm.py L235-L239, L354-L357; data.py L912-L915). The documented usage keeps unnormalised values available:

- The `normalize` docstring's own example copies `X` into a new layer and normalises that layer, leaving `X` (the raw values) untouched (norm.py L189-L202).
- The TMT tutorial builds an explicit layer chain: a `"raw"` layer, `normalized__tss`, `normalized__irs`, `log2_normalized__tss`, `log2_normalized__irs` and a ComBat layer, copying before each step, and later compares all of them side by side (tutorial_05 L443-L450, L618-L626, L1103).
- `normalize` can additionally record the per-sample factors via `key_added` (norm.py L241-L242).

Caveat recorded in the verdict: retention is not automatic — the default call `normalize(adata)` overwrites `adata.X` in place (norm.py L236-L237) — but the tool's documented design and workflows keep unnormalised values alongside normalised ones, which is what the criterion asks.

- [normalize layer/example docs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L189-L202)
- [normalize result assignment and key_added](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L235-L242)
- [Tutorial layer chain around normalize](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L436-L452)
- [Tutorial layer chain around irs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L611-L628)

## 4. NRM-STD-TEST: correctness tests with known results

The methods are tested against fixed expected results (G5.4):

- `tests/pp/test_norm.py` defines three fixed test matrices with hand-computed expected normalised arrays and factors for both strategies (`TestDataFactory`, L13-L53) and asserts the low-level functions reproduce them to 1e-6 (L95-L104). The high-level `normalize` is tested for both strategies across all three matrices (L110-L119), for group-wise normalisation with `key_added` factors (L121-L146), and for layer/inplace handling (L162-L192).
- IRS is tested against precomputed expected arrays for both an explicit reference channel and a virtual per-run mean reference, including error cases when the reference value is missing (L195-L370).
- `pp.scale_and_center` is tested for `standard` and `robust` scalers against ground-truth expected matrices, centre-only and scale-only variants (tests/pp/test_data.py L756-L895).

All normalisation methods here are deterministic (no random component), so the fixed-seed requirement of G5.5 has nothing to bind to and is satisfied trivially. Edge behaviour is also covered: NaN inputs are asserted to propagate as NaN (L39-L49, L103), and invalid strategies raise (L84-L89).

- [Test data factory with expected results](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L13-L53)
- [Low-level correctness assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L95-L104)
- [Group-wise normalize test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L121-L146)
- [IRS correctness tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L278-L345)
- [scale_and_center robust/standard tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L815-L828)

# Defects noticed

- The docstrings of `_total_mean_normalization` and `_total_median_normalization` state "NaN-values are interpreted as zero-values" ([norm.py L37-L38](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L37-L38), same statement at [L80-L81](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/src/alphapepttools/pp/norm.py#L80-L81)), but in the returned matrix NaN entries remain NaN (only the per-sample totals used for the factors treat them as zero); the tests explicitly assert that NaNs are preserved in the output ([test_norm.py L39-L49](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L39-L49)). The wording can mislead users into expecting zero-filled output.

# Not run

- The expected values hard-coded in the correctness tests were read but not independently recomputed; per the skill's rules nothing of the tool was installed or executed, including its test suite.
- The study notebooks (`docs/notebooks/studies/`) were searched by grep for normalisation usage but not read end to end; tutorial_05 was read in the relevant sections.
- Whether the rendered HTML API pages (built from `docs/api.md` by Sphinx) match the committed source was not checked, since building the docs would execute the tool's toolchain.