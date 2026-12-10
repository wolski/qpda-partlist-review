---
title: "alphapepttools — Technical-effect correction: adversary review"
author: "wolski (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "ComBat cites its primary method paper, while the documented batch covariate path gives encoding and input assumptions without a primary reference. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "ComBat forwards designated biological covariates, and the documented inference workflow puts the confounder in the model fitted to uncorrected data. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "disputed"
      reason: "The cited tutorial copies `normalized__tss`, and preserving the source in the same object requires preparing a separate layer before correction. See 3."
    - criterion: TEC-STD-TEST
      outcome: "disputed"
      reason: "The model-term test injects a known batch offset and asserts recovery of the true group effect within a fixed tolerance. See 4."
  feature_checks:
    - label: technical effects handled as a corrected matrix
      outcome: "confirmed"
      reason: "The documented ComBat wrapper returns corrected intensities to the selected matrix slot. See 5."
    - label: technical effects handled as a model term
      outcome: "confirmed"
      reason: "The documented `batch` covariate becomes indicator columns in the design matrix passed to the inference fit. See 6."
    - label: batch-effect assessment via principal component regression
      outcome: "confirmed"
      reason: "The public PCR metric scores covariate association with PCA structure, a diagnostic distinct from the three existing correction rows. See 7."
  not_run:
    - "Runtime behavior and test results were not checked. The tool, dependencies, notebooks, examples, and tests were neither installed nor executed for this review."
    - "The exact Codex harness version was unavailable in the session metadata."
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

- Components cloned: alphapepttools at `a72c02b051954b2bc63b8b3abf89d58c2fad7445` (tag `v0.5.1`).
- Session read: the reviewer opened the review skill, part list, report template and general standards. Repository reads covered `README.md`, `CHANGELOG.md`, `pyproject.toml`, `docs/api.md`, `docs/index.md`, `docs/tutorials.md`, `docs/references.bib`, the ComBat wrapper, the copy decorator, normalization code, eBayes, PCR, the `pp` and `tl` package initializers, `test_batch_correction.py`, and excerpts or search matches in `test_diff_exp.py`, `test_norm.py`, the CSF and skin studies and the TMT and basic workflow tutorials. The reviewer used `git clone`, `git rev-parse`, `git log`, `git remote`, `git config`, `git status`, `ls`, `find`, `head`, `cat`, `nl`, `sed`, `grep`, `wc`, `date`, `env`, `which`, `awk`, `sort` and `uniq`. Python, Node and Ruby calls checked interpreter or parser availability or validated the report YAML. The log shows reads of every cited file and the cited verdict ranges. It shows no installation or execution of alphapepttools and no unsupported claim that a test ran.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts were confirmed and two were disputed. All three feature claims were confirmed. The original session shows no installation or execution of alphapepttools.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | ComBat cites its primary method paper, while the documented batch covariate path gives encoding and input assumptions without a primary reference. See 1. |
| TEC-UNB-BIOLOGY | ✓ | confirmed | ComBat forwards designated biological covariates, and the documented inference workflow puts the confounder in the model fitted to uncorrected data. See 2. |
| TEC-PRV-RAW | ✓ | disputed | The cited tutorial copies `normalized__tss`, and preserving the source in the same object requires preparing a separate layer before correction. See 3. |
| TEC-STD-TEST | ✗ | disputed | The model-term test injects a known batch offset and asserts recovery of the true group effect within a fixed tolerance. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | The documented ComBat wrapper returns corrected intensities to the selected matrix slot. See 5. |
| technical effects handled as a model term | confirmed | The documented `batch` covariate becomes indicator columns in the design matrix passed to the inference fit. See 6. |
| batch-effect assessment via principal component regression | confirmed | The public PCR metric scores covariate association with PCA structure, a diagnostic distinct from the three existing correction rows. See 7. |

# Details

## 1. TEC-STD-DOC: Primary references and assumptions

TEC-STD-DOC applies to each method. ComBat describes the complete-data requirement, identifies the covariates to retain and cites Johnson et al. The singleton-batch restriction is enforced in the wrapper. The eBayes path documents the categorical batch term, k−1 encoding and missing-label checks. I searched the public API, reference bibliography, source and study notebooks for a primary citation for that adjustment. The model documentation names limma and InMoose and shows the batch argument, with no primary citation for the model-term method.

