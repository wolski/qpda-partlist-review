---
title: "prepaired — Filtering: AI-assisted part review"
author: "not stated in prompt (AI-assisted, claude-code (version not recorded) / claude-opus-5-5)"
date: 2026-12-09
qpda:
  schema: 1
  kind: review
  tool: prepaired
  part: filtering
  components:
    - name: PrePAIReD
      repository: https://github.com/Ralser-lab/PrePAIReD
      version: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
      commit: 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
  harness: claude-code (version not recorded)
  model: claude-opus-5-5
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✗"
      reason: "Fixed-threshold filters are documented with their rule and the DIA-NN filters cite DIA-NN, but the rule of the automated missingness thresholds (mean + z·SD; empirical quantile) is not stated in user documentation and its parameter is mislabelled a 'significance level'. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✓"
      reason: "No filter reads condition or group labels; detection proportions are computed over all samples. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "A per precursor × sample mask with a code→rule table, filtered_samples.tsv and id_mapping flags record most removals, but samples missing from the metadata are dropped from data and mask with only a count logged. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "The repository contains no tests for any filter; no correctness or edge-case tests exist. See 4."
  features:
    - label: filter by q-value or score
      status: "found"
      implementation: "FILTERING_LONG flags filter_by_qvalue, filter_by_global_qvalue, filter_by_gg_qvalue, filter_by_pg_qvalue, filter_by_global_pg_qvalue, filter_by_p_qvalue, filter_by_lib_qvalue, filter_by_lib_pg_qvalue (qvalue_thresh, lib_qvalue_thresh), filter_by_PEP, filter_by_MScorr, filter_by_evidence, filter_by_MScorr_evidence_combined; select_filtering_columns() + filtering() in module_filtering_long.py"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L133-L227"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L17-L35"
    - label: filter by number of peptides per protein
      status: "found"
      implementation: "filtering_wide_methods = filter_proteins_by_peptide_count (min_peptides) or filter_proteins_by_precursor_count (min_precursors); filter_proteins_by_id_count() in module_filtering_wide.py"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L368-L444"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L110-L111"
    - label: filter by detection count across all samples
      status: "found"
      implementation: "filtering_wide_methods = filter_precursors_by_detection_proportion (precursor_missingness_thresh, precursor_missingness_confidence); filter_precursors_by_detection_proportion() in module_filtering_wide.py"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L216-L322"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L99-L100"
    - label: filter by detection count per group
      status: "not found"
  new_features:
    - label: "sample removal by missing-value proportion with data-derived threshold"
      implementation: "filtering_wide_methods = filter_samples_by_detection_proportion (sample_missingness_thresh, sample_missingness_confidence)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L151-L210"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L97-L98"
    - label: "protein-wise rescue of precursors by detection in samples where the protein is detected"
      implementation: "proteinwise_precursor_missingness, proteinwise_precursor_missingness_min_precursors in filter_precursors_by_detection_proportion"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L288-L318"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L101-L102"
    - label: "sample removal by metadata annotation"
      implementation: "filtering_wide_methods = filter_samples_by_metadata (sample_filter_cols, sample_filter_operators, sample_filter_values)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L38-L148"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L94-L96"
    - label: "exclusion list filter (e.g. contaminants)"
      implementation: "filtering_wide_methods = filter_precursors_by_exclusion_list (exclusion_list_fp, exclusion_list_id_col)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L325-L365"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L106-L107"
    - label: "proteotypicity and feature-annotation filter"
      implementation: "FILTERING_LONG flag filter_proteotypic; filtering_wide_methods = filter_precursors_by_metadata (precursor_filter_col, precursor_filter_operator, precursor_filter_value)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L545-L640"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L103-L105"
    - label: "removal of features by label substring (e.g. heavy SILAC)"
      implementation: "filtering_wide_methods = filter_precursors_by_peptide_labels (remove_label, is_remove_label_regex)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L647-L689"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L108-L109"
    - label: "removal of identified but unquantified (zero) values"
      implementation: "FILTERING_LONG flag filter_by_zero_values"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L229-L235"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L27-L27"
    - label: "user-defined column/operator/value filters on search-engine output"
      implementation: "FILTERING_LONG ms_filter_columns, ms_filter_operators, ms_filter_values, ms_filter_dtypes; select_custom_filtering_columns()"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L367-L420"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L39-L42"
  defects:
    - summary: "select_filtering_columns() returns only inside the filter_by_zero_values branch, so it returns None when that flag is off and filtering() then iterates over None."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L229-L237"
    - summary: "Combined MS1-correlation/mass-evidence filter reads item['Ms1.Profile.Corr'] (a key that does not exist), so it always falls to the 'filter skipped' branch; the code also sums the scores (corr + 0.5·evidence) while the documentation says product (corr * 0.5 * evidence)."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L468-L480"
    - summary: "Input-validation guards test for the misspelt '###ERRROR###', so the documented 'Returning unfiltered data' early return never triggers (four functions); one message also uses '##ERROR###' and one reports precursor_col instead of protein_col."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L402-L412"
    - summary: "filter_precursors_by_metadata: for missing-value filtering the drop list computed in the 'None' branch (using data_df.columns instead of the index for '==') is overwritten by the generic comparison below it."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L596-L627"
    - summary: "filter_by_precursorcharge, preccharge_min and preccharge_max are documented parameters, but the implementing function is commented out (string literal) and never called."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L670-L711"
    - summary: "filter_precursors_by_detection_proportion docstring says precursor_thresh is 0–100% while the code requires 0–1."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L229-L267"
    - summary: "Parameter_Overview describes proteinwise_precursor_missingness_min_precursors as the number of detected precursors needed to count a protein as detected in a sample; the code uses it as the minimum number of precursors of the protein in the data for eligibility."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L299-L302"
    - summary: "Mask label for filter_precursors_by_metadata uses the full ';'-joined precursor_filter_col parameter instead of the current filter column, so repeated calls share one mask code."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1194-L1200"
    - summary: "Logged percentage of excluded samples divides by the number of remaining samples, not the number before filtering."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1051-L1053"
  not_run:
    - "No code was executed (per skill rules); all findings are source-traced. Defects listed were not confirmed by running the pipeline."
    - "docs/Manual_PrePAIReD.pdf and the image_versions PDF were not read; filter documentation was assessed from Parameter_Overview.tsv, Method_description.tsv, README.md and docstrings."
    - "The Nextflow wiring (nextflow.nf) and the GUI (Initialization/gui.py) were not traced in detail; entry points are taken as the documented FILTERING_LONG / FILTERING_WIDE parameters."
    - "Harness version could not be recorded without running a non-inspection command."
