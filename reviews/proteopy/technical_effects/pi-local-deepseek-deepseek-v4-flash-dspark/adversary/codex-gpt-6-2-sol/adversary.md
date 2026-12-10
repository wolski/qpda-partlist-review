---
title: "proteopy — Technical-effect correction: adversary review"
author: "AI-assisted review (Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: "Codex (version unavailable)"
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "disputed"
      reason: "The documentation advertises batch correction via Scanpy without naming a method, giving a primary reference, or explaining assumptions. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "The documented entry points provide within-batch scaling and group comparisons, with no correction workflow or batch term for differential abundance. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "confirmed"
      reason: "No documented correction workflow produces a corrected matrix whose original values ProteoPy would need to retain. See 3."
    - criterion: TEC-STD-TEST
      outcome: "disputed"
      reason: "The reviewer retrieved declarations from the cited test files by grep without opening their bodies, and the report incorrectly describes the suite as limited to three topics. See 4."
  feature_checks: []
  not_run:
    - "ProteoPy and its dependencies were neither installed nor executed. Tests, examples, notebooks, and builds were not run."
    - "Runtime interoperability with external Scanpy correction routines was not checked."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: technical_effects
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (v0.1.1).
- Session read: the pi reviewer opened the review skill, part list, report template, general standards, and the final report. Repository reads used the read tool, `cat`, `sed`, or numbered excerpts for `.bumpversion.cfg`, `README.md`, `AGENTS.md`, `pyproject.toml`, `docs/sphinx/source/index.rst`, `docs/sphinx/source/installation.rst`, `docs/sphinx/source/api/pp.rst`, `proteopy/pp/__init__.py`, `proteopy/pp/normalization.py`, and `proteopy/tl/stat_tests.py`. Shell calls also cloned the tag, checked the commit and working tree with Git, listed and searched the source, docs, notebooks, and tests, and retrieved test declarations using `wc` and `grep`. The reviewer queried harness metadata and used Python, Node, and Ruby for report validation or availability checks. The three clone and revision operations reported in Method appear in the log, with equivalent working-directory syntax for the revision commands.
- Prompt check: `passed: the session's first user message equals the rendered prompt`

# Headline

Two verdicts are confirmed and two are disputed, with zero false feature claims among eligible entries because the report contains no found or proposed features. The session shows no installation or execution of ProteoPy, and the pinned repository contains an `AGENTS.md` addressed to developers and LLM-based assistants whose instructions were treated as repository text.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | not claimed | disputed | The documentation advertises batch correction via Scanpy but omits a named method, primary reference, and assumptions. See 1. |
| TEC-UNB-BIOLOGY | not claimed | confirmed | The package supplies within-batch scaling and group comparisons, with no documented correction workflow or batch term for differential abundance. See 2. |
| TEC-PRV-RAW | not claimed | confirmed | The documented workflow specifies no corrected matrix for which ProteoPy would retain originals. See 3. |
| TEC-STD-TEST | not claimed | disputed | The session shows declaration searches in place of reads of the cited test bodies, and the suite covers additional topics. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. TEC-STD-DOC: Advertised correction lacks method documentation

The cited README and Sphinx overview list batch correction under preprocessing and attribute it to Scanpy. Both installation excerpts describe Scanpy as an optional route to extended functionality. The preprocessing exports list no callable for batch-effect correction, and searches of the API docs and notebooks found no correction procedure. The advertisement makes documentation of the advertised method applicable under G1.0 and G1.3. A general dependency link supplies neither the primary reference for a specific correction method nor its assumptions. The session accessed all five cited files. The absence of a package wrapper, which the report already lists under defects, does not remove the documented feature claim.

- [README feature list](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L52-L58)
- [Sphinx feature list](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/index.rst#L30-L37)
- [Notebook extra](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/installation.rst#L53-L55)
- [Optional dependencies](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/installation.rst#L91-L93)
- [Preprocessing exports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L1-L29)

## 2. TEC-UNB-BIOLOGY: Batch-aware paths do not fit a correction model

The session opened the cited normalization and differential-abundance ranges. The `batch_id` path computes sample shifts or scales toward a separate target for each batch. It does not estimate a between-batch offset on a common scale. The differential-abundance signature also exposes the test method, intensity-space and missing-value settings. Its documented `setup` selects comparison groups and supplies no covariate or blocking term. As a countercheck, the public COPF correlation function accepts `batch_key` and pools within-batch peptide correlations with a between-batch variance adjustment. That path produces correlation summaries for proteoform inference rather than a corrected intensity matrix or a batch term in an abundance model. I found no documented correction workflow to assess for protection of biological differences or degrees-of-freedom accounting.

- [Batch normalization argument and formulas](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L9-L66)
- [Per-batch normalization implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L172)
- [Differential-abundance signature and comparison setup](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L692)
- [Public COPF API](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/tl.rst#L28-L41)
- [Pooling within-batch correlations](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/copf.py#L126-L192)

## 3. TEC-PRV-RAW: No documented corrected output to pair with raw data

Both cited ranges were opened by the reviewer. The preprocessing exports and optional Scanpy dependency do not establish an output contract for batch correction. The closest matrix-changing path, median normalization, writes normalized values to `.X` on the input or a copy and stores sample factors in `.uns`. The documentation gives no batch-corrected output or persistence behavior to assess under this criterion.

- [Preprocessing exports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L1-L29)
- [Optional Scanpy extra](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/pyproject.toml#L72-L78)
- [Median normalization output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L211)

## 4. TEC-STD-TEST: Session evidence stops at test declarations

The session shows a repository-wide test keyword search and targeted grep matches at the cited lines. This establishes that the reviewer saw the declarations, but the reviewer never opened the cited test bodies. In particular, the cited quantification range contains a class docstring and context absent from the search output. The pinned bodies exercise filtering, peptide grouping, and correlations against rCOPF. The suite also includes utility tests such as parsing differential-abundance result keys, contrary to the report's inventory. My static check found no test of an intensity correction on data with a known technical effect under G5.4 or G5.6. The dispute concerns the report's evidence and inventory.

- [Filtering test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212-L222)
- [Quantification test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L106-L122)
- [COPF reference comparison](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L136-L150)
- [Result-key parser tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_parsers.py#L12-L25)

# Not run

- ProteoPy and its dependencies were neither installed nor executed. Tests, examples, notebooks, and builds were not run.
- Runtime interoperability with external Scanpy correction routines was not checked.
