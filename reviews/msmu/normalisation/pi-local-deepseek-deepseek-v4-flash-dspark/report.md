---
title: "msmu — Normalisation: AI-assisted part review"
author: "qpda review agent (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "The normalisation methods are described, but none of them cites a primary reference from published literature (G1.0); only the PTM adjustment cites Demeulemeester et al. (2024). See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✓"
      reason: "Default normalisation uses no group labels (group_obs/group_var default to None); grouping is opt-in, and the docstring documents that a true global change between conditions is removed. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✗"
      reason: "normalise overwrites the target layer with normalised values and does not keep the unnormalised values alongside them in the returned container; only per-sample summary diagnostics are recorded. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✓"
      reason: "Methods are tested for correctness against known results, with fixed random seeds where random. See 4."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: "mm.pp.normalise / mm.pp.normalize, with the required method= argument selecting among median, median_center, quantile, total_sum, pairwise_median"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L234"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L30"
    - label: median or mean centring
      status: "found"
      implementation: "mm.pp.normalise(method=\"median\" | method=\"median_center\"), dispatched to Normalisation._median / _median_center"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L105-L113"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19"
    - label: quantile normalisation
      status: "found"
      implementation: "mm.pp.normalise(method=\"quantile\"), dispatched to Normalisation._quantile and normalise_quantile"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L93-L94"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19"
    - label: variance-stabilising normalisation
      status: "unclear"
      implementation: "mm.pp.log2_transform"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L18-L52"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L5-L15"
      note: "log2_transform is documented as a transformation that helps stabilise variance, but it is not one of the normalise() method options and it does not align samples across the matrix (it is a per-value transform applied before normalisation), so it only partly matches this row."
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "not found"
  new_features:
    - label: total-intensity (constant-sum) normalisation
      implementation: "mm.pp.normalise(method=\"total_sum\")"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L394-L414"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19"
    - label: pairwise-median normalisation
      implementation: "mm.pp.normalise(method=\"pairwise_median\")"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L296-L306"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19"
  defects: []
  not_run:
    - "No code of the tool was executed (read-only review); tests were read, not run."
    - "The v0.4.5 tag is annotated; the commit it points to (fafd424cfe6f96e45f34524878d6983b5c4d4d82) was checked out and used for all links."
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

qpda-review, from local plugin.

# Method

- Components cloned: msmu at fafd424cfe6f96e45f34524878d6983b5c4d4d82 (`git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu`, exit 0).
- Commands run, verbatim, with their exit status: `git clone ...` (0); `git -C src/msmu rev-parse HEAD` (0) → fafd424cfe6f96e45f34524878d6983b5c4d4d82; read-only `ls`, `find`, `grep`, `nl -ba`, `sed -n`, `cat`, `env`, `date`, `pi --version` (all 0).
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

`msmu` exposes normalisation through `mm.pp.normalise`/`mm.pp.normalize`, letting a user choose among `median`, `median_center`, `quantile`, `total_sum` and `pairwise_median`, with opt-in within-group normalisation and a per-sample provenance record written to `adata.uns["normalisation"]`. The methods are well tested against known results with fixed seeds, but the documented methods cite no primary reference (only the PTM adjustment does), and the function overwrites the target layer without retaining the unnormalised values alongside the normalised ones.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | Methods are described but none cites a primary reference (G1.0); only PTM adjustment cites Demeulemeester et al. (2024). See 1. |
| NRM-UNB-LABELS | ✓ | Default uses no group labels; grouping is opt-in and the consequence (removal of a true global change between conditions) is documented. See 2. |
| NRM-PRV-RAW | ✗ | normalise overwrites the target layer and does not keep unnormalised values alongside in the output container. See 3. |
| NRM-STD-TEST | ✓ | Methods are tested for correctness against known results, with fixed random seeds where random. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`mm.pp.normalise`/`mm.pp.normalize`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L234), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L30) |
| median or mean centring | found | [`Normalisation._median`/`_median_center`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L105-L113), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19) |
| quantile normalisation | found | [`Normalisation._quantile`/`normalise_quantile`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L93-L94), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19) |
| variance-stabilising normalisation | unclear | `log2_transform` is a variance-stabilising log2 transform, but it is not one of the `normalise()` methods and does not align samples across the matrix — only a partial match. See [code](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L18-L52), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L5-L15) |
| robust scaling (e.g. z-score with robust estimators) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| total-intensity (constant-sum) normalisation | [`mm.pp.normalise(method="total_sum")`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L394-L414) |
| pairwise-median normalisation | [`mm.pp.normalise(method="pairwise_median")`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L296-L306) |

