---
title: "alphapepttools — Technical-effect correction: adversary review"
author: "wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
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
      outcome: "confirmed"
      reason: "The ComBat docstring cites Johnson 2007 and Wolf 2018 with its assumptions, while ebayes.py contains no citation of any kind. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "The covariates argument, PCR assessment and batch-as-model-term alternative all exist as claimed and are used in study_01. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "The layer/inplace mechanism keeps uncorrected values alongside corrected ones, as the TMT tutorial demonstrates (one layer name in the report is misstated). See 3."
    - criterion: TEC-STD-TEST
      outcome: "disputed"
      reason: "The report missed test_diff_exp_ebayes_covariate_corrects_confounded_batch, a parameter-recovery test on data with an injected batch offset in the model-term path. See 4."
  feature_checks:
    - label: technical effects handled as a corrected matrix
      outcome: "confirmed"
      reason: "scanpy_pycombat with helpers exists at the cited lines and performs ComBat batch correction of a layer or X. See 5."
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "diff_exp_ebayes builds a design matrix with categorical_covariate_column and documents and exemplifies batch adjustment. See 6."
    - label: batch-effect assessment via principal component regression
      outcome: "confirmed"
      reason: "metrics.principal_component_regression exists, is documented with references, is used to assess batch correction, and no part-list row covers it. See 7."
  not_run:
    - "The tool was not installed or executed, so no test was run; the missed test at tests/tl/test_diff_exp.py L1326 was only read. It carries @pytest.mark.skipif(not _HAS_INMOOSE), so whether it executes in a default environment was not verified."
    - "Runtime behaviour of the correction and of PCR was not observed; all checks are source-traced at commit a72c02b051954b2bc63b8b3abf89d58c2fad7445."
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

# Method

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (tag v0.5.1, verified with `git rev-parse HEAD`).
- Session read: the session shows the reviewer reading the qpda-review skill files, cloning the repo, and then read-only inspection: full read of `src/alphapepttools/pp/batch_correction.py` and `nl` of L150-400; `nl` of `tl/diff_exp/ebayes.py` in ranges 1-120, 119-400, 400-650, 650-800 and 800-840; `nl` of `tests/pp/test_batch_correction.py` (whole file); `nl` of `metrics/principal_component_regression.py` 1-200; greps over tests, docs and notebooks; `nl`/`sed` of the study_01 notebook cells (L1395-1410, 1464-1478, 1528-1540, 1529-1545, 1705-1715, 1985-2000, 1989-1995) and tutorial_05 (L798-806); reads of api.md, index.md, tutorials.md, README.md, CHANGELOG.md, `_decorator.py`, `pp/norm.py`, `tests/tl/test_diff_exp.py` via `grep ... | head -40` and `nl` L770-930; then a write of report.md and YAML-parse checks of its own report. Nothing of the tool was installed or executed; no files inside `src/alphapepttools` were modified. No instructions addressed to reviewers or AI agents were found in the repository.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

Three of four verdicts are confirmed; the TEC-STD-TEST ✗ is disputed because the reviewer, whose grep of `tests/tl/test_diff_exp.py` was truncated by `head -40` and whose file reading stopped at L930, missed `test_diff_exp_ebayes_covariate_corrects_confounded_batch` (L1326-1351), a parameter-recovery test that injects a known batch offset and verifies recovery of the true group effect through the model-term path. All three found/proposed features are confirmed, and the report's single defect (log messages prefixed `coerce_nans_to_batch:` inside `drop_singleton_batches`) is confirmed at L113 and L116.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | ComBat docstring carries Johnson 2007 plus assumptions; ebayes.py has no citation at all. See 1. |
| TEC-UNB-BIOLOGY | ✓ | confirmed | covariates argument, PCR metric and batch-as-model-term all verified in source and study_01. See 2. |
| TEC-PRV-RAW | ✓ | confirmed | Layer/inplace mechanism and the TMT tutorial pattern verified; the report misnames the retained layer. See 3. |
| TEC-STD-TEST | ✗ | disputed | A parameter-recovery test on an injected batch effect exists in the model-term path and the session shows the reviewer never saw it. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | `scanpy_pycombat` at the cited lines performs ComBat correction with documented helper functions. See 5. |
| technical effects handled as a model term | confirmed | `diff_exp_ebayes` with `categorical_covariate_column` and `_build_design_matrix` verified at the cited lines. See 6. |
| batch-effect assessment via principal component regression | confirmed | `metrics.principal_component_regression` exists, matches the neutral label, and is not covered by any part-list row. See 7. |

