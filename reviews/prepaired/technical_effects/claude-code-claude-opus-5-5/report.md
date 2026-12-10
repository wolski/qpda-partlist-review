---
title: "prepaired — Technical-effect correction: AI-assisted part review"
author: "Reviewer not recorded (AI-assisted, claude-code version not recorded / claude-opus-5-5)"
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
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: TEC-STD-DOC
      verdict: "✗"
      reason: "ComBat, Harmony and limma cite primary references, but the regression/LOESS confounder adjustment (adjust_confounders, adjust_confounders_batchwise), which is also the drift-correction path, has no reference. See 1."
    - criterion: TEC-UNB-BIOLOGY
      verdict: "✗"
      reason: "Optional ways to protect biology exist (ComBat preserve covariates, limma Class design, fitting on QC samples), but none is on by default, Harmony has none, and nothing accounts for or warns about the degrees of freedom the correction uses before downstream tests. See 2."
    - criterion: TEC-PRV-RAW
      verdict: "✓"
      reason: "Correction writes data_NN.tsv into its own step folder; the previous step's uncorrected data_NN.tsv stays in its own folder. See 3."
    - criterion: TEC-STD-TEST
      verdict: "✗"
      reason: "The repository has no tests at all, so correction is never tested on data with a known technical effect. See 4."
  features:
    - label: technical effects handled as a corrected matrix
      status: "found"
      implementation: "CORRECTION module, correct_method = combat | harmony | adjust_confounders | adjust_confounders_batchwise (Python); limma | combat_r (R)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L90-L219"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L22-L25"
    - label: technical effects handled as a model term
      status: "not found"
    - label: run-order drift correction
      status: "found"
      implementation: "correct_method = adjust_confounders (or adjust_confounders_batchwise) with adjust_cols = [\"Order\"], adjust_cols_dtypes = [\"continuous\"], adjust_model = loess (or a linear model), optionally fitted on QC samples via adjust_fitsamples_meta_column/_level"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L788-L816"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L84-L91"
  new_features:
    - label: "correction model fitted on reference (QC) samples only, then applied to all samples"
      implementation: "combat_fitsamples_meta_column/_level (combat); adjust_fitsamples_meta_column/_level (adjust_confounders, adjust_confounders_batchwise)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L193-L210"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L77-L78"
    - label: "per-feature covariate adjustment applied only where the association test is significant"
      implementation: "correct_method = adjust_confounders / adjust_confounders_batchwise with adjust_alpha"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L698-L705"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L24-L25"
    - label: "PCA-space batch integration (Harmony)"
      implementation: "correct_method = harmony"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L45-L88"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L22-L22"
  defects:
    - summary: "With adjust_covariates_onebyone = 0 and adjust_covariates_over_same_ids_per_batch = 1, the per-batch p-value columns are renamed with a _batch<b> suffix and a column 'pval' is filled with a column-wise min (no axis=1). adjust_confounders then looks up 'pval_<covariate>', which does not exist. The documented option cannot work in this mode (the code carries a #TODO)."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L998-L1003"
    - summary: "fitsamples_idx_list is documented for combat_r (Parameter_Overview and manual p. 70), but the R batchcorrect_combat never reads it and always fits on all samples."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L322-L352"
    - summary: "'logistic' is listed as an allowed adjust_model, but correct_method = adjust_confounders rejects it as not implemented (the batchwise path does not check)."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1394-L1398"
    - summary: "In adjust_confounders_batchwise, an early return when a batch has no fit samples returns the list corr_dfs instead of a DataFrame; __main__ then calls corr_df.to_csv on it, so the error surfaces as a generic exception."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1011-L1015"
  not_run:
    - "Nothing was executed (per skill rules): no behaviour of ComBat/Harmony/limma/LOESS correction was observed on data."
    - "docs/Manual_PrePAIReD.pdf (section 5.7, pp. 63-71) was read, but PDF pages cannot be line-anchored, so it is cited without anchors."
    - "The behaviour of the third-party libraries (pycombat, harmony-pytorch, sva, limma, skmisc loess) was not inspected."
    - "Nextflow's publishDir copying (nextflow.nf L362, L424) was not traced in full; retention of pre-correction data rests on the README folder layout and the per-step output naming in module_helper."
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

