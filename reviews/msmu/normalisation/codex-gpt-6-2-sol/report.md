---
title: "msmu — Normalisation: AI-assisted part review"
author: "Unspecified (AI-assisted, Codex version unspecified / GPT-6)"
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
  harness: "Codex (version unspecified)"
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✗"
      reason: "The guide specifies log2 input and the API explains some method assumptions, but the five sample-alignment methods lack primary references and method-specific assumptions are incomplete. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✗"
      reason: "Sample grouping is opt-in and accepts biological labels, but the documentation omits the implications of fitting separate normalisations for downstream contrasts across those groups. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✗"
      reason: "The input object retains its values, but the returned copy retains them alongside the normalised values only if the caller explicitly saves a separate layer or already has one. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✗"
      reason: "Several methods have value-based checks, including seeded offset recovery for pairwise median, but quantile tests lack an expected normalised distribution. See 4."
  features:
    - label: "choice among several normalisation methods"
      status: "found"
      implementation: "msmu.pp.normalise(method=...), msmu.pp.normalize(method=...)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L84-L116"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L29"
    - label: "median or mean centring"
      status: "found"
      implementation: "msmu.pp.normalise / msmu.pp.normalize (method='median_center' or 'median')"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L105-L113"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L29"
    - label: "quantile normalisation"
      status: "found"
      implementation: "msmu.pp.normalise / msmu.pp.normalize (method='quantile')"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L196-L257"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L29"
    - label: "variance-stabilising normalisation"
      status: "found"
      implementation: "msmu.pp.log2_transform"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L18-L52"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L5-L14"
    - label: "robust scaling (e.g. z-score with robust estimators)"
      status: "not found"
  new_features:
    - label: "constant-sum normalisation"
      implementation: "msmu.pp.normalise / msmu.pp.normalize (method='total_sum')"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L394-L414"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L29"
    - label: "pairwise median normalisation"
      implementation: "msmu.pp.normalise / msmu.pp.normalize (method='pairwise_median')"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L296-L322"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L141-L150"
    - label: "parent-protein adjustment of PTM intensities"
      implementation: "msmu.pp.adjust_ptm_by_protein (method='ratio' or 'ridge')"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L583-L636"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L32-L53"
  defects:
    - summary: "For sparse pairwise-median blocks with one observed sample, the early return leaves out the promised pairwise median and shared-count matrices."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L147-L163"
  not_run:
    - "Runtime behaviour and test outcomes, including notebook and example execution and H5MU round-trips, were not checked because the skill requires source-only review."
    - "The accountable person's name and exact Codex harness version were not supplied."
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