---

# Prompt

> Use the qpda-review skill to review one part of one tool.
>
> Tool: prepaired
> Part: filtering
> Components, each to be cloned at the given version:
> - PrePAIReD: https://github.com/Ralser-lab/PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
>
> Write the report to ./report.md in the current directory, following the skill's report template exactly. Do not modify the cloned repositories. Work without asking questions; record anything you could not check under "Not run".

# Skill

qpda-review, from local plugin (`.qpda-plugin/skills/qpda-review`), commit unknown.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status:
  - `git init -q src/PrePAIReD && git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4 && git -C src/PrePAIReD checkout -q --detach FETCH_HEAD && git -C src/PrePAIReD rev-parse HEAD` (0)
  - `ls <skill>/references <skill>/references/standards` (0)
  - `find src/PrePAIReD -type f -not -path "*/.git/*"` (0)
  - `nl -ba src/PrePAIReD/modules_python/module_filtering_long.py` (0)
  - `nl -ba src/PrePAIReD/modules_python/module_filtering_wide.py` (0)
  - `nl -ba src/PrePAIReD/modules_python/module_helper.py | sed -n '1490,1515p'` (0), `... sed -n '517,556p'` (0), `... sed -n '1258,1322p'` (0)
  - `grep -n -i "filter\|missingness\|q.value\|exclusion\|peptide\|contamin" src/PrePAIReD/README.md` (0)
  - `nl -ba src/PrePAIReD/docs/Method_description.tsv` (0)
  - `grep -n -i "FILTERING\|missingness\|..." src/PrePAIReD/Initialization/Parameter_Overview.tsv` (0) and `grep -n -i "module_filtering_wide\|qvalue\|filter_by_\|module_filtering_long	FILTERING" src/PrePAIReD/Initialization/Parameter_Overview.tsv` (0)
  - `grep -n -i "filter\|missingness\|qvalue" src/PrePAIReD/modules_python/README.md src/PrePAIReD/Initialization/README.md src/PrePAIReD/example/README.md src/PrePAIReD/REPRODUCIBILITY.md` (1, no matches)
  - `grep -rn -i -l "test" src/PrePAIReD --include=*.py --include=*.R --include=*.nf --include=*.sh` (0)
  - `grep -rn -i "def test\|unittest\|pytest\|testthat" src/PrePAIReD` (0; only `.gitignore` matches)
  - `grep -n -i "mask\|FILTERING\|filtered_samples\|id_mapping" src/PrePAIReD/README.md` (0)
  - `grep -n -i "group\|condition\|contrast" src/PrePAIReD/modules_python/module_filtering_wide.py src/PrePAIReD/modules_python/module_filtering_long.py` (0)
  - Content searches of `module_helper.py` with the Grep tool (mask/close_module) and of the standards file `general.md` (G1.0, G1.3, G5.4, G5.8).
