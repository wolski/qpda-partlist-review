---
title: "prepaired — Missing values: AI-assisted part review"
author: "Codex (AI-assisted, Codex, version unavailable / GPT-6)"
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
  harness: "Codex (version unavailable)"
  model: "GPT-6"
  skill: qpda-review
  verdicts:
    - criterion: "MIS-STD-CHECKS"
      verdict: "✗"
      reason: "The Python path checks for missing entries, but the design lacks consistent checks for undefined inputs. See 1."
    - criterion: "MIS-STD-OPTIONS"
      verdict: "✗"
      reason: "Users can impute or leave selected entries missing, but there is no explicit error-on-missing policy. See 2."
    - criterion: "MIS-UNB-LABELS"
      verdict: "✗"
      reason: "Metadata groups can drive imputation, and the workflow supplies provenance flags without a mask-aware statistical test. See 3."
    - criterion: "MIS-PRV-MARK"
      verdict: "✓"
      reason: "The imputation step exports a cell-level mask with the matrix and a legend. See 4."
    - criterion: "MIS-STD-TEST"
      verdict: "✗"
      reason: "No repository assertions were found for known imputed values or all-missing rows or groups. See 5."
  features:
    - label: "matrix imputation"
      status: "found"
      implementation: "IMPUTATION step, imputation_method (Python module_imputation.py and R impute())"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1390-L1438"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L26-L47"
    - label: "left-censored imputation (e.g. down-shifted normal, minimum)"
      status: "found"
      implementation: "imputation_method=minval or minval-noise (Python) and imputation_method=lcg (R)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L534-L554"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L31-L47"
    - label: "kNN or random-forest imputation"
      status: "found"
      implementation: "imputation_method=knn or knn-ML (Python) and imputation_method=missforest (R)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L448-L457"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L30-L43"
    - label: "missingness-mechanism-specific imputation, chosen per value or per protein"
      status: "found"
      implementation: "eval_missingness_on_protein_presence, eval_missingness_by_detection_threshold, and imputation_method_* (Python)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1343-L1374"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L26-L30"
    - label: "hierarchical or within-batch imputation"
      status: "found"
      implementation: "hierarchical_imputation and imputation_sample_hierarchies (Python)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1230-L1276"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L119-L123"
    - label: "model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout)"
      status: "not found"
  new_features:
    - label: "within-protein precursor-ratio imputation"
      implementation: "imputation_method=graphbased"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L380-L408"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L296-L302"
    - label: "principal-component imputation"
      implementation: "imputation_method=bpca (Python), bpca_R or ppca (R)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L204-L223"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L34-L45"
    - label: "predictive mean matching imputation"
      implementation: "imputation_method=ppm (R)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L248-L266"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L46-L46"
    - label: "mean or median imputation with optional noise"
      implementation: "imputation_method=meanval, meanval-noise, medianval or medianval-noise (Python)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1399-L1408"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L32-L38"
  defects:
    - summary: "The R wrapper docstring says the mask passes through unchanged, but the wrapper adds 0.99 to originally missing positions, including positions that lcg leaves missing by design."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L29-L103"
    - summary: "The documented lcg center and sigma settings are assigned only when the corresponding parameters are NULL, leaving no assignment for a supplied value."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L270-L303"
    - summary: "The kNN docstring says transposed=True transposes the matrix, but that branch passes the original matrix to KNNImputer."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L429-L457"
    - summary: "The minval-noise method table describes adding a draw to the minimum, but the code assigns the draw from a Gaussian already centered near the minimum."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L36-L36"
  not_run:
    - "Pipeline, module calls, examples and dependency behavior were not executed or installed, per the source-only review protocol."
    - "The binary PDF manual was not checked because the skill limits repository inspection to plain read-only commands."
    - "Use of the exported imputation mask by downstream statistical tests outside the pinned repository was not checked."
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

qpda-review, from local plugin.

# Method

- Components cloned: PrePAIReD at `5269d1639d8ce5c39d3073b47224da1f4b5d1df4`.
- Commands run, verbatim, with their exit status

