---
title: "prepaired — Technical-effect correction: AI-assisted part review"
author: "Automated review (AI-assisted, pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: technical_effects
  components:
    - name: PrePAIReD
      repository: https://github.com/Ralser-lab/PrePAIReD
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "Primary references are given for harmony, combat, limma and combat_r, but the confounder-adjustment methods (adjust_confounders, adjust_confounders_batchwise) have no primary reference. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "limma preserves the group label via a design matrix and ComBat preserves specified covariates, and the tool does not feed a corrected matrix into a statistical test, so the degrees-of-freedom concern does not arise. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "Each step's data matrix is kept in its own published step folder, so the pre-correction (uncorrected) matrix is retained alongside the corrected matrix. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "No test suite exists in the repository, so correction is not tested against data with a known technical effect (G5.4, G5.6 not met). See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: found
      implementation: "correct_method parameter of the CORRECTION step (module_correction.py: harmony, combat, adjust_confounders, adjust_confounders_batchwise; module_correction.R: limma, combat_r)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1253-L1267, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L253-L308, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L311-L352"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L22-L25, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L41-L42"
    - label: technical effects handled as a model term
      status: not found
    - label: run-order drift correction
      status: found
      implementation: "adjust_confounders / adjust_confounders_batchwise with a continuous acquisition-order covariate (e.g. 'Order' / 'File.Name') supplied via adjust_cols + adjust_cols_dtypes"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L561-L571, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L10"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L86-L87"
  new_features: []
  defects:
    - summary: "The R correction module is named 'module_correction.R' and its entry function is 'batch_correct', but the parameter overview labels the module 'module_batch_correction' and the function 'batchcorrect'."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L173, https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L120"
  not_run:
    - "The binary PDF manual (docs/Manual_PrePAIReD.pdf) was not read; text-based documentation (README, Method_description.tsv, Parameter_Overview.tsv, docstrings) was used instead, because PDF text extraction is outside the read-only commands allowed by the skill."
    - "Nothing of the tool was installed or executed; all evidence is source-traced."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: technical_effects
> Components, each to be cloned at the given version:
> - PrePAIReD: https://github.com/Ralser-lab/PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from the local plugin at `<repository>/skills/qpda-review` (no repository URL known).

# Method

- Components cloned: PrePAIReD at `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`.
- Commands run, verbatim, with their exit status:
  - `git init -q src/prepaired` (exit 0)
  - `git -C src/prepaired fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (exit 0)
  - `git -C src/prepaired checkout -q --detach FETCH_HEAD && git -C src/prepaired rev-parse HEAD` (exit 0; `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`)
  - Read-only inspection: `ls`, `grep`, `nl -ba`, `sed -n`, `find`, `cat`, `git ls-files`.
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

PrePAIReD is a Nextflow preprocessing pipeline whose `05_CORRECTION` step removes technical effects by writing a corrected intensity matrix. It offers several batch-correction methods (Harmony, ComBat, limma, and a regression-based confounder adjustment) and can also correct run-order drift by treating an acquisition-order covariate as a continuous confounder; it does not model a technical factor as a term in an inference model, because the pipeline stops before any statistical test. The documented design protects biology in the limma and ComBat paths and keeps the pre-correction matrix, but two of its correction methods lack a primary reference and the correction is not tested at all.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | Primary references are given for harmony, combat, limma and combat_r, but the confounder-adjustment methods have none. See 1. |
| TEC-UNB-BIOLOGY | ✓ | limma preserves the group label and ComBat preserves covariates; no corrected matrix is fed into a test. See 2. |
| TEC-PRV-RAW | ✓ | The pre-correction matrix is retained in the preceding step folder alongside the corrected matrix. See 3. |
| TEC-STD-TEST | ✗ | No test suite exists, so correction is not tested against a known technical effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [`correct_method` (module_correction.py)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1253-L1267), [`limma` / `combat_r` (module_correction.R)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L253-L352), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L22-L25) |
| technical effects handled as a model term | not found | |
| run-order drift correction | found | [`adjust_confounders` (module_correction.py)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L561-L571), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L86-L87) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. TEC-STD-DOC: primary reference and assumptions per method

The correction methods are enumerated in `docs/Method_description.tsv` under the CORRECTION step. The batch-correction methods carry a method-specific primary reference: harmony cites `https://doi.org/10.1038/s41592-019-0619-0`, combat cites the ComBat Biostatistics paper, limma cites `https://doi.org/10.1093/nar/gkv007`, and combat_r cites the ComBat paper. The two regression-based confounder-adjustment methods, `adjust_confounders` and `adjust_confounders_batchwise`, list `-` in the method-reference column. Their implementation package `sklearn` does have a reference in `docs/Package_references.tsv` (Pedregosa et al., JMLR 2011), but that is a library reference, not a primary reference for the confounder-adjustment statistical approach itself.

