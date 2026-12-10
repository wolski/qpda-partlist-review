---
title: "prepaired — Missing values: AI-assisted part review"
author: "witold@ethz.ch (AI-assisted, claude-code unknown / claude-opus-5-5)"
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
  harness: claude-code unknown
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: MIS-STD-CHECKS
      verdict: "✗"
      reason: "The Python module checks for NaN and optionally turns zeros into NaN, but neither the Python nor the R module checks for or handles Inf/-Inf (G2.16). See 1."
    - criterion: MIS-STD-OPTIONS
      verdict: "✗"
      reason: "Users choose among many imputation methods and can leave values unimputed (thresholds, no_imputation per missingness type), but there is no error-on-missing option and leftover missing values are only logged, not warned about. See 2."
    - criterion: MIS-UNB-LABELS
      verdict: "✓"
      reason: "Default imputation uses no labels; the optional per-group/per-batch hierarchical imputation is user-chosen, recorded in imputation_procedures.tsv, and every imputed cell is flagged in the output mask. See 3."
    - criterion: MIS-PRV-MARK
      verdict: "✓"
      reason: "Each imputed cell gets 0.99 (\"Imputed\") added in the per-step data_XX_mask.tsv, written with its mask description, in both the Python and R modules. See 4."
    - criterion: MIS-STD-TEST
      verdict: "✗"
      reason: "The repository has no test files; imputation is not tested against known values or edge cases. See 5."
  features:
    - label: matrix imputation
      status: "found"
      implementation: "IMPUTATION step, parameter imputation_method (Python module_imputation.py; R module_imputation.R)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1343-L1428"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L29-L47"
    - label: left-censored imputation (e.g. down-shifted normal, minimum)
      status: "found"
      implementation: "imputation_method = minval / minval-noise (Python, minval_imputation); imputation_method = lcg (R, impute_MNAR)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L499-L554"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L31-L36"
    - label: kNN or random-forest imputation
      status: "found"
      implementation: "imputation_method = knn / knn-ML (Python, knn_imputation); imputation_method = missforest (R, impute_missForest)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L421-L457"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L30-L43"
    - label: missingness-mechanism-specific imputation, chosen per value or per protein
      status: "found"
      implementation: "eval_missingness_by_detection_threshold (HA/LA by intensity-dependent detection curve) and eval_missingness_on_protein_presence (ProtAbsence), with imputation_method_HA / _LA / _ProtAbsence / _ProtAbsenceHA / _ProtAbsenceLA"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1355-L1369"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L26-L27"
    - label: hierarchical or within-batch imputation
      status: "found"
      implementation: "hierarchical_imputation with imputation_sample_hierarchies (e.g. Superbatch;Batch;Plate), missingness_imputation_thresholds and imputation_procedures.tsv"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1230-L1341"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L119-L124"
    - label: model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)
      status: "not found"
  new_features:
    - label: "graph-based imputation from within-protein precursor ratios"
      implementation: "imputation_method = graphbased (graphbased_imputation)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L296-L408"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L29-L29"
    - label: "Bayesian or probabilistic PCA imputation"
      implementation: "imputation_method = bpca (Python, bpca_fill); bpca_R / ppca (R, impute_pca)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L182-L224"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L44-L45"
    - label: "predictive mean matching (chained equations) imputation"
      implementation: "imputation_method = ppm (R, impute_ppm)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L238-L267"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L46-L46"
    - label: "feature mean or median imputation, optionally with noise"
      implementation: "imputation_method = meanval / meanval-noise / medianval / medianval-noise"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L556-L633"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L32-L38"
  defects:
    - summary: "R lcg imputation: user-supplied center and sigma (documented parameters) are never assigned to the local variables used later, which are only set when the parameter is NULL."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L292-L303"
    - summary: "R impute() adds the 0.99 Imputed flag to every originally missing cell, including cells that lcg leaves unimputed (features at or above cutoff_feat_complete)."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L75-L89"
    - summary: "Python write-back with add(fill_value=0).replace(0, NaN) turns any value exactly 0 (observed or imputed) into missing."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1423-L1425"
  not_run:
    - "Nothing was executed (per skill rules); all behaviour is source-traced."
    - "docs/Manual_PrePAIReD.pdf was not read; documentation was taken from README.md, docs/Method_description.tsv and Initialization/Parameter_Overview.tsv."
    - "Whether the R ppm method uses only the first of n_multi_impute imputations depends on mice::complete defaults, which are outside the repository and were not checked."
    - "Harness version could not be determined."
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