```text
/bin/zsh -lc 'cat .agents/skills/qpda-review/SKILL.md'
Exit status 0
/bin/zsh -lc 'cat input/scope.json'
Exit status 0
/bin/zsh -lc 'cat .agents/skills/qpda-review/references/report-template.md'
Exit status 0
/bin/zsh -lc "rg -n 'missing_values|Missing values' .agents/skills/qpda-review/references/partlist.md"
Exit status 0
/bin/zsh -lc 'git init -q src/PrePAIReD'
Exit status 0
/bin/zsh -lc "sed -n '83,120p' .agents/skills/qpda-review/references/partlist.md"
Exit status 0
/bin/zsh -lc 'git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4'
Exit status 0
/bin/zsh -lc 'git -C src/PrePAIReD checkout -q --detach FETCH_HEAD'
Exit status 0
/bin/zsh -lc 'ls -a'
Exit status 0
/bin/zsh -lc "rg -n 'G2\\.1[3-6]|G5\\.(4|8c)' .agents/skills/qpda-review/references/standards/general.md"
Exit status 0
/bin/zsh -lc "rg --files --hidden -g '"'!.git'"' src/PrePAIReD"
Exit status 0
/bin/zsh -lc "rg -ni 'imput|missing|dropout|hurdle|is.na|na.rm|complete.cases|is.finite|nan|knn' src/PrePAIReD -g '"'!*.csv'"' -g '"'!*.tsv'"' -g '"'!*.txt'"'"
Exit status 0
/bin/zsh -lc 'git -C src/PrePAIReD rev-parse HEAD'
Exit status 0
/bin/zsh -lc 'ls -a input'
Exit status 0
/bin/zsh -lc 'nl -ba src/PrePAIReD/modules_R/module_imputation.R'
Exit status 0
/bin/zsh -lc "rg -n '"'^(def |#|    def )'"' src/PrePAIReD/modules_python/module_imputation.py"
Exit status 0
/bin/zsh -lc "sed -n '374,395p;484,504p;525,535p' .agents/skills/qpda-review/references/standards/general.md"
Exit status 0
/bin/zsh -lc "rg -ni 'imput|differential|test|filtermask' src/PrePAIReD/README.md src/PrePAIReD/modules_python/README.md src/PrePAIReD/modules_R/README.md src/PrePAIReD/REPRODUCIBILITY.md src/PrePAIReD/Initialization/README.md src/PrePAIReD/nextflow.nf"
Exit status 0
/bin/zsh -lc "rg -n 'def |isfinite|inf|dropna|all\\(|missingness_type|graph|mask|imputation_method|metadata|assert' src/PrePAIReD/modules_python/module_imputation.py -m 260"
Exit status 0
/bin/zsh -lc "rg -n -i 'normalisation|mask|preprocessing|manual' src/PrePAIReD/README.md src/PrePAIReD/example/README.md"
Exit status 0
/bin/zsh -lc "rg --files --hidden -g '"'!.git'"' -g '*test*' -g '*spec*' src/PrePAIReD"
Exit status 0
/bin/zsh -lc "rg -n 'imputation_method|imputation_hier|sample_hier|IMPUTATION|group' src/PrePAIReD/Initialization/dict_parameters.json src/PrePAIReD/Initialization/parameter_generation.py src/PrePAIReD/Initialization/dict_flags.json"
Exit status 0
/bin/zsh -lc 'git -C src/PrePAIReD status --short'
Exit status 0
/bin/zsh -lc "sed -n '978,1090p;1228,1415p' src/PrePAIReD/modules_python/module_imputation.py"
Exit status 0
/bin/zsh -lc "rg -n 'all\\(|isna|isfinite|no_imputation|to_csv|assert' src/PrePAIReD/modules_python/module_imputation.py -m 100"
Exit status 0
/bin/zsh -lc "rg --files --hidden -g '"'!.git'"' -g '*test*' -g '*spec*' src/PrePAIReD"
Exit status 0
/bin/zsh -lc "rg -n 'hierarch|imputation' src/PrePAIReD/Initialization/parameter_generation.py src/PrePAIReD/Initialization/gui.py -m 15"
Exit status 0
/bin/zsh -lc 'nl -ba src/PrePAIReD/example/README.md'
Exit status 0
/bin/zsh -lc "rg -n -A 55 'data_part_df =  data_part_df.*missingness_type' src/PrePAIReD/modules_python/module_imputation.py"
Exit status 0
/bin/zsh -lc "rg -n -A 11 -B 4 'def (graphbased_imputation|knn_imputation|minval_imputation|meanval_imputation|medianval_imputation|bpca_fill)|fit_transform|values\\[mask\\]|data_arr\\[|return pd.DataFrame' src/PrePAIReD/modules_python/module_imputation.py -m 30"
Exit status 0
/bin/zsh -lc "rg -n -A 16 -B 4 'Some step folders|optional imputation procedures|Manual_PrePAIReD' src/PrePAIReD/README.md"
Exit status 0
/bin/zsh -lc "rg -n -A 24 'def create_imputation_table|def save_module' src/PrePAIReD/modules_python/module_helper.py"
Exit status 0
/bin/zsh -lc "rg -n -i -g '*.py' -g '*.R' -g '*.nf' 'differential expression|hurdle|dropout|pytest|testthat|assert.*imput' src/PrePAIReD"
Exit status 0
/bin/zsh -lc "rg -n -A 12 -B 3 'mask_description_df\\[\"filter\"\\]|def save' src/PrePAIReD/modules_python/module_helper.py -m 9"
Exit status 0
/bin/zsh -lc "rg -n -A 15 -B 3 'save_output|no_imputation|imputation skipped|num_missing_values0|sample_hierarchies.reverse|if data_df.isnull' src/PrePAIReD/modules_python/module_imputation.py"
Exit status 0
/bin/zsh -lc "rg -n -A 22 -B 6 'IMPUTATION|module_imputation' src/PrePAIReD/run_pipeline.sh -m 5"
Exit status 1
/bin/zsh -lc 'head -n 14 harness.log'
Exit status 0
/bin/zsh -lc "rg -n -A 24 -B 4 'n_estimates=np.sum' src/PrePAIReD/modules_python/module_imputation.py"
Exit status 0
/bin/zsh -lc "rg -n -i --max-columns 250 'imput|assert|normalis' src/PrePAIReD/example/Example_normalisation.ipynb -m 12"
Exit status 0
/bin/zsh -lc "rg -n -o '\"(imputation_sample_hierarchies|hierarchical_imputation|no_imputation|imputation_method|level_for_intensity_dependent_missingness_estimation)\": \\{["'^}]{0,420}'"' src/PrePAIReD/Initialization/dict_flags.json -m 1"
Exit status 0
/bin/zsh -lc "rg -n -A 14 -B 5 'modules_python|modules_R|run_module' src/PrePAIReD/nextflow.nf -m 12"
Exit status 0
/bin/zsh -lc "rg -n -A 12 -B 4 'def detection_probability_curve|return res_df,|def intensity_dependent_missingness_estimation' src/PrePAIReD/modules_python/module_imputation.py"
Exit status 0
/bin/zsh -lc "rg -n -A 12 -B 4 'def close_module|save_data\\(data_processed_df' src/PrePAIReD/modules_python/module_helper.py"
Exit status 0
/bin/zsh -lc "rg -n -A 14 -B 3 'no_imputation|imputation_sample_hierarchies' src/PrePAIReD/Initialization/parameter_generation.py src/PrePAIReD/Initialization/gui.py -m 5"
Exit status 0
/bin/zsh -lc "rg -n -A 10 -B 5 'imputation_mask_df = a|elif imputation_method == \"graphbased\"' src/PrePAIReD/modules_python/module_imputation.py"
Exit status 0
rg -o '"id":"item_[0-9]+","type":"command_execution"|"command":("(\\.|[^"\\])*"),"aggregated_output"|"exit_code":(null|[0-9]+),"status":"(completed|failed|in_progress)"' harness.log
Exit status 0
rg -n -A 12 -B 5 'module_\$|module_\{|Rscript --vanilla|CODE_PY' src/PrePAIReD/nextflow.nf -m 10
Exit status 0
rg -n -o '"imputation_method_(HA|LA|ProtAbsence)": \{[^}]{0,440}' src/PrePAIReD/Initialization/dict_flags.json -m 1
Exit status 0
rg -n -A 9 -B 5 'return missingness_mask_df' src/PrePAIReD/modules_python/module_imputation.py
Exit status 0
git -C src/PrePAIReD ls-tree -r --name-only HEAD
Exit status 0
rg -n -A 3 -B 3 'sample_sd =|a = 0|mask_df\[|mask_df =' src/PrePAIReD/modules_python/module_helper.py src/PrePAIReD/modules_python/module_imputation.py -m 14
Exit status 0
rg -ni 'imput|hurdle|dropout' src/PrePAIReD/docs/Method_description.tsv src/PrePAIReD/docs/Package_references.tsv src/PrePAIReD/Initialization/Parameter_Overview.tsv -m 65
Exit status 0
```

