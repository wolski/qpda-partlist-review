---
title: "prepaired — Filtering: AI-assisted part review"
author: "qpda review operator (AI-assisted, pi 1.8.0 / Qwen/Qwen4-35B-A3B-FP8)"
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
  harness: pi 1.8.0
  model: Qwen/Qwen4-35B-A3B-FP8
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✓"
      reason: "Every filter is documented with its rule in function docstrings, Parameter_Overview.tsv and Method_description.tsv; the q-value/PEP/MS1–MS2 filtering step cites the DIA-NN primary reference. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✓"
      reason: "No filter function takes or reads experimental group labels; missingness and count filters are computed globally or per protein. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✓"
      reason: "A per-value mask (mask_df + mask_description_df), a filtered_samples.tsv and per-rule boolean columns in id_mapping.tsv record every removal with its rule. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "The repository contains no test suite at all; no correctness or edge-case tests for any filter exist. See 4."
  features:
    - label: "filter by q-value or score"
      status: "found"
      implementation: "FILTERING_LONG module: parameters filter_by_qvalue, filter_by_global_qvalue, filter_by_gg_qvalue, filter_by_pg_qvalue, filter_by_global_pg_qvalue, filter_by_p_qvalue, filter_by_lib_qvalue, filter_by_lib_pg_qvalue (qvalue_thresh / lib_qvalue_thresh), filter_by_PEP, filter_by_MScorr, filter_by_evidence, filter_by_MScorr_evidence_combined"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L104-L248"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L17-L35"
    - label: "filter by number of peptides per protein"
      status: "found"
      implementation: "FILTERING_WIDE method filter_proteins_by_peptide_count (parameter min_peptides, counting column peptide_col), implemented in filter_proteins_by_id_count; a sibling method filter_proteins_by_precursor_count counts precursors instead"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L368-L444"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L110-L111"
    - label: "filter by detection count across all samples"
      status: "found"
      implementation: "FILTERING_WIDE methods filter_precursors_by_detection_proportion and filter_samples_by_detection_proportion, with a user-set missingness threshold or an automated threshold from calculate_optimum_threshold"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L151-L322"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L97-L102"
    - label: "filter by detection count per group"
      status: "not found"
  new_features:
    - label: "filter samples by metadata column"
      implementation: "FILTERING_WIDE method filter_samples_by_metadata (parameters sample_filter_cols, sample_filter_operators, sample_filter_values), e.g. dropping runs flagged 'Corrupted'"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L38-L148"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L94-L96"
    - label: "exclude features by ID exclusion list"
      implementation: "FILTERING_WIDE method filter_precursors_by_exclusion_list (parameters exclusion_list_fp, exclusion_list_id_col), e.g. contaminants"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L325-L365"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L19"
    - label: "filter precursors by ID substring (e.g. SILAC labels)"
      implementation: "FILTERING_WIDE method filter_precursors_by_peptide_labels (parameters remove_label, is_remove_label_regex)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L647-L691"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L20"
    - label: "filter precursors by an annotation column in the ID mapping"
      implementation: "FILTERING_WIDE method filter_precursors_by_metadata (parameters precursor_filter_col, precursor_filter_operator, precursor_filter_value), e.g. keeping only proteotypic precursors"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L545-L645"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L18"
  defects:
    - summary: "Error fallbacks check for the typo '###ERRROR###' while the messages are logged as '###ERROR###', so the documented 'return unfiltered data' path never triggers"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L92-L97"
    - summary: "update_mask's docstring says the new mask value is one greater than the second-largest existing value, but the code (the second-largest branch is commented out) uses the largest"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L866-L873"
    - summary: "Parameter_Overview.tsv documents the combined MS1–MS2 filter rule as 'Ms1.Profile.Corr * 0.5 * Mass.Evidence' while the code computes Ms1.Profile.Corr + 0.5 * Mass.Evidence"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L466-L470"
    - summary: "In filter_proteins_by_id_count the error message for a missing protein_col names precursor_col instead"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L407-L408"
  not_run:
    - "docs/Manual_PrePAIReD.pdf (the manual referenced by the README) was not read: PDF text extraction was outside the permitted read-only commands; filter documentation in the manual is therefore unverified."
    - "Nothing was executed; no pipeline run, no GUI (Initialization/gui.py) interaction and no parameter generation was performed, so the documented behaviour was assessed from source and parameter tables only."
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

qpda-review, from https://github.com/wolski/qpda-partlist-review.git at 3213704b8b3f06fe532b7f77087bb3a966a178ca.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4
- Commands run, verbatim, with their exit status: `git init -q src/PrePAIReD`, `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4`, `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD`, `git -C src/PrePAIReD rev-parse HEAD` (all exit 0); then read-only inspection with `ls`, `grep`, `rg`-style searches, `nl -ba`, `sed -n`, `find`, `wc` (all exit 0).
- Nothing of the tool was installed or executed; tests were read, not run (no test suite exists). All evidence is source-traced.
- No files in the cloned repositories were modified.

# Headline

