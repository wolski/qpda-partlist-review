---
title: "proteinbatcher — Normalisation: adversary review"
author: "QPDA adversary review operator (AI-assisted, Codex version unavailable / GPT-6)"
date: 2026-12-09
qpda:
  schema: 1
  kind: adversary
  tool: proteinbatcher
  part: normalisation
  reviewed_report:
    harness: pi 1.8.0
    model: Qwen/Qwen4-35B-A3B-FP8
  harness: Codex version unavailable
  model: GPT-6
  skill: qpda-adversary-review
  prompt_check: "passed"
  verdict_checks:
    - criterion: NRM-STD-DOC
      outcome: "confirmed"
      reason: "The documented workflow offers no method for aligning intensities across samples. See 1."
    - criterion: NRM-UNB-LABELS
      outcome: "confirmed"
      reason: "Condition labels enter imputation and modelling, and the DIA import transform is elementwise. See 2."
    - criterion: NRM-PRV-RAW
      outcome: "confirmed"
      reason: "The pipeline returns successive processing stages without a cross-sample-normalised assay. See 3."
    - criterion: NRM-STD-TEST
      outcome: "confirmed"
      reason: "The pinned package offers no cross-sample intensity normalisation method for a correctness test to exercise. See 4."
  feature_checks: []
  not_run:
    - "Package installation, execution, builds, examples and tests were outside the permitted source-only review."
    - "The exact Codex harness version and model identifier beyond GPT-6 were unavailable in the run metadata."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: proteinbatcher
> Part: normalisation
> Components, each to be cloned at the given version:
> - ProteinBatcher: https://github.com/bioc/ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35`.
- Session read: The reviewer opened the review skill, part list and template, listed the standards directory, cloned and verified HEAD, listed source, help, test, vignette and bundled-data paths, and searched for normalisation terminology and method names. The transcript shows the README read by `head` and numbered excerpts, the wrapper read at lines 200–330, matched lines in both cited helper files, selected DESCRIPTION lines from `grep -n -A8`, and an excerpt of `man/impute_se.Rd` from `sed`. The reviewer searched tests for keywords, with no matching lines or individual test-file reads shown. The report's description of `nl -ba` reads of DESCRIPTION and the imputation help page is inaccurate. The transcript also shows a Pi metadata and version check, the report write, a failed PyYAML import and a successful regex check of the report fields. No ProteinBatcher installation or execution appears in the transcript.
- Prompt check: “passed: the session's first user message equals the rendered prompt”

# Headline

Four verdicts confirmed and zero disputed. There were zero false feature claims across zero eligible feature entries. The session supports source inspection of each cited file, with narrower coverage than the report's method section describes.

# Verdict checks

| Criterion | Report verdict | Outcome | Reason |
| --- | --- | --- | --- |
| NRM-STD-DOC | not claimed | confirmed | The documented workflow offers no method for aligning intensities across samples. See 1. |
| NRM-UNB-LABELS | not claimed | confirmed | Condition labels enter imputation and modelling, and the DIA import transform is elementwise. See 2. |
| NRM-PRV-RAW | not claimed | confirmed | The pipeline returns successive processing stages without a cross-sample-normalised assay. See 3. |
| NRM-STD-TEST | not claimed | confirmed | The pinned package offers no cross-sample intensity normalisation method for a correctness test to exercise. See 4. |

# Feature checks

| Feature | Outcome | Reason |
| --- | --- | --- |

# Details

## 1. NRM-STD-DOC: Documented workflow and imports

The README and wrapper show the pipeline proceeding from import through filtering and imputation to limma testing. The signature and exported entry points offer no method for aligning intensity levels or distributions across samples. The pinned helper excerpts concern model formula syntax and annotation headers. The reviewer saw the formula declaration and the header-trimming comment through numbered search matches. DESCRIPTION identifies dependencies, including limma. Its list cannot establish which algorithms ProteinBatcher calls. The session displayed lines 23–31 and 35–38, omitting three imports at lines 32–34 and accounting for the report's incomplete list. G1.0 and G1.3 apply to methods offered in this part.

- [README pipeline entry point and sequence](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L26-L31)
- [Wrapper signature](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L282)
- [Exported functions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L3-L9)
- [Model formula helper](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L47-L64)
- [Annotation header trimming](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L178-L179)
- [Declared dependencies](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L23-L38)

## 2. NRM-UNB-LABELS: Condition-aware imputation and DIA import

The imputation help describes how condition labels determine which observed values contribute to missing-value replacements. The wrapper subsequently passes a design formula and reference condition to limma. The DIA protein import defaults to applying log2 to each intensity. The transform uses each intensity in isolation and estimates no sample-specific centre, scale or distribution. It therefore falls outside the part's cross-sample alignment scope.

- [Imputation method](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/man/impute_se.Rd#L34-L47)
- [Wrapper's filtering, imputation and testing](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L311)
- [DIA default for the log2 transform](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L495-L506)
- [Elementwise intensity transform](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L458-L463)

## 3. NRM-PRV-RAW: Returned assay stages

The vignette defines `se_raw` as the post-import object. With the DIA default, its intensity assay already contains log2 values. The wrapper also returns filtered and imputed objects, and none of those stages contains a cross-sample-normalised counterpart.

- [Vignette's description of returned objects](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L259-L264)
- [Construction of the imported intensity assay](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L459-L484)
- [Pipeline return values](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L364-L371)

## 4. NRM-STD-TEST: Applicability of correctness-test standards

Searches across R source, help, vignette and tests for normalisation and related transformations found formula and header handling, elementwise log2 import, and plotting or modelling references. No cross-sample normalisation entry point surfaced. G5.4 concerns correctness against expected results and G5.5 concerns a fixed seed for correctness tests. Neither has an applicable normalisation method here. The reviewer's keyword search supports the narrower statement that no test matched the normalisation terms used.

- [Documented workflow](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L26-L31)
- [Exported functions](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L3-L9)

# Not run

- Package installation, execution, builds, examples and tests were outside the permitted source-only review.
- The exact Codex harness version and model identifier beyond GPT-6 were unavailable in the run metadata.
