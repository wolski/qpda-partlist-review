---
title: "prepaired — Technical-effect correction: AI-assisted part review"
author: "QPDA part-list maintainers (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "Batch methods (harmony, ComBat, limma, ComBat-R) carry primary references, but the confounder-adjustment methods are documented with no reference at all. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✓"
      reason: "Correction steps take explicit biological-protection options (ComBat preserve/adjust covariates, limma design matrix) and only remove effects the user names. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "Each pipeline step writes its own output file, so the uncorrected predecessor matrix is kept on disk alongside the corrected one, and quality assessment plots origin vs processed. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "The repository contains no test suite at all; correction is not tested against data with a known technical effect. See 4."
  features:
    - label: "technical effects handled as a corrected matrix"
      status: "found"
      implementation: "CORRECTION pipeline step, selected by correct_method: harmony, combat, adjust_confounders, adjust_confounders_batchwise (Python) and limma, combat_r (R)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1250-L1269 and https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L227-L233"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L22-L25 and https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L661-L674"
    - label: "technical effects handled as a model term"
      status: "not found"
    - label: "run-order drift correction"
      status: "found"
      implementation: "adjust_confounders / adjust_confounders_batchwise with a run-order column (e.g. \"Order\") supplied as a continuous covariate in adjust_cols; the module docstrings label these functions \"drift correction\" and the parameter documentation uses \"Order\" as the example covariate"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L561-L566 and https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L86-L87"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L86-L87 and https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1-L19"
  new_features: []
  defects:
    - summary: "README links three times to docs/Manual_alpha_version.pdf, but the repository contains docs/Manual_PrePAIReD.pdf instead"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17-L17"
    - summary: "adjust_confounders docstring claims features are skipped when metadata groups contain fewer than 5 samples, but the code enforces 10x the number of covariates (get_min_samples)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L661-L661"
    - summary: "Quality-assessment PCA branch compares correct_method against upper-case names (\"LIMMA_R\", \"COMBAT_R\", \"HARMONY_R\") that the parameter schema never produces (values are lower-case \"limma\", \"combat_r\"), so that branch is dead code"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_quality_assessment.py#L3292-L3299"
  not_run:
    - "docs/Manual_PrePAIReD.pdf is a binary PDF; its text could not be inspected with the read-only text tools, so documentation claims that appear only in the manual were not checked."
    - "example/Example_normalisation.ipynb was not examined in detail (it concerns the NORMALISATION step, not CORRECTION)."
    - "No pipeline run, test or reproduction was performed, per the review rules; all evidence is source-traced."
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

qpda-review, from local plugin (skills/qpda-review under <repository>).

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD` (0)
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (0)
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` (0)
  - `git -C src/PrePAIReD rev-parse HEAD` (0)
  - plus read-only `ls`, `grep`, `rg`, `find`, `nl`, `sed -n`, `head`, `file`, `wc` inspections (all 0)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD handles technical effects exclusively through a dedicated CORRECTION pipeline step that writes a corrected intensity matrix: batch correction with Harmony, ComBat (Python and R/sva), limma::removeBatchEffect, and a custom per-feature confounder-regression adjustment (optionally per batch). The design keeps the uncorrected matrix on disk and offers explicit options to protect biological covariates, but the repository contains no tests at all, the confounder-adjustment methods are documented without any reference, and there is no model-term route because the tool performs no downstream inference; run-order drift is addressed only through the generic covariate-adjustment mechanism, whose documentation uses "Order" as its example covariate.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | harmony, combat, limma and combat_r have primary references in Method_description.tsv, but adjust_confounders and adjust_confounders_batchwise have "-" as reference and no equivalent-algorithm pointer; assumptions are only partly documented. See 1. |
| TEC-UNB-BIOLOGY | ✓ | ComBat preserve/adjust covariate lists and the limma design-matrix option protect named biological factors inside the correction; group labels enter the step only when the user names them. See 2. |
| TEC-PRV-RAW | ✓ | Per-step output files keep the uncorrected predecessor matrix alongside the corrected one, and the quality-assessment module plots data_origin vs data_processed for the CORRECTION step. See 3. |
| TEC-STD-TEST | ✗ | No test suite exists in the repository; nothing tests correction against data with a known technical effect. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [CORRECTION step, correct_method dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1250-L1269), [R batch_correct switch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L227-L233), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L22-L25) |
| technical effects handled as a model term | not found | |
| run-order drift correction | found | [adjust_confounders (docstring: "drift correction")](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1-L19), [adjust_cols parameter with "Order" example](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L86-L87), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L86-L87) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| none | |

# Details

## 1. TEC-STD-DOC: references and assumptions per correction method

