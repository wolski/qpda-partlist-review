---
title: "alphapepttools — technical_effects: adversary review"
author: "qpda run operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: technical_effects
  reviewed_report:
    harness: "Codex version unavailable"
    model: GPT-6
  harness: "pi 1.8.0"
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "Johnson.2007 and Plubell.2017 are cited for ComBat and IRS, but the eBayes docstring has no References section and no Smyth/limma citation exists anywhere in the repo. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "IRS with the documented virtual reference estimates scaling from all samples per run with no condition term, so condition-mix changes can enter the estimate. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "Both correction methods overwrite the selected layer or adata.X and neither stores the uncorrected values alongside; preservation only via user-side copies in the tutorials. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "The ComBat wrapper tests assert only agreement with a direct scanpy.pp.combat call and copy/inplace behaviour; no test asserts recovery from a specified batch effect. See 4."
  feature_checks:
    - label: technical effects handled as a corrected matrix
      outcome: "confirmed"
      reason: "pp.scanpy_pycombat and pp.irs exist, are listed in docs/api.md, and produce a corrected intensity matrix in the selected layer or X. See 5."
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "tl.diff_exp_ebayes accepts categorical_covariate_column, builds k-1 covariate indicators into the design matrix, and documents batch adjustment. See 6."
  not_run:
    - "Notebook outputs and runtime behaviour were not verified by execution; the read-only rule forbids running the tool or its tests."
    - "Scanpy and inmoose internals were outside the pinned component and were not inspected; wrapper call sites were traced in alphapepttools only."
    - "The report's harness field says 'Codex version unavailable' although the session metadata records cli_version 0.174.0; this metadata discrepancy was noted but is not a verdict or feature check."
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

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (v0.5.1, matches the report's pinned commit)
- Session read: the session shows `cat` of the qpda-review skill, report template and partlist; `git clone` of v0.5.1; `git rev-parse HEAD`; file listings and keyword `rg` searches over the whole repo (batch, drift, covariate, combat, run-order, lowess, Smyth/limma, etc.); `nl -ba` of `pp/batch_correction.py`, `tests/pp/test_batch_correction.py`, `docs/api.md`; `sed`/`rg` reads of `tl/diff_exp/ebayes.py` (L128-225, L630-819, plus whole file via `rg -n '^'`), `pp/norm.py` (`def irs` +170 lines), `tests/pp/test_norm.py` (`TestIRS` +150 lines), `tests/tl/test_diff_exp.py` (L1285-1354, plus whole file); `rg` over `docs/references.bib`, README and the TMT/CSF/skin notebooks; a final `cat report.md` comparison. Every command in the report's Method list appears in the session; nothing was installed or executed; no repo file was modified. All cited evidence files were opened by the reviewer, including the notebook cells cited for tutorial_05 and study_01.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts (all ✗) are confirmed against the pinned commit, and both found features are confirmed; no false feature claims were found. The reviewer read every file it cited and ran nothing but read-only inspection; the only discrepancy noted is that the report's harness field says the Codex version was unavailable although the session metadata records cli_version 0.174.0.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | ComBat and IRS carry primary references, but no primary citation or explicit joint-fit assumptions exist for the eBayes method. See 1. |
| TEC-UNB-BIOLOGY | ✗ | confirmed | The virtual-reference IRS path uses all samples per run with no condition term, so it does not protect condition differences. See 2. |
| TEC-PRV-RAW | ✗ | confirmed | Both default methods overwrite the selected matrix; no design keeps uncorrected values alongside. See 3. |
| TEC-STD-TEST | ✗ | confirmed | The ComBat wrapper tests assert Scanpy agreement only, not recovery from a known batch effect. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | pp.scanpy_pycombat and pp.irs exist and produce corrected intensity matrices; both are in docs/api.md. See 5. |
| technical effects handled as a model term | confirmed | tl.diff_exp_ebayes(categorical_covariate_column=...) exists and is documented for batch adjustment. See 6. |

# Details

## 1. TEC-STD-DOC: references and assumptions

Checked the ComBat docstring and reference list (`Johnson.2007` at L188, `Wolf.2018` at L189), the IRS docstring and reference (`Plubell.2017` at L297), and the full `diff_exp_ebayes` docstring L647-762. The ComBat and IRS citations are present as claimed. The eBayes docstring names "Limma" and shows a `categorical_covariate_column="batch"` example but has no References section; `grep -i smyth` over the whole repository finds only a `SmythLab/limpa` URL in an unrelated notebook, and `docs/references.bib` and `docs/api.md` contain no limma/Smyth entry. The docstring also states no explicit additive/full-rank assumptions for the joint condition+covariate fit. The ✗ verdict is supported.

- [ComBat references](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L186-L189)
- [IRS reference](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L295-L298)
- [eBayes docstring without references](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L762)

## 2. TEC-UNB-BIOLOGY: biological signal and inference

Checked `irs` in norm.py: with `reference_column=None` (the documented virtual reference, L278-279) the per-run reference is `np.nanmean` over all samples in the run (L341-345), with no condition term anywhere in the scaling computation (L321-352). A change in condition composition across runs therefore enters the scaling estimate. The wrapper `scanpy_pycombat` passes caller covariates to `scanpy.pp.combat` (L221) and returns only the corrected matrix without correction degrees of freedom, and the model-term alternative (`diff_exp_ebayes`) exists but does not change the IRS gap. The report also correctly traced the CSF notebook: ComBat on a copy for PCA (L1706-1714) and `diff_exp_ebayes` with covariate `sex` on the uncorrected object (L1988-1993). The ✗ verdict is supported by the design at the pinned commit.

- [IRS virtual reference from all samples](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L326-L352)
- [ComBat covariates and call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L202-L228)
- [CSF covariate-adjusted inference](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1988-L1993)

## 3. TEC-PRV-RAW: retention of uncorrected values

Checked both methods: `scanpy_pycombat` overwrites `adata.X` or `adata.layers[layer]` with the corrected result (L221-228) and its docstring states "The corrected values overwrite this layer" (L148-150); `irs` likewise overwrites the selected location (L350-359) and stores no normalization factors in obs (unlike `normalize`, which does store `norm_factors`). Neither method offers an option to keep uncorrected values alongside; the tutorials preserve inputs only by user-side copies (`adata.layers["log2_combat"] = ...copy()` in tutorial_05 around L800-805; `adata_25pc.copy()` in study_01). The ✗ verdict is supported.

- [ComBat overwrite](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L221-L228)
- [IRS overwrite](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L350-L359)
- [Separate ComBat layer in the tutorial](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L800-L805)

## 4. TEC-STD-TEST: known technical effects in tests

Checked all of `tests/pp/test_batch_correction.py`: the only pycombat test (`test_scanpy_pycombat`, L89-119, plus `test_scanpy_pycombat_nan_batch`, L124-138) builds the expectation by calling `scanpy.pp.combat` directly (`_expected_combat`, L64-74) and asserts equality plus copy/inplace behaviour; no assertion recovers a specified batch offset. This matches G5.4b (test against a previous implementation) but not the criterion's requirement of data with a known technical effect (G5.6). The report's contrasting evidence checks out: the IRS tests use hand-computed scaling factors (test_norm.py L195-337) and the eBayes covariate test simulates feature-specific batch offsets and asserts the adjusted effect is within `_COVARIATE_MAX_ADJUSTED_ERROR` of the true effect (test_diff_exp.py L1285-1351). The ✗ verdict is supported.

- [ComBat tests assert Scanpy agreement only](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_batch_correction.py#L64-L119)
- [eBayes parameter-recovery test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1285-L1351)

## 5. Feature: technical effects handled as a corrected matrix

`pp.scanpy_pycombat` is defined at batch_correction.py L122 and its body at L191-228 matches the cited evidence; `pp.irs` is `irs` at norm.py L248 with body L311-359; both are exported in `pp/__init__.py` and listed in `docs/api.md` (L19, L24). The cited documentation range L130-159 is the docstring describing batch correction of the matrix. Both produce an intensity matrix with estimated technical effects removed, matching the part-list row scope. Confirmed; no duplicate-row issue since these are existing part-list rows.

- [scanpy_pycombat implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L191-L228)
- [irs implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/norm.py#L311-L359)
- [api.md listing](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L19-L24)

## 6. Feature: technical effects handled as a model term

`tl.diff_exp_ebayes` (ebayes.py L638) accepts `categorical_covariate_column` and passes it to `_build_design_matrix`, which appends k-1 covariate indicator columns to the design (L96-116); the fit/moderation steps at L775-804 match the cited evidence, and the docstring example at L718-730 explicitly documents adjusting for `batch`. The implementation does what the label says: a technical factor enters the inference model as a covariate. Confirmed. The report's noticed defect also checks out: L83 describes the design-matrix columns as "features" although they are condition and covariate indicators.

- [Covariate in the design matrix](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L775-L804)
- [Batch-adjustment example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L718-L730)

# Not run

- Notebook outputs and runtime behaviour were not verified by execution; the read-only rule forbids running the tool or its tests.
- Scanpy and inmoose internals were outside the pinned component and were not inspected; wrapper call sites were traced in alphapepttools only.
- The report's harness field says 'Codex version unavailable' although the session metadata records cli_version 0.174.0; this metadata discrepancy was noted but is not a verdict or feature check.