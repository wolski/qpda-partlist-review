---
title: "msmu — Technical-effect correction: adversary review"
author: "qpda adversary pipeline, unattended (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: technical_effects
  reviewed_report:
    harness: Codex
    model: GPT-6
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "Median centering has no primary reference and the ComBat and limma covariate guidance omits design/confounding assumptions. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "The corrected-matrix path has no condition protection and carries no correction degrees of freedom into the test; only the limma model-term path protects the contrast. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "Correction replaces the selected matrix in a copy and never retains uncorrected values automatically; retention needs the explicit save_layer workflow. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "Only GIS/IRS and median centering assert expected corrected values; ComBat, continuous and the limma covariate path have shape/size-only assertions. See 4."
  feature_checks:
    - label: technical effects handled as a corrected matrix
      outcome: "confirmed"
      reason: "correct_batch_effect implements and returns a corrected matrix for all four methods; documented in the batch guide. See 5."
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "run_de accepts covariates, joins them into the limma design, and dea.md documents the batch covariate. See 6."
    - label: run-order drift correction
      outcome: "confirmed"
      reason: "The continuous method fits lowess against an ordered covariate; the guide shows category=\"run_order\". See 7."
  not_run:
    - "Runtime behavior, numerical outputs and test results were not executed; per the skill rules the tool was never installed or run, only its source read."
    - "InMoose internals (pycombat_norm, lmFit, squeezeVar) were outside the pinned component and were not inspected."
    - "The generated API reference pages (docs/reference/**) are not checked into the repository; documentation was checked in the how-it-works sources and function docstrings only."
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

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag v0.4.5)
- Session read: the session is Codex JSONL. It shows the reviewer read the qpda-review skill and template, cloned the repository at v0.4.5, verified HEAD, then read (via `nl`/`rg`/`sed`) the full text of `msmu/_preprocessing/_batch_correction.py`, `docs/how-it-works/batch_correction.md`, `tests/test_preprocessing_correct_batch.py`, `docs/how-it-works/data.md`, `tests/test_tools_limma.py`, `msmu/_statistics/_limma.py`, `docs/how-it-works/dea.md`, targeted ranges of `tests/conftest.py`, `msmu/_data.py`, `msmu/_tools/_dea.py`, both `__init__.py` files, and searched the tutorials for batch/correction terms. The command list in the report's Method matches the session's exec calls. Nothing of the tool was installed or executed; tests were read, not run. Every evidence link cited by the report falls in a file the session opened. No instructions addressed to reviewers or AI agents were found in the repository text.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed and all three found features are confirmed; there are no false feature claims and no disputed verdicts. The report's single defect (the data guide's sparse-preservation claim versus ComBat's dense output) is real at the pinned commit. The prompt check passed, and the session shows a read-only, source-only review with no execution of the tool.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | Median centering has no primary reference, and the ComBat and limma batch guidance omits design/confounding assumptions. See 1. |
| TEC-UNB-BIOLOGY | ✗ | confirmed | The corrected-matrix path lacks condition protection and correction degrees-of-freedom accounting; only the limma model-term path protects the contrast. See 2. |
| TEC-PRV-RAW | ✗ | confirmed | Correction replaces the selected matrix in the returned copy; no automatic retention of uncorrected values. See 3. |
| TEC-STD-TEST | ✗ | confirmed | Only GIS/IRS and median centering assert expected corrected values; ComBat, continuous and the limma covariate test are smoke-level. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | `correct_batch_effect` dispatches four methods and returns the corrected matrix; the batch guide documents it. See 5. |
| technical effects handled as a model term | confirmed | `run_de(covariates=[...])` joins the covariate design into the limma design; dea.md documents batch as a covariate. See 6. |
| run-order drift correction | confirmed | The `continuous` method fits lowess against an ordered covariate; the guide shows `category="run_order"`. See 7. |

# Details

## 1. TEC-STD-DOC: Method references and assumptions

I re-read the batch guide and the DE guide at the pinned commit. The References section of `batch_correction.md` (L55-67) cites Plubell et al. 2017 (GIS/IRS), Colange et al. 2025 (InMoose/ComBat) and Čuklina et al. 2021 (LOWESS); median centering appears at L9 and L50 with a description and the balance assumption but no primary reference, and no reference anywhere in the module docstring either. The ComBat entry (L51) is one line ("models batch location/scale and handles its own scaling") with no statement of the design needed to distinguish batch from biology. In `dea.md`, the covariates section (L74-78) shows `covariates=["batch"]` but never states the additive batch assumption or the confounding/estimability requirement when batch and condition overlap. Standard G1.0 requires a primary reference per method, so the ✗ is supported. All cited files were opened by the session (full `nl` reads).

- [Batch guide methods list](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L5-L14)
- [Batch guide references](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L55-L67)
- [DE covariates section](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L105)

## 2. TEC-UNB-BIOLOGY: Protection of biological contrasts

The `correct_batch_effect` signature (L28-38) takes only a technical `category` column and optional `gis_samples`; there is no biological design argument. GIS reference estimation (L161-207), median centering (L222-241), ComBat (L243-274) and the lowess fit (L276-315) are all fits against batch/order indices that are blind to condition. The return path (L121-135) writes the corrected matrix back and returns the MuData; nothing carries correction degrees of freedom onward, and the DE step re-fits with its own residual degrees of freedom (`_fit_contrast`, L213-250: `df_residual`, `df_total`). The limma model-term path does protect the contrast: the covariate design is concatenated with the cell design (L171-175) and inference uses the fitted model's residual df. I also searched for any degrees-of-freedom accounting helper (e.g., an `n_effect`-style export) and found none in the pinned tree. The criterion's "or batch is a model term instead" alternative is exactly the path the reviewer credits, which does not repair the corrected-matrix workflow the criterion judges. The ✗ is supported.

