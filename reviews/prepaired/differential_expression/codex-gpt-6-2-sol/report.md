---
title: "prepaired — Differential expression: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unknown / GPT-6)"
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
  harness: Codex version unknown
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: DEA-STD-SPEC
      verdict: "not claimed"
      reason: "The workflow has no differential expression model to specify. See 1."
    - criterion: DEA-STD-OUTPUT
      verdict: "not claimed"
      reason: "The workflow produces processed abundances and correction diagnostics. See 2."
    - criterion: DEA-UNB-MULTIPLE
      verdict: "not claimed"
      reason: "The association tests screen covariates for correction. See 3."
    - criterion: DEA-PRV-INPUT
      verdict: "not claimed"
      reason: "The workflow produces no differential expression result to trace. See 4."
    - criterion: DEA-STD-TEST
      verdict: "not claimed"
      reason: "The workflow has no differential expression model to test. See 5."
    - criterion: DEA-UNC-REPORT
      verdict: "not claimed"
      reason: "The workflow reports association p-values for correction. See 6."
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
  defects:
    - summary: "The adjust_confounders docstring says nonsignificant associations produce NaN for r and p, but the screening code records the computed statistics before assigning correction status."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L641-L645"
    - summary: "The README body points to docs/Manual_alpha_version.pdf, which is absent from the pinned tree. The documentation badge points to the bundled Manual_PrePAIReD.pdf."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L11-L17"
  not_run:
    - "The bundled PDF manual was not inspected because the skill limits inspection to plain read-only commands and provides no PDF text extractor."
    - "Runtime behavior was not checked because the skill prohibits installing or executing the workflow, dependencies, tests and examples."
    - "The local skill revision, Codex version and exact model variant were unavailable in the session metadata."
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

qpda-review, from local plugin.

# Method

- Components cloned: PrePAIReD at `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`
- Commands run, verbatim, with their exit status
  - `cat .agents/skills/qpda-review/SKILL.md` (exit 0)
  - `git init -q src/PrePAIReD` (exit 0)
  - `cat input/scope.json` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -A100 '^.*differential_expression' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (exit 0)
  - `rg -n 'RE1\.0|RE1\.4|RE4\.[2345]|RE7\.[01]' .agents/skills/qpda-review/references/standards/regression.md` (exit 0)
  - `rg -n 'G5\.6' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `sed -n '162,166p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `ls -a` (exit 0)
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` (exit 0)
  - `sed -n '75,115p;185,196p;297,308p' .agents/skills/qpda-review/references/standards/regression.md` (exit 0)
  - `sed -n '503,515p' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `ls -la input` (exit 0)
  - `git -C src/PrePAIReD rev-parse HEAD` (exit 0)
  - `rg --files --hidden -g '!.git' src/PrePAIReD` (exit 0)
  - `rg -in 'differential|limma|lmFit|ttest|t.test|wilcox|anova|p.adjust|bayesian|mixed.effect|volcano' src/PrePAIReD -g '!*.svg' -g '!*.csv' -g '!*.ipynb'` (exit 0)
  - `nl -ba src/PrePAIReD/README.md` (exit 0)
  - `rg -n 'workflow|^process |publishDir|report\(' src/PrePAIReD/nextflow.nf` (exit 0)
  - `rg -in --max-columns 250 'differential|limma|\blmFit\b|\bttest\b|\bt\.test\b|eBayes|contrast|wilcox|anova|p\.adjust|bayesian|mixed.effect|volcano|multipletests' src/PrePAIReD -g '*.md' -g '*.nf' -g '*.R' -g '*.py' -g '*.ipynb'` (exit 0)
  - `rg --files --hidden -g '*test*' -g '!.git' src/PrePAIReD` (exit 0)
  - `sed -n '300,356p;435,493p;507,536p;645,668p;765,810p;1370,1435p' src/PrePAIReD/modules_python/module_correction.py` (exit 0)
  - `rg -n 'covariate_associations|adjust_confound|quant_df.*to_csv|RUN_ALL_MODULES\(' src/PrePAIReD/nextflow.nf src/PrePAIReD/modules_python/module_correction.py` (exit 0)
  - `rg -n '.' src/PrePAIReD/modules_R/README.md src/PrePAIReD/modules_python/README.md src/PrePAIReD/example/README.md src/PrePAIReD/Initialization/README.md -m 28` (exit 0)
  - `rg -n -C 3 'removeBatchEffect|return\(corrected' src/PrePAIReD/modules_R/module_correction.R` (exit 0)
  - `head -n 12 harness.log` (exit 0)
  - `grep -n '^' src/PrePAIReD/modules_python/module_correction.py` (exit 0)
  - `grep -n '^' src/PrePAIReD/modules_R/module_correction.R` (exit 0)
  - `rg -n -C 2 'module_\$|MODULE_SCRIPT|data_\$|RUN_ALL_MODULES\(run_input_ch\)' src/PrePAIReD/nextflow.nf -m 16` (exit 0)
  - `git -C src/PrePAIReD ls-tree -r --name-only HEAD docs` (exit 0)
  - `git -C src/PrePAIReD status --short` (exit 0)
  - `rg -n -m 10 --max-columns 200 'codex_version|model_provider|model_slug' harness.log` (exit 1)
  - `rg -in --max-columns 300 'differential|limma|anova|contrast|bayesian|p.value' src/PrePAIReD/docs -g '*.tsv'` (exit 0)
  - `rg -n -C 4 'corr_df.to_csv|If no significant association|corr_dict\["pval_"|pval < alpha_significance' src/PrePAIReD/modules_python/module_correction.py -m 16` (exit 0)
  - `rg -n -C 4 'targetName|RUN_ALL_MODULES\(run_input_ch\)' src/PrePAIReD/nextflow.nf` (exit 0)
  - `rg -n --max-columns 220 'module_|Normalisation|assert' src/PrePAIReD/example/Example_normalisation.ipynb -m 18` (exit 0)
  - `rg -ni --max-columns 180 'differential|contrast|volcano|ebayes|t.test' src/PrePAIReD/Initialization -g '*.json'` (exit 1)
  - `rg -n -C 4 'get_ids_for_correction\(|return data_processed_df, log_string, corr_df|corr_df\[comment_col\]' src/PrePAIReD/modules_python/module_correction.py -m 14` (exit 0)
  - `nl -ba src/PrePAIReD/docs/Method_description.tsv` (exit 0)
  - `rg -n -C 2 'summari[sz]|MaxLFQ' src/PrePAIReD/modules_R/module_summarisation.R -m 10` (exit 0)
  - `rg -n -m 18 '06_SUMMARISATION|^This repository|Manual_alpha_version|covariate_associations' src/PrePAIReD/README.md` (exit 0)