- Nothing of the tool was installed or executed; tests were read, not run (none exist). All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD filters in two pipeline steps: FILTERING_LONG applies per precursor × run thresholds on DIA-NN q-values and scores (plus user-defined column filters), and FILTERING_WIDE removes samples and precursors by missingness (fixed or data-derived threshold), metadata, exclusion lists, labels and minimum peptides/precursors per protein. No filter uses group labels, and a precursor × sample mask with a code table records most removals. The automated-threshold rules are not documented for users, samples absent from the metadata leave no record, and there are no tests.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✗ | Fixed-threshold filters are documented with their rule and DIA-NN is cited, but the automated missingness-threshold rule is not stated in user documentation and its parameter is mislabelled a "significance level". See 1. |
| FLT-UNB-LABELS | ✓ | No filter reads condition or group labels; detection proportions are computed over all samples. See 2. |
| FLT-PRV-RECORD | ✗ | Mask, mask description, filtered_samples.tsv and id_mapping flags record most removals, but samples missing from the metadata are dropped with only a count logged. See 3. |
| FLT-STD-TEST | ✗ | No tests exist for any filter. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [FILTERING_LONG q-value/PEP/score flags, `select_filtering_columns` + `filtering`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L133-L227), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L17-L35) |
| filter by number of peptides per protein | found | [`filter_proteins_by_peptide_count` / `filter_proteins_by_precursor_count` → `filter_proteins_by_id_count`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L368-L444), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L110-L111) |
| filter by detection count across all samples | found | [`filter_precursors_by_detection_proportion`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L216-L322), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L99-L100) |
| filter by detection count per group | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| sample removal by missing-value proportion with data-derived threshold | [`filter_samples_by_detection_proportion`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L151-L210) |
| protein-wise rescue of precursors by detection in samples where the protein is detected | [`proteinwise_precursor_missingness`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L288-L318) |
| sample removal by metadata annotation | [`filter_samples_by_metadata`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L38-L148) |
| exclusion list filter (e.g. contaminants) | [`filter_precursors_by_exclusion_list`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L325-L365) |
| proteotypicity and feature-annotation filter | [`filter_precursors_by_metadata`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L545-L640) |
| removal of features by label substring (e.g. heavy SILAC) | [`filter_precursors_by_peptide_labels`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L647-L689) |
| removal of identified but unquantified (zero) values | [`filter_by_zero_values`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L229-L235) |
| user-defined column/operator/value filters on search-engine output | [`ms_filter_columns` etc., `select_custom_filtering_columns`](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L367-L420) |