PrePAIReD filters in two pipeline modules: a long-format step (FILTERING_LONG) that filters DIA-NN precursor identifications by q-value, PEP, MS1–MS2 correlation and mass evidence while building a per-value provenance mask, and a wide-format step (FILTERING_WIDE) that filters samples and precursors by missingness (with a user-set or statistically automated threshold), proteins by minimum peptide/precursor count, and features by metadata, exclusion lists, ID-mapping annotations and ID substrings. Documentation of the rules is thorough and group labels never enter a filter, and every removal is recorded with its rule in mask/id-mapping files. The one clear gap is testing: the repository contains no test suite, so no filter is verified against known results or edge cases.

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✓ | Each filter's rule is documented in its docstring, in Parameter_Overview.tsv and in Method_description.tsv; the DIA-NN-based step cites the DIA-NN primary reference. See 1. |
| FLT-UNB-LABELS | ✓ | No filter function receives or reads experimental group labels; all rules are computed globally, per protein or from user-supplied metadata/ID columns. See 2. |
| FLT-PRV-RECORD | ✓ | Removals are recorded per value in mask_df with mask_description_df mapping each numeric mask value to its rule, plus filtered_samples.tsv and per-rule columns in id_mapping.tsv. See 3. |
| FLT-STD-TEST | ✗ | No tests exist anywhere in the repository; correctness (G5.4) and edge-case (G5.8a, G5.8c) testing is absent. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [FILTERING_LONG filters (filter_by_qvalue, filter_by_global_qvalue, filter_by_gg_qvalue, filter_by_pg_qvalue, filter_by_global_pg_qvalue, filter_by_p_qvalue, filter_by_lib_qvalue, filter_by_lib_pg_qvalue, filter_by_PEP, filter_by_MScorr, filter_by_evidence, filter_by_MScorr_evidence_combined)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L104-L248), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L17-L35) |
| filter by number of peptides per protein | found | [filter_proteins_by_peptide_count → filter_proteins_by_id_count](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L368-L444), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L110-L111) |
| filter by detection count across all samples | found | [filter_precursors_by_detection_proportion and filter_samples_by_detection_proportion](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L151-L322), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L97-L102) |
| filter by detection count per group | not found | |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter samples by metadata column | [filter_samples_based_on_metadata (method filter_samples_by_metadata)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L38-L148) |
| exclude features by ID exclusion list | [filter_precursors_by_exclusionlist (method filter_precursors_by_exclusion_list)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L325-L365) |
| filter precursors by ID substring (e.g. SILAC labels) | [filter_precursors_by_peptide_labels](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L647-L691) |
| filter precursors by an annotation column in the ID mapping | [filter_precursors_by_metadata (method filter_precursors_by_metadata)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L545-L645) |

# Details

## 1. FLT-STD-DOC: filters documented with their rules

