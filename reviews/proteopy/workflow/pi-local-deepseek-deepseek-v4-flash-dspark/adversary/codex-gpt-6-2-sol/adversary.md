---
title: "proteopy — Workflow: adversary review"
author: "AI-assisted review (Codex, version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: workflow
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: "Codex (version unavailable)"
  model: gpt-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: WRK-REP-RECORD
      outcome: "disputed"
      reason: "The tutorial results record the ProteoPy Git revision, contrary to the report’s categorical claim. See 1."
    - criterion: WRK-REP-RERUN
      outcome: "disputed"
      reason: "The cited docstring does not show the NumPy generator call used to support the verdict. See 2."
    - criterion: WRK-STD-EXTTEST
      outcome: "disputed"
      reason: "The session shows test declarations and search hits, but did not open the cited test passages in full. See 3."
  feature_checks: []
  not_run:
    - "Runtime verification of identical reruns, notebook results, and test and CI behavior was outside the source-only review."
    - "The exact Codex harness version and model variant were unavailable in the session metadata provided."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: workflow
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag `v0.1.1`).
- Session read: the reviewer cloned the tag, resolved HEAD, inventoried and searched files with `find`, `ls`, `grep`, and `wc`, and read the review skill, part list, template, standards, README, package metadata, AGENTS.md, CI configuration, Sphinx indexes, package and public submodule initializers, AnnData utilities, and excerpts of imputation, normalization, differential abundance, and the Karayel notebook. The reviewer located test declarations with `grep`, probed notebook paths with `test -e`, extracted notebook cells as text with Python JSON parsing, checked the date and pi version, inspected selected environment variables, wrote and reread the report, attempted YAML parsing, and checked Git status. No `rg` call appears in the log despite the report listing it. The package entry-point search and the report YAML parse each exited 1. The YAML parse failed because PyYAML was unavailable.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Zero verdicts were confirmed as written and three were disputed. There were zero false feature claims across zero found or proposed features. The session shows no ProteoPy installation or execution, and the pinned repository contains AGENTS.md guidance addressed to developers and LLM-based assistants, which was treated as evidence.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| WRK-REP-RECORD | ✗ | disputed | The tutorial results record the ProteoPy Git revision, contrary to the report’s categorical claim. See 1. |
| WRK-REP-RERUN | ✗ | disputed | The cited docstring does not show the NumPy generator call used to support the verdict. See 2. |
| WRK-STD-EXTTEST | ✗ | disputed | The session shows test declarations and search hits, but did not open the cited test passages in full. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. WRK-REP-RECORD: Notebook results include ProteoPy revisions

The session opened every cited passage for this verdict. The pinned passages show that imputation stores its seed and selected parameters, median normalization stores factors, and differential abundance stores a table under a key that omits settings such as the correction method and alpha. The package initializer declares the version. Both published analysis notebooks also save `pip freeze` output identifying their ProteoPy Git revisions alongside analysis outputs. The revisions identify the notebook environments and differ from the audited commit. The recorded parameters remain incomplete, so the negative criterion may still be warranted with a narrower rationale. The stronger claim that the tool version is never recorded with results is unsupported.

- [Imputation metadata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [Imputation metadata documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L254-L262)
- [Normalization factors](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L202-L209)
- [Package version](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/__init__.py#L6)
- [Differential abundance results](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L967-L989)
- [Karayel notebook environment output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1394-L1406)
- [Bludau notebook environment output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L2387-L2395)

## 2. WRK-REP-RERUN: Seed documentation and implementation are on different lines

The session opened the cited ranges. Line 192 gives the default seed, lines 244–245 describe the argument, and the Karayel notebook fixes it to 123. The cited lines do not show the claimed call to `np.random.default_rng(random_state)`, which is at line 323 of the same implementation. The Bludau notebook also sets a Python seed. Under the part criterion and G5.5, these settings establish control over random draws. I found no test or documented procedure that compares the results of two identical workflow runs. The citation mismatch warrants disputing the verdict as written even though source inspection supports the negative conclusion.

- [Default seed](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L192)
- [Cited seed docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L244-L246)
- [Actual generator call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L323)
- [Karayel notebook seed](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L813-L821)

## 3. WRK-STD-EXTTEST: Test declarations alone do not establish workflow coverage

The session opened the cited CI configuration and saw the plain pytest command. For all six linked test files, it returned declarations and other isolated matches through searches. It did not open the cited test passages in full, including the setup or calls used to support the characterization of the suite. Independent inspection confirms the cited tests target individual operations. The rCOPF comparisons also use real reference data, including preprocessed mouse-tissue traces, and compare individual stages with saved outputs. The scoring test consumes saved correlations and cluster assignments. I found no test chaining import, preprocessing, and analysis for either tutorial workflow, and no extended-test switch of the kind described in G5.10 or corresponding run conditions under G5.12. The dispute concerns the session’s evidence for the verdict.

- [Filtering test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L212-L228)
- [Quantification test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L113-L122)
- [rCOPF correlation test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L136-L158)
- [rCOPF scoring test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/tl/test_copro.py#L533-L573)
- [AnnData validation test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_anndata.py#L10-L24)
- [Parser test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_parsers.py#L15-L25)
- [Data structure test](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_data_structures.py#L4-L8)
- [CI test command](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/.github/workflows/format-code_perform-tests_on_push-pr.yaml#L113-L115)

# Not run

- ProteoPy, the notebooks, tests, and CI were inspected as source. Identical reruns, notebook outputs, and runtime test and CI behavior were not independently exercised.
- The exact Codex harness version and model variant were unavailable in the session metadata provided.