- Nothing of the tool was installed or executed. The review searched for tests and read the normalisation example as text. All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD imputes quantification matrices in Python and R, with optional missingness classification and metadata-defined sample hierarchies in Python. Its output tracks imputation at the cell level. The documented design has gaps in undefined-value checks, error-on-missing controls, statistical treatment of group-aware imputations, and test coverage.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| MIS-STD-CHECKS | ✗ | The Python path checks for missing entries, but the design lacks consistent checks for undefined inputs. See 1. |
| MIS-STD-OPTIONS | ✗ | Users can impute or leave selected entries missing, but there is no explicit error-on-missing policy. See 2. |
| MIS-UNB-LABELS | ✗ | Metadata groups can drive imputation, and the workflow supplies provenance flags without a mask-aware statistical test. See 3. |
| MIS-PRV-MARK | ✓ | The imputation step exports a cell-level mask with the matrix and a legend. See 4. |
| MIS-STD-TEST | ✗ | No repository assertions were found for known imputed values or all-missing rows or groups. See 5. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| matrix imputation | found | [IMPUTATION step, imputation_method (Python module_imputation.py and R impute())](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1390-L1438), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L26-L47) |
| left-censored imputation (e.g. down-shifted normal, minimum) | found | [imputation_method=minval or minval-noise (Python) and imputation_method=lcg (R)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L534-L554), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L31-L47) |
| kNN or random-forest imputation | found | [imputation_method=knn or knn-ML (Python) and imputation_method=missforest (R)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L448-L457), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L30-L43) |
| missingness-mechanism-specific imputation, chosen per value or per protein | found | [eval_missingness_on_protein_presence, eval_missingness_by_detection_threshold, and imputation_method_* (Python)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1343-L1374), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L26-L30) |
| hierarchical or within-batch imputation | found | [hierarchical_imputation and imputation_sample_hierarchies (Python)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1230-L1276), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L119-L123) |
| model-based handling without an imputed matrix (e.g. hurdle model, probabilistic dropout) | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| within-protein precursor-ratio imputation | [imputation_method=graphbased](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L380-L408), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L296-L302) |
| principal-component imputation | [imputation_method=bpca (Python), bpca_R or ppca (R)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L204-L223), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L34-L45) |
| predictive mean matching imputation | [imputation_method=ppm (R)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L248-L266), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L46-L46) |
| mean or median imputation with optional noise | [imputation_method=meanval, meanval-noise, medianval or medianval-noise (Python)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1399-L1408), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L32-L38) |

