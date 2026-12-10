---
title: "proteopy — technical_effects: adversary review"
author: "Wolski (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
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
      reason: "No correction method is documented; the only batch-correction trace is the README/index.rst bullet deferring to external scanpy. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "No technical-effect correction exists in proteopy at v0.1.1, so the unbiasedness criterion has no object. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "No proteopy code emits a corrected matrix; the pp module exports no correction function. See 3."
    - criterion: TEC-STD-TEST
      outcome: "confirmed"
      reason: "No correction code exists and no test in tests/ mentions batch, combat, drift or technical effects. See 4."
  feature_checks: []
  not_run:
    - "The report's feature row 'technical effects handled as a corrected matrix' has status 'unclear' and is therefore not checked per the skill (only 'found' features and new features are checked); the report has no 'found' features and no new features."
    - "Whether scanpy's batch-correction routines work on a proteopy AnnData object was not verified, as that would require installing or executing external software; no proteopy wrapper exists."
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

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (tag v0.1.1; annotated tag object cb12c680 dereferences to this commit, matching the report)
- Session read: the session (pi JSONL, 104 lines) shows the reviewer cloned the repo at v0.1.1, verified HEAD with `git rev-parse` and `git log -1`, then read/searched only: README.md (lines 54-60, 100-104), docs/sphinx/source/index.rst (25-45), installation.rst (45-100), pyproject.toml (55-80), AGENTS.md (85-110), proteopy/pp/__init__.py (full), proteopy/pp/normalization.py (9-20, 42-44, 155-192), proteopy/tl/stat_tests.py (1-120, 622-700), plus repo-wide `grep -rniE` searches for batch/combat/technical/drift/run-order/acquisition, scanpy imports, covariate/block/design terms in the stat-test modules, and batch/combat/drift/regress in tests/ and the tutorial notebooks; it listed the tests/ tree and grepped test function names in test_filtering.py, test_quantification.py and test_copro.py. It ran `python3 -c`/`ruby -ryaml` only to validate its own report YAML and `git status --porcelain` to confirm the clone was unmodified. No tool code was installed or executed. All cited evidence ranges were opened in the session.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

All four verdicts are confirmed; none disputed. The report found no features ("unclear"/"not found" only) and proposes no new features, so there are no feature checks; my independent sweep of the package source, docs, tutorials and tests found no technical-effect correction anywhere, matching the report. The repository contains an agent-instruction file (AGENTS.md) mentioning a `batch_correct` function only as a docstring-convention example; the report flagged it and did not follow it, consistent with the ground rules.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | not claimed | confirmed | No correction method documented; only a bullet deferring batch correction to external scanpy. See 1. |
| TEC-UNB-BIOLOGY | not claimed | confirmed | No correction exists, so there is nothing to protect biological differences in. See 2. |
| TEC-PRV-RAW | not claimed | confirmed | No corrected matrix is produced by any proteopy entry point. See 3. |
| TEC-STD-TEST | not claimed | confirmed | No correction code and no correction-related test exists. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| (none) | — | The report contains no feature with status "found" and no new features; its one "unclear" row is not checked per the skill. |

# Details

## 1. TEC-STD-DOC: no documented correction method

I verified the cited lines at the pinned commit. README.md lines 57-58 and index.rst lines 36-37 list "batch correction (via scanpy)" as a preprocessing feature; installation.rst lines 53-55 and 91-93 list scanpy as an optional dependency "for batch control"/"batch correction". These are marketing/installation mentions of an external library, not a documented proteopy method with a primary reference or assumptions. My own repo-wide sweep for `combat`, `batch_correct`, `remove_batch`, `regress_out`, `harmony`, `bbknn`, `mnn` and drift terms across `*.py`, `*.rst`, `*.md` and `*.ipynb` found no proteopy method; the two tutorial notebooks import scanpy but only call `sc.pp.neighbors` (dimensionality reduction), never a batch-correction routine. The `proteopy.pp` module (`__init__.py` lines 1-29) exports filtering, imputation, median normalization, quantification and CV only. The "not claimed" verdict is supported.

- [README.md:57-58](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L57-L58)
- [docs/sphinx/source/index.rst:36-37](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/index.rst#L36-L37)
- [docs/sphinx/source/installation.rst:53-55](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/installation.rst#L53-L55)
- [docs/sphinx/source/installation.rst:91-93](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/installation.rst#L91-L93)
- [proteopy/pp/__init__.py:1-29](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L1-L29)

## 2. TEC-UNB-BIOLOGY: no correction to protect biology in

Since no technical-effect correction exists (see 1), the criterion has no object and "not claimed" is correct. I independently confirmed the report's treatment of the only batch-aware code: `normalize_median` accepts `batch_id` (normalization.py line 16) and normalizes within batch groups (lines 155-172), which is per-batch normalisation, not effect removal — the report correctly excludes it from this part. I also checked that `differential_abundance` (stat_tests.py lines 622-634) takes no batch/covariate argument, and its `setup` dict only carries group specifications validated by `_validate_setup_two_group`/`_validate_setup_1vrest` (stat_tests.py lines 54-140), so no technical factor can enter the model as a term either.

- [proteopy/pp/normalization.py:16](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L16)
- [proteopy/pp/normalization.py:42-43](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L42-L43)
- [proteopy/pp/normalization.py:155-172](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L155-L172)
- [proteopy/tl/stat_tests.py:622-634](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L634)

## 3. TEC-PRV-RAW: no corrected matrix produced

The `proteopy.pp` public API (lines 1-29) exports no correction function, and my sweep found no code anywhere in the package (including `proteopy/tl`, `proteopy/get`, `proteopy/pl`) that estimates or removes a technical effect or writes a corrected matrix. pyproject.toml lines 72-78 confirm scanpy is only in the optional `usage` extra, and `grep -rn scanpy proteopy/` returns nothing — the package never imports it. With no corrected matrix, the provenance criterion has no object; "not claimed" is supported.

- [proteopy/pp/__init__.py:1-29](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L1-L29)
- [pyproject.toml:72-78](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L72-L78)

## 4. TEC-STD-TEST: no correction to test

The tests/ tree contains test_filtering.py, test_quantification.py, test_copro.py and utility tests only; `grep -rniE 'batch|combat|drift|technical' tests/` returns nothing at the pinned commit. The cited lines match: test_filtering.py:212 is `def test_filter_axis_obs_min_fraction` (filtering), test_quantification.py:106-113 is the `TestSummarizeModifications` class (quantification), test_copro.py:136 is `test_pairwise_peptide_correlations_vs_rcopf` (COPF). There is no correction code to test, so the standards G5.4/G5.6 do not apply; "not claimed" is supported.

- [tests/pp/test_filtering.py:212](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212)
- [tests/pp/test_quantification.py:106-113](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L106-L113)
- [tests/tl/test_copro.py:136](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L136)

# Not run

- The report's feature row "technical effects handled as a corrected matrix" has status "unclear" and is not checked per the skill (only "found" features and new features are checked); the report has no "found" features and no new features, so feature_checks is empty.
- Whether scanpy's batch-correction routines operate on a proteopy AnnData object was not verified, as that would require installing or executing external software; proteopy provides no wrapper for this.