G1.0 (list at least one primary reference) is therefore met for the batch-correction methods but not for the confounder-adjustment methods. G1.3 (clarify statistical terminology) is largely met: the `batchcorrect_combat` docstring explains its missing-value and covariate handling, and the `adjust_confounders` docstring spells out each model option and its characteristics. Because not every method carries a primary reference, the criterion is judged ✗.

- [Method_description.tsv CORRECTION rows, reference column](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L22-L25)
- [Method_description.tsv R CORRECTION rows](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L41-L42)
- [Package_references.tsv: sklearn (Pedregosa et al.) and the batch-correction packages](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Package_references.tsv#L7-L12)
- [ComBat docstring: missing-value and covariate assumptions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L100-L124)
- [adjust_confounders docstring: model options and assumptions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L586-L602)

## 2. TEC-UNB-BIOLOGY: protecting biological differences

The R limma path accepts a `Class` parameter and builds a `model.matrix(~0 + Class)` design passed to `removeBatchEffect`, which is documented in the parameter overview as "Group label preserved in limma via design matrix (~0+Class) to avoid removing true biology." The ComBat paths (Python and R) accept `combat_cols_preserve_meta` / `combat_cols_preserve_meta`, documented as covariates to be left untouched or preserved so their effects remain in the data.

The second clause of the criterion (degrees of freedom accounted for when a corrected matrix feeds a test) does not apply: PrePAIReD is a preprocessing workflow whose last step is SUMMARISATION; no differential-expression or other statistical test consumes the corrected matrix inside the pipeline. The README lists `06_SUMMARISATION` as the final step folder and there is no inference step among the modules.

- [limma Class design matrix (module_correction.R)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L290-L301)
- [Parameter overview: limma Class comment](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L175)
- [ComBat preserve-covariate (Python)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L168-L171)
- [ComBat preserve-covariate (R)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L329-L335)
- [README folder structure, final step SUMMARISATION](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L672-L674)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected

The CORRECTION step reads the previous step's data matrix and writes only the corrected matrix (`data_05.tsv`) plus a pass-through mask; it does not emit uncorrected values in the same file. However, the pipeline publishes every step's data matrix into its own numbered step folder, so the pre-correction (uncorrected) matrix from `04_IMPUTATION` (`data_04.tsv`) is retained alongside the corrected matrix written to `05_CORRECTION`. The README documents this per-step folder design.

- [README step folders, each with its own data_<n>.tsv](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L670-L674)
- [README: step folders contain the files produced and copied for that step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L685-L687)
- [nextflow.nf publishes data_<counter>.tsv per step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L682-L687)

## 4. TEC-STD-TEST: correction tested against a known technical effect

No test suite is present. `git ls-files` returns 57 files and none is a test (no `tests/` directory, no pytest/testthat files, no `.github` workflow). The correction step therefore has no correctness tests (G5.4) and no parameter-recovery tests against data with a known technical effect (G5.6). The only bundled example is `example/Example_normalisation.ipynb`, which exercises normalisation, not correction, as the example README states.

- [Example README: only a normalisation example is bundled](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1)
- [README folder structure: no test step among the pipeline steps](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L660-L674)

# Defects noticed

- The R correction module file is `modules_R/module_correction.R` and its entry function is `batch_correct`, but the parameter overview labels the module `module_batch_correction` and the function `batchcorrect`. [Parameter_Overview.tsv L173](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L173) vs [module_correction.R L120](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L120).

# Not run

- The binary PDF manual (`docs/Manual_PrePAIReD.pdf`) was not read; text-based documentation (README, `Method_description.tsv`, `Parameter_Overview.tsv`, and code docstrings) was used instead, because extracting PDF text is outside the read-only commands the skill allows.
- Nothing of the tool was installed or executed; no tests, scripts or build were run. All evidence is source-traced from the checked-out commit.