qpda-review, from local plugin at an unspecified commit.

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82`.
- Commands run, verbatim, with their exit status (the initial combined command is shown as issued):
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (0)
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (0)
  - `rg -n -i 'normalisation|normalization' .agents/skills/qpda-review/references/partlist.md` (0)
  - `sed -n '56,85p' .agents/skills/qpda-review/references/partlist.md` (0)
  - `git -C src/msmu rev-parse HEAD` (0)
  - `rg --files src/msmu` (0)
  - `rg -in 'normali[sz]|quantile|cyclic loess|median cent' src/msmu -g '!*.csv' -g '!*.tsv' -g '!*.lock' -g '!*.ipynb'` (0)
  - `nl -ba src/msmu/docs/how-it-works/normalization.md` (0)
  - `rg -n '^def |^class |median|quantile|layer|group_obs|raw' src/msmu/msmu/_preprocessing/_normalise.py` (0)
  - `rg -n '^def |^class |method.*:' src/msmu/msmu/_preprocessing/_normalisation.py` (0)
  - `rg -n 'G1\.0|G1\.3|G5\.4|G5\.5' .agents/skills/qpda-review/references/standards/general.md` (0)
  - `rg -n 'harness|model|author' harness.log` (0)
  - `rg -n 'normalise|scale_data|log2_transform' src/msmu/msmu/_preprocessing/__init__.py` (0)
  - `sed -n '60,71p;110,117p;484,509p' .agents/skills/qpda-review/references/standards/general.md` (0)
  - `nl -ba src/msmu/msmu/_preprocessing/_normalisation.py` (0)
  - `nl -ba src/msmu/msmu/_preprocessing/_normalise.py` (0)
  - `nl -ba src/msmu/tests/test_preprocessing_normalisation.py` (0)
  - `nl -ba src/msmu/tests/test_preprocessing_normalise.py` (0)
  - `rg -n 'def test|assert|seed|parametrize' src/msmu/tests/test_preprocessing_normalise_pairwise_median.py src/msmu/tests/test_preprocessing_normalise_sparse.py src/msmu/tests/test_preprocessing_ptm_adjustment.py` (0)
  - `rg -n 'save_layer|unnormal|group_obs|variance.stabili|robust.scal|Bolstad|Cox|MaxLFQ' src/msmu/docs src/msmu/msmu/_preprocessing -g '*.md' -g '*.py'` (0)
  - `head -n 2 harness.log` (0)
  - `rg -n 'def save_layer|layers\[layer\].*copy' src/msmu/msmu/_data.py` (0)
  - `rg -n -i 'group_obs|quantile|variance.stabili|robust.scal|pairwise_median|unnormali[sz]ed' src/msmu/docs -g '*.ipynb' -o` (0)
  - `rg -n 'normalise\(|normalize\(|normalise_quantile|Bolstad|scale_data\(' src/msmu/tests src/msmu/msmu/_tools -g '*.py'` (0)
  - `nl -ba src/msmu/CHANGELOG.md` (0)
  - `git -C src/msmu status --short` (0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

msmu offers five sample-alignment methods for log2 intensities, optional within-block normalisation, and a log2 variance-stabilising preprocessing step. All four criteria have gaps in the documented design or its test coverage.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✗ | The guide specifies log2 input and the API explains some method assumptions, but the five sample-alignment methods lack primary references and method-specific assumptions are incomplete. See 1. |
| NRM-UNB-LABELS | ✗ | Sample grouping is opt-in and accepts biological labels, but the documentation omits the implications of fitting separate normalisations for downstream contrasts across those groups. See 2. |
| NRM-PRV-RAW | ✗ | The input object retains its values, but the returned copy retains them alongside the normalised values only if the caller explicitly saves a separate layer or already has one. See 3. |
| NRM-STD-TEST | ✗ | Several methods have value-based checks, including seeded offset recovery for pairwise median, but quantile tests lack an expected normalised distribution. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`msmu.pp.normalise(method=...), msmu.pp.normalize(method=...)`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L84-L116), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L29) |
| median or mean centring | found | [`msmu.pp.normalise / msmu.pp.normalize (method='median_center' or 'median')`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L105-L113), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L29) |
| quantile normalisation | found | [`msmu.pp.normalise / msmu.pp.normalize (method='quantile')`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L196-L257), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L29) |
| variance-stabilising normalisation | found | [`msmu.pp.log2_transform`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L18-L52), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L5-L14) |
| robust scaling (e.g. z-score with robust estimators) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| constant-sum normalisation | [`msmu.pp.normalise / msmu.pp.normalize (method='total_sum')`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L394-L414), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L29) |
| pairwise median normalisation | [`msmu.pp.normalise / msmu.pp.normalize (method='pairwise_median')`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L296-L322), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L141-L150) |
| parent-protein adjustment of PTM intensities | [`msmu.pp.adjust_ptm_by_protein (method='ratio' or 'ridge')`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L583-L636), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L32-L53) |

# Details

## 1. NRM-STD-DOC: References and assumptions

The guide specifies log2 input for all five sample-alignment options. The API explains the shared-feature assumption for pairwise median, and the constant-sum implementation documents the linear-scale total used to estimate a loading correction. The public method list gives the median variants and quantile method by name, with no primary references or explanation of the assumptions under which their alignment preserves biological differences. The documentation also records log2 variance stabilisation as the purpose of a preprocessing step. The separate PTM adjustment API describes the slope-one ratio and ridge alternatives and cites a primary reference for differential PTM usage.

The median options subtract the sample median, with `median` then adding the block median. Quantile normalisation interpolates ranked values to construct a common target. The variance-stabilising row records the documented log2 transform. The separate `scale_data` function standardises features across samples using the ordinary mean and standard deviation. The median methods provide location shifts, and the reviewed API offers no dedicated robust scaling method.

- [Normalisation guide and public options](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L5-L29)
- [Pairwise median assumptions and consequences](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L118-L150)
- [Constant-sum calculation and input scale](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L394-L414)
- [Median variants and subtraction of the sample median](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L105-L113), [median-centering kernel](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L260-L267)
- [Per-feature mean and standard-deviation scaling](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L56-L88)
- [PTM adjustment assumptions and primary reference](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L605-L628)

## 2. NRM-UNB-LABELS: Sample labels and downstream contrasts

By default, `normalise` passes no sample labels into estimation. If the caller supplies `group_obs` or its deprecated alias `batch_key`, the function takes the values of the selected observation column and uses them to partition the rows. `group_var` also partitions the features when supplied. Each resulting block is normalised independently, so a biological-condition column can define separate fits for groups that will later be compared.

The API documents the independent fits and warns that median and pairwise median alignment can remove a true global condition change. The warning describes the effect of global alignment. The documentation gives no account of what independent reference distributions or scaling factors imply for a downstream test across the groups used for normalisation.

- [Grouping contract, global-shift warning and deprecated aliases](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L104-L162)
- [Metadata lookup and dispatch to sparse or dense block processing](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L185-L219)
- [Partition construction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L427-L432), [dense per-block estimation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L515-L542)
- [Grouping guidance and examples](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/normalization.md#L17-L29)

## 3. NRM-PRV-RAW: Unnormalised intensities in the output

The function copies the input MuData and writes the normalised matrix over the selected `.X` or named layer in the copy. The caller can keep the input object or explicitly preserve `.X` in a separate layer with `mm.dt.save_layer`. The returned object has no automatic snapshot of the replaced matrix. It records sample and block summaries, including observed feature counts, shifts and before/after locations, and pairwise diagnostics where available. Those summaries do not store the original cell-level intensities.

- [Input copy and matrix selection](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L174-L183), [output assignment and return](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L227-L234)
- [Recorded normalisation fields](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L293-L332)
- [Explicit layer snapshot workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L48-L53), [matrix copy into a layer](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_data.py#L18-L43)

## 4. NRM-STD-TEST: Expected numerical results and fixed seeds

Median centring tests check for zero medians. Constant-sum tests use fixed inputs with known totals and verify removal of a pure loading shift. Pairwise median tests generate input with a fixed default seed, check recovery of the planted offsets and compare with a separately constructed least-squares solution. The log2 test compares with the logarithms of an explicit input matrix.

The quantile tests check shape, missing-value handling and sparse behaviour. They do not assert the expected transformed intensities or the shared target distribution. The median alignment smoke test checks shape, and its sparse parity checks compare paths within msmu.

- [Median centring, quantile and constant-sum assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalisation.py#L13-L56)
- [Log2 expected values and sample-alignment smoke tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise.py#L7-L44)
- [Pairwise median fixture seed](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L34-L36), [offset recovery and least-squares check](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_pairwise_median.py#L74-L96)
- [Sparse quantile assertions](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_sparse.py#L156-L161), [sparse/dense grouped parity](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_normalise_sparse.py#L189-L209)

# Defects noticed

- For sparse pairwise-median blocks with one observed sample, the early return leaves out the promised pairwise median and shared-count matrices. [Promised pairwise diagnostics](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L152-L157), [sparse early return](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalisation.py#L147-L163).

# Not run

- Runtime behaviour and test outcomes, including notebook and example execution and H5MU round-trips, were not checked because the skill requires source-only review.
- The accountable person's name and exact Codex harness version were not supplied.