# Details

## 1. FLT-STD-DOC: rules documented for fixed thresholds, not for automated ones

The fixed-threshold filters are documented with their rule in `Parameter_Overview.tsv`, the parameter reference the GUI uses. Each q-value, PEP, score and zero-value flag states the column, the direction and how ties are handled (for example "excludes precursors per run with Q.Value above qvalue_thresh (precursors with Q.Value == qvalue_thresh are kept)"). The minimum peptides and precursors filters, the sample and precursor missingness thresholds, the exclusion list and the metadata and label filters are documented the same way. `docs/Method_description.tsv` gives one line per filter and cites the DIA-NN paper for the long-format filters on DIA-NN scores, which meets G1.0 for the one published method used.

The automated threshold is the default (`sample_missingness_thresh` and `precursor_missingness_thresh` default to `None`). The user documentation says only that it is "estimated from data automatically based on parametric/non-parametric statistical approach". The code sets the threshold to the mean plus `norm.ppf(alpha)` times the SD of per-sample missingness for samples, and to the empirical `alpha`-quantile of per-precursor missingness for precursors. Neither rule appears in the user documentation. The parameters are also described as a "significance level", while 0.95 is used as a quantile or confidence level. This conflicts with G1.3 (terminology clarified and unambiguous). Met: rules for the fixed filters and the DIA-NN reference. Not met: the rule and terminology for the default automated thresholds.

- [Parameter_Overview: long-format filter rules](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L16-L42)
- [Parameter_Overview: wide-format filter rules, "significance level"](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L93-L111)
- [Method_description: filter summaries and DIA-NN reference](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L12-L21)
- [calculate_optimum_threshold: mean + z·SD or quantile](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L783-L816)

## 2. FLT-UNB-LABELS: no group labels enter filtering

None of the filtering functions takes a condition, group or contrast argument. `condition_on_detection_proportion` computes the mean missingness over the whole matrix (all samples for a precursor, all precursors for a sample). The sample and precursor detection filters compare that value with one global threshold. The optional protein-wise rescue conditions on samples where other precursors of the same protein are detected, which is not a group label. `filter_samples_based_on_metadata` filters on a user-named metadata column (default `Corrupted`) for QC exclusion, not on the experimental design. The only place a sample-group column appears in either module is the deprecated `create_profiles`, which sits inside a string literal and never runs. Because filtering is label-free, there is no consequence for the later test to document.

- [condition_on_detection_proportion: missingness over all samples](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L761-L780)
- [filter_precursors_by_detection_proportion signature and global thresholding](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L216-L322)
- [filter_samples_by_detection_proportion](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L151-L210)
- [deprecated create_profiles (string literal) is the only group-column use](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L824-L980)

## 3. FLT-PRV-RECORD: mask records most removals, but not unmatched samples

FILTERING_LONG builds a code table (`mask_description_df`: "not measured", "measured and kept", one code per filter). `filtering()` writes, for each precursor × run entry that fails a filter, that filter's code into `mask_arr`. A later failing filter overwrites an earlier code, so only one rule per entry is kept; the log states that the filters overlap. `create_mask` turns this into a precursor × sample `mask_df`. `close_module` saves it as `*_mask.tsv` and `*_mask_description.tsv`. Filtered values are set to NaN in the data table (`long_to_wide_format`), and the input report is left unchanged, so the values can be recovered from it.

FILTERING_WIDE loads that mask. After each method, `update_mask` replaces "measured and kept" with a new code for the method in the removed rows or columns. Removed samples are also written to `filtered_samples.tsv`, and removed precursors are flagged per rule in `id_mapping.tsv` (missingness, peptide/precursor count, exclusion list and label filters). Not met: `exclude_runs_not_in_metadata` drops runs whose file is not in the metadata, and `rename_filter_mask_columns` drops the same runs from the mask. Only the count goes into the log, so these sample removals have no recorded rule per sample. `filter_precursors_by_metadata` also writes no `id_mapping` flag, although it does write a mask code.

