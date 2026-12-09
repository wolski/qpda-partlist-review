---
title: "msmu — Normalisation: AI-assisted part review"
author: "qpda maintainer (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: normalisation
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "Methods are described and key assumptions stated (log2 input, pairwise-median assumption), but none of the five intensity methods carries a primary reference from published literature. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "All five methods derive per-sample shifts from the intensity matrix alone; grouping is an optional, user-supplied technical partition and no condition label enters automatically. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✗"
      reason: "normalise overwrites .X or the chosen layer in place; unnormalised values survive only if the user first saves a layer snapshot manually, which no tutorial does. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "pairwise_median and total_sum are tested against known results and sparse/dense paths agree, with fixed seeds; quantile is tested only for shape and NaN preservation, not against known results. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "found"
      implementation: "msmu.pp.normalise / msmu.pp.normalize, method parameter ('median', 'median_center', 'quantile', 'total_sum', 'pairwise_median')"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L114; https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L20-L22"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19-L30"
    - label: "median or mean centring"
      status: "found"
      implementation: "msmu.pp.normalise method='median' and method='median_center'; normalise_median_center"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L105-L118; https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L260-L267"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19"
    - label: "quantile normalisation"
      status: "found"
      implementation: "msmu.pp.normalise method='quantile'; normalise_quantile"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L196-L257"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19"
    - label: "variance-stabilising normalisation"
      status: "not found"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "not found"
  new_features:
    - label: "total-intensity (constant-sum) normalisation"
      implementation: "msmu.pp.normalise method='total_sum'; normalise_total_sum"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L394-L414"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19"
    - label: "pairwise-median normalisation (alignment on co-observed features)"
      implementation: "msmu.pp.normalise method='pairwise_median'; normalise_pairwise_median"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L296-L306"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19"
  defects: []
  not_run:
    - "The generated API reference pages under docs/reference/ are not committed to the repository (docs/gen_ref_pages.py generates them), so the rendered docstring pages could not be inspected; docstrings themselves were read in the source."
    - "No code was installed or executed, so no test was run; test behaviour is judged from reading the test files only."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: normalisation
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, local plugin at 7341e1d8a615b5ce498bbdbc6b1340d7739532ad.

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (tag v0.4.5)
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (0)
  - `git -C src/msmu rev-parse HEAD` (0)
  - `ls src/msmu`, `ls src/msmu/msmu/_preprocessing`, `ls src/msmu/tests`, `ls src/msmu/docs`, `ls src/msmu/docs/reference` (0; the last listed nothing — docs/reference is not committed)
  - `grep -rn -il "normali" src/msmu/msmu src/msmu/docs src/msmu/README.md src/msmu/tests` (0)
  - `grep -n` / `nl -ba` / `sed -n` reads of `msmu/_preprocessing/_normalisation.py`, `msmu/_preprocessing/_normalise.py`, `docs/how-it-works/normalization.md`, `docs/how-it-works/data.md`, `tests/test_preprocessing_normalisation.py`, `tests/test_preprocessing_normalise.py`, `tests/test_preprocessing_normalise_pairwise_median.py`, `tests/test_preprocessing_normalise_sparse.py`, `msmu/_core/_provenance.py` (0)
  - `grep -rn "quantile" src/msmu/tests` (0), `grep -rn "group_obs\|within group\|within-group" src/msmu/docs --include="*.md"` (0)
  - `pi --version` (0), `date -u +%F` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu normalises sample intensities through one entry point, `msmu.pp.normalise`/`normalize`, offering five methods (median, median_center, quantile, total_sum, pairwise_median) that all derive per-sample shifts from the intensity matrix alone, plus a detailed per-call record of what was done to each sample in `adata.uns["normalisation"]`. The design is label-free and well instrumented, and four of the five methods have correctness tests against known results or cross-implementations. The gaps are documentation and provenance: no method cites a primary reference, and normalisation overwrites the matrix in place so unnormalised values are kept only if the user manually snapshots them first.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Methods and assumptions are described, but no primary reference is given for any intensity method. See 1. |
| NRM-UNB-LABELS | ✓ | Methods use only the intensity matrix; grouping is optional and technical. See 2. |
| NRM-PRV-RAW | ✗ | Unnormalised values are overwritten in place; retention is a manual, undocumented-in-practice user step. See 3. |
| NRM-STD-TEST | ✗ | Strong correctness tests for pairwise_median/total_sum and sparse/dense parity, but quantile has no correctness test against known results. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`normalise(method=...)`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L114), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19-L30) |
| median or mean centring | found | [`method='median'` / `'median_center'`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L105-L118), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19) |
| quantile normalisation | found | [`normalise_quantile`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L196-L257), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19) |
| variance-stabilising normalisation | not found | |
| robust scaling (e.g. z-score with robust estimators) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| total-intensity (constant-sum) normalisation | [`normalise_total_sum` / `method='total_sum'`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L394-L414) |
| pairwise-median normalisation (alignment on co-observed features) | [`normalise_pairwise_median` / `method='pairwise_median'`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L296-L306) |

# Details

## 1. NRM-STD-DOC: methods documented without primary references

The part is offered by [`msmu.pp.normalise` / `normalize`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L114), with the accepted methods fixed in the [`NormalisationMethod` literal](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L20-L22). The in-repo documentation ([docs/how-it-works/normalization.md](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L30)) names and briefly describes all five methods and states that "All methods assume log2-transformed input". The docstrings carry further assumptions: `normalise_total_sum` explains the linear-scale summation and the log2-input convention ([L394-L408](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L394-L408)), and the `normalise` docstring states the pairwise-median assumption that "most of the features shared between two samples are unchanged" ([L145-L150](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L145-L150)).

