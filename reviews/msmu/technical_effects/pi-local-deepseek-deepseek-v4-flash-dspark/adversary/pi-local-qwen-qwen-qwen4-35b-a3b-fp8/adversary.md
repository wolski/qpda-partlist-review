---
title: "msmu — technical_effects: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: msmu
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "disputed"
      reason: "median_center carries no primary reference anywhere in code or docs, so a literal '✓' on 'each method is documented with a primary reference' is not supported by the evidence; the reviewer's own text admits the gap. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "covariates in run_de put batch into the limma design matrix as documented, and the correction methods' assumptions are documented. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "correct_batch_effect overwrites .X or the named layer on a copy with no retention of the pre-correction array, and the provenance log stores parameters, not data. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "gis and median_center tests assert exact corrected values on data with a known batch offset; the criterion says 'correction', not 'each method', and ComBat/continuous shape-only tests are disclosed. See 4."
  feature_checks:
    - label: technical effects handled as a corrected matrix
      outcome: "confirmed"
      reason: "correct_batch_effect exists with the four named methods and the how-it-works page documents it. See 5."
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "run_de's limma-only covariates argument enters the design matrix and is documented with a batch example. See 6."
    - label: run-order drift correction
      outcome: "confirmed"
      reason: "the continuous method fits lowess against an ordered covariate and the docs show category='run_order'. See 7."
  not_run:
    - "The published API reference pages (docs/reference/*) were not checked because they are not in the repository (docs/gen_ref_pages.py generates them); the report used the same fallback."
    - "Tests were not executed, per the skill's no-execution rule; verdicts on test behaviour rest on reading the assertions."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: msmu
> Part: technical_effects
> Components, each to be cloned at the given version:
> - msmu: https://github.com/bertis-informatics/msmu at v0.4.5
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: msmu at `fafd424cfe6f96e45f34524878d6983b5c4d4d82` (tag `v0.4.5`, an annotated tag resolving to this commit)
- Session read: the session shows the reviewer read the review skill, partlist, templates and standards; cloned the repo; read `README.md`, `_batch_correction.py`, `_batch_correction/__init__.py`, `batch_correction.md`, `_limma.py`, `_de_base.py`, `_dea.py`, `dea.md`, `_normalise.py`, `test_preprocessing_correct_batch.py`, `conftest.py`, `_provenance.py`, `__init__.py`, `test_tools_limma.py`; ran `find`, `grep`, `nl`/`sed` views of those files, `git rev-parse`/`git log`, `pi --version`, `date`; then wrote and YAML-checked `report.md`. Every evidence link in the report was opened in the session. Nothing of the tool was installed or executed; tests were read, not run. No repository files were modified (`git status --porcelain` clean at the end of the session). No instructions addressed to reviewers or agents were found in the repository.
- Prompt check: passed, quoted from input/prompt_check.txt: "passed: the session's first user message equals the rendered prompt"

# Headline

Three of four verdicts are confirmed and one is disputed (TEC-STD-DOC: `median_center` has no primary reference, which the report itself notes, so a literal ✓ on "each method is documented with a primary reference" is not supported by the evidence at the pinned commit). All three found features are confirmed with no false claims. The session was clean: every cited evidence link was opened, and no tool code was installed or executed.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✓ | disputed | `median_center` carries no primary reference in the docstring, `batch_correction.md`, or `_normalisation.py`; the criterion says "each method", and the ✓ rests on the reviewer's own discretionary leniency. See 1. |
| TEC-UNB-BIOLOGY | ✓ | confirmed | `covariates` in `run_de` (limma-only) enters the design matrix, documented with a batch example; method assumptions documented. See 2. |
| TEC-PRV-RAW | ✗ | confirmed | The corrected array overwrites `.X`/the named layer on a copy; no raw retention, and provenance logs parameters, not the matrix. See 3. |
| TEC-STD-TEST | ✓ | confirmed | gis and median_center are tested against data with a known batch offset and exact expected values; the report discloses that ComBat/continuous are only shape-tested. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | `correct_batch_effect()` at `_batch_correction.py` L28–L135 with the four named methods; documented in `batch_correction.md`. See 5. |
| technical effects handled as a model term | confirmed | `run_de(..., covariates=[...])` and `_build_covariate_design` enter the design; `dea.md` L74–L105 documents batch as a covariate. See 6. |
| run-order drift correction | confirmed | `BatchCorrector.continuous()` fits lowess against an ordered covariate; docs show `category="run_order"`. See 7. |

# Details

## 1. TEC-STD-DOC: median_center has no primary reference

I verified the cited ranges: the `correct_batch_effect` docstring (L42–L81) cites Plubell et al. 2017 (GIS) and Colange et al. 2025 (ComBat via inmoose) and describes each method's assumptions; `batch_correction.md` documents all four methods and cites Plubell, Colange and Čuklina (L5–L67); the `continuous` method's docstring (L276–L287) cites the Čuklina tutorial. The one gap is real and the report states it: `median_center` has no dedicated citation anywhere — a repository-wide grep for median-center references finds only the code (`_normalisation.py` `normalise_median_center`, no citation) and the docs' prose. The criterion is "Each method is documented with a primary reference and its assumptions", and one of the four documented methods lacks a primary reference. The reviewer knew this and granted ✓ anyway on the grounds that median centering is a standard method. That is a defensible judgement, but the verdict as recorded is not supported by the literal criterion, so I dispute it; the report's own reason line makes the tension visible.

- [correct_batch_effect docstring, references](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L42-L81)
- [batch_correction.md, methods and references](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L5-L67)

## 2. TEC-UNB-BIOLOGY: batch as a model term, assumptions documented