PrePAIReD documents its filters on three levels. Every filter function carries a docstring stating the rule and its parameters (for example `filter_precursors_by_detection_proportion`, module_filtering_wide.py L216-L258, which documents the global threshold, the optional protein-wise recovery and its edge semantics). `Initialization/Parameter_Overview.tsv` gives, for every filter parameter, its type, default, allowed range and a plain-language rule statement (e.g. rows 16–42 for the long-format identification filters and thresholds, rows 93–111 for the wide-format methods, missingness thresholds and minimum peptide/precursor counts). `docs/Method_description.tsv` lists each filtering method with a short description and, for the DIA-NN-based long-format step, the primary reference of DIA-NN (Vaudel et al., https://www.nature.com/articles/s41592-019-0638-x). The wide-format methods are standard operations (missingness thresholding, minimum peptide counts) for which no published method is claimed, and their rows in Method_description.tsv mark the reference as "-", which is consistent with G1.0's scope (implementations of prior methods need a primary reference). Statistical wording ("parametric"/"non-parametric statistical approach", alpha levels) is defined in the function docstrings and parameter table (G1.3).

- [FILTERING_LONG filter dictionary (q-value, PEP, correlation, evidence rules)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L104-L248)
- [filter_precursors_by_detection_proportion docstring](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L216-L258)
- [Parameter_Overview.tsv filter parameter documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L16-L42)
- [Method_description.tsv filtering rows with DIA-NN reference](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L12-L21)

## 2. FLT-UNB-LABELS: filters do not use group labels

I read the signature and body of every filtering entry point. In FILTERING_LONG, `select_filtering_columns` (L104-L248) builds per-precursor, per-run filters from DIA-NN score columns only (Q.Value family, PEP, Ms1.Profile.Corr, Mass.Evidence, zero quantities, proteotypicity), and `filtering` (L424-L512) applies column-wise comparisons; no metadata or group argument enters. In FILTERING_WIDE, `filter_samples_by_detection_proportion` (L151-L213) and `filter_precursors_by_detection_proportion` (L216-L322) compute missingness over all columns/rows (`condition_on_detection_proportion`, L761-L780, is a plain `isna().mean`); the optional protein-wise recovery (L296-L318) conditions on co-detection of precursors of the same protein, not on experimental groups. `filter_proteins_by_id_count` (L368-L444) counts IDs per protein without any group input. `filter_samples_based_on_metadata` (L38-L148) uses a user-designated metadata column (e.g. 'Corrupted'), not the experimental design; the tool never derives a filter rule from its `Sample.Type`/group columns within this part (group columns appear in FILTERING_LONG only in deprecated, commented-out code, and per-group computations elsewhere in the repository belong to QC statistics in modules_R/utils.R, not to filtering). Since no filter consumes group labels, there is no consequence for downstream testing to account for.

- [filter_samples_by_detection_proportion](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L151-L213)
- [filter_precursors_by_detection_proportion (global threshold and protein-wise recovery)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L216-L322)
- [condition_on_detection_proportion and calculate_optimum_threshold](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L761-L819)
- [select_filtering_columns (score-based rules only)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L104-L190)

## 3. FLT-PRV-RECORD: removals recorded with their rule and recoverable

In the long-format step, `filtering` writes the numeric rule code of each failed filter into `mask_arr` per precursor and run, and logs a per-filter exclusion count (module_filtering_long.py L424-L512); `create_mask` turns this into a dense `mask_df` with precursor rows and sample columns, and `mask_description_df` maps every numeric mask value to its rule name (L514-L555; the initial rule table is set up at L1110-L1120). Removed values therefore stay traceable to the exact rule even after they are set to NaN/removed from the wide matrix. In the wide-format step, each method snapshots rows/columns before filtering, calls `update_mask` (L821-L893) to overwrite the mask value of removed precursors/samples from "measured and kept" to the method's value, additionally flags removed precursors as `True` in per-rule boolean columns of `id_mapping_df` (e.g. L1082-L1085, L1130-L1133), writes removed samples with their rule columns to `filtered_samples.tsv` and the annotated `id_mapping.tsv` to the output directory (L1302-L1309). Because the mask and ID mapping retain the removed features/samples and the rule that removed them, they can be recovered for inspection; the values themselves are dropped from the working matrix by design and handled in the imputation part.

- [filtering: per-value mask assignment and per-filter tracking](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L424-L512)
- [create_mask](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L514-L555)
- [update_mask](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L821-L893)
- [peptide-count filter: mask update and id_mapping flagging](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1118-L1133)
- [filtered_samples.tsv and id_mapping.tsv written at module end](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1302-L1309)

## 4. FLT-STD-TEST: no tests for any filter

The criterion requires filters to be tested against known results and edge cases such as empty input and all-missing rows (G5.4, G5.8a, G5.8c). I searched the whole repository: `find` for test files and `grep` for `pytest`, `unittest` and `def test_` across all `.py` and `.R` files returned nothing; the only matches for "test" are example data files named `data_02__test__.tsv` and `data_03__test__.tsv` in `example/`. There is consequently no correctness test for the missingness-threshold computation, the automated threshold (`calculate_optimum_threshold`), the protein-wise recovery logic or any of the score filters, and no edge-case test for empty inputs or all-missing rows. The tool claims this part extensively (both filtering modules, parameter tables, documentation), so the criterion fails on the documented design's lack of tests.

- [Repository tree has no tests directory or test files (only example data files match "test")](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/data_02__test__.tsv)
- [calculate_optimum_threshold — untested statistical threshold](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L783-L819)

# Defects noticed

- Error fallbacks never trigger: messages are appended as `###ERROR###` but the guard checks the typo `###ERRROR###`, so the documented behaviour "log an error and return unfiltered data" (filter_samples_based_on_metadata docstring, L48-L51) cannot happen; execution continues into code that will raise on the missing key. Same pattern at module_filtering_wide.py L96, L359, L411, L537, L593. [link](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L92-L97)
- `update_mask` docstring (L831-L834) states the new mask value is "one greater than the second-largest value in mask_description_df['value'] (or the largest if fewer than two values exist)", but the second-largest branch is commented out and the code always uses the largest (L868-L873). [link](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L866-L873)
- Parameter_Overview.tsv row 29 documents `filter_by_MScorr_evidence_combined` as excluding precursors when "Ms1.Profile.Corr * 0.5 * Mass.Evidence is below" the threshold, while the code computes `Ms1.Profile.Corr + 0.5 * Mass.Evidence` (module_filtering_long.py L469). [link](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L466-L470)
- In `filter_proteins_by_id_count`, the error message for a missing `protein_col` prints `precursor_col` (module_filtering_wide.py L407-L408). [link](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L407-L408)
- The FILTERING_LONG log message for an empty result (module_filtering_long.py L1168-L1171) warns about empty filter columns, i.e. the tool is aware of the edge case but does not test it; noted for completeness, not a contradiction.

# Not run

- `docs/Manual_PrePAIReD.pdf`, referenced by the README as the detailed description of the parameter files, was not read (PDF text extraction was outside the permitted read-only commands); any filter documentation contained only in the manual is unverified.
- No pipeline run, GUI session (`Initialization/gui.py`) or parameter generation was performed — execution of the tool is excluded by the review rules — so the parameter table and docstrings were the only documentation sources for user-facing behaviour.
- The interaction of filtering outputs with downstream modules (imputation, DE) was not traced beyond the hand-off files (mask_df, id_mapping.tsv), which belong to other parts.