- [filtering(): per-entry mask code, last rule overwrites](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L461-L511)
- [mask code table construction](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1112-L1149)
- [create_mask and long_to_wide_format (filtered values set to NaN)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L514-L606)
- [update_mask](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L821-L888)
- [filtered_samples.tsv and id_mapping.tsv saved](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1299-L1312)
- [save_mask / save_mask_description](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1262-L1300)
- [exclude_runs_not_in_metadata: only a count is logged](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L294-L330)
- [rename_filter_mask_columns trims the mask to metadata samples](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L544-L549)

## 4. FLT-STD-TEST: no tests

The repository has no test directory and no test files. A search for `def test`, `unittest`, `pytest` and `testthat` matches only a `.gitignore` entry. `Initialization/error_check.py` checks parameters before a run; it is not a test of filter results. Nothing tests the filters against known results (G5.4), against empty input (G5.8a) or against all-missing rows or columns (G5.8c). The functions do contain runtime guards: `close_module` stops on empty output, and FILTERING_LONG warns when the filtered input is empty.

- [module_filtering_wide.py: no accompanying tests; guards only in main](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L896-L1318)
- [close_module empty-data check](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1496-L1499)
- [.gitignore pytest cache entry (only test-related match)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/.gitignore#L31-L32)

# Defects noticed

- `select_filtering_columns()` returns only inside the `filter_by_zero_values` branch, so it returns `None` when that flag is off: [module_filtering_long.py#L229-L237](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L229-L237)
- The combined MS1-correlation/mass-evidence filter reads `item["Ms1.Profile.Corr"]`, a key that does not exist, so the filter is always skipped. The code also sums the two scores (corr + 0.5·evidence), while [Parameter_Overview L29](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L29-L29) documents a product: [module_filtering_long.py#L468-L480](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L468-L480)
- The input-validation guards check for the misspelt `"###ERRROR###"`, so the documented "Returning unfiltered data" never happens. This affects L96, L359, L411 and L593. L404 writes `##ERROR###`, and L408 names `precursor_col` instead of `protein_col`: [module_filtering_wide.py#L402-L412](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L402-L412)
- In `filter_precursors_by_metadata`, the drop list for filtering on missing values is overwritten by the generic comparison below it, and the `==` branch uses `data_df.columns` instead of the index: [module_filtering_wide.py#L596-L627](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L596-L627)
- The precursor-charge filter is documented ([Parameter_Overview L36-L38](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L36-L38)), but its implementation is commented out: [module_filtering_long.py#L670-L711](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L670-L711)
- The docstring says `precursor_thresh` is a percentage (0–100), but the code accepts only 0–1: [module_filtering_wide.py#L229-L267](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L229-L267)
- `proteinwise_precursor_missingness_min_precursors` means different things in [Parameter_Overview L102](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L102-L102) (precursors detected per sample) and in the code (precursors of the protein in the data): [module_filtering_wide.py#L299-L302](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L299-L302)
- The mask label for `filter_precursors_by_metadata` is the full `;`-joined `precursor_filter_col` parameter, not the current column: [module_filtering_wide.py#L1194-L1200](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1194-L1200)
- The logged percentage of excluded samples is divided by the number of samples remaining, not the number before filtering: [module_filtering_wide.py#L1051-L1053](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1051-L1053)

# Not run

- No code was executed (per skill rules); all findings are source-traced. The defects listed were not confirmed by running the pipeline.
- `docs/Manual_PrePAIReD.pdf` and `image_versions/image_versions_unified_env_all_1.0.pdf` were not read; filter documentation was assessed from `Parameter_Overview.tsv`, `Method_description.tsv`, `README.md` and docstrings.
- The Nextflow wiring (`nextflow.nf`) and the GUI (`Initialization/gui.py`) were not traced in detail; entry points are taken as the documented FILTERING_LONG / FILTERING_WIDE parameters.
- The harness version could not be recorded without running a non-inspection command.
