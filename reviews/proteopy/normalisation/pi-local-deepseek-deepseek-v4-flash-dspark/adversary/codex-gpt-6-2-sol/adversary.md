---
title: "proteopy — Normalisation: adversary review"
author: "Codex (AI-assisted, Codex CLI / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: DeepSeek-V4-Flash-DSpark
  harness: Codex CLI
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "disputed"
      reason: "The bibliography and references ranges do not substantiate the report’s account of the cited literature. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "The documented default is global and the optional grouping is documented for batches. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "disputed"
      reason: "The Karayel tutorial keeps a raw layer alongside the normalised matrix. See 3."
    - criterion: NRM-STD-TEST
      outcome: "disputed"
      reason: "The test citation shows imports rather than suite coverage, and the session returned only lines 1–5 of the cited 1–10. See 4."
  feature_checks:
    - label: median or mean centring
      outcome: "confirmed"
      reason: "The public function implements and documents per-sample median alignment. See 5."
  not_run:
    - "ProteoPy, its dependencies, tests and notebooks were not installed or executed. Runtime behaviour was outside this read-only check."
    - "The exact Codex CLI version and model identifier were unavailable in the session metadata accessible to this review."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: normalisation
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at `75b031b20837be74f75e3f2be47acb2148a52be7` (tag `v0.1.1`).
- Session read:
  - The reviewer read the review skill, report template, part list and relevant General standards with `read`, `ls`, `cat`, `grep` and `sed`.
  - The reviewer ran `git clone`, verified HEAD and the peeled tag with two `git rev-parse` calls, and inventoried files with `find | sort`.
  - The reviewer opened `README.md`, `HISTORY.md`, `AGENTS.md`, the start of `pyproject.toml`, `proteopy/__init__.py`, `proteopy/pp/__init__.py`, `proteopy/pp/normalization.py`, excerpts from `proteopy/utils/anndata.py` and `proteopy/utils/array.py`, the Sphinx API index and preprocessing page, `references.bib` and `references.rst`, sections of the Karayel and ProteoData basics notebooks, and lines 1–5 of each preprocessing test file. The reviewer used `read`, `cat`, `nl`, `sed`, and a Python snippet to extract Markdown headings from notebook JSON.
  - The reviewer used `grep`, `ls` and `find` to look for normalisation methods, references, batch/group arguments and tests. The exact test command quoted in the report (`grep -rn "normalize_median\|normalization_factors" src/proteopy/tests/`) is absent. The broader `grep -rn "normalize\|normalization" src/proteopy/tests/` returned exit 1. The package-wide method search returned auxiliary helpers as well as the public normaliser. The reported bare `nl -ba` calls for the source, API page, tutorial and changelog were logged with `sed` ranges, alongside direct reads of the source and API page.
  - The reviewer queried harness/version metadata with `env`, `grep`, `sed`, `cat`, `head` and `date`, wrote and edited the report, checked parser availability with `which` and Python, attempted YAML validation in Python and Ruby, successfully parsed the report with Ruby, and read the final file.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

One verdict was confirmed and three were disputed. The single found feature was confirmed, with zero false feature claims. The session shows no installation or execution of ProteoPy, and the repository’s `AGENTS.md` contains instructions addressed to LLM-based assistants that were treated as repository text.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | ✗ | disputed | The bibliography and references ranges do not substantiate the report’s account of the cited literature. See 1. |
| NRM-UNB-LABELS | ✓ | confirmed | The documented default is global and the optional grouping is documented for batches. See 2. |
| NRM-PRV-RAW | ✗ | disputed | The Karayel tutorial keeps a raw layer alongside the normalised matrix. See 3. |
| NRM-STD-TEST | ✗ | disputed | The test citation shows imports rather than suite coverage, and the session returned only lines 1–5 of the cited 1–10. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| median or mean centring | confirmed | The public function implements and documents per-sample median alignment. See 5. |

# Details

## 1. NRM-STD-DOC: Primary reference and assumptions

The cited docstring explains the two formulas and target choices, and the API page lists the entry point. The reviewer opened both bibliography files, but the cited bibliography lines contain only the unpublished ProteoPy entry, and the cited references-page range ends after COPF. The report’s account omits dataset publications and the bibliography’s Perseus entry. An independent read of the full bibliography and references page, the API documentation, the README and the tutorial’s normalisation section still found no published reference identified as the source of this median-normalisation method. The negative conclusion is plausible, but the cited ranges do not show the literature coverage claimed for them.

- [Parameters and equations](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L20-L79)
- [Unpublished framework entry at the report’s cited range](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.bib#L1-L8)
- [Additional bibliography entries](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.bib#L86-L124)
- [Related publications beyond the cited range](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.rst#L41-L60)
- [Public API listing](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L25-L31)

## 2. NRM-UNB-LABELS: Experimental grouping

The session opened the signature, parameter description and both dispatch branches. The default passes all samples to the same median-target calculation without reading an observation label. The optional branch is documented for batches and computes a separate target for each batch. The README uses `cell_type` in the later differential abundance call and supplies no group label to normalisation. Supplying a biological condition as a batch column is possible, but the pinned documentation gives that parameter a batch-correction role.

- [Signature and batch parameter](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L9-L43)
- [Global and batch dispatch](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L155-L172)
- [Documented analysis workflow](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L134-L145)

## 3. NRM-PRV-RAW: Raw values in the documented workflow

The cited assignments overwrite the active matrix and record factors without creating a raw layer inside the function. The criterion asks whether unnormalised values are kept alongside normalised ones. In the documented Karayel workflow, the tutorial copies the unnormalised, unlogged intensities into `adata.layers["raw"]`, log-transforms `adata.X`, then calls `normalize_median` in place on the same object. The raw layer remains alongside the normalised `.X`. The session’s tutorial excerpt request started at the layer assignment, and the report omitted this workflow when drawing its part-level conclusion.

- [Tutorial saves raw intensities](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L679-L687)
- [Tutorial normalises the same object](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L738-L746)
- [Factor construction and output writes](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L179-L211)

## 4. NRM-STD-TEST: Correctness against known results

I independently enumerated the test files and searched for the public entry point, factor field and alternate terminology. Median-related test matches cover modification summarisation. I found no expected-result test for normalisation, and the part criterion requires a fixed seed only where randomness applies. The cited range in `test_quantification.py` is the imports and blank lines, which cannot establish the directory inventory or the absence of a test. The reviewer listed the directory and ran a broader search, but directly opened only the first five lines of the ten-line citation. The negative conclusion agrees with the independent search and the citation still fails the evidence check.

- [Cited import block](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L1-L10)
- [Median-related assertions exercise modification summarisation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/tests/pp/test_quantification.py#L176-L194)

## 5. median or mean centring: Public implementation

The package exports `proteopy.pp.normalize_median`, which is listed in the API and used in the tutorial. The cited implementation computes each sample median, selects a common target, and shifts log intensities or scales linear intensities. The cited documentation gives both equations and usage examples.

- [Public export](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/__init__.py#L16-L18)
- [Median centring implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L126-L150)
- [Equations and examples](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L56-L79)

# Not run

- ProteoPy, its dependencies, tests and notebooks were not installed or executed. Runtime behaviour was outside this read-only check.
- The exact Codex CLI version and model identifier were unavailable in the session metadata accessible to this review.
