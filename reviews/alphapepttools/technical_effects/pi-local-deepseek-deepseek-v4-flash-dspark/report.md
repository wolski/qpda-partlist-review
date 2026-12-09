---
title: "alphapepttools — Technical-effect correction: AI-assisted part review"
author: "wolski (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: alphapepttools
  part: technical_effects
  components:
    - name: alphapepttools
      repository: https://github.com/MannLabs/alphapepttools
      version: v0.5.1
      commit: a72c02b051954b2bc63b8b3abf89d58c2fad7445
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "The ComBat corrected-matrix method is documented with a primary reference (Johnson 2007) and assumptions, but the covariate model-term path documents its encoding assumptions without a primary reference. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "ComBat retains biological variation via the `covariates` argument and its effect is assessed by principal component regression, and the tool offers batch as a model term in `diff_exp_ebayes`. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "Corrected values are written to a chosen layer (or to a copy with `inplace=False`), leaving the uncorrected matrix alongside, as shown in the TMT tutorial. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "The wrapper is compared to `scanpy.pp.combat`, but no test corrects data with a known injected technical effect and verifies recovery. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "found"
      implementation: "`pp.scanpy_pycombat(adata, batch, covariates, layer, inplace)` (ComBat), with helpers `pp.drop_singleton_batches` and `coerce_nans_to_batch`"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L122-L228"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L130-L189"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "`tl.diff_exp_ebayes(adata, between_column, comparison, categorical_covariate_column=...)`, building the design matrix in `_build_design_matrix`"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L116"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L673-L730"
    - label: run-order drift correction
      status: "not found"
  new_features:
    - label: batch-effect assessment via principal component regression
      implementation: "`metrics.principal_component_regression(adata, covariate, ...)`"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/principal_component_regression.py#L73-L167"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/principal_component_regression.py#L80-L148"
  defects:
    - summary: "The log messages emitted by `drop_singleton_batches` are prefixed `coerce_nans_to_batch:`, mislabelling the function that produces them."
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L113-L116"
  not_run:
    - "The tool was not installed or executed (per the skill's ground rules). All evidence is source-traced from documentation, source and tests; runtime behaviour of the correction was not observed."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: alphapepttools
> Part: technical_effects
> Components, each to be cloned at the given version:
> - alphapepttools: https://github.com/MannLabs/alphapepttools at v0.5.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from https://github.com/wolski/qpda-partlist-review (local clone at 7341e1d8a615b5ce498bbdbc6b1340d7739532ad).

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1).
- Commands run, verbatim:
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` (exit 0)
  - `git -C src/alphapepttools rev-parse HEAD` → `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (exit 0)
  - Read-only inspection: `nl -ba`, `grep -rn`, `sed -n`, `find`, `wc -l`. No files were written inside `src/alphapepttools`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

