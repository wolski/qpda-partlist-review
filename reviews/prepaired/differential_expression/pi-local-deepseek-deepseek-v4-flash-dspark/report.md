---
title: "prepaired — Differential expression: AI-assisted part review"
author: "AI-assisted review (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: differential_expression
  components:
    - name: PrePAIReD
      repository: https://github.com/Ralser-lab/PrePAIReD
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "not claimed"
      reason: "The tool offers no differential-expression model whose specification could be returned. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "not claimed"
      reason: "No differential-expression coefficients, errors, or observation counts are produced. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "not claimed"
      reason: "No differential-expression multiple-testing adjustment is performed or documented. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "not claimed"
      reason: "No differential-expression result links model, contrast and input values. See 4."
    - criterion: DEA-STD-TEST
      verdict: "not claimed"
      reason: "No differential-expression model is tested for parameter recovery. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "not claimed"
      reason: "No uncertainty is reported for a differential-expression estimate. See 6."
  features:
    - label: differential-expression testing
      status: "not found"
    - label: moderated t-test (limma or equivalent)
      status: "not found"
    - label: linear or mixed-effects models
      status: "not found"
    - label: peptide-level models
      status: "not found"
    - label: Bayesian models
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "No differential-expression functionality exists to exercise; the tool's code was never installed, run or tested, per the ground rules."
    - "The manual PDF (docs/Manual_PrePAIReD.pdf) was converted to text with pdftotext for reading; its page numbering cannot be pinned to a GitHub blob line, so it is cited as a repository file but not with #L anchors."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: differential_expression
> Components, each to be cloned at the given version:
> - PrePAIReD: https://github.com/Ralser-lab/PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from the local plugin at `<repository>/skills/qpda-review` (references in `references/partlist.md`, `references/report-template.md`, `references/standards/`). No commit for the skill is available; it was read from the working tree.

# Method