The CORRECTION step offers six methods. In `docs/Method_description.tsv`, the four batch methods carry primary literature references: harmony (doi 10.1038/s41592-019-0619-0), combat (doi 10.1093/biostatistics/article/8/1/118/252073), limma (doi 10.1093/nar/gkv007) and combat_r (same ComBat reference). However, `adjust_confounders` and `adjust_confounders_batchwise` — the custom per-feature regression adjustment that is one of the two main routes for arbitrary technical covariates — have "-" in the Reference column, and neither the table nor the module docstring points to an equivalent published algorithm, although the implementation is a standard feature-wise linear/robust/local regression on metadata covariates. G1.0 asks each method to list at least one primary reference; G1.0's second case (an implementation of a new method) still expects "the most suitable reference for equivalent algorithms or implementations". Assumption documentation is also uneven: the ComBat function documents missing-value handling, one-hot encoding and fit-sample selection in its docstring, and limma documents its design-matrix option, but the empirical-Bayes assumptions of ComBat and the association-test assumptions of the confounder adjustment (minimum-sample rule of thumb, per-dtype tests) live only in code docstrings, and the README itself barely mentions correction (only the output folder structure). The criterion is therefore not met: half of the methods lack any reference.

- [Method_description.tsv, CORRECTION rows](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L22-L25)
- [Method_description.tsv, R CORRECTION rows](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L41-L42)
- [module_correction.py header, method list](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1-L19)
- [batchcorrect_combat docstring, assumptions and notes](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L115-L149)

## 2. TEC-UNB-BIOLOGY: protection of biological differences

Group (biological) labels enter the CORRECTION step only where the user names them, and the design provides explicit mechanisms to keep them out of the removal. Python ComBat separates `cov_preserve_list` ("covariate columns to be left untouched during correction") from `combat_cols_adjust_meta` ("covariate columns to correct for"), so biological covariates can be declared and protected while batches are removed; the docstring states that preserved covariates are not affected. In R, `batchcorrect_limma` accepts a `Class` metadata column and builds `model.matrix(~0 + Class)` as the `design` argument of `limma::removeBatchEffect`; `Parameter_Overview.tsv` documents this as "Group label preserved in limma via design matrix (~0+Class) to avoid removing true biology". R ComBat similarly builds its `mod` matrix from `combat_cols_preserve_meta` ("Variables to preserve in ComBat model so their effects remain in the data"). The confounder adjustment only regresses out covariates the user lists in `adjust_cols` and only for features with a significant association, so biology is removed only if the user explicitly asks for it. Regarding degrees of freedom: PrePAIReD performs no statistical inference itself — its pipeline ends at summarisation — so the corrected matrix feeds testing outside the tool, and the tool's answer to that concern is the documented preserve/design options rather than a degrees-of-freedom bookkeeping; within this part, the protection design is present and documented. One caveat noted, not verdict-changing: the protection options default to unset (`combat_cols_preserve_meta` and `Class` default to None), so protection depends on user configuration.

- [batchcorrect_combat docstring: preserve/adjust covariate lists](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L115-L149)
- [Parameter_Overview.tsv: combat preserve/adjust parameters](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L79-L83)
- [module_correction.R: limma Class design matrix](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L281-L302)
- [Parameter_Overview.tsv: Class design-matrix documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L173-L178)

## 3. TEC-PRV-RAW: uncorrected values kept alongside corrected ones

