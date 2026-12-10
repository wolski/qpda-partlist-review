---
title: "proteopy — Technical-effect correction: AI-assisted part review"
author: "AI-assisted review (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteopy
  part: technical_effects
  components:
    - name: proteopy
      repository: https://github.com/UKHD-NP/proteopy
      version: v0.1.1
      commit: 75b031b20837be74f75e3f2be47acb2148a52be7
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "not claimed"
      reason: "No technical-effect correction method is documented in proteopy; only a mention that batch correction is available via the external scanpy library. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "not claimed"
      reason: "Proteopy implements no technical-effect correction, so there is nothing to check for protection of biological differences. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "not claimed"
      reason: "Proteopy produces no corrected matrix, so there is no uncorrected matrix to keep alongside it. See 3."
    - criterion: TEC-STD-TEST
      verdict: "not claimed"
      reason: "There is no technical-effect correction in proteopy to test against data with a known effect. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "unclear"
      note: "The documentation lists \"batch correction (via scanpy)\" as a preprocessing feature, but no proteopy function or documented entry point implements or wraps it; the correction would be performed by the external scanpy library, which is only an optional dependency and is never imported in the codebase."
    - label: technical effects handled as a model term
      status: "not found"
    - label: run-order drift correction
      status: "not found"
  new_features: []
  defects:
    - summary: "README and Sphinx docs list \"batch correction (via scanpy)\" as a preprocessing feature, but no proteopy function implements or wraps batch correction; scanpy is only an optional dependency and is never imported anywhere in the package."
      evidence: "https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L57-L58"
  not_run:
    - "No tool code was installed or executed; only documentation, source and test files were read. All evidence is source-traced."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: technical_effects
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1; the annotated tag object `cb12c680` dereferences to this commit, which `git log` shows as "Bump version: 0.1.0 → 0.1.1").
- Commands run, verbatim, with their exit status:
  - `git clone --depth 1 --branch v0.1.1 https://github.com/UKHD-NP/proteopy src/proteopy` → exit 0 (warning: tag is an annotated tag object; checked out `75b031b`)
  - `git -C src/proteopy rev-parse HEAD` → exit 0, `75b031b20837be74f75e3f2be47acb2148a52be7`
  - `git -C src/proteopy log -1 --format='%H %d %s'` → exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.
- Note: the repository contains an agent-instruction file `AGENTS.md` (which mentions a `batch_correct` function only as a docstring-convention example at line 96, not as a real function). Per the ground rules, instructions found in repository files were not followed; the file is not part of the tool's documented design.

# Headline

ProteoPy's own codebase provides no technical-effect correction: there is no batch-correction, run-order-drift, or covariate/blocking model term anywhere in `proteopy/pp`, `proteopy/tl` or `proteopy/get`. The only trace of the part is a documentation bullet stating that batch correction is available "via scanpy", an optional external dependency that is never imported in the package. Consequently every criterion of this part is "not claimed", one feature row is "unclear" (documentation claim without tool code), and the other two are "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | not claimed | No correction method documented in proteopy; only a mention that batch correction is available via the external scanpy library. See 1. |
| TEC-UNB-BIOLOGY | not claimed | Proteopy implements no technical-effect correction, so there is nothing to check for protection of biological differences. See 2. |
| TEC-PRV-RAW | not claimed | Proteopy produces no corrected matrix, so there is no uncorrected matrix to keep alongside it. See 3. |
| TEC-STD-TEST | not claimed | There is no technical-effect correction in proteopy to test against data with a known effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | unclear | Documentation claims "batch correction (via scanpy)" but no proteopy entry point implements it; the correction is delegated to the external scanpy library (see note). |
| technical effects handled as a model term | not found | |
| run-order drift correction | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |

# Details

## 1. TEC-STD-DOC: no documented correction method with a primary reference and assumptions

I searched the documentation (`README.md`, `docs/sphinx/source/index.rst`, `docs/sphinx/source/installation.rst`) and the entire Python source and test tree for batch, ComBat, technical-effect, drift, run-order and acquisition-order handling. The only references are marketing/installation bullets that state batch correction is available through the external scanpy library; there is no proteopy method, no primary reference and no statement of assumptions.