- [Correction API signature](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L28-L38)
- [Return path](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L121-L135)
- [Joint limma design](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L163-L187)
- [Fit and residual degrees of freedom](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L219-L248)

## 3. TEC-PRV-RAW: Retention of uncorrected values

The function copies the input (L83), computes `corrected_arr`, and assigns it to `adata.X` or `adata.layers[layer]` (L127-130) of the copy; no layer or attribute retains the uncorrected values. I searched the module and the package for any automatic raw/original retention and found none. The documented workflow for side-by-side retention is the explicit `mm.dt.save_layer()` snapshot (`data.md` L43-53, implemented in `_data.py` L17-44), which the user must invoke before correcting. So by default uncorrected values are not kept alongside corrected ones, and the ✗ is supported. The cited snapshot implementation range matches `save_layer`.

- [Input copy](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L83-L95)
- [Writes to the selected matrix](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L121-L135)
- [Optional snapshot workflow](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L39-L53)
- [save_layer implementation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_data.py#L18-L44)

## 4. TEC-STD-TEST: Tests against known effects

I re-read the cited tests. The `simple_mdata_protein` fixture (conftest L145-155) has a six-unit shift between corresponding samples across the two batches, and `test_correct_batch_effect_gis_protein` (test L72-95) asserts the full corrected protein matrix with `np.allclose`, plus an untouched-PSM check. The median-centering tests assert exact expected matrices (`test_correct_batch_effect_median_center_shared_restores_orphan`, L195-218, and the fixture-based test at L148-168). By contrast, `test_correct_batch_effect_combat` and `test_correct_batch_effect_continuous` (L242-261) assert only `X.shape == (6, 2)`, and the continuous test indeed passes `category="batch"` rather than the fixture's `run_order` column (L253-261; the fixture does define `run_order` at conftest L139/L153). A separate test pins ComBat densification (L347-353). The limma covariate test `test_covariate_adjustment_runs` (test_tools_limma L192-198) asserts feature count and that some `log2fc` values are finite. I searched the whole tests tree for combat/continuous/lowess/covariate coverage and found no additional recovery assertions. Against G5.4/G5.6 the ✗ is supported.

- [GIS/IRS fixture](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/conftest.py#L145-L155)
- [GIS/IRS expected matrix](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L72-L95)
- [Median-centering expected output](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L195-L218)
- [ComBat and continuous smoke tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L242-L261)
- [Limma covariate smoke test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_tools_limma.py#L192-L198)

## 5. Feature: technical effects handled as a corrected matrix

`correct_batch_effect` (L28-135) dispatches `gis`, `median_center`, `combat` and `continuous`, computes a corrected array, and writes it back to `.X` or the named layer, returning the corrected MuData — an intensity matrix with estimated technical effects removed, matching the part-list scope. The cited evidence range L83-L135 shows exactly this. The documentation link (batch guide L5-27) describes the function and all four methods with an example. Confirmed.

- [Method dispatch and return](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L83-L135)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L5-L27)

## 6. Feature: technical effects handled as a model term

`run_de` accepts `covariates` (`_tools/_dea.py` L354, L427, L486-488: limma only), `_build_covariate_design` builds columns for them (`_limma.py` L92-97), and `build_contrast` concatenates the covariate design with the cell design (L171-175). The cited evidence range L163-L187 shows the joint design. `dea.md` L74-L105 documents `covariates=["batch"]` with an example, matching the part-list scope (technical factor as a covariate in the inference model). Confirmed.

- [Joint design with covariates](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L163-L187)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L105)

## 7. Feature: run-order drift correction

`BatchCorrector.continuous` (L276-L315) treats `category` as an ordered continuous covariate (docstring: acquisition/run order), fits per-feature lowess against the sorted-unique batch index with `statsmodels.nonparametric.lowess` (frac 0.8), subtracts the fitted trend, and restores the per-feature median scale. This matches the part-list scope (acquisition order used to estimate and correct systematic drift). The cited evidence range L276-L320 covers the method and `_make_batch_matrix`; the documentation link (batch guide L37-L52) shows `category="run_order"` and the ordered-covariate description. Confirmed.

- [Continuous lowess correction](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L276-L320)
- [Documentation](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L37-L52)

## 8. Report defect: sparse-preservation claim vs ComBat densification

Checked for completeness: `data.md` L155-161 states "Normalization, scaling, and batch correction also return sparse output for sparse input", but `_batch_correction.py` excludes `combat` from `_NAN_PRESERVING_METHODS` (L15-18, L121-125) so ComBat stays dense, and `test_correct_batch_effect_combat_densifies_sparse_input` (L347-353) pins that dense output. The report's defect is real; it belongs in the defect list, not the verdicts, as the report places it.

- [Data guide claim](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/data.md#L155-L161)
- [Densification test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L347-L353)

# Not run

- Runtime behavior, numerical outputs, examples and test results were not executed; the skill forbids installing or running the tool, so only source was read.
- InMoose internals (`pycombat_norm`, `lmFit`, `contrasts_fit`, `squeezeVar`) were outside the pinned component and were not inspected; the report likewise traces only the arguments msmu passes and the outputs it consumes.
- The generated API reference pages under `docs/reference/` are produced by `gen_ref_pages.py` at build time and are not in the repository; documentation claims were checked against the how-it-works sources and function docstrings only.
- Whether the rendered prompt template exactly matched is taken from `input/prompt_check.txt` ("passed"); the template itself was not re-rendered.