# Details

## 1. NRM-STD-DOC: methods are described but cite no primary reference

The normalisation entry point `mm.pp.normalise`/`mm.pp.normalize` documents the accepted methods and their behaviour in the docstring (`method` options and a Notes block for `pairwise_median`), and `docs/how-it-works/normalization.md` describes each method in prose. However, none of the sample normalisation methods cites a primary reference from published academic literature, which G1.0 asks for. The only reference in the whole normalisation module is to Demeulemeester et al. (2024) for the PTM adjustment (`adjust_ptm_by_protein`), which is not one of the sample normalisation methods. G1.3 (terminology clarified) is partly satisfied — some assumptions are stated, e.g. "All methods assume log2-transformed input" and the pairwise-median assumption that most shared features are unchanged — but the primary-reference requirement (G1.0) is not met, so the criterion is ✗.

- [`normalise` docstring with method list and pairwise-median Notes](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L115-L157)
- [`NormalisationMethod` Literal listing the methods](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L20-L22)
- [documentation describing methods, no primary reference](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L30)
- [the only published reference in the module, for PTM adjustment](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L622-L628)

## 2. NRM-UNB-LABELS: default is label-free and the grouping consequence is documented

`normalise` defaults `group_obs` and `group_var` to `None`, so by default it runs on the whole matrix in a single block and no group/condition label is consulted. Grouping is opt-in: passing `group_obs` (an `adata.obs` column, e.g. batch or type) or `group_var` (an `adata.var` column, e.g. `"filename"`) performs normalisation independently within each group. The docstring documents the consequence for the test: for `median` and `pairwise_median`, "A true global change between conditions is removed", and missing group values are rejected rather than silently processed. This satisfies the "documents the consequence for the test" branch.

- [`normalise` signature with group_obs/group_var defaulting to None](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L114)
- [grouping semantics and "true global change between conditions is removed"](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L124-L157)
- [group_obs missing values are rejected](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L185-L193)
- [documentation of within-group normalisation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L19)

## 3. NRM-PRV-RAW: unnormalised values are not kept alongside the normalised ones

`normalise` copies the `MuData`, reads the selected `.X` or layer, normalises it, and writes the result back to that same `.X` or layer in the copy. It does not create or preserve a separate unnormalised layer in the returned object; only per-sample diagnostics (observed-value median before/after and the applied shift, plus pairwise matrices for `pairwise_median`) are stored in `adata.uns["normalisation"]`. The caller's original object is not mutated (the function operates on a copy), but within the returned container the unnormalised values are not retained alongside the normalised ones. Hence ✗.

- [`normalise` copies, reads the target layer, writes the result back to it](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L176-L234)
- [only summary diagnostics (location before/after, shift) recorded](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L254-L290)
- [the recorded record does not hold the raw values](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L293-L362)

## 4. NRM-STD-TEST: correctness tests against known results, fixed seeds

The normalisation methods are exercised by correctness tests. `normalise_median_center` is checked to centre per-sample medians to zero; `normalise_quantile` is checked for shape and NaN preservation; `normalise_total_sum` is checked to rescale each sample so its linear total equals the median of the per-sample totals and to remove a pure loading shift while preserving within-sample structure; `pairwise_median` is checked to recover known zero-sum offsets exactly (atol 1e-10) and to equal the least-squares solution. Random data is generated with `np.random.default_rng(seed)` using fixed seeds, so G5.5 is satisfied where random.

- [`test_normalise_median_center_preserves_shape`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalisation.py#L13-L17)
- [`test_normalise_quantile_shape_and_nans`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalisation.py#L26-L30)
- [`test_normalise_total_sum_scales_columns_to_median_total`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalisation.py#L33-L38)
- [fixed-seed random data generator](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L34-L40)
- [`test_recovers_noise_free_offsets_exactly_with_zero_sum`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L74-L78)

# Defects noticed

none

# Not run

- No code of the tool was executed (read-only review); tests were read, not run.
- The `v0.4.5` tag is annotated; the commit it points to (`fafd424cfe6f96e45f34524878d6983b5c4d4d82`) was checked out and used for all links. The annotated tag object itself was not inspected beyond `git rev-parse HEAD`.
