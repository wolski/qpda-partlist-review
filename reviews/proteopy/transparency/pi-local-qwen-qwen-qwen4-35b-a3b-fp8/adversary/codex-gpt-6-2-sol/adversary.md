---
title: "proteopy — Transparency: adversary review"
author: "qpda pipeline operator (AI-assisted, Codex / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteopy
  part: transparency
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: "Codex (version unavailable)"
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: TRN-PRV-VALUE
      outcome: "confirmed"
      reason: "Documented filters subset the data without saving the removed positions, while downshift imputation saves a per-value mask. See 1."
    - criterion: TRN-PRV-STEP
      outcome: "confirmed"
      reason: "The documented filtering path leaves no parameter record in the output. See 2."
    - criterion: TRN-STD-REPRO
      outcome: "disputed"
      reason: "The purported Figure 6B reproduction link describes a related plot, and the pinned citations alone establish only the repository's publication status. See 3."
  feature_checks:
    - label: "visualisation of imputed vs observed values"
      outcome: "false claim"
      reason: "The cited implementation range resolves and validates the mask, while the histogram overlay is implemented later. See 4."
  not_run:
    - "ProteoPy, its tests, and its tutorials were not executed under the source-only review rules. Stored notebook results were not independently reproduced."
    - "Publication status outside the pinned repository was not checked."
    - "The Codex harness version was unavailable in the session metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteopy
> Part: transparency
> Components, each to be cloned at the given version:
> - proteopy: https://github.com/UKHD-NP/proteopy at v0.1.1
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: proteopy at 75b031b20837be74f75e3f2be47acb2148a52be7 (v0.1.1).
- Session read:
  - The reviewer read the review skill, part list, template and general standard. They cloned the tag and verified its commit with Git. They listed the repository, package, tests, workflows and Sphinx files.
  - The session opened README.md, HISTORY.md, filtering.py, imputation.py, normalization.py, stat_tests.py and api/pp.rst. It read selected lines from intensities.py, both tutorial notebooks, and parts of the Sphinx documentation, including the plotting API, tutorial index, main index, release notes and acknowledgements. It searched AGENTS.md, test names and package source for filtering, metadata, plotting and report generation.
  - The session shows three Python commands that parsed notebook JSON and printed cell sources. It shows notebook excerpts containing stored output, but no execution of the cells. The report describes one notebook-parsing command. The session also shows an unsuccessful Python YAML check and a successful Node YAML check, which the report omits. No claimed ProteoPy execution is missing from the session.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Two verdicts were confirmed and one was disputed. One feature claim failed the citation check, although the plotting capability exists at the pinned commit. The session shows no ProteoPy installation or execution, and the repository contains instructions addressed to LLM-based assistants in [AGENTS.md](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/AGENTS.md#L1-L5).

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| TRN-PRV-VALUE | ✗ | confirmed | Documented filters subset the data without saving the removed positions, while downshift imputation saves a per-value mask. See 1. |
| TRN-PRV-STEP | ✗ | confirmed | The documented filtering path leaves no parameter record in the output. See 2. |
| TRN-STD-REPRO | not claimed | disputed | The purported Figure 6B reproduction link describes a related plot, and the pinned citations alone establish only the repository's publication status. See 3. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |
| visualisation of imputed vs observed values | false claim | The cited implementation range resolves and validates the mask, while the histogram overlay is implemented later. See 4. |

# Details

## 1. TRN-PRV-VALUE: filtering discards the keep mask

The session opened all cited files. The imputation docstring specifies the mask and metadata, and the public function calls the cited writer in both output modes. The mask distinguishes observed from imputed positions in the matrix produced by that run. The cited plotting code reads and validates the mask. The filtering API lists the public filter operations. The cited axis and peptide-count paths count removals and subset the object, and the category-count, zero-variance and contaminant paths likewise leave no persistent record of removed positions. The documented output therefore lacks the filtered part of the history.

- [Imputation writer](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L181)
- [Imputation documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L214-L216)
- [Imputation return documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L252-L262)
- [Imputation output paths](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L369-L385)
- [Filtering API](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pp.rst#L10-L23)
- [Axis filtering](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L149-L163)
- [Peptide-count filtering](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L287-L293)
- [Mask lookup in plotting](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1072-L1087)

## 2. TRN-PRV-STEP: processing parameters are recorded only in part

The session opened the cited evidence. The axis filter's output omits the thresholds, which is enough to fail the all-steps criterion on the documented path. The report also overstates several details. Imputation retains width, downshift, grouping and seed, while its writer omits the `zero_to_na` option used to determine missingness. The normalization output includes a factor column identifying log or linear treatment and retains the batch column when supplied, while omitting settings such as the target and fill value. Differential-abundance keys encode method, grouping, design and the optional layer. The README's tracking claim belongs in the report's defects list.

- [Filter thresholds and subset](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/filtering.py#L142-L163)
- [Imputation metadata and parameters](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L159-L193)
- [Imputation preprocessing](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/imputation.py#L303-L321)
- [Normalization factor fields](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L179-L190)
- [Normalization output](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pp/normalization.py#L202-L211)
- [Differential-abundance result keys](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/tl/stat_tests.py#L981-L989)
- [README tracking claim](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L43-L44)

## 3. TRN-STD-REPRO: tutorial citation overstates figure reproduction

The session opened the cited ranges. G1.5 concerns code for the results underlying software performance claims in associated publications. The pinned README and bibliography mark the ProteoPy manuscript as unpublished. The documentation separately identifies the published COPF algorithm paper. The Bludau tutorial summary gives the comparison counts reported in the review, and the Karayel tutorial contains an environment-capture cell. The review calls the Bludau figure citation “figure reproduction,” but line 1137 describes the plot as related to Figure 6B. The citation does not establish that the figure was reproduced. The citation mismatch makes this verdict disputed under the review skill. The pinned publication evidence still supports the narrower observation that the repository lists the ProteoPy manuscript as unpublished and identifies no specific ProteoPy performance claim.

- [ProteoPy citation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/README.md#L168-L169)
- [Separate ProteoPy and COPF bibliography entries](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/references.bib#L1-L18)
- [Bludau tutorial description of the related plot](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L1137)
- [Bludau tutorial comparison counts](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/bludau-2021_tissue-specific-proteoform-inference-across-five-mouse-organs.ipynb#L2284-L2290)
- [Karayel tutorial environment capture](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/tutorials/karayel-2020_proteome-remodeling-during-human-erythropoiesis.ipynb#L1454-L1457)

## 4. visualisation of imputed vs observed values: overlay falls outside the implementation citation

The label is neutral and describes an on-demand plot. The existing provenance row covers recording the mask, and the automated QC row covers automatic generation. The documented public entry point exists, and its docstring describes the overlay. The cited implementation lines resolve and validate the mask. The lines that actually assign measured and imputed labels and draw the overlay are 1164–1183, outside the cited evidence range. The outcome reflects the template's citation rule.

- [Public plotting API](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/docs/sphinx/source/api/pl.rst#L10-L19)
- [Overlay documentation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L941-L947)
- [Cited mask lookup](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1072-L1087)
- [Histogram overlay implementation](https://github.com/UKHD-NP/proteopy/blob/75b031b20837be74f75e3f2be47acb2148a52be7/proteopy/pl/intensities.py#L1164-L1183)

# Not run

- ProteoPy, its tests, and its tutorials were not executed under the source-only review rules. Stored notebook results were not independently reproduced.
- Publication status outside the pinned repository was not checked.
- The Codex harness version was unavailable in the session metadata.