# Details

## 1. TEC-STD-DOC: the corrected-matrix method is referenced, the model-term path is not

At the pinned commit, `scanpy_pycombat`'s docstring (L130-189) cites Johnson 2007 for ComBat and Wolf 2018 for the wrapped `scanpy.pp.combat`, states the NaN-free input assumption, the meaning of `covariates`, and detects singleton batches with a warning and a `ValueError` (L193-219). In `tl/diff_exp/ebayes.py`, `grep -n ":cite:\|References\|doi\|http"` returns nothing: `_build_design_matrix` (L63-116) documents the k-1 encoding and validation, and `diff_exp_ebayes` documents `categorical_covariate_column` with a batch example (L673-730), but no published reference is given; the module header only names "eBayes moderation via inmoose's limma" (L1-2), and `docs/references.bib` contains no limma/eBayes/Smyth entry. Since the part offers both mechanisms and the criterion requires each method to carry a primary reference, the ✗ is supported. The reviewer opened every cited file.

- [scanpy_pycombat docstring with references and assumptions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L130-L189)
- [_build_design_matrix without a citation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L116)

## 2. TEC-UNB-BIOLOGY: biology protected via covariates, PCR and the model-term alternative

The `covariates` parameter is documented as "Columns in `adata.obs` indicating biological variation. Variation associated with these columns will be retained" (L146-147) and is forwarded to `scanpy.pp.combat(proxy, key=batch, covariates=covariates, inplace=False)` (L221). `metrics.principal_component_regression` exists and quantifies how much covariate variance is captured in PCA space (L73-167); the study_01 notebook uses it and states that stable or increased PCR for biological factors confirms "the biological signal has been preserved" (L1531-1537). The criterion's alternative clause is met: `diff_exp_ebayes(..., categorical_covariate_column=...)` treats batch as a model term, and study_01 applies it with `categorical_covariate_column="sex"` (L1993). The reviewer opened all cited evidence. The ✓ is confirmed.

- [covariates parameter](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L143-L147)
- [covariates forwarded to scanpy.pp.combat](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L202-L221)
- [study_01: PCR confirms biological signal is preserved](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1531-L1543)
- [study_01: diff_exp_ebayes with categorical_covariate_column="sex"](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1993)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected ones

`scanpy_pycombat` writes the corrected matrix to `adata.layers[layer]` when a layer is given and only overwrites `adata.X` when `layer=None` (L148-153, L223-228); with `inplace=False` it operates on a copy (L191). The TMT tutorial demonstrates the pattern: it copies `adata.layers["normalized__tss"]` into `log2_combat`, log-transforms that copy, and corrects only `log2_combat`, so the uncorrected layer is retained (tutorial_05 L800-805). One inaccuracy in the report's prose: it calls the retained layer `log2_normalized__tss`; the actual name at the pinned commit is `normalized__tss`. The cited evidence lines do show the mechanism, so the ✓ stands, with the layer name corrected here.

- [layer/inplace documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L148-L159)
- [writes to layer or copy](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L191-L228)
- [TMT tutorial keeps the uncorrected layer](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L800-L805)

## 4. TEC-STD-TEST: a parameter-recovery test on a known technical effect exists and was missed