In alphapepttools the `technical_effects` part is served by two mechanisms: a ComBat batch correction that produces a corrected matrix (`pp.scanpy_pycombat`, which wraps `scanpy.pp.combat` and offers a `covariates` argument to retain biology), and a linear-model path that treats a technical factor as a categorical covariate in the moderated t-test (`tl.diff_exp_ebayes` with `categorical_covariate_column`). The corrected-matrix method is documented and its wrapper is tested against `scanpy.pp.combat`, but it is not tested against data with a known technical effect; the model-term path is documented but carries no primary reference. There is no run-order drift correction.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | ComBat is documented with a primary reference and assumptions, but the covariate model-term path lacks a primary reference. See 1. |
| TEC-UNB-BIOLOGY | ✓ | `covariates` retains biology, PCR assesses preservation, and batch is offered as a model term. See 2. |
| TEC-PRV-RAW | ✓ | Corrected values go to a layer or a copy, keeping uncorrected values alongside. See 3. |
| TEC-STD-TEST | ✗ | Tests compare to `scanpy.pp.combat`; no test against data with a known technical effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [`pp.scanpy_pycombat`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L122-L228) ([documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L130-L189)) |
| technical effects handled as a model term | found | [`tl.diff_exp_ebayes`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L116) ([documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L673-L730)) |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| batch-effect assessment via principal component regression | [`metrics.principal_component_regression`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/principal_component_regression.py#L73-L167) |

# Details

## 1. TEC-STD-DOC: documentation with a primary reference and assumptions

The corrected-matrix method, `scanpy_pycombat`, is documented in its docstring with a primary reference for the algorithm (Johnson et al. 2007 for ComBat, and Wolf et al. 2018 for the scanpy implementation it wraps) and with its assumptions: the input must be free of NaN values ("The input data must be free of NaN values. Remove features with missing values or run an appropriate imputation method before calling this function."), the `covariates` columns indicate biological variation that is retained, and singleton batches cause the underlying `scanpy.pp.combat` to fail (which the code detects and reports). This is the documented design that satisfies G1.0 and G1.3.

The model-term path, however, documents its mechanics and assumptions but not a primary reference. `_build_design_matrix` describes the k-1 covariate encoding ("the first level is dropped to avoid multicollinearity") and validates the covariate column, and `diff_exp_ebayes` documents the `categorical_covariate_column` parameter and shows its use in an example. Neither cites a published reference for the linear-model covariate adjustment (the underlying limma/eBayes approach is only named via the module header, "eBayes moderation via inmoose's limma"). Because the part offers two methods and one of them is documented without a primary reference, the criterion is only partly met.

- [scanpy_pycombat docstring, references and assumptions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L130-L189)
- [ComBat NaN / singleton-batch assumptions in code](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L193-L219)
- [_build_design_matrix covariate encoding and validation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L116)
- [diff_exp_ebayes covariate parameter and example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L673-L730)

## 2. TEC-UNB-BIOLOGY: protecting biological differences

The corrected-matrix method protects biology in two ways. First, `scanpy_pycombat` takes a `covariates` argument documented as "Columns in `adata.obs` indicating biological variation. Variation associated with these columns will be retained", and it forwards those columns to `scanpy.pp.combat`. Second, the tool provides a dedicated metric, `principal_component_regression`, that quantifies how much variance in a biological covariate is preserved after correction; the study notebooks use it to check that "the biological signal has been preserved". This is the design's answer to the over-correction risk, as stated in the study notebooks.

Where a corrected matrix would feed a test, the design does not itself account for the degrees of freedom consumed by the correction, but it offers the alternative the criterion allows: batch is included as a model term instead, via `diff_exp_ebayes(..., categorical_covariate_column=...)`. The study_01 notebook applies this directly with `categorical_covariate_column="sex"` alongside the condition of interest. Both clauses of the criterion are therefore met.

- [scanpy_pycombat covariates parameter](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L143-L147)
- [covariates forwarded to scanpy.pp.combat](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L202-L221)
- [principal_component_regression documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/principal_component_regression.py#L80-L148)
- [study_01 notebook: PCR used to confirm biological signal is preserved](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1531-L1543)
- [study_01 notebook: diff_exp_ebayes with categorical_covariate_column="sex"](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1993)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected ones

`scanpy_pycombat` writes the corrected matrix into the requested layer and only overwrites `adata.X` when no layer is given ("The corrected values overwrite this layer. If None (default), adata.X is corrected"); with `inplace=False` it returns a modified copy instead of touching the caller's object. This lets a user keep the uncorrected intensities alongside the corrected ones. The TMT tutorial demonstrates the pattern: it copies the uncorrected `log2_normalized__tss` layer, applies a log transform into `log2_combat`, and batch-corrects only that layer, so the uncorrected `log2_normalized__tss` is retained. The design does not preserve the uncorrected matrix automatically when the default `layer=None, inplace=True` is used, but it does provide the mechanism.

- [scanpy_pycombat layer/inplace documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L148-L159)
- [scanpy_pycombat writes to layer or copy](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L191-L226)
- [TMT tutorial keeps uncorrected layer alongside the corrected one](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L800-L805)

## 4. TEC-STD-TEST: correction tested against a known technical effect

The tests for the corrected-matrix method compare the wrapper's output against the underlying `scanpy.pp.combat` on the same data. `test_scanpy_pycombat` builds the expected result in `_expected_combat` by calling `scanpy.pp.combat` directly and then asserts the wrapper produces the same AnnData, and `test_scanpy_pycombat_nan_batch` does the same for a batch column containing NaN. This is a consistency/correctness check against the wrapped implementation (a G5.4-style comparison), and edge cases are covered (singleton batches, NaN coerced to a batch, NaN in the matrix raising). However, no test constructs data with a known, injected technical effect and verifies that the correction recovers the true (biological) signal, which is the parameter-recovery behaviour that G5.6 asks for. The criterion as a whole is therefore not met.

- [test_scanpy_pycombat compares to scanpy.pp.combat](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_batch_correction.py#L64-L119)
- [test_scanpy_pycombat_nan_batch](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_batch_correction.py#L122-L138)
- [singleton-batch and NaN-coercion tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_batch_correction.py#L41-L61)

# Defects noticed

- The two log messages emitted by `drop_singleton_batches` are prefixed `coerce_nans_to_batch:` even though they are produced by `drop_singleton_batches`, mislabelling the function that emits them. See [batch_correction.py L113-L116](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L113-L116).

# Not run

- The tool was not installed or executed (per the skill's ground rules). All evidence is source-traced from documentation, source and tests; runtime behaviour of the correction was not observed.
