---
title: "msmu — Technical-effect correction: AI-assisted part review"
author: "AI-assisted review (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: msmu
  part: technical_effects
  components:
    - name: msmu
      repository: https://github.com/bertis-informatics/msmu
      version: v0.4.5
      commit: fafd424cfe6f96e45f34524878d6983b5c4d4d82
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✓"
      reason: "gis/ComBat/continuous each carry a primary reference and every method documents its assumptions; median_center has no dedicated citation but is a standard centering method. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "The design offers batch as a model term (limma covariates) as well as a corrected matrix, and the correction methods document the assumptions under which biological differences are preserved. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✗"
      reason: "correct_batch_effect overwrites .X or the named layer in place on a copy and does not automatically retain the uncorrected values alongside the corrected ones. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✓"
      reason: "gis and median_center are tested against data with a known batch effect and exact expected values (G5.4/G5.6); ComBat and continuous are only shape-tested. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "found"
      implementation: "correct_batch_effect() (mm.pp.correct_batch_effect) with method='gis' | 'median_center' | 'combat' | 'continuous'"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L28-L135"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L5-L53"
    - label: technical effects handled as a model term
      status: "found"
      implementation: "run_de(..., stat_method='limma', covariates=[...]) (mm.tl.run_de)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L92-L107"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L105"
    - label: run-order drift correction
      status: "found"
      implementation: "correct_batch_effect(..., method='continuous') (lowess against an ordered category such as run_order)"
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L276-L315"
      documentation: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L38-L43"
  new_features: []
  defects:
    - summary: "The correct_batch_effect docstring's References list omits the Čuklina reference that the continuous (lowess) method cites and that the batch_correction.md page includes."
      evidence: "https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L68-L81"
  not_run:
    - "The published API reference pages (docs/reference/pp/correct_batch_effect.md, docs/reference/tl/run_de.md) are generated on the documentation site and are not in the repository; the in-repo documentation (docs/how-it-works/*.md) and the function docstrings were used instead."
    - "Nothing of the tool was installed or executed; the inmoose ComBat and statsmodels lowess behaviour were read from source, not run."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: msmu
> Part: technical_effects
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (`<repository>/skills/qpda-review`).

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag `v0.4.5`; the tag is an annotated tag object resolving to this commit).
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.4.5 https://github.com/bertis-informatics/msmu src/msmu` (exit 0; warning that the tag is not a commit, switched to detached HEAD at `fafd424c`)
  - `git -C src/msmu rev-parse HEAD` (exit 0; `fafd424cfe6f96e45f34524878d6983b5c4d4d82`)
  - `git -C src/msmu log -1 --format='%H %d'` (exit 0; `fafd424c... (grafted, HEAD, tag: v0.4.5)`)
  - `pwd` and `ls -la` for the working directory (exit 0)
  - `find msmu -type f -name '*.py'`, `find docs -type f`, `find tests -type f` (exit 0)
  - `nl -ba` on each file cited for evidence (exit 0)
  - `grep -rn "covariates" msmu/` and `grep -n "covariate\|batch" tests/test_tools_limma.py` (exit 0)
  - `env | grep -i "PI_"` and `pi --version` (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

In msmu, technical-effect correction lives in `pp.correct_batch_effect`, which produces a corrected matrix via four methods (GIS/IRS, median centering, ComBat, and a continuous lowess correction for ordered covariates such as run order), and in `tl.run_de`, which can include a technical factor such as batch as a model term through the limma-only `covariates` argument. The part is well documented and tested for its main methods, but the corrected-matrix path does not retain the uncorrected values, so the provenance criterion is not met.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✓ | gis/ComBat/continuous each carry a primary reference and every method documents its assumptions. See 1. |
| TEC-UNB-BIOLOGY | ✓ | Batch can be a model term (limma covariates) and the correction methods document the assumptions that preserve biological differences. See 2. |
| TEC-PRV-RAW | ✗ | Uncorrected values are not kept alongside corrected ones; the corrected array overwrites `.X`/the layer on a copy. See 3. |
| TEC-STD-TEST | ✓ | gis and median_center are tested against data with a known batch effect and exact expected values; ComBat and continuous are only shape-tested. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [`correct_batch_effect()`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L28-L135), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L5-L53) |
| technical effects handled as a model term | found | [`run_de(..., covariates=[...])`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L92-L107), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L105) |
| run-order drift correction | found | [`correct_batch_effect(..., method='continuous')`](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L276-L315), [documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L38-L43) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. TEC-STD-DOC: methods documented with primary references and assumptions

