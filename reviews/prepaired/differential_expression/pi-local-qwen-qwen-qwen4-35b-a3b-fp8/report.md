---
title: "prepaired — Differential expression: AI-assisted part review"
author: "qpda part review (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "not claimed"
      reason: "The tool is a preprocessing workflow and performs no differential-expression testing. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "not claimed"
      reason: "No testing step exists, so no test results with coefficients or standard errors are produced. See 1."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "not claimed"
      reason: "No test statistics are produced in this tool, so there is no multiple testing or imputation influence on test statistics to control or document. See 1."
    - criterion: DEA-PRV-INPUT
      verdict: "not claimed"
      reason: "No result objects link to models or contrasts because no models or contrasts are fitted. See 1."
    - criterion: DEA-STD-TEST
      verdict: "not claimed"
      reason: "No differential-expression model exists to be tested against known or simulated relationships. See 1."
    - criterion: DEA-UNC-REPORT
      verdict: "not claimed"
      reason: "No reported uncertainty from a differential-expression model exists. See 1."
  features:
    - label: "differential-expression testing"
      status: "not found"
    - label: "moderated t-test (limma or equivalent)"
      status: "not found"
    - label: "linear or mixed-effects models"
      status: "not found"
    - label: "peptide-level models"
      status: "not found"
    - label: "Bayesian models"
      status: "not found"
  new_features: []
  defects: []
  not_run:
    - "docs/Manual_PrePAIReD.pdf is a binary PDF and was not read; its coverage of differential expression could not be checked directly. The repository's method catalogue (docs/Method_description.tsv) and parameter dictionaries list only the six preprocessing steps, which is consistent with the absence of a differential-expression part."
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

qpda-review, from local plugin at <repository>/skills/qpda-review.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD` — 0
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` — 0
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` — 0
  - `git -C src/PrePAIReD rev-parse HEAD` — 0 (printed 5269d1639d8ce5c39d3073b47224da1f4b5d1df4)
  - `find src/PrePAIReD -type f -not -path '*/.git/*' | sort` — 0
  - `grep -rniE 'differential|diff_express|DE analysis|DEA' ...`, `grep -rniE 't[ ._-]?test|scipy\.stats|statsmodels|lmer|lm\(|anova|regress|bayes|wilcox|mann|p_value|pvalue|log2fc|fold_change|...' ...`, `grep -niE 'limma|removeBatch|lmFit|eBayes|topTable' ...`, plus targeted `grep -n`, `nl -ba`, `sed -n`, `cut`, `head` inspections of README.md, nextflow.nf, nextflow.config, docs/Method_description.tsv, Initialization/dict_flags.json, Initialization/parameter_generation.py, modules_python/*.py, modules_R/*.R — all exit 0
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD is a Nextflow-based preprocessing workflow for bottom-up proteomics data whose pipeline consists of exactly six steps — long-format filtering, wide-format filtering, normalisation, imputation, batch/confounder correction and summarisation. It performs no differential-expression testing: there is no statistical testing module, no contrast or hypothesis-testing entry point, and no test output of any kind. Every criterion of the Differential expression part is therefore "not claimed" and every feature row "not found".

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | not claimed | The tool is a preprocessing workflow and performs no differential-expression testing. See 1. |
| DEA-STD-OUTPUT | not claimed | No testing step exists, so no test results with coefficients or standard errors are produced. See 1. |
| DEA-UNB-MULTIPLE | not claimed | No test statistics are produced, so there is no multiple testing to control or imputation influence on test statistics to document. See 1. |
| DEA-PRV-INPUT | not claimed | No result objects link to models or contrasts because no models or contrasts are fitted. See 1. |
| DEA-STD-TEST | not claimed | No differential-expression model exists to be tested against known or simulated relationships. See 1. |
| DEA-UNC-REPORT | not claimed | No reported uncertainty from a differential-expression model exists. See 1. |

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
| none | |

# Details

## 1. Scope of the tool: no differential-expression part

PrePAIReD describes itself as "a **Nextflow-based preprocessing workflow** for MS-based bottom-up proteomics data" ([README.md#L13](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L13)). The documented folder structure of a completed run contains exactly six numbered step folders — `01_FILTERING_LONG`, `02_FILTERING_WIDE`, `03_NORMALISATION`, `04_IMPUTATION`, `05_CORRECTION`, `06_SUMMARISATION` — and no testing or statistics step ([README.md#L658-L674](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L658-L674)). The parameter generator accepts only these six step names as valid start points for a (re)run ([parameter_generation.py#L483](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/parameter_generation.py#L483)), and the method catalogue `docs/Method_description.tsv` lists methods only under those six step names.

A keyword search across all documentation and source (`differential`, `DEA`, `t-test`, `scipy.stats`, `statsmodels`, `lm(`, `lmer`, `anova`, `regress`, `bayes`, `wilcox`, `p_value`, `fold_change`, `contrast`, `fdr`, `p-adj`) found no differential-expression entry point. The only statistical modelling in the repository is: (a) a statsmodels binomial GLM inside the imputation module that models precursor completeness over abundance to classify the missingness mechanism (high- vs low-abundance) — a missingness diagnostic, not abundance testing ([module_imputation.py#L177-L194](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L177-L194)); and (b) `limma::removeBatchEffect`, used in the correction module purely for batch correction, not for moderated testing ([module_correction.R#L253-L267](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L253-L267)).

Because the tool does not claim the Differential expression part at all, all six criteria are "not claimed" and all five feature rows are "not found".

- [README.md#L13](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L13)
- [README.md#L658-L674](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L658-L674)
- [parameter_generation.py#L483](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/parameter_generation.py#L483)
- [module_imputation.py#L177-L194](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L177-L194)
- [module_correction.R#L253-L267](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L253-L267)

# Defects noticed

- none

# Not run

- docs/Manual_PrePAIReD.pdf is a binary PDF and was not read; its coverage of differential expression could not be checked directly. The repository's method catalogue (docs/Method_description.tsv), parameter dictionaries (Initialization/dict_flags.json) and the six-step workflow definition are consistent with the absence of a differential-expression part, but the manual itself was not inspected.
- Nothing else was left unchecked; the tool does not claim this part, so no implementation or test files exist for it to review.