# Details

## 1. MIS-STD-CHECKS: Missing and undefined values

The Python entry point optionally treats zeros as missing, checks for nulls before entering imputation, and drops all-null rows and columns from each fitting subset. The detection-curve fit strips infinities from its own fitting table. The matrix-imputation entry points lack a consistent finite-input check or policy for positive and negative infinity. The R wrapper dispatches the matrix directly, and the left-censored Gaussian path calculates row standard deviations with the default missing-value behavior before taking their median. G2.13, G2.15 and G2.16 are therefore only partly met.

- [Python entry-point null check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1043-L1059)
- [Whole-matrix selection and fitting subset](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1370-L1392)
- [R input and dispatch](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L51-L69)
- [R left-censored Gaussian parameter estimation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L289-L306)

## 2. MIS-STD-OPTIONS: User control over missingness

Users choose an imputer and can leave selected missingness classes unfilled through the Python class-specific `no_imputation` option. The whole-dataset pass logs which precursors exceed its eligibility threshold and the fraction remaining missing. The documented settings and dispatch provide no policy that rejects the input simply because missing entries are present. G2.14a is unmet even though the design supports replacement and reporting residual missingness.

- [Python method options, including class-specific no_imputation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/dict_flags.json#L1-L1)
- [Whole-dataset missingness cutoff and logging](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1381-L1392)
- [Residual missingness log](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1459-L1466)
- [R method selection](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L59-L69)

## 3. MIS-UNB-LABELS: Group labels and downstream testing

The ordinary R imputation dispatch passes the matrix and parameters. The Python hierarchy can use metadata columns to select donors and determine precursor eligibility within each group. The detection-threshold classification can also fit within a selected metadata level. A technical batch is one example, and the generic metadata selection permits a biological condition column.

The workflow exports flags, and its documented mean-based summarisation uses imputation status to help rank precursors. The repository describes a preprocessing workflow and supplies no downstream hypothesis test that consumes the flags, down-weights imputed observations, or propagates imputation uncertainty. The group-aware path therefore lacks the in-test handling required by this criterion.

- [R dispatch without sample metadata](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L44-L69)
- [Hierarchy parameters and group/batch examples](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L119-L123)
- [Metadata-defined selection of samples and precursor subsets](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1230-L1276)
- [Detection-curve metadata levels](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1132-L1155)
- [Precursor ranking by imputation status](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L8-L11)
- [Workflow scope](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L11-L17)

## 4. MIS-PRV-MARK: Cell-level provenance

The mask legend defines measured and imputed entries. Python compares cell coordinates before and after filling, adds an imputation or missingness-type code, and writes the matrix, mask and legend to companion files. The R path also writes companion mask files and uses the additive 0.99 encoding. The verdict covers the documented cell-level provenance design. The R marking discrepancy for unresolved cells is recorded below.

- [Measured and imputed mask codes](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L501-L513)
- [Python replacement tracking](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1424-L1438)
- [Python mask and legend export](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1497-L1507)
- [R mask construction and export](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L71-L103)

## 5. MIS-STD-TEST: Correctness and edge cases

The tracked tree and test-keyword searches revealed no imputation assertions covering known expected values or all-missing rows or groups. The test-named TSV files are inputs and outputs for the normalisation example. The R file header names an R version used for testing but provides no fixtures or assertions. The Python all-missing-subset guard is implementation code. G5.4 and G5.8c lack repository test evidence for this part.

- [Example described as a module demonstration](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1-L1)
- [Example TSVs used before and after normalisation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/Example_normalisation.ipynb#L305-L306)
- [R module test-version comment](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L1-L6)
- [Python all-missing subset handling](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L1272-L1280)

# Defects noticed

- The R wrapper docstring says the mask passes through unchanged, but the wrapper adds 0.99 to originally missing positions, including positions that lcg leaves missing by design. [Evidence](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L29-L103) [Documented LCG eligibility](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L170-L170) [LCG leaves the ineligible subset unfilled](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L305-L321)
- The documented lcg center and sigma settings are assigned only when the corresponding parameters are NULL, leaving no assignment for a supplied value. [Evidence](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_imputation.R#L270-L303)
- The kNN docstring says transposed=True transposes the matrix, but that branch passes the original matrix to KNNImputer. [Evidence](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L429-L457)
- The minval-noise method table describes adding a draw to the minimum, but the code assigns the draw from a Gaussian already centered near the minimum. [Evidence](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L36-L36) [Assignment of Gaussian draws](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_imputation.py#L542-L554)

# Not run

- Pipeline, module calls, examples and dependency behavior were not executed or installed, per the source-only review protocol.
- The binary PDF manual was not checked because the skill limits repository inspection to plain read-only commands.
- Use of the exported imputation mask by downstream statistical tests outside the pinned repository was not checked.
