---
title: "proteopy — Transparency: adversary review"
author: "Codex (AI-assisted, codex-cli 0.174.0 / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: codex-cli 0.174.0
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "Filtering drops rows or columns without recording the removed entries. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "The documented filtering and normalisation paths omit processing parameters from the output. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "disputed"
      reason: "The tutorials cover selected workflows from prior studies and do not establish coverage of publication-level performance claims. See 3."
  feature_checks: []
  not_run:
    - "The package, tests, and notebooks were not executed. Numerical reproduction, data download availability, and end-to-end compatibility remain unverified."
    - "The scope of the unpublished ProteoPy manuscript could not be checked from the pinned repository."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: transparency
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (v0.1.1).
- Session read: The pi log records the clone, revision and tag checks, directory and test-file listings, source searches, and successful reads of all cited ranges. It covers the review skill, standards and template, README, AGENTS.md, package metadata and exports, filtering, imputation, normalisation, quantification, statistics, long-format import, AnnData utilities, plotting, tutorial index and excerpts from both notebooks. The reviewer wrote and edited report.md, attempted validation with Python, then used Node and Ruby to check the report. The log shows no test source opened beyond a file listing and an unsuccessful content search, so it does not substantiate the report's statement that tests were read.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts were confirmed, one was disputed, and there were zero false feature claims across zero eligible feature entries. The session shows no installation or execution of ProteoPy and no execution of its tests or notebooks. The repository's [AGENTS.md](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L8) contains instructions addressed to LLM-based assistants.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | Filtering drops rows or columns without recording the removed entries. See 1. |
| TRN-PRV-STEP | ✗ | confirmed | The documented filtering and normalisation paths omit processing parameters from the output. See 2. |
| TRN-STD-REPRO | ✓ | disputed | The tutorials cover selected workflows from prior studies and do not establish coverage of publication-level performance claims. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. TRN-PRV-VALUE: Filtering loses the removed entries

The reviewer saw all six cited ranges. Imputation writes a boolean layer and documents its meaning. The filtering implementation uses temporary masks to subset the output and prints aggregate removal counts. Its copy path also returns a subset without recording the removed entries. Normalisation stores factors, and the imputation example explicitly creates a raw layer before transforming the data. The criterion concerns the history of individual values, so the missing filtering record independently supports the negative verdict.

- [Imputation mask implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [Imputation mask documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L214-L262)
- [Axis filtering and return paths](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163)
- [Peptide-count filter](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L285-L306)
- [Normalisation output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L209)
- [Example preserving raw values explicitly](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L286-L289)

## 2. TRN-PRV-STEP: Parameters are recorded selectively

The session shows inspection of all five cited ranges. The documented filter uses thresholds to build a temporary mask and leaves no parameter record on the output. Normalisation stores a factor table. Its column name identifies the transformation space and it can include batch labels, so the report understates what can be inferred from the table. The table still omits settings such as the target and missing-value handling. The imputation metadata also omits the documented `zero_to_na` option, despite the report calling the recorded parameter set complete. Differential abundance encodes selected settings in its storage key, and the cited long-format importer constructs the annotated matrix without a separate import parameter record.

- [Filtering mask, counts and returned subset](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163)
- [Normalisation factor schema and write](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L174-L209)
- [Imputation metadata and function signature](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L167-L193)
- [Differential abundance result storage](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L978-L989)
- [Long-format import finalisation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)

## 3. TRN-STD-REPRO: Tutorial scope falls short of the publication criterion

The session shows successful inspection of both notebook summaries, the tutorials index and the Bludau notebook's seed. G1.5 calls for all code necessary to reproduce results underlying performance claims in associated publications. The pinned README labels the ProteoPy manuscript unpublished and separately cites Bludau et al. for COPF. The Bludau tutorial has code for a core COPF workflow and reports comparable counts, including 65 versus 63 proteins with proteoform groups. The Karayel tutorial demonstrates key processing steps on a published dataset. Even treating the COPF publication as associated, the report does not identify its relevant performance claims or map them to a complete set of reproduction code. The seed and the presence of the notebooks support availability of those tutorial workflows, which is narrower than the affirmative verdict.

- [ProteoPy and COPF citation guidance](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L164-L185)
- [Tutorials index](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/tutorials/index.rst#L4-L12)
- [Bludau tutorial results and scope](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L2284-L2290)
- [Bludau tutorial seed](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L55-L56)
- [Karayel tutorial scope](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1303-L1306)

# Not run

- The package, tests, and notebooks were not executed. Numerical reproduction, data download availability, and end-to-end compatibility remain unverified.
- The scope of the unpublished ProteoPy manuscript could not be checked from the pinned repository.