- [ComBat documentation and references](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L130-L189)
- [ComBat input checks](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L193-L219)
- [Covariate encoding and validation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L116)
- [Public batch adjustment example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L673-L730)

## 2. TEC-UNB-BIOLOGY: Biological covariates and inference

ComBat documents which variation to retain and passes the names through to Scanpy. The CSF notebook explains how PCR monitors over-correction and compares original and corrected PCA results. The score measures association, so it supports a diagnostic check. The same notebook fits `diff_exp_ebayes` to `adata_25pc` with sex as a covariate. The two ComBat examples use separately named copies. This satisfies the model-term alternative for the documented inference workflow.

- [ComBat covariate documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L143-L147)
- [ComBat covariate forwarding](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L202-L221)
- [PCR interpretation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1529-L1539)
- [PCR comparisons](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1874-L1913)
- [Model-term inference on uncorrected data](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/studies/study_01_biomarker_csf.ipynb#L1989-L1994)

## 3. TEC-PRV-RAW: Preservation and the tutorial citation

The cited tutorial copies `normalized__tss` into `log2_combat`, then log-transforms and corrects that copy. It creates `log2_normalized__tss` separately, so both uncorrected layers are available in that workflow. The report attributes the copy to the wrong layer in its cited range. The wrapper overwrites the selected slot and defaults to overwriting `adata.X` in place. With `inplace=False`, the caller retains the original object and the returned object has the selected slot replaced. The tutorial demonstrates opt-in preservation, while the report’s ✓ describes preservation as a property of the method.

- [Layer selection and default behavior](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L148-L159)
- [Copy and matrix assignment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L191-L228)
- [Tutorial creates the uncorrected layers](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L444-L450)
- [Tutorial copies and corrects the target layer](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_05_tmt-data.ipynb#L800-L805)

## 4. TEC-STD-TEST: Known-effect recovery test

The ComBat wrapper tests use `scanpy.pp.combat` to derive the expected matrix, which supports the report’s narrower observation about ComBat. The criterion covers technical-effect correction as a model term as well. `test_diff_exp_ebayes_covariate_corrects_confounded_batch` generates ten features with a true group effect of 1.0 and known feature-specific batch offsets. It fits with and without the batch term and asserts that every adjusted fold change is within 0.5 of the true effect and improves on the unadjusted fit. The session’s direct read of `test_diff_exp.py` stopped at line 930 and missed this test. The check here concerns what the test asserts in source.

- [Scanpy comparison](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_batch_correction.py#L64-L138)
- [Synthetic batch effect and recovery assertions](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1285-L1351)
- [Documented model-term path](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L718-L730)

## 5. technical effects handled as a corrected matrix: ComBat output

The implementation calls Scanpy ComBat on a proxy whose matrix comes from the selected input slot, then writes the resulting matrix to that slot on the target AnnData. The documented singleton-batch helper is defined separately. The wrapper invokes the missing-label helper where needed.

- [Singleton-batch helper](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L64-L118)
- [ComBat documentation and implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L122-L228)

## 6. technical effects handled as a model term: Batch covariate in the inference fit

The evidence range builds the design matrix with k−1 covariate indicators. The public docstring uses `categorical_covariate_column="batch"`, and the public entry point passes that argument to the builder and uses the resulting design in `_nan_lmfit`.

- [Design matrix construction](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L63-L116)
- [Batch covariate example](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L718-L730)
- [Public entry point fits the design](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L768-L779)

## 7. batch-effect assessment via principal component regression: PCR as a batch diagnostic

The docstring shows PCR for a batch column, including use with PCA on a corrected layer. The implementation encodes the covariate and delegates to the weighted regression score. The label describes assessment. The function returns a score and leaves correction to other methods, so the corrected-matrix, model-term and run-order correction rows do not cover it.

- [Weighted regression score](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/principal_component_regression.py#L37-L70)
- [PCR documentation and implementation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/metrics/principal_component_regression.py#L73-L167)

# Not run

- Runtime behavior and test results were not checked. The tool, dependencies, notebooks, examples, and tests were neither installed nor executed for this review.
- The exact Codex harness version was unavailable in the session metadata.
