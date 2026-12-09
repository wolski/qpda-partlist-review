---
title: "proteinbatcher — Normalisation: AI-assisted part review"
author: "qpda part-review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: proteinbatcher
  part: normalisation
  components:
    - name: ProteinBatcher
      repository: https://github.com/bioc/ProteinBatcher
      version: ffbf19397bf870f036fd6920889c236a320c6e35
      commit: ffbf19397bf870f036fd6920889c236a320c6e35
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "not claimed"
      reason: "The tool offers no intensity normalisation method, so there is nothing to document. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "not claimed"
      reason: "The tool offers no normalisation step in which group labels could enter. See 1."
    - criterion: NRM-PRV-RAW
      verdict: "not claimed"
      reason: "No normalisation is performed, so there are no normalised values to keep raw counterparts of. See 1."
    - criterion: NRM-STD-TEST
      verdict: "not claimed"
      reason: "No normalisation method exists in the tool to test. See 1."
  features:
    - label: choice among several normalisation methods
      status: "not found"
    - label: median or mean centring
      status: "not found"
    - label: quantile normalisation
      status: "not found"
    - label: variance-stabilising normalisation
      status: "not found"
    - label: robust scaling (e.g. z-score with robust estimators)
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "None: all documentation, source and test files in the repository were searched; the tool was not installed or executed, per the skill's ground rules."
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

# Skill

qpda-review, from local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: ProteinBatcher at ffbf19397bf870f036fd6920889c236a320c6e35
- Commands run, verbatim, with their exit status:
  - `git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD` (exit 0; HEAD = ffbf19397bf870f036fd6920889c236a320c6e35)
  - `grep -rni "normalis\|normaliz\|median cent\|mean cent\|quantile\|vsn\|z-score\|zscore\|center" src/ProteinBatcher --include="*.R" --include="*.Rmd" --include="*.md" --include="*.Rd" -l` (exit 0; only R/test_limma_helpers.R and R/Wrapper_Imputation_helpers.R matched)
  - `grep -rni "normalis\|normaliz" src/ProteinBatcher/README.md src/ProteinBatcher/man src/ProteinBatcher/vignettes ...` (exit 0; one unrelated man-page hit about a log scale)
  - `grep -rni "quantile\|median\|centering\|centring\|standardi\|z-score\|vsn\|cyclicloess\|normalizeBetweenArrays\|removeBatchEffect\|ComBat" src/ProteinBatcher/R src/ProteinBatcher/README.md src/ProteinBatcher/vignettes src/ProteinBatcher/man ...` (exit 0; only imputation fallbacks, formula normalisation and unrelated hits)
  - `grep -rni "normalis\|normaliz" src/ProteinBatcher/tests` (exit 1; no matches)
  - `nl -ba` reads of README.md, Step6_Wrapper_Workflow.R, man/impute_se.Rd and DESCRIPTION (exit 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher is a downstream-analysis pipeline (import → missingness filtering → imputation → limma testing → output organisation → optional plots) and does not offer any intensity-normalisation step, method or option anywhere in its code or documentation. Consequently every criterion is "not claimed" and every feature row of the normalisation part is "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | not claimed | The tool offers no normalisation method, so there is nothing to document. See 1. |
| NRM-UNB-LABELS | not claimed | No normalisation step exists in which group labels could enter. See 1. |
| NRM-PRV-RAW | not claimed | No normalisation is performed, so no normalised-vs-raw pairing applies. See 1. |
| NRM-STD-TEST | not claimed | No normalisation method exists to test. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| choice among several normalisation methods | not found | |
| median or mean centring | not found | |
| quantile normalisation | not found | |
| variance-stabilising normalisation | not found | |
| robust scaling (e.g. z-score with robust estimators) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. All criteria: the tool does not offer normalisation

The part list defines normalisation as "Making intensities comparable across samples". I searched the whole repository (README.md, vignettes/Vignette.Rmd, man/, R/, tests/testthat/, inst/, DESCRIPTION) for any normalisation entry point, and found none:

- The documented pipeline is `run_proteomics_pipeline()`, which the README describes as "import -> missingness filtering -> imputation -> limma testing -> output organization -> (optional) plots and tables" — no normalisation step is listed. The wrapper body confirms this: after import it calls `filter_se_missing()`, then `impute_se()`, then `test_limma_customized()` directly, with no normalisation call between import and testing, and no normalisation parameter among its arguments.
- A case-insensitive search for `normalis|normaliz` over all R, Rmd, md and Rd files matched only two occurrences, neither about intensities: a helper that normalises a model-matrix formula (`.tl_normalize_formula_for_model_matrix()`) and a comment about normalising column names (trimming whitespace) during import.
- Searches for concrete methods (`quantile`, `median centring`, `vsn`, `z-score`, `cyclicloess`, `normalizeBetweenArrays`, `ComBat`, `removeBatchEffect`) found nothing in R/, man/, vignettes/ or tests/; the only `median` hits are imputation fallback statistics, not scaling.
- No test file mentions normalisation (`grep -rni "normalis\|normaliz" src/ProteinBatcher/tests` returned no matches), and the package Imports (data.table, ggplot2, ggrepel, grDevices, grid, limma, methods, S4Vectors) contain no normalisation dependency.

Because the tool neither documents nor implements any normalisation method, the criteria that judge how such methods are documented, unbiased, provenance-preserving and tested are all "not claimed", and all five feature rows are "not found". Note that batch handling does exist in this tool (a `batch` covariate in the design formula and `block_effect` via `duplicateCorrelation`), but that is model-based accounting for batch effects, not intensity normalisation, and belongs to a different part of the part list.

- [README.md, documented pipeline steps](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L26-L31)
- [Step6_Wrapper_Workflow.R, run_proteomics_pipeline signature](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L274-L282)
- [Step6_Wrapper_Workflow.R, pipeline body: filter → impute → limma, no normalisation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L311)
- [test_limma_helpers.R, the only "normalize" code, a formula helper](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/test_limma_helpers.R#L47-L50)
- [Wrapper_Imputation_helpers.R, the other "Normalize" hit, column-name trimming](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L178-L178)
- [DESCRIPTION, imports with no normalisation dependency](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/DESCRIPTION#L23-L38)

# Defects noticed

- none

# Not run

- None: all documentation, source and test files in the repository were searched for normalisation content. The tool itself was not installed or executed, per the skill's ground rules (read-only, source-traced review).