What is missing is the primary reference (standard G1.0): none of the five intensity-normalisation methods cites a published source, in the docs page or in the docstrings (`normalise_quantile` has no docstring at all; the other method functions carry no citation). The only literature reference on the normalisation docs page belongs to `adjust_ptm_by_protein` (Demeulemeester et al. 2024), a different function in the same module. Since the criterion requires each method to be documented with a primary reference and its assumptions, and no method has a reference, the verdict is ✗; the assumption documentation is the half that is met.

- [normalise signature and method parameter](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L114)
- [docs/how-it-works/normalization.md, method list](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L30)
- [method functions without citations](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L196-L267)

## 2. NRM-UNB-LABELS: normalisation is label-free by design

Each method computes per-sample shifts from the intensity matrix alone. [`Normalisation.normalise`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L177-L193) receives only an `arr` (plus the axis) and dispatches to `_median`, `_median_center`, `_quantile`, `_total_sum` or `_pairwise_median`; none of these reads any sample metadata. In the entry point, [`group_obs` and `group_var` default to `None`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L114) and are documented as optional technical partitions ("an `adata.obs` column, e.g., sample batch or type"; `group_var` e.g. `"filename"` for fractionated runs, [docs L19-L28](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19-L28)). No condition or group label is read automatically anywhere in the code path, so the criterion "normalisation does not use group labels" holds; the within-group option exists but is an explicit user choice for technical grouping, not a use of experimental design labels.

- [Normalisation.normalise dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L177-L193)
- [normalise signature with optional group keys](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L114)
- [grouping documented as technical](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19-L28)

## 3. NRM-PRV-RAW: unnormalised values are overwritten, retention is manual

`normalise` writes the normalised matrix straight back over the input: [`adata.X = normalised_arr` or `adata.layers[layer] = normalised_arr`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L227-L232). Nothing in the function or the `Normalisation` class stores the pre-normalisation values. The docs are explicit that this is by design and that retention is the user's job: "The raw, normalized, and batch-corrected layers in this schematic are optional snapshots. `normalise` and `correct_batch_effect` update `.X` or a selected existing layer; they do not create those layers automatically" ([docs/how-it-works/data.md L43](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L43-L53)), with `mm.dt.save_layer` shown as the snapshot mechanism. So the half that is met: a documented mechanism exists to keep unnormalised values alongside normalised ones, and every call additionally records per-sample shifts and before/after locations in `adata.uns["normalisation"]` ([_normalise.py L152-L157](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L152-L157)). The half that is not: the tool itself never keeps the raw matrix — after `normalise` the unnormalised values are gone unless the user remembered to save a layer first, and the DDA-LFQ tutorial calls `mm.pp.normalize` directly without saving a raw layer ([docs/tutorials/dda-lfq.ipynb L691](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-lfq.ipynb#L691)). The criterion "unnormalised values are kept alongside normalised ones" is therefore not met by the documented design.

- [in-place overwrite of .X / layer](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L227-L232)
- [docs: layers are optional snapshots](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L43-L53)
- [tutorial normalises without saving raw](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/tutorials/dda-lfq.ipynb#L691)

## 4. NRM-STD-TEST: correctness tests for four methods, none for quantile

The tests read (not run) show real correctness testing for four of the five methods. [`test_preprocessing_normalisation.py`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalisation.py#L13-L56) checks median centering against the known zero-median result and `total_sum` against a hand-computed target (totals 200/100/50 → all equal 100, pure loading difference removed, within-sample structure preserved). [`test_preprocessing_normalise_pairwise_median.py`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L74-L96) recovers known per-sample offsets exactly with the zero-sum property, verifies the shifts are the equal-weight least-squares solution, and includes a truncated-sample scenario with a fixed seed (`np.random.default_rng(1)`, [L99-L120](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L99-L120); the fixture generator takes a fixed `seed=0` default, [L34-L40](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L34-L40)), satisfying the fixed-seed expectation where randomness appears. Cross-implementation testing is present too: [`test_sparse_layer_matches_dense`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_sparse.py#L108-L126) requires every sparse-path result to equal the dense computation for median, median_center, quantile and total_sum.

The specific gap: `quantile` has no test against a known result. Its tests are [`test_normalise_quantile_shape_and_nans`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalisation.py#L26-L30) (shape and NaN preservation), [`test_normalise_quantile_runs`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise.py#L26-L28) (runs, shape only) and the sparse-vs-dense and re-sparsification tests, which check self-consistency, not correctness of the quantile alignment. Since the criterion requires methods (plural) to be tested for correctness against known results and one offered method is not, the verdict is ✗ with the gap named; the other three criteria-relevant elements (known-result tests, cross-implementation tests, fixed seeds) are met.

- [known-result tests for median_center and total_sum](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalisation.py#L13-L56)
- [pairwise-median exact-recovery and least-squares tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L74-L96)
- [quantile tested for shape/NaN only](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalisation.py#L26-L30)
- [sparse matches dense for all methods](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_sparse.py#L108-L126)

# Defects noticed

- none

# Not run

- The generated API reference pages under `docs/reference/` are not committed to the repository (they are produced by `docs/gen_ref_pages.py`), so the rendered docstring pages could not be inspected; the docstrings themselves were read in the source.
- No code was installed or executed, so no test was run; test behaviour is judged from reading the test files only.
- Whether `docs/reference/pp/normalize/` exists on the published documentation site was not checked (network access beyond cloning the component is out of scope).