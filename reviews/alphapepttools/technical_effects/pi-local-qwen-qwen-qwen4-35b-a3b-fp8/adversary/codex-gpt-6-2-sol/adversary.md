---
title: "alphapepttools — Technical-effect correction: adversary review"
author: "Codex acting for the QPDA reviewers (AI-assisted, Codex version unavailable / model ID unavailable)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: alphapepttools
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex (version unavailable)
  model: unavailable
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "The model-term route is documented, but its documentation supplies no primary methods reference. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "ComBat forwards biological covariates, and the documented batch-as-model-term route accounts for batch in the fit. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "disputed"
      reason: "A named layer is both the input and the output and is overwritten in place by default. The copy option does preserve the original object. See 3."
    - criterion: TEC-STD-TEST
      outcome: "disputed"
      reason: "The ComBat wrapper test checks parity with the same Scanpy routine, and only the model-term route is tested against a planted batch effect. See 4."
  feature_checks:
    - label: "technical effects handled as a corrected matrix"
      outcome: "confirmed"
      reason: "The public ComBat wrapper computes and writes a corrected intensity matrix. See 5."
    - label: "technical effects handled as a model term"
      outcome: "confirmed"
      reason: "The public eBayes fit includes indicator columns for the documented batch covariate. See 6."
  not_run:
    - "The repository code, tests, examples, and build were not executed under the skill’s read-only rules. Test assertions were inspected statically."
    - "The exact Codex harness version and underlying model ID were not exposed in this session."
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

- Components cloned: alphapepttools at a72c02b051954b2bc63b8b3abf89d58c2fad7445 (v0.5.1).
- Session read: the reviewer used `read` for the review skill, part list, template, general standards, ComBat implementation and tests, and the public eBayes entry point. The transcript shows `git clone` and `git rev-parse`, directory listings, `rg` and `grep` searches of the source, documentation, bibliography and tests, and numbered reads of the ComBat and eBayes code, preprocessing exports, API index, tutorial notebook, and both test files. Search excerpts also covered the t-test, differential-expression exports and IRS normalization. The reviewer checked the harness version, date and skill repository metadata, wrote and edited the report, and validated its YAML with Ruby after failed Python and Ruby attempts. The report’s command list abbreviates several calls. Its stated drift-search exit status of 1 is not established by the recorded pipeline ending in `head`, though the search returned no output. The session shows no installation or execution of alphapepttools.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts are confirmed and two are disputed. Both found features are confirmed, with zero false feature claims.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | The model-term route is documented, but its documentation supplies no primary methods reference. |
| TEC-UNB-BIOLOGY | ✓ | confirmed | ComBat forwards biological covariates, and the documented batch-as-model-term route accounts for batch in the fit. |
| TEC-PRV-RAW | ✓ | disputed | A named layer is both the input and the output and is overwritten in place by default. The copy option does preserve the original object. |
| TEC-STD-TEST | ✓ | disputed | The ComBat wrapper test checks parity with the same Scanpy routine, and only the model-term route is tested against a planted batch effect. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | confirmed | The public ComBat wrapper computes and writes a corrected intensity matrix. |
| technical effects handled as a model term | confirmed | The public eBayes fit includes indicator columns for the documented batch covariate. |

# Details

## 1. TEC-STD-DOC: Primary methods reference

The reviewer opened the ComBat docstring, API listing, tutorial discussion, eBayes docstring and moderation call. ComBat supplies Johnson’s primary paper, cites Scanpy, and states the missing-data precondition. The public eBayes docstring names limma and demonstrates batch adjustment. The internal design-matrix helper explains indicator encoding and enforces the covariate NaN restriction. Neither the public documentation nor the bibliography supplies a primary reference for that model. The study notebooks demonstrate eBayes and cite application studies or related tools. Those citations leave the method reference missing under G1.0, even with the usage details relevant to G1.3.

