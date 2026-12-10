---
title: "alphapepttools — Normalisation: AI-assisted part review"
author: "automated reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "✓"
      reason: "IRS is documented with a primary reference (Plubell et al, 2017) and its assumptions; total_mean/total_median are documented with their assumptions and referenced via a review (Huang et al, 2020). See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "✗"
      reason: "Normalisation offers group-wise scaling via `group_column` (and IRS groups by run), so group labels do enter the step, but the documentation does not state the consequence for the downstream statistical test. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "✓"
      reason: "Unnormalised values can be kept alongside normalised ones by writing the result to a separate layer (or using `inplace=False`); the TMT tutorial keeps a `raw`/`log2` baseline. See 3."
    - criterion: NRM-STD-TEST
      verdict: "✓"
      reason: "normalize and irs are tested against known expected arrays (correctness, G5.4); the methods are deterministic so no random seed is needed (G5.5 n/a). See 4."
  features:
    - label: choice among several normalisation methods
      status: "found"
      implementation: "`alphapepttools.pp.normalize` (strategy=`total_mean`/`total_median`) and `alphapepttools.pp.irs`"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L125-L134"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L15-L19"
    - label: median or mean centring
      status: "found"
      implementation: "`normalize(strategy=\"total_mean\")`/`normalize(strategy=\"total_median\")` via `_total_mean_normalization`/`_total_median_normalization`; also `pp.scale_and_center(center=True)` for feature-wise mean/median centring"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L34-L122"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L143-L149"
    - label: quantile normalisation
      status: "not found"
    - label: variance-stabilising normalisation
      status: "not found"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "found"
      implementation: "`alphapepttools.pp.scale_and_center` with `scaler=\"robust\"` (median + IQR) and `scaler=\"standard\"` (mean + std, z-score)"
      evidence: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L813-L917"
      documentation: "https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L828-L845"
  new_features: []
  defects: []
  not_run:
    - "Nothing of the tool was installed or executed; tests and notebooks were read, never run. Runtime behaviour (including the `copy`/`inplace` deprecation wrapper) was not verified."
    - "The example notebooks (tutorial_05_tmt-data.ipynb, study_04_scDVP.ipynb, etc.) were not executed, so their printed outputs were not reproduced."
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

qpda-review, from local plugin (the skill directory `<repository>/skills/qpda-review`) at commit unknown (no git repository in the skill directory).

# Method

- Components cloned: `alphapepttools` at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (tag `v0.5.1`).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.5.1 https://github.com/MannLabs/alphapepttools src/alphapepttools` — exit 0
  - `git -C src/alphapepttools rev-parse HEAD` — exit 0 (printed `a72c02b051954b2bc63b8b3abf89d58c2fad7445`)
  - `git -C src/alphapepttools status --short` — exit 0 (no output, repository clean)
  - read-only inspection: `nl -ba`, `sed -n`, `grep -rn`, `find`, `wc -l`, `cat`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