- Components cloned: PrePAIReD at `5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (`git rev-parse HEAD`).
- Commands run, verbatim:
  - `git init -q src/PrePAIReD` — exit 0
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` — exit 0
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` — exit 0
  - `git -C src/PrePAIReD rev-parse HEAD` — exit 0 (printed `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`)
  - Read-only inspection only: `find`, `ls`, `grep`, `rg`, `nl -ba`, `awk`, `sed -n`, `wc`, and `pdftotext docs/Manual_PrePAIReD.pdf /tmp/prepaired_manual.txt`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced. No files in the cloned repository were modified.

# Headline

PrePAIReD is a Nextflow-based preprocessing workflow for MS-based bottom-up proteomics data, whose documented modules are filtering (long and wide), normalisation, imputation, technical-effect correction, and summarisation. It ends at a summarised protein intensity matrix and a quality-assessment figure set; there is no differential-expression testing step, no statistical model for condition contrasts, and no differential-abundance inference. The part is therefore not offered: every criterion is `"not claimed"` and every feature row `"not found"`.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | not claimed | No differential-expression model exists whose specification could be returned. See 1. |
| DEA-STD-OUTPUT | not claimed | No differential-expression coefficients, errors, or observation counts are produced. See 2. |
| DEA-UNB-MULTIPLE | not claimed | No differential-expression multiple-testing adjustment is performed or documented. See 3. |
| DEA-PRV-INPUT | not claimed | No differential-expression result links model, contrast and input values. See 4. |
| DEA-STD-TEST | not claimed | No differential-expression model is tested for parameter recovery. See 5. |
| DEA-UNC-REPORT | not claimed | No uncertainty is reported for a differential-expression estimate. See 6. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | not found | |
| moderated t-test (limma or equivalent) | not found | |
| linear or mixed-effects models | not found | |
| peptide-level models | not found | |
| Bayesian models | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| *(none)* | |

# Details

## 1. DEA-STD-SPEC: no differential-expression model specification

The criterion asks whether the model specification and its assumptions are documented and returned with the results. PrePAIReD does not fit any differential-abundance model. The repository describes itself as a "preprocessing workflow" (README line 13) and the documented pipeline runs exactly six steps: `01_FILTERING_LONG`, `02_FILTERING_WIDE`, `03_NORMALISATION`, `04_IMPUTATION`, `05_CORRECTION`, `06_SUMMARISATION` (README lines 663-674). The module catalogue in `docs/Method_description.tsv` lists only NORMALISATION, SUMMARISATION, FILTERING_LONG, FILTERING_WIDE, CORRECTION and IMPUTATION methods — there is no DE module, no contrast/design specification, and no model term for a biological condition. Consequently there is no model specification to return, so the criterion is not claimed.

- [PrePAIReD README, "preprocessing workflow" and six-step folder structure](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L13)
- [PrePAIReD README, six-step folder structure](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L663-L674)
- [Method description module catalogue](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L1-L49)

## 2. DEA-STD-OUTPUT: no differential-expression results

The criterion asks that results include coefficients, their standard errors or confidence intervals, and the number of observations per feature. PrePAIReD produces no such output. Its result generation (`modules_python/report.py`) assembles a PDF from per-step figures and method documentation cards; it never computes a DE statistic. The modules that do fit models (`module_correction`, R and Python) fit them to regress out technical confounders, and the summarisation module fits a robust linear model per protein to roll precursors up to a protein intensity — neither is a test of abundance differences between conditions, and neither reports coefficients, standard errors or per-feature observation counts for a contrast.

- [Report generator builds a figure/method PDF, no DE statistics](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/report.py#L529-L739)
- [Correction module: confounder regression, not condition testing](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L757-L772)

## 3. DEA-UNB-MULTIPLE: no multiple-testing control for DE statistics

The criterion asks whether multiple testing is controlled and documented, and whether the influence of imputed values on test statistics is documented, in this part. PrePAIReD performs no differential-expression testing, so there is no family of DE test statistics to control and no DE-specific multiple-testing adjustment. The p-values that do appear in the codebase are association p-values used inside the correction module (to decide which confounders are significant) and correlation p-values in the quality-assessment module; these are not differential-expression tests and no multiple-testing correction for DE is documented.

- [Correction module: per-feature confounder association p-values](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L339)
- [Quality-assessment module: correlation p-values](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_quality_assessment.py#L394)

## 4. DEA-PRV-INPUT: no DE result links model, contrast and input values

The criterion asks that each result links to the model, the contrast and the input values that produced it. PrePAIReD has no differential-expression result object. Its outputs are the processed (filtered, normalised, imputed, corrected, summarised) matrices and a QA figure set, with provenance tracked at the preprocessing level (masks, id mapping, step logs). There is no contrast, no DE model and therefore no DE result that could carry such a link.

- [PrePAIReD README, outputs include masks, id_mapping and step logs, no DE results](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L663-L676)

## 5. DEA-STD-TEST: no DE model is tested for parameter recovery

The criterion asks that models be tested with exact or simulated relationships and parameter recovery. PrePAIReD ships no test suite at all (there is no `tests/`, no `test_*.py` or `test-*.R` files in the tree), and, because there is no differential-expression model, there is no parameter-recovery test for one. The repository's only example is a normalisation notebook (`example/Example_normalisation.ipynb`), which does not test a DE model.

- [modules_python README: collection of modules, no test suite](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/README.md#L1)
- [Only shipped example is a normalisation notebook](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1)

## 6. DEA-UNC-REPORT: no uncertainty for a DE estimate

The criterion asks whether reported uncertainty (standard errors, degrees of freedom, confidence intervals) is calibrated and documented, not only p-values. PrePAIReD reports no differential-abundance estimate and therefore no associated uncertainty. The summarisation module reports protein intensities but no per-contrast uncertainty, and the correction module's linear models are used to remove technical effects rather than to report effect sizes for biological contrasts.

- [Python summarisation: top-N precursors pooled into a protein intensity](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_summarisation.py#L84-L110)
- [R summarisation: robust linear model per protein, no DE contrast](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_summarisation.R#L216-L261)

# Defects noticed

- none

# Not run

- No differential-expression functionality exists to exercise; the tool's code was never installed, run or tested, per the ground rules.
- The manual PDF (`docs/Manual_PrePAIReD.pdf`) was converted to text with `pdftotext` for reading; its page numbering cannot be pinned to a GitHub blob line, so it is cited as a repository file but not with `#L` anchors.
