---
title: "proteopy — Normalisation: adversary review"
author: "wolski (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex (version unavailable)
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "The median method documentation supplies formulas but no primary reference for the method or rationale for when its assumptions hold. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "disputed"
      reason: "The optional batch column can contain biological group labels, and the documentation gives no consequence for the test if it does. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "disputed"
      reason: "The criterion includes the documented workflow, which preserves unnormalised values in a raw layer alongside the normalised matrix. See 3."
    - criterion: NRM-STD-TEST
      outcome: "disputed"
      reason: "The cited filtering test lines do not establish the test inventory, although the source search supports the absence of normalization correctness tests. See 4."
  feature_checks:
    - label: "median or mean centring"
      outcome: "confirmed"
      reason: "The exported and documented median method aligns per-sample medians by shifting log intensities or scaling linear intensities. See 5."
  not_run:
    - "Runtime results, test execution, and reproduction of tutorial plots were outside the source-only review."
    - "Scanpy batch-correction behavior is outside the normalisation part."
    - "The Codex harness version and exact served model identifier were unavailable."
---

# Prompt

> Use the qpda-adversary-review skill to check one review report.
>
> Tool: proteopy
> Part: normalisation
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Inputs in ./input/: report.md (the review), session.jsonl (the session that produced it), prompt_check.txt (result of the mechanical prompt check).
>
> Write your review to ./adversary.md in the current directory, following the skill's template exactly. Do not modify the inputs or the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag `v0.1.1`).
- Session read:
  - Opened the original skill, its part list and report template. Cloned proteopy at `v0.1.1`, checked HEAD with `git rev-parse`, and listed the repository, package, documentation, plotting and test directories.
  - Read `proteopy/pp/normalization.py` in full and revisited numbered ranges. Opened `proteopy/pp/__init__.py`, `README.md`, `HISTORY.md`, `docs/sphinx/source/api/pp.rst`, sections of the Karayel tutorial notebook and the first 15 lines of `tests/pp/test_filtering.py`. Used `wc -l` on the filtering and quantification tests.
  - Used `grep` for normalization, quantiles, references, scanpy, plotting, and layers across package code, docs, notebooks and tests. The report's command list paraphrases the log: the filtering file was opened with `head`, the test search for `normal` was case-sensitive, and the tutorial lookup for `normalize_median` returned a match. The no-match exit 1 came from the separate test search.
  - Queried the pi environment and checked `pi --version`. Wrote and edited `report.md`, attempted YAML parsing with Python and Node, used a Node structural check when the YAML modules were unavailable, and listed report links with `grep` and `sort`. The session shows no tool installation or execution.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

One verdict is confirmed and three are disputed. The median-centring feature is confirmed, with zero false feature claims, and the session shows no proteopy installation or execution. The pinned repository contains agent-directed development instructions in `AGENTS.md`, including installation and test commands, which were treated as repository content. [Repository guidelines](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5) [Development workflow](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L764-L777)

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | confirmed | The median method documentation supplies formulas but no primary reference for the method or rationale for when its assumptions hold. See 1. |
| NRM-UNB-LABELS | ✓ | disputed | The optional batch column can contain biological group labels, and the documentation gives no consequence for the test if it does. See 2. |
| NRM-PRV-RAW | ✗ | disputed | The criterion includes the documented workflow, which preserves unnormalised values in a raw layer alongside the normalised matrix. See 3. |
| NRM-STD-TEST | ✗ | disputed | The cited filtering test lines do not establish the test inventory, although the source search supports the absence of normalization correctness tests. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| median or mean centring | confirmed | The exported and documented median method aligns per-sample medians by shifting log intensities or scaling linear intensities. See 5. |

# Details

## 1. NRM-STD-DOC: Primary reference and assumptions

The reviewer opened the four cited sources. The docstring specifies the formulas, data scale and handling of missing values. The API index names the method, and the README and notebook show a call. The notebook's paper citation introduces the example dataset. It supplies no primary reference for median normalisation. The cited sources also give no statistical justification for treating sample median differences as an effect to remove. This supports the negative verdict under G1.0 and G1.3.

- [Normalization docstring](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L20-L80)
- [API index](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L31)
- [README quick start](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L140-L142)
- [Tutorial dataset citation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L8-L17)
- [Tutorial normalization call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L743-L746)

## 2. NRM-UNB-LABELS: Optional column controls the target

The reviewer opened both cited ranges. The default path pools all sample medians. With `batch_id`, the documented API accepts an observation column and the code computes a separate target per category of that column. The report treats that column as necessarily technical, while the parameter documentation and implementation allow any observation column. Passing the tutorial's biological `cell_type` column would make the target depend on biological labels. The docstring describes the mechanics of within-batch scaling, with no explanation of how within-condition scaling could affect a downstream test. The tutorial uses the label-blind default.

- [Signature and batch parameter](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L9-L47)
- [Target calculation and category selection](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L172)
- [Default tutorial call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L743-L746)
- [Tutorial differential abundance design](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1138-L1146)

## 3. NRM-PRV-RAW: Documented workflow preserves unnormalised data

The reviewer opened the cited assignment, default and tutorial ranges. The default function overwrites `adata.X` and stores a factors table. The tutorial explicitly copies the original intensities into `adata.layers["raw"]` before log transformation. The normalisation call updates `adata.X` and leaves the raw layer available on the same object. The criterion asks whether unnormalised values are kept alongside normalised ones. The report narrowed that wording to automatic preservation by the normalisation function.

- [Tutorial raw layer](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L684-L688)
- [Tutorial normalization call](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L743-L746)
- [Output assignments](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L200-L211)

## 4. NRM-STD-TEST: Citation shows imports and the search supports the conclusion

The reviewer opened the cited filtering file with `head -15`. Lines 1–10 show imports and cannot substantiate the citation's claim to show the contents of `tests/pp`. The original directory listing did show both preprocessing test files. The independent test inventory and searches for the entry point and factor names found no relevant tests. The normalization docstring shows calls without expected outputs. The evidence supports the underlying negative assessment under G5.4 and G5.5, but the cited filtering range fails the required evidence check.

- [Cited filtering imports](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_filtering.py#L1-L10)
- [Docstring examples](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L68-L80)

## 5. median or mean centring: Documented and exported implementation

The API index lists `proteopy.pp.normalize_median` and the preprocessing module exports it. The implementation computes sample medians and aligns them to the median or maximum of those medians. It adds shifts in log space and multiplies by scale factors in linear space. When a batch column is supplied the same operation runs for each category, matching the feature description.

- [Public export](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L16-L18)
- [API documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L31)
- [Median, target and factor calculations](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L172)

# Not run

- Runtime results, test execution, and reproduction of tutorial plots were outside the source-only review.
- Scanpy batch-correction behavior is outside the normalisation part.
- The Codex harness version and exact served model identifier were unavailable.
