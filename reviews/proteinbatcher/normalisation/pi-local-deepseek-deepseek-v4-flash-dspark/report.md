---
title: "proteinbatcher — normalisation: AI-assisted part review"
author: "QPDA reviewer (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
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
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: NRM-STD-DOC
      verdict: "not claimed"
      reason: "The tool documents no normalisation method, so nothing is documented with a primary reference or assumptions. See 1."
    - criterion: NRM-UNB-LABELS
      verdict: "not claimed"
      reason: "The tool does no normalisation, so group labels cannot enter a normalisation step. See 2."
    - criterion: NRM-PRV-RAW
      verdict: "not claimed"
      reason: "The tool does no normalisation, so there are no normalised vs unnormalised values to keep alongside each other. See 3."
    - criterion: NRM-STD-TEST
      verdict: "not claimed"
      reason: "There is no normalisation method to test for correctness, so no normalisation tests exist. See 4."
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
    - "The package was not installed, its dependencies were not installed, and no code, test, example or vignette was executed. All evidence is source-traced by reading, per the skill's read-only rule."
    - "No normalisation entry point, method or test was found; because the part is absent, no normalisation output object could be inspected beyond the absence noted above."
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

qpda-review, from local plugin (`<repository>/skills/qpda-review`).

# Method

- Components cloned: ProteinBatcher at `ffbf19397bf870f036fd6920889c236a320c6e35` (verified `git rev-parse HEAD`).
- Commands run, verbatim, with their exit status:
  - `cd <run-dir> && mkdir -p src && git init -q src/ProteinBatcher && git -C src/ProteinBatcher fetch -q --depth 1 https://github.com/bioc/ProteinBatcher ffbf19397bf870f036fd6920889c236a320c6e35 && git -C src/ProteinBatcher checkout -q --detach FETCH_HEAD && git -C src/ProteinBatcher rev-parse HEAD` — exit 0, output `ffbf19397bf870f036fd6920889c236a320c6e35`
  - `ls -la src/ProteinBatcher` — exit 0
  - `grep -rniE "normaliz|normalis|normalise|quantile|median center|mean center|center|centering|scale|robust|z-score|zscore|vsn|variance.stabil" --include="*.R" --include="*.md" --include="*.Rd" .` — exit 0
  - `grep -rniE "normaliz|normalis|quantile|cyclic|loess|rma|rowSums|colSums|colMedians|scale|center|variance stabil" --include="*.R" --include="*.md" --include="*.Rd" --include="*.Rmd" . | grep -viE "scale_color|scale_fill|scale_x|scale_y|geom_|ggplot|scale_"` — exit 0
  - `find . -path ./.git -prune -o -type f -print | xargs grep -liE "normaliz|normalis|quantile|cyclic|loess|TMM|library size|rowSums|colSums|colMeans|colMedians|z-score|zscore" 2>/dev/null` — exit 0
  - `head -1 inst/extdata/2024MK017_HaCaT_Stimulation_1to24_Astral_report.pg_matrix.tsv | tr '\t' '\n' | grep -iE "normaliz|quantile|zscore|TMM"` — exit 1 (no matching header)
  - `nl -ba NAMESPACE | sed -n '1,25p'` — exit 0
  - `nl -ba R/Step6_Wrapper_Workflow.R | sed -n '280,350p'` — exit 0
  - `nl -ba vignettes/Vignette.Rmd | sed -n '1,45p'` — exit 0
  - `nl -ba README.md | sed -n '1,60p'` — exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

ProteinBatcher is a downstream wrapper for label-free proteomics whose documented pipeline is import → missingness filtering → imputation → limma differential testing → output organization → (optional) plots. It does not implement or document any normalisation of intensities across samples: there is no normalisation function in the package's exported API, no normalisation step in `run_proteomics_pipeline()`, and no mention of a normalisation method anywhere in the README, vignette or man pages. Accordingly every normalisation feature row is "not found" and every normalisation criterion is "not claimed".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| NRM-STD-DOC | not claimed | The tool documents no normalisation method, so nothing is documented with a primary reference or assumptions. See 1. |
| NRM-UNB-LABELS | not claimed | The tool does no normalisation, so group labels cannot enter a normalisation step. See 2. |
| NRM-PRV-RAW | not claimed | The tool does no normalisation, so there are no normalised vs unnormalised values to keep alongside each other. See 3. |
| NRM-STD-TEST | not claimed | There is no normalisation method to test for correctness, so no normalisation tests exist. See 4. |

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
| *(none)* | |

