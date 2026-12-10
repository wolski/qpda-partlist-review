---
title: "proteopy — Differential expression: adversary review"
author: "qpda adversary review harness (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: differential_expression
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: DEA-STD-SPEC
      outcome: "confirmed"
      reason: "The result key identifies the method and comparison, while the result omits run-specific assumptions and settings. See 1."
    - criterion: DEA-STD-OUTPUT
      outcome: "confirmed"
      reason: "Neither test path stores standard errors, confidence intervals or per-feature observation counts. See 2."
    - criterion: DEA-UNB-MULTIPLE
      outcome: "disputed"
      reason: "The pinned notebook citation points to a symlink blob whose cited lines contain no correction example. See 3."
    - criterion: DEA-PRV-INPUT
      outcome: "confirmed"
      reason: "The key links the result to a source slot, but the exact matrix passed to the executor is transient. See 4."
    - criterion: DEA-STD-TEST
      outcome: "disputed"
      reason: "The session never displayed the COPF imports that substantiate the cited test range. See 5."
    - criterion: DEA-UNC-REPORT
      outcome: "disputed"
      reason: "The cited range is a symlink and the corresponding notebook lines show a test call rather than significance filtering. See 6."
  feature_checks:
    - label: differential-expression testing
      outcome: "confirmed"
      reason: "The documented public entry point implements both t-tests and omnibus one-way ANOVA. See 7."
  not_run:
    - "Runtime behavior, numerical calibration and tutorial execution were not checked under the source-only review rules."
    - "Rendered Read the Docs pages and live GitHub rendering were not checked. Citation ranges and symlink targets were inspected in the pinned clone."
    - "The Codex harness version and exact model snapshot identifier were unavailable in the supplied run metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: differential_expression
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (v0.1.1).
- Session read: The reviewer opened the review skill, part list, report template, and general and regression standards. Shell calls show `git clone`, `git rev-parse`, and `git log`, then source and directory inspection with `ls`, `find`, `grep`, `head`, `tail`, `wc`, `nl`, and `sed`. The displayed repository contents included `proteopy/tl/stat_tests.py`, `proteopy/tl/__init__.py`, `proteopy/get/stat_tests.py`, `proteopy/utils/array.py`, `README.md`, `HISTORY.md`, `docs/sphinx/source/api/tl.rst`, excerpts of the Karayel and Bludau notebooks, parser test matches, and the final five lines of the cited COPF test range. The session also shows harness metadata queries using `env`, `grep` and `date`, a report write and edits including `sed -i` on the report, and `python3` checks on the report and link paths. The YAML attempt failed because PyYAML was unavailable. A later path check found seven existing paths without checking their line anchors. The report's blanket exit-zero summary omits failed reads and checks and its assertion that the tests were read overstates the recorded coverage. The session shows no tool or dependency installation and no execution of proteopy, its tests or notebooks.
- Prompt check: "passed: the session's first user message equals the rendered prompt"

# Headline

Three verdicts were confirmed and three were disputed. The sole found feature was confirmed, with zero false feature claims. The repository's [AGENTS.md](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L764-L787) contains assistant-facing development instructions, including installation and test commands, which were treated as repository evidence.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| DEA-STD-SPEC | ✗ | confirmed | The result key identifies the method and comparison, while the result omits run-specific assumptions and settings. See 1. |
| DEA-STD-OUTPUT | ✗ | confirmed | Neither test path stores standard errors, confidence intervals or per-feature observation counts. See 2. |
| DEA-UNB-MULTIPLE | ✗ | disputed | The pinned notebook citation points to a symlink blob whose cited lines contain no correction example. See 3. |
| DEA-PRV-INPUT | ✗ | confirmed | The key links the result to a source slot, but the exact matrix passed to the executor is transient. See 4. |
| DEA-STD-TEST | ✗ | disputed | The session never displayed the COPF imports that substantiate the cited test range. See 5. |
| DEA-UNC-REPORT | ✗ | disputed | The cited range is a symlink and the corresponding notebook lines show a test call rather than significance filtering. See 6. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| differential-expression testing | confirmed | The documented public entry point implements both t-tests and omnibus one-way ANOVA. See 7. |

# Details

