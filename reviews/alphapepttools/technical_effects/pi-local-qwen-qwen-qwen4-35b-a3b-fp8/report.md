---
title: "alphapepttools — Technical-effect correction: AI-assisted part review"
author: "Pi coding agent acting for the QPDA reviewers (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "ComBat is documented with primary references and preconditions, but the model-term route (diff_exp_ebayes covariate) carries no primary reference. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "ComBat retains biological variation via documented covariates, and batch can be a model term in the DE fit instead. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "Uncorrected values are kept via the layer argument or inplace=False, both documented and exercised in tests. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✓"
      reason: "ComBat is tested against the reference scanpy.pp.combat implementation; the model-term route recovers a planted batch effect in simulation. See 4."
  features:
    - label: "technical effects handled as a corrected matrix"
      status: "found"
      implementation: "pp.scanpy_pycombat (ComBat via scanpy.pp.combat, with batch, covariates, layer arguments); auxiliary exported pp.drop_singleton_batches and internal coerce_nans_to_batch"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L121-L228"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L130-L190; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L24-L25; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L1239-L1243"
    - label: "technical effects handled as a model term"
      status: "found"
      implementation: "tl.diff_exp_ebayes with categorical_covariate_column (a covariate column such as batch is encoded as k-1 indicator columns in the design matrix)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L646; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L96-L116"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L673-L674; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L718-L730; https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L44"
    - label: "run-order drift correction"
      status: "not found"
  new_features: []
  defects:
    - summary: "Log messages inside drop_singleton_batches are labelled 'coerce_nans_to_batch', misattributing the diagnostic to the wrong function"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L112-L116"
    - summary: "The tutorial cites ComBat with an unresolved '[REF]' placeholder although the docstring carries the full references"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L1241"
  not_run:
    - "none"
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

