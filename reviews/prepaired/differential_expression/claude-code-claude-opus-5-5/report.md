---
title: "prepaired — Differential expression: AI-assisted part review"
author: "witold (AI-assisted, claude-code unknown / claude-opus-5-5)"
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
  harness: claude-code unknown
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "not claimed"
      reason: "PrePAIReD is a preprocessing pipeline and offers no differential-expression model. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "not claimed"
      reason: "No differential-expression results are produced. See 1."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "not claimed"
      reason: "No between-condition testing is offered; the only per-feature tests screen covariates for confounder correction. See 1."
    - criterion: DEA-PRV-INPUT
      verdict: "not claimed"
      reason: "No differential-expression results exist to link to models or contrasts. See 1."
    - criterion: DEA-STD-TEST
      verdict: "not claimed"
      reason: "No differential-expression model is offered to be tested. See 1."
    - criterion: DEA-UNC-REPORT
      verdict: "not claimed"
      reason: "No effect sizes or their uncertainty are reported for condition contrasts. See 1."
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
    - "Only the table of contents and overview (pages 1-4) of docs/Manual_PrePAIReD.pdf were read; its chapter list (Modules 5.3-5.8: filtering, normalisation, imputation, correction, summarisation; Evaluation) contains no differential-expression chapter, and the Evaluation chapter (pp. 76-106) was not read in full."
    - "Harness version could not be determined without running commands outside the allowed set."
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

qpda-review, from local plugin (qpda-partlist-review) at unknown commit.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD && git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4 && git -C src/PrePAIReD checkout -q --detach FETCH_HEAD && git -C src/PrePAIReD rev-parse HEAD` (0)
  - `find src/PrePAIReD -not -path "*/.git/*" -type f` (0)
  - `grep -rniE "differential|limma|t-test|ttest|p.value|pvalue|p_value|fdr|benjamini|lmFit|eBayes|mixed|lme4|anova|contrast|fold.change|statsmodels|wilcox" src/PrePAIReD --include=... -l` (0)
  - `grep -rniEo ".{0,80}(differential|limma|t-test|ttest|pvalue|p_value|fdr|benjamini|lmFit|eBayes|lme4|anova|contrast|fold.change|wilcox|statistical test).{0,80}" src/PrePAIReD/modules_python src/PrePAIReD/modules_R src/PrePAIReD/README.md src/PrePAIReD/Initialization src/PrePAIReD/docs/Method_description.tsv src/PrePAIReD/nextflow.nf src/PrePAIReD/REPRODUCIBILITY.md src/PrePAIReD/example/README.md` (0)
  - `nl -ba src/PrePAIReD/README.md | head -80` (0)
  - `grep -nE "^process|^workflow|module_|\.py|\.R" src/PrePAIReD/nextflow.nf` (0)
  - `sed -n 260,360p src/PrePAIReD/modules_python/module_correction.py` (0); `sed -n 630,680p ...module_correction.py` (0)
  - `cut -f2,3 src/PrePAIReD/Initialization/Parameter_Overview.tsv | sort -u` (0)
  - `grep -niE "step|module" src/PrePAIReD/README.md` (0); `sed -n 640,690p src/PrePAIReD/README.md` (0)
  - Read of `docs/Manual_PrePAIReD.pdf` pages 1-4
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD is a preprocessing workflow (filtering, normalisation, imputation, correction, summarisation) and does not offer differential-expression testing between conditions. Its only per-feature hypothesis tests (ANOVA / correlation in the correction module) select features associated with covariates for confounder adjustment and do not produce condition contrasts. All criteria are therefore "not claimed" and all feature rows "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | not claimed | PrePAIReD is a preprocessing pipeline and offers no differential-expression model. See 1. |
| DEA-STD-OUTPUT | not claimed | No differential-expression results are produced. See 1. |
| DEA-UNB-MULTIPLE | not claimed | No between-condition testing is offered; the only per-feature tests screen covariates for confounder correction. See 1. |
| DEA-PRV-INPUT | not claimed | No differential-expression results exist to link to models or contrasts. See 1. |
| DEA-STD-TEST | not claimed | No differential-expression model is offered to be tested. See 1. |
| DEA-UNC-REPORT | not claimed | No effect sizes or their uncertainty are reported for condition contrasts. See 1. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| differential-expression testing | not found | |
| moderated t-test (limma or equivalent) | not found | |
| linear or mixed-effects models | not found | |
| peptide-level models | not found | |
| Bayesian models | not found | |

New features (no row yet):

none

# Details

## 1. All DEA criteria: the tool does not offer differential expression

The README describes PrePAIReD as "a Nextflow-based preprocessing workflow" and its documented output folder structure contains only the steps FILTERING_LONG, FILTERING_WIDE, NORMALISATION, IMPUTATION, CORRECTION and SUMMARISATION; the extra per-step files listed are normalisation factors, imputation procedures and covariate associations, with no result table of condition contrasts. The parameter catalogue (`Initialization/Parameter_Overview.tsv`) lists only the modules module_filtering_long/wide, module_normalization, module_imputation, module_correction/module_batch_correction, module_summarisation, module_helper and module_quality_assessment. The manual's table of contents (pp. 1-3) likewise lists only those modules plus an Evaluation chapter. The module files present in `modules_python/` and `modules_R/` match these steps; none implements a differential-expression test.

Searches for `differential`, `t-test`, `eBayes`, `lmFit`, `fdr`, `benjamini`, `contrast`, `wilcox` and `lme4` found no differential-expression code. `limma` is used only for `removeBatchEffect` (batch correction) and normalisation (`normalizeVSN`, `normalizeCyclicLoess`). The only per-feature hypothesis tests are in `get_ids_for_correction`, which tests association of each feature with user-chosen covariates (ANOVA, point-biserial, Spearman, Pearson) to decide which features to adjust in confounder correction; this is part of technical-effect correction, not testing of abundance differences between conditions, and returns no condition contrasts. Every criterion of this part therefore concerns a capability the tool does not offer.

- [README: tool described as a preprocessing workflow](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L11-L15)
- [README: output folder structure, steps and extra per-step files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L658-L685)
- [get_ids_for_correction: covariate association tests used to select features for confounder correction](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L279-L290)
- [get_ids_for_correction: tests per covariate data type](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L346-L352)
- [limma used only for batch correction (removeBatchEffect)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L253-L265)

# Defects noticed

- none

# Not run

- Only the table of contents and overview (pages 1-4) of `docs/Manual_PrePAIReD.pdf` were read; its chapter list contains no differential-expression chapter, and the Evaluation chapter (pp. 76-106) was not read in full.
- Harness version could not be determined without running commands outside the allowed set.