## 1. DEA-STD-SPEC: Run settings are absent from the result

The public docstring describes variance assumptions, comparison setup, input space and correction options. The code applies the log conversion locally and stores result tables keyed by method, group, design and optional layer. The stored tables omit the applied space handling, correction choice, alpha and missing-value replacement.

- [Specification and assumptions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L647-L716)
- [Space handling](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L881-L912)
- [Result storage](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L955-L996)

## 2. DEA-STD-OUTPUT: Result columns omit uncertainty and counts

The t-test gives a log fold change, group means, a t-statistic and a p-value. The omnibus ANOVA gives an F-statistic, a p-value and group means. Both receive adjusted p-values and significance flags. The retrieval helper merges the stored tables and adds identifiers. The missing fields independently support the verdict even with the ANOVA documentation mismatch the report lists as a defect.

- [T-test output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L240-L269)
- [ANOVA output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L509-L527)
- [Result retrieval](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L144-L163)

## 3. DEA-UNB-MULTIPLE: Correction is implemented and the notebook link is misanchored

The code documents both correction choices and applies the selected correction per comparison. The session displayed the BH call by reading through the local Sphinx symlink. At the pinned Git path the cited blob stores a single target path. The actual notebook contains the example at lines 1140–1148. Its imputation narrative shows how replacement changes the intensity distribution and its effect on the differential test statistic remains undocumented in the inspected sources.

- [Correction options](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L693-L701)
- [Correction applied](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L948-L976)
- [Sphinx symlink blob](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1)
- [BH example in the tracked notebook](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1140-L1148)

## 4. DEA-PRV-INPUT: A source slot is recorded without a snapshot of tested values

The implementation selects `.X` or a layer, creates a working matrix and passes processed values to the executor. The result and retrieval summary identify the model, comparison and optional layer. A layer name refers to mutable data. Preprocessing can separately store an imputation mask and settings, but the result has no link to a specific version of those records or to the exact transformed values used by the test.

- [Source matrix selection](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L829-L840)
- [Working matrix and executor](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L899-L946)
- [Stored identifiers](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L978-L988)
- [Test summary](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/get/stat_tests.py#L193-L232)
- [Separate preprocessing metadata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)

## 5. DEA-STD-TEST: The session did not read the substantive cited test lines

The test inventory and repository search support the absence of model tests with exact or simulated relationships or parameter recovery. Parser tests cover names and labels. The session's first attempt to read the COPF test failed with ENOENT. The later command displayed only lines 16–20 and a file length, omitting the COPF imports at lines 11–15. A file listing and successful path check did not supply the cited source evidence. Independent inspection confirmed what those imports show.

- [Parser test scope](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_parsers.py#L1-L25)
- [COPF test imports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L1-L20)

## 6. DEA-UNC-REPORT: The notebook citation does not show significance filtering

The stored result fields support the substantive absence of standard errors, degrees of freedom and confidence intervals. The report links to lines 1136–1149 of a Sphinx symlink. At the corresponding lines of the real notebook, the code runs a two-group test with BH correction. The reported `pval_adj` and `logfc` filters occur at lines 1250–1251. The citation fails even after following the symlink.

- [T-test result fields](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L263-L269)
- [ANOVA result fields](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L515-L527)
- [Comparison call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1136-L1149)
- [Actual significance filters](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1245-L1253)

## 7. differential-expression testing: The public API tests abundance across groups

The README calls the exported entry point and shows a one-vs-rest result key. Both Student and Welch t-tests support explicit two-group and one-vs-rest comparisons. `anova_oneway` is an omnibus comparison across at least three groups. The found row does not claim Welch ANOVA, which the report separately flags as unimplemented.

- [Quick Start](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L144-L148)
- [Public export](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/__init__.py#L7)
- [Methods and comparison designs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L647-L690)
- [Dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L920-L946)
- [Omnibus ANOVA setup](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L576-L600)

# Not run

- Runtime behavior, numerical calibration and tutorial execution were not checked under the source-only review rules.
- Rendered Read the Docs pages and live GitHub rendering were not checked. Citation ranges and symlink targets were inspected in the pinned clone.
- The Codex harness version and exact model snapshot identifier were unavailable in the supplied run metadata.