`run_de`'s docstring (L384: "covariates: limma only — `.obs` columns to adjust for") and `_build_covariate_design`/`build_contrast` in `_limma.py` (L92–L118) show covariates enter the design matrix; `dea.md` L74–L105 documents "Use `covariates` to adjust for additional `.obs` variables, such as batch" with a worked example using `covariates=["batch"]`. The correction methods document the conditions under which biology is preserved (balanced design for `median_center`, GIS reference normalisation per plex, per-feature-constant restore that "does not change differential-expression contrasts"). The report acknowledges the degrees-of-freedom accounting for the corrected-matrix path is undocumented and relies on the model-term alternative, which the criterion explicitly accepts ("or batch is a model term instead"). Confirmed.

- [run_de docstring: covariates](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L364-L387)
- [_build_covariate_design and build_contrast](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L92-L118)
- [dea.md: covariates section](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L105)

## 3. TEC-PRV-RAW: no retention of uncorrected values

At `_batch_correction.py` L83–L135: the function copies the MuData, reads `adata.X` or `adata.layers[layer]`, computes `corrected_arr`, and assigns it back over the same slot (L127–L130) with no storage of the input array anywhere. The provenance decorator (`_provenance.py` `log_provenance`, L526ff) stores parameter values and file inputs in the history, not the data matrix, so it cannot serve as raw retention. The report's cross-reference is accurate: `_normalise.py` L596–L604 states the same overwrite contract for `adjust_ptm_by_protein` and tells the user "To keep the unadjusted values, copy them into a layer first". The ✗ verdict stands on the design, not on a probe. Confirmed.

- [correct_batch_effect body: copy, compute, overwrite](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L83-L135)
- [same overwrite contract in _normalise.py](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_normalise.py#L596-L604)

## 4. TEC-STD-TEST: exact-value tests for gis and median_center

`test_correct_batch_effect_gis` (L45–L69) builds a fixture with two known batch levels and asserts the corrected matrix equals a hand-computed array (reference-relative correction plus the restored per-feature geometric-mean target), i.e. correctness with known injected values; `test_correct_batch_effect_median_center` (L146–L168) does the same for median centering. `test_correct_batch_effect_combat` and `test_correct_batch_effect_continuous` (L242–L261) assert only `out["psm"].X.shape == (6, 2)`, exactly as the report discloses. The criterion reads "Correction is tested against data with a known technical effect" — not "each method" — and the correction methods with hand-checkable expected values are tested this way; the shape-only coverage of ComBat/continuous is noted in the report. Confirmed.

- [gis exact-value test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L45-L69)
- [median_center exact-value test](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L146-L168)
- [ComBat/continuous shape-only tests](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/tests/test_preprocessing_correct_batch.py#L242-L261)

## 5. Feature: technical effects handled as a corrected matrix

`correct_batch_effect` exists at the pinned commit with signature `method: Literal["gis", "median_center", "combat", "continuous"]`, `category`, `layer` (L28–L38) and dispatches to the four methods (L97–L113), returning the MuData with the corrected matrix. `batch_correction.md` L5–L44 documents it with worked examples. This matches the part-list row's scope ("Produces an intensity matrix with estimated technical effects removed") and is not a duplicate of the model-term row, which is a separate mechanism. Confirmed.

- [correct_batch_effect signature and dispatch](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L28-L135)
- [batch_correction.md usage](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L5-L44)

## 6. Feature: technical effects handled as a model term

`run_de` accepts `covariates` (limma-only, L384), which `_build_covariate_design` turns into design columns (numeric passed through, categorical one-hot drop-first) used by `build_contrast` (`_limma.py` L92–L118). `dea.md` L74–L105 documents adjusting for `.obs` variables "such as batch" with an example passing `covariates=["batch"]`. The cited range L92–L107 in the report shows the covariate-design builder. This is the model-term route, distinct from the corrected-matrix row. Confirmed.

- [_build_covariate_design](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_statistics/_limma.py#L92-L107)
- [run_de covariates parameter](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_tools/_dea.py#L384)
- [dea.md covariates example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/dea.md#L74-L105)

## 7. Feature: run-order drift correction

`BatchCorrector.continuous` (L276–L315) treats the category as an ordered continuous covariate, fits `statsmodels.nonparametric.lowess` per feature against the batch index, removes the trend, and restores the per-feature median; its docstring explicitly warns it is not for unordered/nominal labels and cites the Čuklina tutorial. `batch_correction.md` L38–L43 shows the documented use with `category="run_order"`, and L52 describes it as lowess against an ordered covariate. This matches the part-list row's scope ("Uses acquisition order or time to estimate and correct systematic signal drift"). Confirmed.

- [continuous method](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/msmu/_preprocessing/_batch_correction.py#L276-L315)
- [batch_correction.md run_order example](https://github.com/bertis-informatics/msmu/blob/fafd424cfe6f96e45f34524878d6983b5c4d4d82/docs/how-it-works/batch_correction.md#L38-L43)

The report's Defects noticed item is also accurate: the docstring References list (L68–L81) contains only Colange and Plubell, omitting the Čuklina reference cited by the `continuous` method's own docstring (L285–L286) and present on the docs page (L65–L67).

# Not run

- The published API reference pages (`docs/reference/pp/correct_batch_effect.md`, `docs/reference/tl/run_de.md`) were not checked: the repository has no `docs/reference/` directory (generated by `docs/gen_ref_pages.py` on the documentation site); the report used the same in-repo fallback.
- Tests were not executed, per the skill's no-execution rule; the TEC-STD-TEST verdict rests on reading the assertions and fixtures, not on running them.