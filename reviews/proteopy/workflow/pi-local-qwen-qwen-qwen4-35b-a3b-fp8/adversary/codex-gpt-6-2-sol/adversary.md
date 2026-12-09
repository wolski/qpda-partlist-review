---
title: "proteopy — Workflow: adversary review"
author: "qpda unattended run (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "disputed"
      reason: "The cited differential-abundance range does not show the write, and the actual result keys preserve the method and comparison information. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "disputed"
      reason: "The reviewer saw test names and line numbers, but never opened the cited filtering and quantification test bodies. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "disputed"
      reason: "The cited COPF tests use separate reference fixtures, so they do not show the claimed step-chain. See 3."
  feature_checks: []
  not_run:
    - "ProteoPy, its tests, tutorial notebooks and documentation build were not installed or executed under the source-only review rule. Whether the stored notebook results reproduce at v0.1.1 was not checked."
    - "The exact Codex CLI version and deployment model ID were not available in the session metadata."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: workflow
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7`. The clone warning identified the annotated tag object. Both the local tag and the remote peeled ref resolve to the checked-out commit.
- Session read: The reviewer opened the review skill, part list, report template and general standards. Shell calls cloned and identified the checkout, listed the tree, read README.md, AGENTS.md, HISTORY.md, pyproject.toml, the CI workflow and Sphinx indexes, and inspected imputation, normalization, differential-abundance documentation, the package initializer, Sphinx configuration, the Karayel notebook, and COPF and utility tests. The filtering and quantification searches returned test names and other matching lines only. The session shows a JSON-only Python read of the notebook, a pi version check, a report write, and two Python checks of the report. The YAML check failed because PyYAML was absent. The structural fallback passed. No ProteoPy installation or execution appears in the session.
- Prompt check: passed — “passed: the session's first user message equals the rendered prompt”

# Headline

Zero verdicts were confirmed and three were disputed on evidence grounds. The report contains zero found or new features and therefore zero false feature claims were identified. The repository’s AGENTS.md contains development instructions expressly addressed to LLM-based assistants, including testing and validation directives, which were treated as repository evidence only.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | disputed | The cited differential-abundance range does not show the write, and the actual result keys preserve method and comparison information. See 1. |
| WRK-REP-RERUN | ✗ | disputed | The reviewer never opened the cited filtering and quantification test bodies. See 2. |
| WRK-STD-EXTTEST | ✗ | disputed | The cited COPF tests use separate reference fixtures and do not show the claimed step-chain. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. WRK-REP-RECORD: Partial provenance in results

The criterion requires the tool version, parameters and random seeds to be recorded with results. The imputation writer stores selected parameters and the seed, and median normalization stores computed factors. The report’s differential-abundance citation contains the signature and a description of where results go. The key construction and write are later in the file and were absent from the reviewer’s output. The keys encode the method, grouping column, comparison and optional layer, which contradicts the claim that the method is unrecorded. The tutorial also includes a package snapshot cell whose stored output identifies a different commit. These are partial records. The pinned implementation does not show a complete workflow record with the version, parameters and seed.

- [Imputation metadata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [Normalization factors](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L211)
- [Cited differential-abundance signature and description](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L622-L640)
- [Differential-abundance result keys and write](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L976-L989)
- [Tutorial environment snapshot and capture cell](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1403-L1457)

## 2. WRK-REP-RERUN: Cited test bodies absent from the session

The session lists both test files and matches the definitions at their cited line numbers. It never opens the cited test bodies. The pinned filtering code applies the filter to equivalent inputs in copy and in-place modes and checks both against the same expected names. The quantification examples assert expected results on separate fixtures. Neither is a full workflow rerun. G5.5 calls for fixed seeds in correctness tests, and the workflow criterion additionally asks for a test or documented procedure showing identical results on rerun. The seed default and the explicit seed in the Karayel tutorial support repeatability of imputation, but I found no workflow-level comparison or documented procedure demonstrating identical results. The missing session evidence makes the verdict disputed.

- [Filtering assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212-L240)
- [Quantification assertions](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L113-L146)
- [Imputation seed default](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L184-L193)
- [Explicit seed in the Karayel tutorial](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L819)

## 3. WRK-STD-EXTTEST: Separate COPF reference tests

The cited COPF tests compare individual stages against rCOPF references. The correlations test starts from preprocessed traces. Dendrograms and scores load stored correlations, while cluster assignment loads reference dendrograms and scores load reference cluster assignments. Outputs from the ProteoPy stages are never passed down a four-step chain by these tests. CI points pytest at `tests/`, and the Karayel notebook shows the documented import and differential-abundance calls under a Sphinx configuration that disables notebook execution. I found no full workflow test on example data or documented extended-test setup of the kind described by G5.10 and G5.12. The verdict is disputed because its cited ranges do not show the chain it describes.

- [COPF fixtures and correlation comparison](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L57-L158)
- [Reference dendrogram and cluster fixtures](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L161-L193)
- [Cluster assignment and scoring inputs](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L464-L569)
- [CI pytest command](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)
- [Sphinx notebook execution setting](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/conf.py#L100-L102)

# Not run

- ProteoPy, its tests, tutorial notebooks and documentation build were not installed or executed under the source-only review rule. Whether the stored notebook results reproduce at v0.1.1 was not checked.
- The exact Codex CLI version and deployment model ID were not available in the session metadata.