- [ComBat method documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L130-L190)
- [eBayes public documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L647-L762)
- [eBayes moderation call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L446-L454)
- [Documentation bibliography](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/references.bib#L1-L71)

## 2. TEC-UNB-BIOLOGY: Biological covariates and model adjustment

The reviewer opened the cited covariate documentation, forwarding call, encoding code and tutorial text. ComBat forwards the listed biological covariates to Scanpy. The documented eBayes alternative adds batch indicator columns to the fitted design and computes residual degrees of freedom from the rank of that design for each feature. The tutorial uses the corrected matrix for PCA. The criterion’s model-term alternative supports the positive verdict, with the report’s caveat about degrees of freedom if a corrected matrix is used for inference.

- [ComBat covariate documentation](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L146-L147)
- [Scanpy call](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L221)
- [Batch as a term in the fitted design](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L771-L779)
- [Residual degrees of freedom](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L194-L198)
- [Tutorial PCA on the corrected matrix](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L1359-L1365)

## 3. TEC-PRV-RAW: The named layer is overwritten

The reviewer opened all four cited ranges. With a named layer, ComBat reads that layer as its source and writes the corrected matrix back to the same layer. The test makes the selected layer numerically different from `X`, so retaining `X` does not retain the uncorrected source values of the layer. The default in-place path also replaces `X` when no layer is selected. The copy option is documented, tested and demonstrated in the tutorial, and it preserves the original input object. The report’s positive verdict relies in part on a separate-output-layer behavior the cited design does not provide.

- [Source matrix selection and copy behavior](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L191-L204)
- [Write-back to the selected matrix](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L221-L228)
- [Test distinguishes the named layer from X](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_batch_correction.py#L101-L119)
- [Tutorial retains the original object through a copy](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L1327-L1328)

## 4. TEC-STD-TEST: Wrapper parity and simulated batch adjustment

The reviewer opened all five cited test ranges. The ComBat expected-result helper calls the same Scanpy routine used by the wrapper. It checks wrapper parity and write-back behavior, but its fixtures and assertions supply no known technical-effect removal target for ComBat. The complex case also imputes missing matrix values and drops singleton batches before invoking the wrapper. The eBayes fixture does plant a batch offset, and the test checks recovery of the biological contrast in its presence. The assertions compare group fold changes with the true group effect. They never compare an estimated batch coefficient with the planted offset. This is a recovery test for the group contrast under G5.6, with one fixed seed. It cannot establish the known-effect test claim for the corrected-matrix route.

- [ComBat fixtures and Scanpy parity test](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/pp/test_batch_correction.py#L12-L119)
- [Wrapper delegates to the same Scanpy routine](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L215-L228)
- [Simulated group and batch effects](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1292-L1323)
- [Assertions on the biological contrast](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/tests/tl/test_diff_exp.py#L1326-L1351)

## 5. technical effects handled as a corrected matrix: Public ComBat wrapper

The API index and preprocessing exports expose the wrapper and the separate singleton-batch helper. The implementation calls Scanpy and writes corrected values to the selected matrix. The internal NaN-label helper is used on the wrapper path. The tutorial describes the correction and shows the public call.

- [Public preprocessing exports](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/__init__.py#L1)
- [Batch-correction API index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L24-L25)
- [ComBat wrapper](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/pp/batch_correction.py#L121-L228)
- [Tutorial ComBat discussion](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/notebooks/tutorials/tutorial_01_basic_workflow.ipynb#L1239-L1243)

## 6. technical effects handled as a model term: Batch in the eBayes fit

The API lists `tl.diff_exp_ebayes`, and the docstring demonstrates passing the batch column as a categorical covariate. The design builder encodes that column with one fewer indicator than levels. The public entry point passes this design to the linear fit.

- [Differential-expression API index](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/docs/api.md#L44)
- [Documented batch adjustment](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L718-L730)
- [Covariate encoding](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L96-L116)
- [Design passed to the fit](https://github.com/MannLabs/alphapepttools/blob/a72c02b051954b2bc63b8b3abf89d58c2fad7445/src/alphapepttools/tl/diff_exp/ebayes.py#L775-L779)

# Not run

- The repository code, tests, examples, and build were not executed under the skill’s read-only rules. Test assertions were inspected statically.
- The exact Codex harness version and underlying model ID were not exposed in this session.
