---
title: "proteopy — Summarisation: adversary review"
author: "AI-assisted adversary review (Codex, version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: summarisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: "Codex (version unavailable)"
  model: "GPT-6 (exact identifier unavailable)"
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: "SUM-STD-DOC"
      outcome: "confirmed"
      reason: "The documented aggregation methods lack a primary method reference. See 1."
    - criterion: "SUM-UNB-LABELS"
      outcome: "confirmed"
      reason: "Built-in aggregation groups features and does not use sample condition labels. See 2."
    - criterion: "SUM-PRV-LINK"
      outcome: "disputed"
      reason: "The protein wrapper drops peptide_id, but two cited ranges do not establish their provenance claims. See 3."
    - criterion: "SUM-STD-TEST"
      outcome: "confirmed"
      reason: "Modification aggregation has numerical and edge-case assertions, while the protein and overlap paths lack corresponding tests. See 4."
  feature_checks:
    - label: "sum or top-N"
      outcome: "confirmed"
      reason: "The documented entry points implement sum, which satisfies the feature row. See 5."
    - label: "mean, median or max aggregation"
      outcome: "false claim"
      reason: "The named reducers exist, but the cited documentation omits mean. See 6."
  not_run:
    - "Runtime behavior and test results were not checked because the skill requires source-only review."
    - "The Codex harness version and exact model identifier were not available in the session metadata supplied for this review."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: summarisation
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (`v0.1.1`).
- Session read:
  - The reviewer opened the review skill, part list, report template, and general standards. Repository reads covered README and history, package exports, quantification, the quantification tests, the API index and reference files, statistics and proteoform code, AnnData validation, an imputation excerpt, and tutorial excerpts. Every file cited by the four verdicts appears in the recorded reads or command outputs.
  - The log records the clone, Git inspection of the annotated tag and commit, a clean status check, file listings, searches and numbered excerpts. It also records environment and version checks, report writes and edits, a failed Python YAML parse attempt due to a missing module, a Python text check, and Ruby YAML validation. The review's final claim that Git inspection and checkout were the only commands executed omits these operations. The reported clone and commit commands are present.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Three verdicts are confirmed and one is disputed. One feature entry is a false claim because its documentation citation omits a supported reducer. The session shows no ProteoPy installation or execution.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| SUM-STD-DOC | ✗ | confirmed | The documented aggregation methods lack a primary method reference. See 1. |
| SUM-UNB-LABELS | ✓ | confirmed | Built-in aggregation groups features and does not use sample condition labels. See 2. |
| SUM-PRV-LINK | ✗ | disputed | The protein wrapper drops peptide_id, but two cited ranges do not establish their provenance claims. See 3. |
| SUM-STD-TEST | ✗ | confirmed | Modification aggregation has numerical and edge-case assertions, while the protein and overlap paths lack corresponding tests. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| sum or top-N | confirmed | The documented entry points implement sum, which satisfies the feature row. See 5. |
| mean, median or max aggregation | false claim | The named reducers exist, but the cited documentation omits mean. See 6. |

# Details

## 1. SUM-STD-DOC: Primary reference absent for the aggregation methods

The quantification docstrings describe grouping and aggregation options. The modification docstring also describes missing-value handling and includes examples. The cited references range covers the unpublished package citation and the COPF proteoform inference paper. The full bibliography includes additional publications, so the report's repository-wide assertion that COPF is the only published primary reference is too broad. The cited imputation excerpt itself contains a published reference. None of these sources supplies a primary reference for the documented intensity reducers, so the negative verdict under G1.0 and G1.3 stands.