The report's ✗ rests on the claim that "no test constructs data with a known, injected technical effect and verifies that the correction recovers the true (biological) signal". That is true of the corrected-matrix tests alone — `test_scanpy_pycombat` and `test_scanpy_pycombat_nan_batch` indeed only compare the wrapper against `scanpy.pp.combat` via `_expected_combat` (tests/pp/test_batch_correction.py L64-138), with edge-case tests at L41-61. But the part covers technical effects "as a corrected matrix **or as a model term**", and the model-term path has exactly the missing test: `test_diff_exp_ebayes_covariate_corrects_confounded_batch` (tests/tl/test_diff_exp.py L1326-1351) builds a fixture (`confounded_batch_adata`, L1292-1323) with a known, injected feature-specific batch offset plus a known true group effect (`_COVARIATE_TRUE_EFFECT = 1.0`, L1287), then asserts that `diff_exp_ebayes` without the covariate is biased (error > 0.9) while with `categorical_covariate_column="batch"` it recovers the true effect within tolerance (error < 0.5). This is a G5.6-style parameter-recovery test on data with a known technical effect, and the test's own name calls the adjustment "corrects". The session shows why the reviewer missed it: `grep -n -i "covariate\|batch" tests/tl/test_diff_exp.py | head -40` returned output ending near line 900, and the reviewer's `nl` read covered only L770-930; L1292-1351 was never opened. The report's part-level claim is therefore contradicted by the code at the pinned commit, and the ✗ is disputed. (Under a strict reading that limits "correction" to the corrected-matrix path the report's reading would hold, but the part list states no such limitation and the report itself treats the model term as an equivalent alternative in TEC-UNB-BIOLOGY.)

- [confounded-batch fixture with injected batch offset](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1292-L1323)
- [parameter-recovery test for the model-term path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1326-L1351)
- [corrected-matrix tests compare only to scanpy.pp.combat](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_batch_correction.py#L64-L138)

## 5. Feature: technical effects handled as a corrected matrix

`pp.scanpy_pycombat(adata, batch, covariates, layer, inplace)` is defined at L122 and runs to L228, matching the evidence range; it performs ComBat correction via `scanpy.pp.combat`, and the helpers `drop_singleton_batches` (L64-118) and `coerce_nans_to_batch` (L14-61) exist as claimed. The documentation range L130-189 is the docstring with references, assumptions and an example. The implementation does what the label says: it produces a matrix with the batch (technical) effect removed. Not a duplicate — this is the part's own "corrected matrix" row. The reviewer opened the file.

- [scanpy_pycombat definition](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L122-L228)

## 6. Feature: technical effects handled as a model term

`tl.diff_exp_ebayes` accepts `categorical_covariate_column` and builds the design via `_build_design_matrix` (L63-116), adding covariate levels in k-1 encoding (L102-111); the cited evidence range shows exactly this. The documentation range L673-730 documents the parameter and includes an example adjusting for a batch covariate. The implementation accounts for a technical factor as a covariate in the inference model, matching the part-list row's scope. The reviewer opened the file.

- [_build_design_matrix](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L116)
- [diff_exp_ebayes covariate parameter and example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L673-L730)

## 7. New feature: batch-effect assessment via principal component regression

`metrics.principal_component_regression` exists at L73-167 (exported from `alphapepttools.metrics`, `__init__.py` L8/L23) and computes the variance-weighted squared correlation between a covariate and PCA components (L80-148 documentation, with Luecken 2022 and Büttner 2019 references). The study_01 notebook uses it before and after batch correction to assess whether batch dominates and biology is preserved, so it does what the neutral label says. No part-list row covers it: the `technical_effects` rows are correction mechanisms, not assessment metrics, and no other part lists a PCR or batch-assessment row, so it is not a duplicate. The reviewer opened the file.

- [principal_component_regression](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/principal_component_regression.py#L73-L167)

# Not run

- The tool was not installed or executed, so no test was run; the missed test at tests/tl/test_diff_exp.py L1326 was only read. It carries `@pytest.mark.skipif(not _HAS_INMOOSE)`, so whether it executes in a default environment was not verified.
- Runtime behaviour of the correction and of PCR was not observed; all checks are source-traced at commit a72c02b051954b2bc63b8b3abf89d58c2fad7445.