- Nothing of the tool was installed or executed. All evidence is source-traced. The review searched for tests and read the relevant example notebook source.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD preprocesses proteomics abundance data through filtering, normalisation, imputation, correction and summarisation. Its association tests screen covariates for correction, and its peptide-level models summarise peptide intensities to protein abundances. The pinned workflow provides no documented differential expression entry point, so all six criteria are marked “not claimed”. [Workflow outputs](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L656-L687), [Correction methods](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L22-L25), [Peptide-to-protein methods](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L48-L50)

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| DEA-STD-SPEC | not claimed | The workflow has no differential expression model to specify. See 1. |
| DEA-STD-OUTPUT | not claimed | The workflow produces processed abundances and correction diagnostics. See 2. |
| DEA-UNB-MULTIPLE | not claimed | The association tests screen covariates for correction. See 3. |
| DEA-PRV-INPUT | not claimed | The workflow produces no differential expression result to trace. See 4. |
| DEA-STD-TEST | not claimed | The workflow has no differential expression model to test. See 5. |
| DEA-UNC-REPORT | not claimed | The workflow reports association p-values for correction. See 6. |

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

## 1. DEA-STD-SPEC: Model specification

The README describes a preprocessing workflow. In the R correction module, the optional `Class` metadata factor supplies a design matrix to `limma::removeBatchEffect`, which returns corrected abundance values.

- [Workflow scope](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L11-L15)
- [limma design and return value](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L253-L307)

## 2. DEA-STD-OUTPUT: Model outputs

The R correction entry point writes a corrected abundance table and copies the input mask. The Python correction path writes a covariate association table with association statistics and correction status. The reviewed workflow exposes no differential expression result with coefficients, uncertainty and observation counts.

- [Corrected table and mask](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L236-L249)
- [Association table fields](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L320-L339)
- [Association table export](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1486-L1490)

## 3. DEA-UNB-MULTIPLE: Multiple testing and imputation

`get_ids_for_correction` takes metadata covariates and an optional set of samples to fit. For nominal and ordinal covariates it computes per-feature ANOVA p-values and uses a significance threshold to mark features for correction. The workflow includes imputation as a preprocessing step. The criterion concerns how imputation and multiplicity are handled for differential expression tests, which the workflow does not offer.

- [Association function inputs and purpose](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L279-L318)
- [ANOVA and screening decision](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L435-L493)
- [Workflow steps and outputs](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L656-L685)

## 4. DEA-PRV-INPUT: Result provenance

The documented numbered outputs contain processed abundance tables and preprocessing artifacts. The correction diagnostics are indexed by feature and describe its association with a metadata covariate. There is no differential expression result to associate with a fitted model, contrast and input values.

- [Workflow output layout](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L656-L687)
- [Association table construction](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L477-L508)

## 5. DEA-STD-TEST: Parameter recovery tests

The repository example demonstrates a module call and manual use of normalisation functions. The workflow resolves configured steps to the bundled R or Python modules. The review found no differential expression test suite or model against which to assess exact relationships or parameter recovery.

- [Example purpose](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1-L1)
- [Example normalisation call](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L163-L164)
- [Workflow module lookup](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L1712-L1722)

## 6. DEA-UNC-REPORT: Uncertainty reporting

The ANOVA helper uses degrees of freedom internally to compute a p-value. The association table exposes correlation statistics where available, p-values and decision comments. The regression correction uses fitted coefficients to adjust abundance values. These paths provide no differential expression uncertainty estimates to assess.

- [ANOVA p-value calculation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L393-L407)
- [Association table fields](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L320-L339)
- [Regression fitting and adjustment](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L765-L785)

# Defects noticed

- The adjust_confounders docstring says nonsignificant associations produce NaN for r and p, but the screening code records the computed statistics before assigning correction status. [Documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L641-L645), [Statistics and decision assignment](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L477-L493)
- The README body points to docs/Manual_alpha_version.pdf, which is absent from the pinned tree. The documentation badge points to the bundled Manual_PrePAIReD.pdf. [Documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L11-L17), [Documentation badge](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L5-L6)

# Not run

- The bundled PDF manual was not inspected because the skill limits inspection to plain read-only commands and provides no PDF text extractor.
- Runtime behavior was not checked because the skill prohibits installing or executing the workflow, dependencies, tests and examples.
- The local skill revision, Codex version and exact model variant were unavailable in the session metadata.