- [Category quantification docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L474-L517)
- [Modification aggregation docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L685-L806)
- [References and related publications](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.rst#L1-L60)
- [Bibliography](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.bib#L21-L45)
- [Imputation reference](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L275-L280)

## 2. SUM-UNB-LABELS: Grouping operates on features

Category quantification groups by a column in `.var`. The overlap path groups by the peptide group number derived from feature annotations, and modification aggregation groups by stripped peptide sequence. The sample names index the input matrix and the rebuild preserves sample metadata. The built-in reducers use neither sample condition labels nor sample-group membership. The category and overlap APIs also accept user-provided callables, whose behavior depends on the caller.

- [Category grouping](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L522-L535)
- [Overlap grouping](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L312-L346)
- [Modification grouping](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L872-L901)
- [AnnData rebuild](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L29-L56)

## 3. SUM-PRV-LINK: Provenance citations overstate their line ranges

The principal finding is supported by the documented protein-level design. The wrapper selects the protein target and the target-level transformation removes the aggregated `peptide_id` column. With no target level, the category routine retains peptide annotations through its aggregation of `.var` columns. The report's overlap citation at lines 368–372 contains the numeric grouping key, the representative peptide and the count. The membership string survives through the subsequent annotation loop at lines 374–379. The modification citation at lines 731–741 documents two added counts and cannot establish that only counts survive. The builder also returns the stripped peptide ID and protein ID and can carry extra annotations. The ordinary modification output lacks the original peptidoform ID list, and it remains at peptide level. The cited ranges fail the skill's evidence check even though the protein wrapper finding survives.

- [Protein wrapper](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L554-L558)
- [Annotation aggregation and target-level transformation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L418-L453)
- [Overlap record and subsequent annotation loop](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L368-L379)
- [Modification return documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L731-L741)
- [Modification output builder](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L625-L658)

## 4. SUM-STD-TEST: Coverage is concentrated in modification aggregation

The test module imports `summarize_modifications` and asserts fixed expected outputs for all four reducers. It includes single-peptide and all-missing inputs. Searching the tests for the category, protein, proteoform, and overlap entry points found no calls. The numerical fixture and all-missing tests exercise G5.4 and G5.8c for modification aggregation. The quantification test module has no zero-length input case for G5.8a. The documentation's overlap example shows usage, and the test suite lacks corresponding assertions for that path.

- [Quantification test imports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L10)
- [Single-peptide case](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L124-L140)
- [Fixed expected aggregation outputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L146-L174)
- [All-missing sum and mean tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L998-L1024)

## 5. sum or top-N: Sum is implemented and documented

The feature row accepts either summation or top-N. The category and overlap paths reach the shared sum branch through their calls to `_apply_grouped_func`. The modification path has its own sum dispatch. The cited API index lists the public entry points and generates their documentation. Their source docstrings and signatures describe or default to sum. The named reducers provide no top-N option.

- [Quantification API index](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L41-L51)
- [Shared sum branch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L61-L75)
- [Overlap signature and grouping call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L241-L249)
- [Overlap reducer dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L335-L346)
- [Category defaults and reducer documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L466-L493)
- [Protein wrapper](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L554-L558)
- [Modification sum branch and documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L661-L702)

## 6. mean, median or max aggregation: Citation omits mean

The neutral label does not duplicate an existing row. Ordinary median differs from Tukey's median polish, and the maximum reducer returns the largest intensity without implementing MaxLFQ. Mean, median and max exist on the category, protein, overlap and modification paths. The cited implementation range shows the shared dispatcher used by the first three paths. The modification routine uses a separate dispatcher and documents all three options in its own docstring. The feature's cited documentation at lines 492–493 lists sum, median, max and a callable, omitting mean. The false-claim outcome applies to the submitted evidence and documentation for the feature, whose reducers exist in source.

- [Shared mean, median and max implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L66-L71)
- [Cited category option list](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L492-L493)
- [Modification dispatcher](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L661-L669)
- [Modification method documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/quantification.py#L700-L702)

# Not run

- Runtime behavior and test results were not checked because the skill requires source-only review.
- The Codex harness version and exact model identifier were not available in the session metadata supplied for this review.