The pipeline writes one output file per step: the folder-structure example in the README shows separate step folders `04_IMPUTATION/`, `05_CORRECTION/` and `06_SUMMARISATION/`, each with its own `data_NN.tsv`. The correction module writes its result as a new file via `helper.close_module` (Python) or `write_tsv_pd` to `data_<counter>.tsv` (R) while passing the input mask through unchanged, so the uncorrected predecessor matrix remains on disk untouched. The quality-assessment module makes this pairing operational: for the CORRECTION step it loads `data_origin` (the previous step's file) and `data_processed` and plots them side by side — PCA before/after correction coloured by the batch column, scatter plots of the adjusted covariate before/after correction, and batch-effect (eta-squared) comparisons — so the user can verify the correction against the uncorrected data. In addition, when confounders are adjusted, `covariate_associations.tsv` records the association statistics and per-feature comments. Uncorrected values are thus kept alongside corrected ones by the pipeline design.

- [README: step folders keep per-step data files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L661-L674)
- [module_correction.py: corrected matrix written as new step output](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1575-L1581)
- [module_quality_assessment.py: data_origin vs data_processed loading](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_quality_assessment.py#L3193-L3204)
- [module_quality_assessment.py: before/after PCA for the CORRECTION step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_quality_assessment.py#L3290-L3331)
- [module_correction.py: covariate_associations.tsv saved](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1562-L1563)

## 4. TEC-STD-TEST: correction tested against known technical effects

The repository contains no test suite of any kind. `find` for test/spec files returns only example input data (`example/data_02__test__.tsv`, `data_03__test__.tsv`), no `tests/` directory exists in `modules_python/` or `modules_R/`, and a repository-wide search for `pytest`, `testthat` or `unittest` matches only a `.pytest_cache/` entry in `.gitignore`. There are no correctness tests (G5.4) and no parameter-recovery tests (G5.6) — nothing that runs the correction on simulated data with a known batch or drift effect and checks that the effect is removed and biology preserved. The nearest related material is the built-in quality assessment (before/after plots, described under TEC-PRV-RAW), but that is interactive visual evaluation of a user's own run, not a fixed test against data with a known technical effect. The criterion is not met.

- [.gitignore: only a pytest-cache entry, no tests exist](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/.gitignore#L31-L32)
- [module_quality_assessment.py: CORRECTION-step evaluation is plot-based, not a test](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_quality_assessment.py#L3385-L3407)

## 5. Feature rows: corrected matrix, model term, run-order drift

**Corrected matrix (found).** The CORRECTION step is a documented pipeline stage (`05_CORRECTION/` in the README folder structure; `correct_method` in `dict_flags.json` with options harmony, combat, adjust_confounders, adjust_confounders_batchwise, limma, combat_r). The Python module dispatches on `correct_method` and always returns a corrected wide-format matrix ("Input: wide-format data / Output: Corrected wide-format data"); the R module's `batch_correct` switches to `batchcorrect_limma` or `batchcorrect_combat` and writes the corrected matrix. Each method is described with a short description in `Method_description.tsv`.

**Model term (not found).** PrePAIReD is documented as a "Nextflow-based preprocessing workflow" and its pipeline ends at summarisation (`06_SUMMARISATION/`); no differential-expression, model-fitting or inference step exists in the README, the modules or the Nextflow workflow, so a technical factor cannot be handled as a covariate or blocking term in a model used for inference within this tool. The design matrices seen inside the correction step (limma `~0+Class`, ComBat `mod`) serve to protect biology during correction, which is the corrected-matrix route, not an inference model.

**Run-order drift correction (found, via generic covariate adjustment).** There is no dedicated drift-correction method, but the module docstring labels `adjust_confounders` and `adjust_confounders_batchwise` as "drift correction" for confounders drawn from metadata, the `adjust_cols` parameter documentation gives `["Order"]` as its example covariate, the `get_min_samples` docstring uses `InjectionIndex` as its worked example, and the PCA plotting function carries a "Drift correction" example that colours samples by an "Order" column. Supplying a run-order column as a continuous covariate therefore estimates (per feature, by association test) and removes systematic drift against acquisition order — the row's scope — through a documented entry point. It is worth noting the mechanism is generic: run order is not a first-class concept in the parameters, and drift correction is one instantiation of confounder adjustment.

- [module_correction.py: correct_method dispatch to the four Python methods](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1250-L1269)
- [module_correction.py: module header, "drift correction" labelling](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1-L19)
- [Parameter_Overview.tsv: adjust_cols example "Order"](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L86-L87)
- [module_correction.py: InjectionIndex worked example](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L256-L277)
- [module_quality_assessment.py: "Drift correction" plotting example with "Order"](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_quality_assessment.py#L1306-L1315)
- [README: preprocessing workflow scope](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L13-L17)

# Defects noticed

- README links three times (L17, L368, L621) to `docs/Manual_alpha_version.pdf`, but the repository contains `docs/Manual_PrePAIReD.pdf`; the linked manual path does not exist. [README L17](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L17-L17)
- The `adjust_confounders` docstring warns "Skips features if metadata groups contain fewer than 5 samples" ([L661](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L661-L661)), but the code enforces `get_min_samples` = 10 x number of covariates ([L256-L277](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L256-L277), applied at [L706](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L706-L706)).
- The quality-assessment PCA branch for CORRECTION compares `correct_method` against upper-case names `"LIMMA_R","COMBAT_R","HARMONY_R"` ([L3293](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_quality_assessment.py#L3292-L3299)), while the parameter schema only produces lower-case values (`limma`, `combat_r`), so those list entries are dead code.

# Not run

- `docs/Manual_PrePAIReD.pdf` is a binary PDF; its text could not be inspected with the read-only text tools, so documentation claims appearing only in the manual were not checked.
- `example/Example_normalisation.ipynb` was not examined in detail (it concerns the NORMALISATION step, not CORRECTION).
- No pipeline run, test execution or reproduction was performed, per the review rules; all evidence is source-traced.