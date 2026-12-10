---
title: "prepaired — Missing values: AI-assisted part review"
author: "AI-assisted review (pi 1.8.0 / DeepSeek-V4-Flash-DSpark)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: missing_values
  components:
    - name: PrePAIReD
      repository: https://github.com/Ralser-lab/PrePAIReD
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: pi 1.8.0
  model: DeepSeek-V4-Flash-DSpark
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✓"
      reason: "The imputation step checks for missingness at entry, converts zeros to NaN, and its imputation functions use NaN-aware operations and handle ±Inf in the detection function. See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "The tool offers impute and a form of ignore (no_imputation, missingness threshold, skip when none missing) but has no user-selectable 'error on missing data' option (G2.14a). See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✓"
      reason: "Imputation uses technical metadata hierarchies (batch/plate) rather than biological condition/group labels, and imputed values are flagged in the mask so downstream steps can account for them. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✓"
      reason: "Each imputed cell is marked in the companion mask (Imputed = 0.99) written alongside the imputed data matrix. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✗"
      reason: "No tests exist in the repository: no correctness tests against known values (G5.4) and no all-missing edge-case tests (G5.8c) for the imputation module. See 5."
  features:
    - label: matrix imputation
      status: found
      implementation: "module_imputation.py (Python, step 04_IMPUTATION): knn_imputation, minval_imputation, meanval_imputation, medianval_imputation, bpca_fill, graphbased_imputation; module_imputation.R (R step) for missforest/bpca_R/ppca/ppm/lcg"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L421-L455"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L29-L38"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: found
      implementation: "minval_imputation (minval, minval-noise) in module_imputation.py; impute_MNAR (lcg) in module_imputation.R"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L499-L536"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L36"
    - label: kNN or random-forest imputation
      status: found
      implementation: "knn_imputation (knn, knn-ML) in module_imputation.py; impute_missForest (missforest) in module_imputation.R"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L421-L455"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L30"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: found
      implementation: "assign_missingness (protein absence) and intensity_dependent_missingness_estimation (HA/LA) in module_imputation.py, selecting per-type methods imputation_method_ProtAbsence/HA/LA/ProtAbsenceHA/ProtAbsenceLA"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L53-L115; https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L232-L289; https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1355-L1367"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L26-L27"
    - label: hierarchical or within-batch imputation
      status: found
      implementation: "hierarchical_imputation parameter with imputation_sample_hierarchies and imputation_procedures.tsv; create_imputation_table in module_helper.py"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1230-L1282"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L28"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: not found
  new_features: []
  defects:
    - summary: "R lcg impute_MNAR calls sd without na.rm=TRUE, so rows with any NA (typical, since probObserved > 0.5 still allows NAs) yield NA and sigma can become NA, producing NA imputed values."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L299-L300"
    - summary: "R impute_pca docstring lists export_output_pca while the code reads export_output_pcaMethods."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L177"
  not_run:
    - "Nothing of the tool was installed or executed; tests were read, never run. All evidence is source-traced from the checked-out commit."
    - "The GUI (Initialization/gui.py) was not exercised interactively; the imputation parameter surface was read from dict_flags.json, dict_parameters.json and Parameter_Overview.tsv instead."
    - "The user manual docs/Manual_PrePAIReD.pdf is a binary PDF and was not parsed; documentation is taken from the in-repository Method_description.tsv and code docstrings."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: missing_values
> Components, each to be cloned at the given version:
> - PrePAIReD: https://github.com/Ralser-lab/PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from the local plugin at `<repository>/skills/qpda-review` (commit not pinned).

# Method

- Components cloned: PrePAIReD at `5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (git rev-parse HEAD).
- Commands run, verbatim, with exit status:
  - `git init -q src/PrePAIReD` (exit 0)
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (exit 0)
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` (exit 0)
  - `git -C src/PrePAIReD rev-parse HEAD` (exit 0, printed `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`)
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD handles missing values in its `04_IMPUTATION` step, which imputes a wide precursor-by-sample matrix using a broad set of methods (kNN, min/mean/median with and without noise, Bayesian PCA, graph-based precursor-ratio imputation, plus the R methods missForest, ppca, pmm and a left-censored Gaussian), classifies missingness into protein-absence and HA/LA, and can impute hierarchically per batch. It marks imputed cells in a companion mask, so provenance is recorded; the main gaps are the absence of any automated tests for imputation, the lack of an "error on missing data" option, and the absence of model-based (hurdle / probabilistic-dropout) handling without an imputed matrix.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✓ | Entry check for missingness, NaN-aware imputation functions, ±Inf handled in the detection function. See 1. |
| MIS-STD-OPTIONS | ✗ | Offers impute and a form of ignore, but no user-selectable "error on missing data". See 2. |
| MIS-UNB-LABELS | ✓ | Uses technical batch hierarchies, not condition labels; imputed values flagged in the mask. See 3. |
| MIS-PRV-MARK | ✓ | Imputed cells marked with the "Imputed" (0.99) value in the companion mask. See 4. |
| MIS-STD-TEST | ✗ | No tests for imputation correctness or all-missing edge cases. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [module_imputation.py](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L421-L455), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L29-L38) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [module_imputation.py](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L499-L536), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L36) |
| kNN or random-forest imputation | found | [module_imputation.py](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L421-L455), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L30) |
| missingness-mechanism-specific imputation, chosen per value or per protein | found | [module_imputation.py](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L53-L115), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L26-L27) |
| hierarchical or within-batch imputation | found | [module_imputation.py](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1230-L1282), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L28) |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| (none) | |