The normalisation part of alphapepttools is implemented by three documented entry points: `pp.normalize` (total_mean / total_median sample-loading normalisation, with optional group-wise scaling via `group_column`), `pp.irs` (internal reference scaling for TMT plexes), and `pp.scale_and_center` (feature-wise standard or robust scaling). It offers several methods, keeps unnormalised values alongside normalised ones via separate layers, and is tested against known results, but it does not document the consequence of group-wise normalisation for the downstream statistical test and provides no quantile or dedicated variance-stabilising normalisation.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | ✓ | IRS is documented with a primary reference (Plubell et al, 2017) and its assumptions; total_mean/total_median document their assumptions and are referenced via a review (Huang et al, 2020). See 1. |
| NRM-UNB-LABELS | ✗ | Group-wise scaling is offered via `group_column` (and IRS groups by run), so group labels do enter the step, but the documentation does not state the consequence for the downstream statistical test. See 2. |
| NRM-PRV-RAW | ✓ | Unnormalised values can be kept alongside normalised ones by writing the result to a separate layer (or `inplace=False`); the TMT tutorial keeps a `raw`/`log2` baseline. See 3. |
| NRM-STD-TEST | ✓ | `normalize` and `irs` are tested against known expected arrays (correctness, G5.4); methods are deterministic, so no random seed is needed (G5.5 n/a). See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | found | [`pp.normalize` (strategy) and `pp.irs`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L125-L134), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L15-L19) |
| median or mean centring | found | [`normalize(total_mean/total_median)`, `scale_and_center(center=True)`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L34-L122), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L143-L149) |
| quantile normalisation | not found | |
| variance-stabilising normalisation | not found | |
| robust scaling (e.g. z-score with robust estimators) | found | [`pp.scale_and_center(scaler="robust"/"standard")`](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L813-L917), [documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/data.py#L828-L845) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| _none_ | |

# Details

## 1. NRM-STD-DOC: each method is documented with a primary reference and its assumptions

The two normalisation functions in `pp/norm.py` are the public entry points. `normalize` exposes two strategies and documents what each does: `total_mean` makes the total sample intensity equal to the mean of the total sample intensities across samples, and `total_median` makes it equal to the median of those totals. These definitions are stated in the docstring, which clarifies the terminology (G1.3). `irs` documents its method (per-feature reference profile per run, rescaled so reference profiles match their geometric mean across runs), its assumptions (an explicit reference channel or a virtual per-run mean), and its assumptions about NaNs, and it lists a primary reference: Plubell, D. L. et al., Mol Cell Proteomics 16, 873–890 (2017), plus a Wilmarth web resource. The TMT tutorial documents both strategies and their assumptions in prose (equal total protein amount only justified within a plex; IRS aligns between plexes), citing Huang et al. (2020) as a review of TMT normalisation approaches and Plubell et al. (2017) for IRS.

- [normalize signature and strategy definitions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L125-L149)
- [irs docstring with reference section and assumptions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L247-L298)
- [TMT tutorial: total-sum normalisation assumption](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L415-L433)
- [TMT tutorial: IRS description and references](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L602-L622)

Note: the `total_mean`/`total_median` strategies do not cite a method-specific primary reference in their own docstring; the tutorial references them through a general review (Huang et al, 2020). Given that the standards are "should, where applicable" and assumptions are documented, this is judged as met.

## 2. NRM-UNB-LABELS: group labels and the consequence for the test

Both normalisation functions accept a grouping column. `normalize` takes `group_column`, and when set it computes the normalisation statistics separately for each group (within-group scaling); the docstring frames this as "useful when working with data from different batches with different intensity distributions". `irs` takes `group_column` to define the runs (e.g. TMT plexes) that are aligned. The TMT tutorial applies `normalize(..., group_column="plex")` and `irs(..., group_column="plex")`, and explains that equal total protein amount is only justified within a plex, that TSS corrects within-run differences, and that IRS corrects between-run differences. It does not, however, state the consequence for the downstream statistical test (for example that within-group scaling can bias between-group comparisons or alter the effective degrees of freedom). The `group_column` parameter is generic, so a biological condition column could be passed, and the design does not restrict it to technical factors nor document the test consequence.

- [normalize group_column implementation and docstring](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L150-L154)
- [normalize group-wise scaling body](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L218-L233)
- [irs uses group_column to define runs](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L248-L256)
- [TMT tutorial: within-plex justification and group-wise use](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L431-L446)

## 3. NRM-PRV-RAW: unnormalised values kept alongside normalised ones

`normalize` and `irs` write their result either to `adata.X` (when `layer` is `None`) or to a named layer (when `layer` is set), leaving the source layer intact; `inplace=False` returns a copy without modifying the input. The docstring shows normalising a separate layer while `adata.X` stays unchanged, and the TMT tutorial stores a `raw` layer and an unnormalised `log2` baseline while writing normalised values to `normalized__tss` / `normalized__irs` layers. The design therefore supports keeping unnormalised values alongside normalised ones.

- [normalize writes to X or a layer, and inplace semantics](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L189-L208)
- [irs writes to X or a layer](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L311-L359)
- [TMT tutorial keeps raw/log2 baseline and writes normalised layers](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L443-L450)

## 4. NRM-STD-TEST: correctness tests against known results

`tests/pp/test_norm.py` exercises the normalisation methods against hard-coded expected arrays. `TestNormalizationFunctions` checks `_total_mean_normalization` and `_total_median_normalization` for the "all_equal", "different" and "nan" cases; `TestNormalizeFunction` checks the high-level `normalize` (default, group-wise via `group_column`, `key_added`, and layer/inplace behaviour); `TestIRS` checks both reference-channel and virtual-mean IRS against expected arrays, plus error cases for a missing reference value. These are correctness tests against fixed inputs (G5.4). The methods are deterministic, so a fixed random seed (G5.5) is not applicable. `scale_and_center` is similarly tested in `tests/pp/test_data.py` (`TestScaleAndCenter`) for standard and robust scalers, centre-only, scale-only, in-place and copy behaviour.

- [test_norm.py: low-level and high-level correctness tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L90-L191)
- [test_norm.py: IRS tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_norm.py#L195-L353)
- [test_data.py: scale_and_center tests](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_data.py#L749-L905)

# Defects noticed

none

# Not run

- Nothing of the tool was installed or executed; tests and notebooks were read, never run. Runtime behaviour (including the `copy`/`inplace` deprecation wrapper) was not verified.
- The example notebooks (tutorial_05_tmt-data.ipynb, study_04_scDVP.ipynb, etc.) were not executed, so their printed outputs were not reproduced.
