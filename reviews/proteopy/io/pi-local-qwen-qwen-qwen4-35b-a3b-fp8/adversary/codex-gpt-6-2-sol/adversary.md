---
title: "proteopy — IO: adversary review"
author: "QPDA adversary review operator (AI-assisted, Codex version unavailable / model identifier unavailable)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: io
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex (version unavailable)
  model: unavailable
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: IO-STD-INPUT
      outcome: "disputed"
      reason: "The DIA-NN TSV route lacks the claimed input dtype and null-ID checks and checks axis-name uniqueness after import. See 1."
    - criterion: IO-STD-OUTPUT
      outcome: "disputed"
      reason: "The session listed the cited tests/read/__init__.py but never opened it. See 2."
    - criterion: IO-PRV-SOURCE
      outcome: "confirmed"
      reason: "Version selects the DIA-NN parser, and neither reader records source software, version, or input files with the imported data. See 3."
  feature_checks:
    - label: "reads DIA-NN output"
      outcome: "false claim"
      reason: "The cited implementation ranges omit both version dispatch and the parquet read, although both are implemented elsewhere in the file. See 4."
    - label: "writes an analysis-ready container (e.g. SummarizedExperiment, AnnData)"
      outcome: "confirmed"
      reason: "Both documented readers construct AnnData with measurements and sample and feature metadata. See 5."
  not_run:
    - "Runtime behavior of proteopy, its tests, and tutorial notebooks was not checked under the skill’s static-inspection rule."
    - "Bundled example data contents and the exact Codex harness version and model identifier were not verified."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: io
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (v0.1.1).
- Session read:
  - The reviewer opened its skill, part list, report template, and general and EDA standards.
  - The reviewer cloned v0.1.1, resolved HEAD, and used `ls`, `find`, `grep`, `nl`, `sed`, `head`, and `wc` to list and search the tree. The session shows reads of both reader modules, the reader exports, the pandas and AnnData helpers, the README, the reader API page, the MaxQuant and Frankenfield reference pages, and excerpts of `tests/utils/test_anndata.py`. It shows notebook searches with bounded output and a listing of `tests/read/__init__.py`.
  - The reviewer checked the pi version and used write and edit calls on the report. The session also shows unsuccessful Python and Ruby YAML checks followed by a successful Ruby check, which the report's command summary omits. No proteopy installation, import, test, example, or build was run.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

One verdict was confirmed and two were disputed. One feature received a false-claim outcome because its cited implementation ranges omit dispatch and the parquet read, although the feature exists. The session shows no tool execution or installation, and the pinned repository contains assistant-facing development instructions in `AGENTS.md` that were treated as source text. [Repository guidelines](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5)

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| IO-STD-INPUT | ✓ | disputed | The DIA-NN TSV route lacks the claimed input dtype and null-ID checks and checks axis-name uniqueness after import. See 1. |
| IO-STD-OUTPUT | ✗ | disputed | The session listed the cited tests/read/__init__.py but never opened it. See 2. |
| IO-PRV-SOURCE | ✗ | confirmed | Version selects the DIA-NN parser, and neither reader records source software, version, or input files with the imported data. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| reads DIA-NN output | false claim | The cited implementation ranges omit both version dispatch and the parquet read, although both are implemented elsewhere in the file. See 4. |
| writes an analysis-ready container (e.g. SummarizedExperiment, AnnData) | confirmed | Both documented readers construct AnnData with measurements and sample and feature metadata. See 5. |

# Details

## 1. IO-STD-INPUT: validation differs by reader and version

The long reader validates arguments and rejects empty tables, missing required columns, null identifiers, nonnumeric intensities, and repeated sample–feature pairs. Its finalizer calls the shared AnnData validator. The DIA-NN TSV path checks aggregation options, parser callability, required headers and whether rows remain after filtering. It has no equivalent explicit identifier-null or intensity-dtype checks at input, and its duplicate-name checks happen after aggregation and AnnData construction. The parquet path passes required columns to pandas and checks the assembled AnnData. The report’s cited lines 416–433 cover argument checks, while the final validator call is at line 603. G2.9 specifically concerns diagnostics for conversions that add or lose information, and EA2.1 calls for affirming index uniqueness during preprocessing.

- [Long-table validation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L38-L101)
- [DIA-NN TSV header and argument checks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L94-L151)
- [DIA-NN TSV axis-name checks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L373-L395)
- [DIA-NN parquet argument checks](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L416-L433)
- [DIA-NN parquet final validator call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L588-L604)

## 2. IO-STD-OUTPUT: cited test file only listed

Static inspection supports the underlying EA6.0 finding. The docstrings describe the return structure, the cited initializer is empty, and searching the test tree found no test of the reader results. The adjacent validator tests use hand-built AnnData objects. The session shows the initializer in directory listings and a file search, with no read of the linked file. That unopened evidence disputes the verdict under the skill rule. The TSV handler’s documented `sample_id` mismatch is a separate defect already recorded by the report.

- [DIA-NN return documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L674-L679)
- [Long reader return documentation and examples](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L657-L814)
- [Empty reader test initializer](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/read/__init__.py)
- [Validator tests](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/utils/test_anndata.py#L1-L52)

## 3. IO-PRV-SOURCE: import provenance is absent

The DIA-NN call passes the version into the dispatch resolver and forwards the input path to the selected handler. The TSV handler stores run labels and feature metadata, while the parquet handler builds sample identifiers and feature annotations. Neither records import software, version or input file paths as provenance. The long reader loads its inputs and passes tables into its level-specific helpers. Its AnnData finalizer receives only the matrix, sample and feature annotations, and options for the result.

- [DIA-NN version dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L722-L729)
- [TSV run metadata](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L325-L329)
- [TSV AnnData construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L373-L395)
- [Parquet metadata and AnnData construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L548-L604)
- [Long reader input loading and dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L852-L891)
- [Long reader AnnData finalizer](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)

## 4. reads DIA-NN output: implementation citations miss two operations

The API page and docstring describe DIA-NN support. The cited lines 78–147 show the TSV handler and its initial CSV reads. Lines 613–618 show the public signature and lines 398–433 show the parquet handler’s docstring and option checks. The implementation claim also names dispatch and parquet input, whose executable code falls outside those evidence ranges. The corrected anchors below show that the capability itself is present at the pinned commit.

- [Reader API documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/read.rst#L7-L22)
- [Parquet read](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L435-L475)
- [Version table](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L607-L610)
- [Public dispatch call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L722-L729)

## 5. writes an analysis-ready container (e.g. SummarizedExperiment, AnnData): both readers construct AnnData

The cited DIA-NN and long-reader ranges construct AnnData with `.X`, `.obs`, and `.var`. The DIA-NN TSV path also constructs the container, using run identifiers for sample metadata. The DIA-NN return docstring and the Karayel tutorial describe the container, and the tutorial shows long-format import with sample and feature annotations. The feature row covers producing an in-memory container usable downstream.

- [DIA-NN AnnData construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/diann.py#L588-L604)
- [Long reader AnnData construction](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/read/long.py#L368-L392)
- [Karayel tutorial’s import and saved example output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L180-L221)

# Not run

- Runtime behavior of proteopy, its tests, and tutorial notebooks was not checked under the skill’s static-inspection rule.
- Bundled example data contents and the exact Codex harness version and model identifier were not verified.