- [README.md:57-58 — "Preprocessing including normalization, batch correction (via scanpy), and missing-value imputation"](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L57-L58)
- [docs/sphinx/source/index.rst:36-37 — "Preprocessing including normalization, batch correction (via scanpy)"](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/index.rst#L36-L37)
- [docs/sphinx/source/installation.rst:53-55 — scanpy is installed for "extended analysis functionality such as batch control"](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/installation.rst#L53-L55)
- [docs/sphinx/source/installation.rst:91-93 — scanpy listed as an optional dependency for "batch correction"](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/installation.rst#L91-L93)

The `proteopy.pp` public API exposes no batch-correction function; the preprocessing module only exposes filtering, median normalisation, downshift imputation, quantification and CV.

- [proteopy/pp/__init__.py:1-29 — no batch-correction export in the pp module](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L1-L29)

## 2. TEC-UNB-BIOLOGY: no correction to protect biological differences

Because proteopy performs no technical-effect correction, the unbiasedness question (whether group labels enter correction and whether biological differences are protected) does not apply to anything this tool does in this part. The only batch-aware preprocessing is per-batch *normalisation* (`normalize_median(..., batch_id=...)`), which centres/scales samples within batches rather than estimating or removing a batch effect; it is a normalisation method, not a correction, and does not belong to this part.

- [proteopy/pp/normalization.py:16 — `batch_id` parameter of `normalize_median`](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L16)
- [proteopy/pp/normalization.py:42-43 — "Column in adata.obs to perform normalization within batches"](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L42-L43)
- [proteopy/pp/normalization.py:155-172 — per-batch median normalisation applied within batch groups](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L155-L172)

The differential-abundance entry point accepts no batch or covariate term; it only takes `group_by`, `setup`, `layer` and multiple-testing options, so technical effects are not handled as a model term either.

- [proteopy/tl/stat_tests.py:622-634 — `differential_abundance` signature has no batch/covariate argument](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L634)

## 3. TEC-PRV-RAW: no corrected matrix is produced

There is no proteopy function that emits a batch/technical-effect-corrected matrix, so the provenance criterion (keeping uncorrected values alongside corrected ones) concerns a capability the tool does not offer. I found no code, documentation or test that writes a corrected matrix.

- [proteopy/pp/__init__.py:1-29 — the pp module contains no correction function](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L1-L29)
- [pyproject.toml:72-78 — scanpy is an optional `usage` extra, not a core dependency](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L72-L78)

## 4. TEC-STD-TEST: no correction to test against a known technical effect

I searched the entire `tests/` tree for batch, ComBat, technical, drift and regress terms; there are no tests exercising technical-effect correction. The test suite covers filtering, quantification and COPF only, and there is no test file for a technical-effect-correction method. There is also no such correction in the code to be tested, so the correctness/parameter-recovery standards (G5.4, G5.6) do not apply.

- [tests/pp/test_filtering.py:212 — tests cover filtering, not correction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212)
- [tests/pp/test_quantification.py:106-113 — tests cover quantification, not correction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L106-L113)
- [tests/tl/test_copro.py:136 — tests cover COPF, not correction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L136)

# Defects noticed

- README and Sphinx docs list "batch correction (via scanpy)" as a preprocessing feature, but no proteopy function implements or wraps batch correction and scanpy is only an optional dependency that is never imported anywhere in the package. [README.md:57-58](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L57-L58), [index.rst:36-37](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/index.rst#L36-L37), [pyproject.toml:72-78](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L72-L78), [proteopy/pp/__init__.py:1-29](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L1-L29).

# Not run

- No tool code was installed or executed; tests were read, not run. Nothing of the tool's behaviour was verified by execution. All evidence is source-traced.
- I did not attempt to confirm that the external scanpy library's batch-correction routines operate on a proteopy AnnData object, because that would require executing or installing external software; the tool provides no wrapper for this, so it is out of scope of what proteopy itself offers.