# Details

## 1. MIS-STD-CHECKS: checks for missing and undefined values

The imputation step begins by converting zeros to NaN (`replace_zeros_with_nan`) and then only proceeds if missing values are present: `if data_df.isnull().values.any():`, so it never assumes non-missingness. The individual imputation functions are NaN-aware: `knn_imputation` uses scikit-learn's `KNNImputer`, `minval_imputation` works on `data_df.isna()` and uses pandas `min`/`std` (which skip NaN), and `bpca_fill` uses `np.nanmean`/`np.isnan`/`np.nan_to_num`. The intensity-dependent missingness estimation replaces ±Inf with NaN before fitting. The only place where undefined values are not fully covered is the R left-censored function, which is reported as a defect below.

- [Entry missingness check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1054-L1057)
- [minval_imputation NaN-aware](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L531-L536)
- [±Inf handling in detection_probability_curve](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L171)

## 2. MIS-STD-OPTIONS: user choice of error / ignore / impute

The user can pick an imputation method from a long list (`imputation_method`), can leave specific missingness types unimputed (`imputation_method_ProtAbsence`/`_HA`/`_LA` ... default `no_imputation`), and can limit whole-dataset imputation with `missingness_threshold_over_whole_dataset`. When no values are missing the module logs "No missing values identified, imputation skipped." However there is no option to *error* on missing data; the tool always either imputes or leaves values missing, so the minimal set required by G2.14a is not offered.

- [Method dispatch and per-type selection, including the no_imputation path](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1355-L1369)
- [missingness_threshold_over_whole_dataset limiting imputation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1381)

## 3. MIS-UNB-LABELS: imputation and group labels

The imputation step reads metadata only to map samples and to define *technical* hierarchies. `imputation_sample_hierarchies` (e.g. "Superbatch;Batch;Plate") drives hierarchical imputation, and `level_for_intensity_dependent_missingness_estimation` is documented as "e.g. per batch". No biological condition/group label is used to choose how a value is imputed. Where the tool does group samples (batch hierarchies), it still flags every imputed cell in the mask (0.99) so that a downstream test can exclude or down-weight imputed values.

- [Hierarchical imputation over sample hierarchies](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1230-L1243)
- [Per-level intensity-dependent missingness (batch)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1133-L1143)

## 4. MIS-PRV-MARK: observed vs imputed marking

The module writes the imputed data matrix and a companion mask. `mask_description_df["Imputed"]` is set to `0.99`, and every imputed cell gets that value added to its mask entry via `update_mask`; the mask and its description are saved by `close_module(mask=True)`. This makes each value's observed/imputed status traceable, in a separate mask file rather than inside the intensity matrix itself.

- [Imputed value 0.99 in mask description](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L506-L512)
- [update_mask adds the mask value](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L954-L974)
- [Imputed mask value applied in the dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1323-L1328)

## 5. MIS-STD-TEST: testing imputation against known values and edge cases

No test directory, no `test_*` files, and no use of `pytest`/`unittest`/`testthat` exist anywhere in the repository. The only `pytest` reference is an ignore rule in `.gitignore`. Consequently there are no correctness tests against known imputed values (G5.4) and no all-NA row/group edge-case tests (G5.8c) for the imputation module. The in-repository QA (`module_quality_assessment.py`) produces plots, not assertions on known values.

- [No tests; .gitignore only ignores a pytest cache](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/.gitignore#L31-L32)

# Defects noticed

- R `impute_MNAR` (left-censored Gaussian) calls `sd` without `na.rm=TRUE`, so rows selected by `probObserved > 0.5` (which still contain NAs) yield `NA`; `sigma` can therefore become `NA` and `rnorm(..., sd = NA)` produces `NA` imputed values, contradicting the documented method. ([module_imputation.R#L299-L300](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L299-L300))
- R `impute_pca` docstring names the export parameter `export_output_pca`, while the code reads `export_output_pcaMethods`. ([module_imputation.R#L177](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L177))

# Not run

- Nothing of the tool was installed or executed; tests were read, never run. All evidence is source-traced from the checked-out commit.
- The GUI (`Initialization/gui.py`) was not exercised interactively; the imputation parameter surface was read from `dict_flags.json`, `dict_parameters.json` and `Parameter_Overview.tsv` instead.
- The user manual `docs/Manual_PrePAIReD.pdf` is a binary PDF and was not parsed; documentation is taken from the in-repository `Method_description.tsv` and the code docstrings.
