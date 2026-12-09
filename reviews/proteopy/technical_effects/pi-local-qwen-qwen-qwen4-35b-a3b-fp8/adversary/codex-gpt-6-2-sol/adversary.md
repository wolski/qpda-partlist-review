---
title: "proteopy — Technical-effect correction: adversary review"
author: "Codex (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: technical_effects
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TEC-STD-DOC
      outcome: "confirmed"
      reason: "The median-normalization documentation gives the calculation and lacks a method-specific primary reference. See 1."
    - criterion: TEC-UNB-BIOLOGY
      outcome: "confirmed"
      reason: "The differential-abundance tests use the intensity matrix and group labels without a batch term or an adjustment for normalization. See 2."
    - criterion: TEC-PRV-RAW
      outcome: "disputed"
      reason: "The cited factor-storage range builds the table and omits the storage assignment, although the adjoining output code supports the raw-value conclusion. See 3."
    - criterion: TEC-STD-TEST
      outcome: "disputed"
      reason: "Both cited ranges show imports and cannot establish the absence of a technical-effect test. See 4."
  feature_checks:
    - label: "technical effects handled as a corrected matrix"
      outcome: "false claim"
      reason: "The cited method normalizes samples within each batch and retains batch-wide shifts or scales. See 5."
  not_run:
    - "Runtime behavior, including external Scanpy interoperability and test execution, was outside this source-only check."
    - "Generated Sphinx API pages were unavailable in the pinned checkout and no documentation build was run."
    - "The exact Codex harness version and deployed model identifier were unavailable in the session metadata exposed to this review."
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

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag `v0.1.1`).
- Session read: The reviewer read the review skill, part list, template and relevant standards. The recorded repository reads include `README.md`, `AGENTS.md` (keyword matches), the preprocessing export and statistics files, the full `proteopy/pp/normalization.py`, the signature and documentation in `proteopy/tl/stat_tests.py`, and lines 1–5 of both `tests/pp` modules. The session shows reads of the Sphinx preprocessing API, index and installation pages, plus keyword searches across package sources, the statistics helper, tutorials, bibliography, history and tests. The reviewer used `git clone`, `rev-parse` and `log`, and inspected files with `find`, `ls`, `rg`, `grep`, `cat`, `nl`, `sed` and `head`. The session also records an environment-variable search, an unsuccessful search invocation, a pi version check, report writes and Python and Ruby checks of the report itself. The report omits some of these commands. Specifically, the test headers were opened during the final edit, and the reported search for function definitions returned two incidental matches, despite the report's description of no output. The session shows no installation or execution of ProteoPy.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts are confirmed, two are disputed on citation grounds, and one found feature is a false claim under the part's corrected-matrix definition. The session shows no installation or execution of ProteoPy. The clone contains developer and assistant instructions in `AGENTS.md`, which were treated as repository evidence.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TEC-STD-DOC | ✗ | confirmed | The median-normalization documentation gives the calculation and lacks a method-specific primary reference. See 1. |
| TEC-UNB-BIOLOGY | ✗ | confirmed | The differential-abundance tests use the intensity matrix and group labels without a batch term or an adjustment for normalization. See 2. |
| TEC-PRV-RAW | ✗ | disputed | The cited factor-storage range builds the table and omits the storage assignment, although the adjoining output code supports the raw-value conclusion. See 3. |
| TEC-STD-TEST | ✗ | disputed | Both cited ranges show imports and cannot establish the absence of a technical-effect test. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| technical effects handled as a corrected matrix | false claim | The cited method normalizes samples within each batch and retains batch-wide shifts or scales. See 5. |

# Details

## 1. TEC-STD-DOC: Primary reference for median normalization

The reviewer opened the cited API, docstring, README, index and installation evidence. The docstring defines the batch column, target and log-space or linear-space arithmetic. The API lists the function, and the bibliography and tutorial searches located no method-specific primary reference for it. Under the part's G1.0 and G1.3 criterion, the missing reference is sufficient to confirm the negative verdict. The README and Sphinx index mention Scanpy and the installation page names it as optional. Those passages identify a dependency without supplying a correction procedure. The verdict is supported independently of the report's separate defect about the Scanpy wording.

- [Argument and formula](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L29-L66)
- [Normalization API](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L31)
- [README preprocessing claim](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L52-L58)
- [Sphinx feature list](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/index.rst#L33-L37)
- [Optional Scanpy dependency](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/installation.rst#L91-L94)

## 2. TEC-UNB-BIOLOGY: Downstream inference after normalization

The reviewer opened the cited signature and batch loop. The batch column defines which rows share a target. The absence of a separate biological-group argument does not establish protection of biological signal. The differential-abundance API has additional arguments beyond the three highlighted in the report, including layer selection. Its executor still receives the intensity matrix and group information without a batch covariate or an adjustment for degrees of freedom used in normalization. The batch-aware peptide-correlation function found in the source pools within-batch correlations for proteoform inference, so it supplies no batch term for differential abundance.

- [Within-batch row selection and normalization](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L155-L172)
- [Differential-abundance signature and methods](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L663)
- [Differential-abundance executor dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L920-L946)
- [Batch-stratified peptide correlation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/copf.py#L126-L192)

## 3. TEC-PRV-RAW: Factor table and matrix storage

The reviewer read the whole file and opened the cited ranges. Lines 184–190 construct and annotate a factor table. The separate output range, lines 202–211, shows the `.uns` assignment and replacement of `.X` in both the original-object and copy paths. The negative verdict about automatic preservation is supported by the implementation, but the specifically cited factor-storage range omits the assignment. With `inplace=False`, the caller retains the original object separately and the output contains any raw data the caller had already stored.

- [Factor table construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L184-L190)
- [Matrix replacement and factor storage](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L202-L211)

## 4. TEC-STD-TEST: Evidence for test coverage

The session shows that the reviewer opened both cited files at lines 1–5 before amending the report. These ranges contain imports and show neither the contents of the test directory nor which behaviors are asserted. Independent inspection of the test inventory and searches for normalization, batch, drift and related terms found no checked-in test exercising the method on intensities with a known technical effect, as required by the part's G5.4 and G5.6 criterion. The dispute concerns the report's cited evidence.

- [Filtering test file header](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L1-L5)
- [Quantification test file header](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L5)

## 5. technical effects handled as a corrected matrix: Batch-specific normalization targets

The public export and API entry exist, and the docstring correctly describes normalization within batches. The part row requires an intensity matrix with an estimated technical effect removed. Here the function estimates per-sample median shifts or scales around each batch's own target. A common additive shift in log space moves both the sample median and the target by the same amount, so the normalized batch retains that shift. A common multiplicative factor in linear space likewise cancels out of the adjustment ratio and remains in the output. The evidence establishes within-batch sample normalization. It does not show estimation or removal of a batch-wide effect, and the documentation gives no technical-effect interpretation for the within-batch deviations.

- [Public preprocessing export](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L16-L18)
- [Documented public entry](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L31)
- [Documented batch argument](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L42-L43)
- [Sample adjustments and per-batch targets](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L172)
- [Normalized intensity matrix output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L211)

# Not run

- Runtime behavior, including external Scanpy interoperability and test execution, was outside this source-only check.
- Generated Sphinx API pages were unavailable in the pinned checkout and no documentation build was run.
- The exact Codex harness version and deployed model identifier were unavailable in the session metadata exposed to this review.