# Details

## 1. NRM-STD-DOC: normalisation not offered, so no method to document

The package's exported API consists of `.pp_organize_effects`, `filter_se_missing`, `impute_se`, `plot_deregulogram`, `plot_volcano_customized`, `run_proteomics_pipeline` and `test_limma_customized`; there is no normalisation function among them. The documented pipeline (`run_proteomics_pipeline`) lists exactly the steps import → filter → impute → limma → organise → plots, with no normalisation step. The primary documentation states the workflow is "filtering → imputation → differential abundance testing → effect organization → visualization", and the README lists the core features as missingness-based filtering, mean/LDV imputation, flexible multi-variable designs, correlation-aware models and standardised output objects — none of which is a normalisation method. Because no normalisation method is claimed, the standard to document a method with a primary reference and its assumptions (G1.0, G1.3) does not apply.

- [Exported API (no normalisation function)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/NAMESPACE#L3-L9)
- [Pipeline steps in `run_proteomics_pipeline()`](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L283-L350)
- [Vignette: workflow sequence, no normalisation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L21-L27)
- [README: core features, no normalisation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/README.md#L24-L31)

## 2. NRM-UNB-LABELS: no normalisation step for group labels to enter

Because the pipeline has no normalisation stage, there is no code path in which condition/group labels could influence a normalisation across samples. The only group-aware preprocessing in the tool is `filter_se_missing()` (per-condition missingness filtering) and `impute_se()` (within-condition mean and left-censored imputation), both of which belong to the filtering and missing-values parts, not to normalisation. The criterion about documenting the consequence of group-aware normalisation therefore does not apply.

- [Group-aware filtering and imputation are the only group-aware preprocessing](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step1_Filter_Imputation.R#L130-L142)
- [Pipeline calls only filter and impute before the model](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Step6_Wrapper_Workflow.R#L291-L301)

## 3. NRM-PRV-RAW: no normalised values exist to keep with unnormalised ones

There is no normalisation method, so the pipeline never produces a normalised matrix in addition to the input. The only before/after comparison the tool writes is the imputation before/after table (`HaCaT_Imputation_before.csv` / `HaCaT_Imputation_after.csv`), which documents the imputation step, not a normalisation. The criterion about keeping unnormalised values alongside normalised ones is therefore not applicable.

- [Imputation before/after is written, not normalisation](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L253-L268)
- [Vignette describes imputation before/after tables](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/vignettes/Vignette.Rmd#L302-L304)

## 4. NRM-STD-TEST: no normalisation method to test

There are no normalisation tests because there is no normalisation code. A search of the test suite for normalisation terms returned nothing; the tests cover filtering, imputation, limma testing, output organisation, plotting and the workflow wrapper. The standard requiring correctness tests with a fixed seed (G5.4, G5.5) is not applicable to a part the tool does not offer.

- [Test files present (no normalisation test)](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/tests/testthat/test-impute_se.R#L1-L10)
- [Search of the repository for normalisation terms returns only column-name/formula normalisation and log-scale notes](https://github.com/bioc/ProteinBatcher/blob/ffbf19397bf870f036fd6920889c236a320c6e35/R/Wrapper_Imputation_helpers.R#L178-L180)

# Defects noticed

none

# Not run

- The package was not installed, its dependencies were not installed, and no code, test, example or vignette was executed. All evidence is source-traced by reading, per the skill's read-only rule.
- No normalisation entry point, method or test was found; because the part is absent, no normalisation output object could be inspected beyond the absence noted above.