qpda-review, from local plugin at unknown commit.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD && git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4 && git -C src/PrePAIReD checkout -q --detach FETCH_HEAD && git -C src/PrePAIReD rev-parse HEAD` (0)
  - `find src/PrePAIReD -not -path "*/.git/*" -type f` (0)
  - `nl -ba src/PrePAIReD/modules_python/module_imputation.py` (0)
  - `nl -ba src/PrePAIReD/modules_R/module_imputation.R` (0)
  - `grep -n "^def \|^    def \|group\|condition\|Metadata\|metadata" src/PrePAIReD/modules_python/module_imputation.py` (0)
  - `sed -n 960,1400p src/PrePAIReD/modules_python/module_imputation.py | nl -ba -v 960` (0)
  - `sed -n 1400,1520p src/PrePAIReD/modules_python/module_imputation.py | nl -ba -v 1400` (0)
  - `grep -n -i "imput\|missing" src/PrePAIReD/README.md src/PrePAIReD/modules_python/README.md src/PrePAIReD/modules_R/README.md src/PrePAIReD/docs/Method_description.tsv src/PrePAIReD/REPRODUCIBILITY.md src/PrePAIReD/example/README.md src/PrePAIReD/Initialization/README.md` (0)
  - `grep -n -i "imput\|missing\|hierarch\|replace_zeros" src/PrePAIReD/Initialization/Parameter_Overview.tsv` (0)
  - `nl -ba src/PrePAIReD/modules_python/README.md` (0)
  - `grep -n -i "mask\|IMPUTATION\|test\|group" src/PrePAIReD/README.md` (0)
  - `sed -n 650,700p src/PrePAIReD/README.md | nl -ba -v 650` (0)
  - `grep -rn -i "Imputed" src/PrePAIReD/modules_python/module_helper.py src/PrePAIReD/modules_R/helper_functions_R.R src/PrePAIReD/modules_R/utils.R src/PrePAIReD/Initialization` (0)
  - `sed -n 450,530p src/PrePAIReD/modules_python/module_helper.py | nl -ba -v 450` (0)
  - `grep -n "def close_module\|_mask.tsv\|_mask_description\|def create_imputation_table" src/PrePAIReD/modules_python/module_helper.py` (0)
  - `sed -n 1464,1510p src/PrePAIReD/modules_python/module_helper.py | nl -ba -v 1464` (0)
  - `sed -n 965,1060p src/PrePAIReD/modules_python/module_helper.py | nl -ba -v 965` (0)
  - `grep -n "Order" src/PrePAIReD/README.md` (0); `sed -n 395,440p src/PrePAIReD/README.md | nl -ba -v 395` (0)
  - ripgrep searches (Grep tool) for test frameworks (`def test_|pytest|testthat|unittest|assert `), for Inf handling (`isinf|np\.inf|is\.infinite|is\.nan\(`) in `modules_python`, and for `inf|NaN|no_imputation` in `Initialization/error_check.py`
- Nothing of the tool was installed or executed; tests were read, not run. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD handles missing values in a dedicated IMPUTATION pipeline step, with a Python module (kNN, minimum/mean/median value, Bayesian PCA, graph-based) and an R module (missForest, BPCA/PPCA, predictive mean matching, left-censored Gaussian). It can classify missing values by mechanism (high/low abundance, protein absence) and impute per batch hierarchy, and flags every imputed cell in a per-step mask. Provenance and label handling are met; undefined-value checks, an error-on-missing option and tests are missing.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | NaN is checked and zeros can be converted, but Inf/-Inf are neither checked nor handled. See 1. |
| MIS-STD-OPTIONS | ✗ | Method choice and leaving values unimputed are offered; no error-on-missing option, and leftover missing values are logged rather than warned about. See 2. |
| MIS-UNB-LABELS | ✓ | Labels unused by default; optional per-group hierarchy is user-defined, recorded and every imputed cell is flagged. See 3. |
| MIS-PRV-MARK | ✓ | Imputed cells get 0.99 ("Imputed") in data_XX_mask.tsv. See 4. |
| MIS-STD-TEST | ✗ | No tests in the repository. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [imputation_method in module_imputation.py](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1343-L1428), [R impute()](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L44-L106), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L29-L47) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [minval / minval-noise](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L499-L554), [R lcg](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L270-L327), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L31-L36), [lcg documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L47-L47) |
| kNN or random-forest imputation | found | [knn / knn-ML](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L421-L457), [R missforest](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L123-L162), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L30-L43) |
| missingness-mechanism-specific imputation, chosen per value or per protein | found | [per-type method choice](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1355-L1369), [HA/LA classification](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L232-L289), [protein absence](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L53-L115), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L26-L27), [parameters](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L126-L137) |
| hierarchical or within-batch imputation | found | [hierarchical_imputation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1230-L1341), [create_imputation_table](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L965-L1024), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L119-L124), [method description](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L28-L28) |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| graph-based imputation from within-protein precursor ratios | [graphbased_imputation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L296-L408), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L29-L29) |
| Bayesian or probabilistic PCA imputation | [R impute_pca](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L182-L224), [Python bpca_fill](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L636-L651), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L44-L45) |
| predictive mean matching (chained equations) imputation | [R impute_ppm](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L238-L267), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L46-L46) |
| feature mean or median imputation, optionally with noise | [meanval / medianval](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L556-L633), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L32-L38) |

# Details

## 1. MIS-STD-CHECKS: missing checked, undefined values not

The Python entry point optionally replaces zeros with NaN (`replace_zeros_with_nan`, default 1) and only proceeds with imputation if any value is missing, otherwise logging that imputation is skipped. Missing-value counts are tracked before and after each imputation pass and logged. The individual functions are written to work with NaN (e.g. `minval_imputation` returns early when nothing is missing; pandas reductions skip NaN). However, neither the Python nor the R imputation module checks for or offers handling of Inf/-Inf (G2.16): the only `np.inf` handling in the module is inside the detection-curve fit, not on the input matrix, and the R `impute()` reads the data and dispatches to the method with no check at all. G2.13/G2.15 are met for NaN; G2.16 is not.

- [Zero replacement and missing check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1052-L1057)
- [Skip when no missing values](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1475-L1477)
- [Inf only handled inside the detection-curve fit](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L171-L171)
- [R impute(): no input checks before dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L44-L69)

## 2. MIS-STD-OPTIONS: impute or leave, no error option

Users choose `imputation_method` (Python: knn, knn-ML, minval, minval-noise, meanval, meanval-noise, medianval, medianval-noise, bpca, graphbased; R: missforest, bpca_R, ppca, ppm, lcg), per-mechanism methods that include `no_imputation`, and a `missingness_threshold_over_whole_dataset` above which features stay unimputed. The log reports how many precursors are not imputed and what fraction of the dataset remains missing. There is no option to stop with an error on missing data (G2.14a), and values left missing are reported in the log as informational lines, not as warnings (G2.14b). Impute (G2.14c) is met, the other two only partly.

- [Method options](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L125-L130)
- [Missingness threshold over whole dataset](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L153-L154)
- [Log of unimputed precursors](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1380-L1385)
- [Final log of remaining missingness](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1459-L1466)
- [R method dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L59-L67)

## 3. MIS-UNB-LABELS: labels optional, imputed values flagged

With the default `simple_imputation = 1`, hierarchical imputation and per-level missingness estimation are switched off and one method is applied over the whole matrix; none of the imputation functions take a group argument. Group information enters only if the user sets `hierarchical_imputation` with `imputation_sample_hierarchies` (documented as "per group/batch etc.", e.g. "Superbatch;Batch;Plate") or `level_for_intensity_dependent_missingness_estimation`; samples are then subset by that metadata column before imputation. In that case the per-hierarchy procedure is written to `imputation_procedures.tsv`, and every imputed cell is flagged in the output mask (see 4), which is the accounting route the criterion names. PrePAIReD performs no statistical test itself; the documentation does not spell out the consequence of imputing within experimental groups for a later test, which is noted here but does not change the verdict.

- [simple_imputation turns off label-dependent options](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1043-L1050)
- [Hierarchy subsets samples by metadata column](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1230-L1250)
- [Imputation table written](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1066-L1085)
- [Documentation: per group/batch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L119-L124)

## 4. MIS-PRV-MARK: per-cell imputed flag

The mask description created at import maps "Imputed" to 0.99. In the Python module, each successfully imputed cell (missing before, not missing after) gets that value (or a missingness-type code if `remember_missingness_type_in_mask` is set) added to the mask, and `close_module` writes `data_XX_mask.tsv` and `data_XX_mask_description.tsv` next to the data. The R module adds 0.99 to the mask at every originally missing cell and writes the same three files. The README lists the mask files as per-step outputs. (The R module's flag may over-mark cells left unimputed; see Defects.)

- [Imputed = 0.99 in mask description](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L506-L512)
- [Python mask update](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1430-L1438)
- [Mask written by close_module](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1503-L1507)
- [R mask update and output](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L71-L103)
- [README: mask files per step](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L661-L672)

## 5. MIS-STD-TEST: no tests

A search of the whole repository for test functions or frameworks (`def test_`, pytest, testthat, unittest, `assert `) matched only LICENSE and .gitignore. The `example/` folder holds example data, parameters and a notebook for normalisation, not imputation tests. Nothing tests imputation against known values or edge cases (G5.4, G5.8c).

- [File list: modules without test files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L656-L683)
- [Imputation module (untested)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1-L25)

# Defects noticed

- R `impute_MNAR` (lcg): `center` and `sigma` are assigned only inside `if (is.null(parameter_list[[...]]))`; when a user supplies them (documented in Parameter_Overview.tsv lines 168–169), the local variables used at line 303 and 313 are never defined. [module_imputation.R#L292-L303](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L292-L303)
- R `impute()` flags every originally missing cell as Imputed (0.99), but lcg imputes only features below `cutoff_feat_complete` and leaves the others unaltered, so unimputed NA cells are marked as imputed. [module_imputation.R#L75-L89](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L75-L89), [lcg subsetting](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L305-L307)
- Python write-back `.add(data_part_df, fill_value=0).replace(0, np.nan)` turns any value exactly 0 (an observed log-intensity of 0 or an imputed 0) into missing. [module_imputation.py#L1423-L1425](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1423-L1425)

# Not run

- Nothing was executed (per skill rules); all behaviour is source-traced.
- docs/Manual_PrePAIReD.pdf was not read; documentation was taken from README.md, docs/Method_description.tsv and Initialization/Parameter_Overview.tsv.
- Whether the R ppm method uses only the first of `n_multi_impute` imputations depends on `mice::complete` defaults outside the repository; not checked.
- Harness version could not be determined.