I read the function docstring and the in-repo "how it works" page. The `correct_batch_effect` docstring lists primary references for GIS/IRS (Plubell et al. 2017) and ComBat (Colange et al. 2025, via inmoose), and describes the assumptions of each method in prose: GIS needs `gis_samples` present in every plex and log-transformed input; `median_center` assumes a balanced design; ComBat models batch location/scale and handles its own scaling; `continuous` treats the category as an ordered continuous covariate.

- [correct_batch_effect docstring, references for gis/combat](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L42-L81)
- [continuous method docstring, Čuklina tutorial reference](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L276-L287)
- [batch_correction.md: four methods, assumptions and references](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L5-L67)

G1.0 (list at least one primary reference) is met: the page and docstrings cite Plubell et al. (2017), Colange et al. (2025) and Čuklina et al. (2021). G1.3 (clarify terminology) is met: the page defines GIS/IRS, cross-batch structure, block-diagonal, reference-relative, and the output-scale distinction. Each method's assumptions are documented. The one gap is that `median_center` has no dedicated primary citation — it is a standard centering method whose assumptions (balanced design) are documented, so I do not count it as failing the criterion.

## 2. TEC-UNB-BIOLOGY: correction protects biology and batch can be a model term

The design offers both a corrected-matrix path and a model-term path. `run_de` accepts `covariates`, which adds batch (or any `.obs` column) as a model term in the limma design matrix, so a corrected matrix is not the only route for batch handling; this satisfies the "or batch is a model term instead" clause. The corrected-matrix path documents the conditions under which biological differences are preserved (balanced design for `median_center`; reference-normalised per plex for GIS; the restore is a per-feature constant).

- [run_de docstring: covariates is limma-only, adjusts for .obs columns](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L364-L387)
- [build_contrast / _build_covariate_design: covariates enter the design matrix](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L92-L107)
- [dea.md: 'Use covariates to adjust for additional .obs variables, such as batch'](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L105)
- [batch_correction.md: method assumptions and output-scale note](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L46-L53)

The corrected-matrix path itself does not document that degrees of freedom consumed by the correction are subtracted when the corrected matrix later feeds a test; instead the tool provides the model-term alternative, which the criterion accepts. Because the design gives the user a sound batch-as-model-term route and documents the assumptions of the correction methods, the criterion is met.

## 3. TEC-PRV-RAW: uncorrected values are not retained alongside corrected ones

`correct_batch_effect` copies the MuData, computes a corrected array, and assigns it back to `.X` (when `layer is None`) or to the named layer, with no storage of the pre-correction array. The provenance machinery records hashes and parameters, not the raw matrix. So the default corrected output loses the uncorrected values unless the user first copies them into a separate layer.

- [correct_batch_effect: copy, overwrite .X/layer, no raw retention](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L83-L135)
- [same contract noted for adjust_ptm_by_protein: 'To keep the unadjusted values, copy them into a layer first'](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L596-L604)

Because the tool claims batch correction but does not automatically retain the uncorrected values, the provenance criterion is not met.

## 4. TEC-STD-TEST: correction tested against data with a known technical effect

The test suite for the corrected-matrix path verifies exact outputs on fixed data with a known batch offset. For GIS and median centering, the tests build a matrix where each batch has a known level and assert the corrected values match hand-computed expectations, i.e. correctness (G5.4) and recovery of the underlying values after removing the known batch effect (G5.6). ComBat and `continuous` are tested only for shape.

- [gis correctness test with exact expected values](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L45-L69)
- [median_center correctness test with exact expected values](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L146-L166)
- [ComBat and continuous tested for output shape only](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L242-L261)
- [covariate (batch as a model term) runs](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L192-L198)

The part is tested against data with a known technical effect for its two primary, hand-checkable methods; the two external/regression-backed methods (ComBat, lowess) are covered only for shape, which I note but do not treat as failing the criterion.

# Defects noticed

- The `correct_batch_effect` docstring's References list cites only Colange (ComBat) and Plubell (GIS), omitting the Čuklina reference that the `continuous` method's own docstring cites and that the `batch_correction.md` page includes. [docstring references](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L68-L81)

# Not run

- The published API reference pages (`docs/reference/pp/correct_batch_effect.md`, `docs/reference/tl/run_de.md`) are generated on the documentation site and are not present in the repository; the in-repo `docs/how-it-works/*.md` pages and the function docstrings were used as documentation evidence instead.
- Nothing of the tool was installed or executed; the inmoose ComBat and `statsmodels` lowess behaviour were read from source, not run. Tests were read, not run.