qpda-review, from local plugin (`.qpda-plugin/skills/qpda-review`), commit not known.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD && git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4 && git -C src/PrePAIReD checkout -q --detach FETCH_HEAD && git -C src/PrePAIReD rev-parse HEAD` (0)
  - `find src/PrePAIReD -type f -not -path "*/.git/*"` (0)
  - `nl -ba src/PrePAIReD/modules_python/module_correction.py` (0)
  - `nl -ba src/PrePAIReD/modules_R/module_correction.R` (0)
  - `grep -n "^def \|^    def \|correct_method\|drift\|loess\|..." src/PrePAIReD/modules_python/module_correction.py` (0)
  - `sed -n 45,220p`, `sed -n 221,360p`, `sed -n 561,1000p`, `sed -n 1000,1056p`, `sed -n 1060,1620p` on `src/PrePAIReD/modules_python/module_correction.py` (0)
  - `grep -n -i "correct\|batch\|drift\|combat\|harmony\|limma\|confound\|loess" src/PrePAIReD/README.md src/PrePAIReD/modules_python/README.md src/PrePAIReD/modules_R/README.md src/PrePAIReD/docs/Method_description.tsv src/PrePAIReD/docs/Package_references.tsv src/PrePAIReD/REPRODUCIBILITY.md src/PrePAIReD/example/README.md` (0)
  - `nl -ba src/PrePAIReD/README.md` (0), then lines 600-720 of that output
  - `grep -n -i "correct\|batch\|adjust\|combat\|harmony\|Class\|covariates" src/PrePAIReD/Initialization/Parameter_Overview.tsv` (0)
  - `grep -rn -i "degrees of freedom\|biolog\|downstream\|overcorrect\|over-correct" src/PrePAIReD --include=...` (0)
  - `grep -n "def close_module\|def write_output\|to_csv\|outname" src/PrePAIReD/modules_python/module_helper.py` (0); `sed -n 1300,1325p src/PrePAIReD/modules_python/module_helper.py` (0)
  - `grep -n "publishDir\|saveAs\|stepDir\|step_dir\|data_\${" src/PrePAIReD/nextflow.nf` (0)
  - `grep -n -A4 "G1.0\b\|G1.3\b\|G5.4\b\|G5.6\b" .../references/standards/general.md` (0)
  - two more `grep -n` calls on `module_correction.py` for exact line numbers (0)
  - Read of `docs/Manual_PrePAIReD.pdf`, pages 1-3 and 63-72
- Nothing of the tool was installed or executed; tests were read, not run (none exist). All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD's CORRECTION module turns technical effects into a corrected matrix. It offers ComBat and Harmony (Python), limma `removeBatchEffect` and `sva::ComBat` (R), plus per-feature regression or LOESS adjustment for metadata covariates such as injection order, optionally per batch and optionally fitted on QC samples only. The pre-correction data are kept in the previous step's folder (PRV ✓). The adjustment and drift methods have no primary reference. Protecting biology is optional, and nothing accounts for the degrees of freedom the correction uses. There are no tests. So TEC-STD-DOC, TEC-UNB-BIOLOGY and TEC-STD-TEST are ✗.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| TEC-STD-DOC | ✗ | ComBat, Harmony and limma cite primary references; the regression/LOESS confounder and drift adjustment has none. See 1. |
| TEC-UNB-BIOLOGY | ✗ | Protection (preserve covariates, limma Class, QC-only fit) is optional and absent for Harmony; degrees of freedom are not accounted for. See 2. |
| TEC-PRV-RAW | ✓ | Corrected data go to their own step folder; the uncorrected previous-step file is kept. See 3. |
| TEC-STD-TEST | ✗ | No tests in the repository. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| technical effects handled as a corrected matrix | found | [`correct_method` combat / harmony / adjust_confounders(_batchwise)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L90-L219), [limma / combat_r](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L265-L352), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L22-L25) |
| technical effects handled as a model term | not found | |
| run-order drift correction | found | [adjust_confounders with `adjust_cols=["Order"]`, `adjust_model=loess`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L788-L816), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L84-L91) |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| correction model fitted on reference (QC) samples only, then applied to all samples | [`combat_fitsamples_meta_*` / `adjust_fitsamples_meta_*`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L193-L210) |
| per-feature covariate adjustment applied only where the association test is significant | [`adjust_confounders` with `adjust_alpha`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L698-L705) |
| PCA-space batch integration (Harmony) | [`correct_method = harmony`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L45-L88) |

# Details

## 1. TEC-STD-DOC: references for the batch methods, none for regression or drift adjustment

`docs/Method_description.tsv` lists every correction method with a reference column. Harmony cites Korsunsky et al. 2019 (doi 10.1038/s41592-019-0619-0), both ComBat variants cite Johnson et al. 2007 (Biostatistics 8:118), and limma cites Ritchie et al. 2015 (doi 10.1093/nar/gkv007). `adjust_confounders` and `adjust_confounders_batchwise` have `-` in the reference column. These two do the per-feature regression (OLS, ridge, lasso, elastic net, Huber, Bayesian ridge) and the LOESS adjustment, and they are the tool's only drift-correction path. The docstrings and the manual (section 5.7) state several assumptions and terms. Examples: ComBat's temporary median imputation and how it weakens covariate removal (L118-L126); Harmony needs complete data; LOESS cannot extrapolate (L790-L793); the association tests and the 10×covariates rule of thumb (L345-L360, citing only a stats.stackexchange thread at L256-L276). G1.3 is therefore largely met. G1.0 is not met for the regression and LOESS methods, so the verdict is ✗.

- [Method_description.tsv: Python correction methods and references](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L22-L25)
- [Method_description.tsv: R correction methods and references](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L41-L42)
- [batchcorrect_combat docstring with assumptions](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L100-L148)
- [get_min_samples rule of thumb, no literature reference](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L256-L277)
- [adjust_confounders docstring: model options, no reference](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L568-L664)

## 2. TEC-UNB-BIOLOGY: protecting biology is optional; degrees of freedom are not accounted for

Group labels enter the correction only if the user names them, through one of these:
- `combat_cols_preserve_meta` (Python ComBat design matrix X, L179-L184; R `mod`, L329-L335)
- `Class` for limma (`design = model.matrix(~0 + Class)`, L281-L301, documented as "to avoid removing true biology")
- fitting on a QC subset (`*_fitsamples_meta_column/_level`)

All of these default to None or empty. Harmony has no preserve option at all (L45-L88), and the default `correct_method` is `combat` with no preserved covariates (Parameter_Overview L65, L79). The regression adjustment picks features by a significance test against the covariate. If the covariate is confounded with the biological groups, biological signal is removed unless QC-only fitting is used, and the documentation does not warn about this.

The tool only produces a corrected matrix and has no inference step; batch is never a model term. Nothing in the code, the parameter overview or the manual tells users that the correction uses up degrees of freedom, or that batch should be in the downstream model instead. The grep for "degrees of freedom" found hits only in the quality-assessment module's eta² code. Half of the criterion (protection) is available on request; the degrees-of-freedom half is missing. Verdict ✗.

- [limma removeBatchEffect with optional Class design](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L265-L308)
- [R ComBat with optional preserve model matrix](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L322-L352)
- [Python ComBat preserve (X) and adjust (C) covariates, QC-only fit](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L177-L210)
- [Harmony call: batch keys only, no preserved covariates](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L76-L83)
- [Parameter_Overview: defaults (combat, preserve None), Class description](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L65-L79)
- [Parameter_Overview: R limma Class parameter](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L173-L178)

## 3. TEC-PRV-RAW: uncorrected values kept in the previous step folder

Each module writes its output as `data_<counter>.tsv` (`outname` built at module_helper L1115, saved by `save_data` at L1302-L1322). The correction module ends with `helper.close_module` (module_correction L1575-L1582), and the R module writes `data_%02d.tsv` into `outpath` (L238-L247). The README folder layout shows one folder per step (`04_IMPUTATION/`, `05_CORRECTION/`, …), each holding its own `data_NN.tsv`, mask and id mapping. So the pre-correction matrix stays next to the corrected one. Masks are passed through unchanged. For the regression adjustment, `covariate_associations.tsv` also records which features were adjusted, with p-values, coefficients and R² (L1487-L1490, L1561-L1563). The README warns that rerunning in the same folder can overwrite step folders (L689). Verdict ✓.

- [README: per-step folder structure and correction extra file](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/README.md#L656-L689)
- [module_helper save_data](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1302-L1322)
- [module_correction: close_module writes the corrected data](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1575-L1581)
- [R module writes data_NN.tsv and passes the mask through](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L238-L249)

## 4. TEC-STD-TEST: no tests

The full file listing has no test directory or test files: no `tests/`, `test_*.py`, `testthat` or CI configuration. The `example/` folder contains normalisation inputs and outputs only (`03_NORMALISATION_Parameters.json`, `data_02__test__.tsv`, `data_03__test__.tsv`, `Example_normalisation.ipynb`), and the example README never mentions correction. No correctness test (G5.4) or parameter-recovery test with a simulated batch or drift effect (G5.6) exists. Verdict ✗.

- [module_correction.py header: no test reference, "TBD" notes](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1-L21)
- [example/README.md (normalisation example only)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md)

# Defects noticed

- With `adjust_covariates_onebyone = 0` and `adjust_covariates_over_same_ids_per_batch = 1`, the per-batch p-value columns get a `_batch<b>` suffix and `pval` is filled with a column-wise `.min()` (no `axis=1`). `adjust_confounders` then looks up `pval_<covariate>` (L701), which does not exist. The option documented in Parameter_Overview L92 cannot work in this mode. The code carries a `#TODO`. [module_correction.py#L998-L1003](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L998-L1003)
- `fitsamples_idx_list` is documented for `combat_r` (Parameter_Overview L176, manual p. 70), but the R `batchcorrect_combat` never reads it and always fits on all samples. [module_correction.R#L322-L352](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_correction.R#L322-L352)
- `logistic` is listed as an allowed `adjust_model` (Parameter_Overview L84), but `adjust_confounders` mode rejects it as not implemented. [module_correction.py#L1394-L1398](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1394-L1398)
- In `adjust_confounders_batchwise`, the early return for a batch with no fit samples returns the list `corr_dfs` instead of a DataFrame, and `__main__` then calls `.to_csv` on it. The intended error message is replaced by a generic exception. [module_correction.py#L1011-L1015](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_correction.py#L1011-L1015)
- No text addressed to reviewers or AI agents was found.

# Not run

- Nothing was executed (per skill rules): no behaviour of ComBat/Harmony/limma/LOESS correction was observed on data.
- `docs/Manual_PrePAIReD.pdf` (section 5.7, pp. 63-71) was read, but PDF pages cannot be line-anchored, so it is cited without anchors.
- The behaviour of the third-party libraries (pycombat, harmony-pytorch, sva, limma, skmisc loess) was not inspected.
- Nextflow's `publishDir` copying (nextflow.nf L362, L424) was not traced in full; retention of pre-correction data rests on the README folder layout and the per-step output naming in module_helper.