qpda-review, from https://github.com/wolski/qpda-partlist-review at 7341e1d8a615b5ce498bbdbc6b1340d7739532ad.

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` (0)
  - `git -C src/alphapepttools rev-parse HEAD` (0)
  - `ls src/alphapepttools` (0)
  - `find src/alphapepttools/src -maxdepth 3 -type d` (0)
  - `rg -il "batch|technical" src/alphapepttools/src src/alphapepttools/docs` (0)
  - `rg -n "combat|batch" src/alphapepttools/src/alphapepttools/pp/__init__.py src/alphapepttools/src/alphapepttools/__init__.py` (0)
  - `rg -n "batch|combat" src/alphapepttools/docs/api.md` (0)
  - `ls src/alphapepttools/tests; rg -ln "combat|batch" src/alphapepttools/tests` (0)
  - `rg -in "drift|injection order|run order|run_order" src/alphapepttools/src src/alphapepttools/docs src/alphapepttools/README.md` (1, no matches)
  - `rg -n "def |batch|covariate|condition|design" src/alphapepttools/src/alphapepttools/tl/diff_exp/ttest.py src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py src/alphapepttools/src/alphapepttools/tl/diff_exp/__init__.py` (0)
  - `rg -n "diff_exp_ebayes|scanpy_pycombat|drop_singleton" src/alphapepttools/docs/api.md` (0)
  - `rg -ln "pycombat|combat|drop_singleton" src/alphapepttools/docs/notebooks src/alphapepttools/docs/index.md src/alphapepttools/README.md` (0)
  - `rg -n "categorical_covariate_column|def test.*covariate|def test.*ebayes" src/alphapepttools/tests/tl/test_diff_exp.py` (0)
  - `rg -n "def irs" -A 30 src/alphapepttools/src/alphapepttools/pp/norm.py` (0)
  - `grep -n "^def \|^@deprecated" src/alphapepttools/src/alphapepttools/pp/batch_correction.py` (0)
  - `grep -n "cite\|Reference\|Ritchie\|limma\|law" src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py` (0)
  - `grep -in "smyth\|ritchie\|limma" src/alphapepttools/docs/references.bib src/alphapepttools/src/alphapepttools/tl/diff_exp/ebayes.py` (0)
  - `grep -n "Johnson\|Wolf\|Plubell" src/alphapepttools/docs/references.bib` (0)
  - `nl -ba` / `sed -n` numbered reads of `src/alphapepttools/pp/batch_correction.py`, `src/alphapepttools/tl/diff_exp/ebayes.py`, `tests/pp/test_batch_correction.py`, `tests/tl/test_diff_exp.py`, `docs/api.md`, `docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb`, `pp/__init__.py` (0)
  - `date +%Y-%m-%d`, `pi --version` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

alphapepttools handles technical effects along two documented routes: a corrected matrix via `pp.scanpy_pycombat` (ComBat through `scanpy.pp.combat`, with helpers for NaN batches and singleton batches) and batch as a model term via the `categorical_covariate_column` covariate of `tl.diff_exp_ebayes`. Both routes are implemented, documented, and tested, and uncorrected values can be kept via the `layer`/`inplace` mechanism; the documentation criterion fails only because the model-term route lacks a primary reference. No run-order (acquisition-time/injection-order) drift correction was found anywhere in the repository; the adjacent `pp.irs` function is documented and implemented as a normalisation method, not drift correction.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | ComBat is documented with primary references (Johnson 2007, Wolf 2018) and its preconditions; the model-term route documents its covariate handling but cites no primary reference for the limma/eBayes linear model. See 1. |
| TEC-UNB-BIOLOGY | ✓ | ComBat retains biological variation through the documented `covariates` argument, and batch can instead be a model term in `diff_exp_ebayes`, which the design documents and tests. See 2. |
| TEC-PRV-RAW | ✓ | Uncorrected values are kept alongside corrected ones via the `layer` argument (correct into a named layer) or `inplace=False` (return a copy); both are documented and exercised. See 3. |
| TEC-STD-TEST | ✓ | ComBat output is asserted equal to the reference `scanpy.pp.combat` result (G5.4), and the model-term route recovers a planted batch offset and true group effect in simulated data (G5.6). See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [`pp.scanpy_pycombat`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L121-L228) with exported helper [`pp.drop_singleton_batches`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L64-L118); [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L1239-L1243) |
| technical effects handled as a model term | found | [`tl.diff_exp_ebayes(categorical_covariate_column=...)`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L638-L646); [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L718-L730) |
| run-order drift correction | not found | |

New features (no row yet): none

# Details

## 1. TEC-STD-DOC: primary references for both routes

The corrected-matrix route is well documented against G1.0/G1.3: the `scanpy_pycombat` docstring names the method ("Correct batch effects using the ComBat method", cites `Johnson.2007`) and the implementation behind it (`scanpy.pp.combat`, `Wolf.2018`), with full bibliographic entries in the References section; it also states the preconditions ("The input data must be free of NaN values") and documents the `batch`, `covariates`, `layer` and `inplace` parameters, including that missing batch labels are treated as one "NA" batch. The functions are listed in the API reference (`docs/api.md`) and explained in tutorial 1 ("Batch correction" section), which also describes the two failure modes (singleton batches, NaNs) and their mitigations.

The model-term route fails the "each method is documented with a primary reference" requirement. `tl.diff_exp_ebayes` documents its `categorical_covariate_column` parameter (k-1 indicator encoding, NaN rejection) and shows a `"batch"` example, and the moderation is attributed in code comments to "inmoose's limma", but the docstring contains no `:cite:` reference and `docs/references.bib` contains no entry for the limma/eBayes linear model (searched for Smyth, Ritchie, limma: no matches). A primary reference for the linear-model-with-covariates method is therefore missing, so the criterion is not met even though the ComBat route meets it.

- [scanpy_pycombat docstring and references](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L130-L190)
- [API listing of the batch-correction and DE functions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L24-L44)
- [Tutorial 1, Batch correction section](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L1239-L1243)
- [diff_exp_ebayes covariate parameter documentation and batch example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L673-L730)
- [inmoose limma eBayes moderation (no citation in docstring or references.bib)](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L446-L454)

## 2. TEC-UNB-BIOLOGY: protection of biological differences and the model-term alternative

For the corrected-matrix route, `scanpy_pycombat` exposes a `covariates` argument documented as "Columns in `adata.obs` indicating biological variation. Variation associated with these columns will be retained", and it is passed through to `scanpy.pp.combat`; tutorial 1 states that ComBat "can remove technical or sampling batch effects while retaining biological information". For the model-term route, batch enters the inference directly as a design-matrix term: `_build_design_matrix` adds the covariate column as k-1 one-hot indicator columns (first level dropped to avoid multicollinearity) alongside the condition columns, rejecting missing covariate values, so the batch effect is estimated within the fit rather than removed beforehand and no separate degrees-of-freedom correction is needed.

One caveat, recorded without changing the verdict: when a ComBat-corrected matrix is subsequently fed to a test, the tool neither documents nor implements an accounting of the degrees of freedom consumed by the correction; the design's answer to that concern is the model-term route, which the criterion explicitly allows ("or batch is a model term instead"), and which is documented and tested.

- [covariates parameter documentation and pass-through to scanpy.pp.combat](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L146-L147)
- [covariates forwarded to scanpy.pp.combat](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L221-L221)
- [design-matrix construction with k-1 covariate encoding and NaN checks](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L96-L116)
- [Tutorial 1: ComBat retains biological information](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L1241-L1241)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected ones

`scanpy_pycombat` accepts a `layer` argument: when set, the corrected values are written to that named layer ("The corrected values overwrite this layer"), leaving the source matrix and `adata.X` untouched; with `layer=None` (default) `adata.X` is corrected in place, and `inplace=False` returns a modified copy instead of mutating the caller's object. So the design keeps uncorrected values available alongside corrected ones whenever the user corrects into a separate layer or works on a copy. Both mechanisms are exercised: the parametrised test runs with `layer="new_layer"` distinct from `X` ("Layer must differ from X, otherwise correcting the wrong matrix goes unnoticed") and asserts the original object is unchanged when `inplace=False`; tutorial 1 applies the correction with `inplace=False` to a fresh object `adata_25pc_corr`. The default (`layer=None`, `inplace=True`) overwrites `X` in place, so retention is opt-in, but the documented design provides the mechanism.

- [layer/inplace parameter documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L148-L159)
- [write-back to X or layer](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L223-L226)
- [test with a distinct layer and inplace copy](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_batch_correction.py#L77-L119)
- [Tutorial 1 applies correction with inplace=False](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L1327-L1328)

## 4. TEC-STD-TEST: correctness and parameter-recovery tests

For the corrected-matrix route, `test_scanpy_pycombat` builds an independent reference result by calling `scanpy.pp.combat` directly (`_expected_combat`) and asserts the function's output is equal to it across `inplace`, `layer` and data variants (NaNs in data and batch, singleton batches), i.e. a correctness test against a previous implementation in the sense of G5.4b; `test_scanpy_pycombat_nan_batch` covers the NaN-batch coercion, and `test_drop_singleton_batches` covers the helper. For the model-term route, `test_diff_exp_ebayes_covariate_corrects_confounded_batch` simulates data with a known, planted per-feature batch offset and a known true group effect, and asserts that the unadjusted fit is biased by the batch offset while the covariate-adjusted fit recovers the true effect within tolerance — a parameter-recovery test on data with a known technical effect in the sense of G5.6; `test__build_design_matrix_with_covariate` pins the k-1 covariate encoding. Together these satisfy both cited standards (G5.4 via the reference-implementation comparison, G5.6 via the recovery test). Note that the ComBat tests compare against the reference implementation rather than against a planted effect; the recovery requirement is met by the model-term route's test.

- [reference-result helper calling scanpy.pp.combat](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_batch_correction.py#L64-L74)
- [parametrised correctness test against the reference](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_batch_correction.py#L77-L119)
- [simulated confounded-batch fixture with planted offsets](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1292-L1323)
- [recovery test: covariate absorbs the batch offset](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1326-L1351)
- [k-1 covariate encoding test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L798-L811)

# Defects noticed

- `drop_singleton_batches` logs its messages with the prefix "coerce_nans_to_batch" ("Some levels of batch ... Dropped samples ...", "No singleton batches found ..."), misattributing the diagnostic to the wrong function: [batch_correction.py#L112-L116](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L112-L116)
- The tutorial's Batch correction section cites ComBat with an unresolved "[REF]" placeholder, although the function docstring carries the full references: [tutorial_01_basic_workflow.ipynb#L1241](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L1241)

# Not run

- none