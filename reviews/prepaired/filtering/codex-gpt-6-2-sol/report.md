---
title: "prepaired — Filtering: AI-assisted part review"
author: "Codex (AI-assisted, Codex version unknown / GPT-6)"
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
  harness: Codex
  model: GPT-6
  skill: qpda-review
  verdicts:
    - criterion: FLT-STD-DOC
      verdict: "✗"
      reason: "The parameter reference documents the main rules and cites DIA-NN, but describes the automated missingness percentile as a significance level. See 1."
    - criterion: FLT-UNB-LABELS
      verdict: "✗"
      reason: "Detection thresholds pool samples, but metadata predicates can select experimental conditions without guidance on downstream tests. See 2."
    - criterion: FLT-PRV-RECORD
      verdict: "✗"
      reason: "Output masks and flags identify many removals, but the filtered outputs do not retain the removed quantities. See 3."
    - criterion: FLT-STD-TEST
      verdict: "✗"
      reason: "The checkout contains a normalisation example, but no filtering assertions for known results, empty input or all-missing rows were found. See 4."
  features:
    - label: "filter by q-value or score"
      status: "found"
      implementation: "FILTERING_LONG: DIA-NN q-value and score flags"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L133-L227"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L17-L35"
    - label: "filter by number of peptides per protein"
      status: "found"
      implementation: "FILTERING_WIDE: filter_proteins_by_peptide_count (min_peptides)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1100-L1108"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L110-L111"
    - label: "filter by detection count across all samples"
      status: "found"
      implementation: "FILTERING_WIDE: filter_precursors_by_detection_proportion (precursor_missingness_thresh or automatic threshold)"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L260-L322"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L99-L101"
    - label: "filter by detection count per group"
      status: "not found"
  new_features:
    - label: "filter samples by precursor detection proportion"
      implementation: "FILTERING_WIDE: filter_samples_by_detection_proportion"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L187-L210"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L13-L15"
    - label: "filter samples by metadata"
      implementation: "FILTERING_WIDE: filter_samples_by_metadata"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L131-L148"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L93-L96"
    - label: "filter proteins by number of precursors"
      implementation: "FILTERING_WIDE: filter_proteins_by_precursor_count"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1137-L1146"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L110-L111"
    - label: "filter precursors by metadata"
      implementation: "FILTERING_WIDE: filter_precursors_by_metadata"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L626-L640"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L103-L105"
    - label: "filter precursors by identifier exclusion list"
      implementation: "FILTERING_WIDE: filter_precursors_by_exclusion_list"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L362-L365"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L106-L107"
    - label: "filter precursors by label pattern"
      implementation: "FILTERING_WIDE: filter_precursors_by_peptide_labels"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1248-L1255"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L108-L109"
    - label: "filter precursor measurements by proteotypicity"
      implementation: "FILTERING_LONG: filter_proteotypic"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L125-L131"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L16-L17"
    - label: "filter precursor measurements by zero quantity"
      implementation: "FILTERING_LONG: filter_by_zero_values"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L229-L235"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L26-L28"
    - label: "filter measurements by custom report-column comparison"
      implementation: "FILTERING_LONG: ms_filter_columns, ms_filter_operators, ms_filter_values and ms_filter_dtypes"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L402-L420"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L39-L42"
    - label: "filter precursors by detection conditional on other precursors of the same protein"
      implementation: "FILTERING_WIDE: proteinwise_precursor_missingness"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L288-L314"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L101-L102"
    - label: "filter peptides by tryptic sequence list"
      implementation: "R import CLI: --tryptic_file"
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L40-L57"
      documentation: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L101-L104"
  defects:
    - summary: "The combined MS1 correlation and mass evidence option documents multiplication, while filtering uses correlation plus half the mass evidence."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L467-L473"
    - summary: "The parameter overview exposes a precursor charge range, while the charge-specific helper is in an inactive block and the long-format dispatcher does not invoke it."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L673-L711"
    - summary: "The R import help describes protein IDs, while the implementation expects peptide sequences in a peptide column."
      evidence: "https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L40-L56"
  not_run:
    - "Runtime behavior, output recovery and edge-case results were not exercised because the review is source-only."
    - "The tracked PDF manual was not checked because the review command set permits text inspection only. The repository’s text method and parameter tables were used."
    - "Filtering inside the external msdap DIA-NN importer was not checked because its implementation is outside the pinned component."
    - "The harness version and exact model ID were not available in the supplied run metadata."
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

qpda-review, from local plugin.

# Method

- Components cloned: PrePAIReD at 5269d1639d8ce5c39d3073b47224da1f4b5d1df4.
- Commands run, verbatim, with their exit status. Search exit status 1 means no matches.
  - `cat .agents/skills/qpda-review/SKILL.md; ls -a` (exit 0)
  - `cat input/scope.json` (exit 0)
  - `cat .agents/skills/qpda-review/references/report-template.md` (exit 0)
  - `rg -n -i 'filtering' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `ls -a input` (exit 0)
  - `git init -q src/PrePAIReD` (exit 0)
  - `git -C src/PrePAIReD fetch -q --depth 1 https://github.com/Ralser-lab/PrePAIReD 5269d1639d8ce5c39d3073b47224da1f4b5d1df4` (exit 0)
  - `sed -n '33,55p' .agents/skills/qpda-review/references/partlist.md` (exit 0)
  - `head -30 harness.log` (exit 0)
  - `git -C src/PrePAIReD checkout -q --detach FETCH_HEAD` (exit 0)
  - `rg -n -A 3 'G1\.0|G1\.3|G5\.4|G5\.8a|G5\.8c' .agents/skills/qpda-review/references/standards/general.md` (exit 0)
  - `git -C src/PrePAIReD rev-parse HEAD` (exit 0)
  - `rg --files src/PrePAIReD` (exit 0)
  - `rg -ni 'q.?value|filter|contaminant|complete\.cases|dropna' src/PrePAIReD -g '*.R' -g '*.py' -g '*.md' -g '*.Rmd' -g '*.Rd' -g '*.nf'` (exit 0)
  - `rg -n '^(def |if __name__)|group|reference' src/PrePAIReD/modules_python/module_filtering_wide.py` (exit 0)
  - `rg -n '^(def |if __name__)|q.value|mask|to_csv' src/PrePAIReD/modules_python/module_filtering_long.py` (exit 0)
  - `rg -ni 'filter|test|doi' src/PrePAIReD/README.md src/PrePAIReD/modules_python/README.md src/PrePAIReD/REPRODUCIBILITY.md src/PrePAIReD/Initialization/dict_parameters.json src/PrePAIReD/Initialization/dict_flags.json` (exit 0)
  - `rg -n -A 4 'filter_by_qvalue|Mass.Evidence|mask_arr\[~filter_arr\]|filtering_operation_dict.*Proteotypic|filter_codes =|Ms1.Profile.Corr \+' src/PrePAIReD/modules_python/module_filtering_long.py` (exit 0)
  - `rg -n -A 7 'def filter_|def calculate_optimum|detection_prop|quantile|confidence|precursor_counts|elif method ==|to_csv' src/PrePAIReD/modules_python/module_filtering_wide.py -m 100` (exit 0)
  - `rg -n -i 'groupwise|per.group|by.group|condition.*filter|filter.*condition|msdap|tryptic' src/PrePAIReD/modules_R src/PrePAIReD/nextflow.nf src/PrePAIReD/modules_python/README.md -m 25` (exit 0)
  - `rg -n -A 6 'msdap|module_import|module_filtering|tryptic' src/PrePAIReD/nextflow.nf src/PrePAIReD/modules_R/module_normalisation.R src/PrePAIReD/modules_R/README.md -m 14` (exit 1)
  - `rg -n -A 4 'Description|operator|filter_by_proteotypic|filter_proteotypic|outside|>=|<=|exclude_runs' src/PrePAIReD/modules_python/module_filtering_long.py -m 35` (exit 0)
  - `rg -n -A 4 'mask_description.*to_csv|masked_df.*to_csv|data_processed_df.*to_csv' src/PrePAIReD/modules_python/module_helper.py` (exit 0)
  - `rg --files --hidden src/PrePAIReD -g '!.git/**' -g '*test*' -g '*.yml' -g '*.yaml'` (exit 0)
  - `rg -n -A 5 'Manual|01_FILTERING_LONG|02_FILTERING_WIDE|Lemke' src/PrePAIReD/README.md -m 14` (exit 0)
  - `git -C src/PrePAIReD ls-tree -r --name-only HEAD` (exit 0)
  - `rg -n -A 19 'if filter_per_protein|def condition_on_detection_proportion|def calculate_optimum_threshold|def update_mask|protein_counts =|meta.*key_operator' src/PrePAIReD/modules_python/module_filtering_wide.py` (exit 0)
  - `rg -n -A 5 'qvalue_thresh|MScorr_evidence_combined_thresh|filter_by_zero_values|filter_by_normalization_factors|sample_filter_cols|proteinwise_precursor_missingness' src/PrePAIReD/Initialization/dict_flags.json -o` (exit 0)
  - `rg -n -A 9 'module_import|intensity_by_group|function\(' src/PrePAIReD/modules_R/utils.R -m 3` (exit 0)
  - `rg -n -A 7 'nextflow run|assert|FILTERING' src/PrePAIReD/example/README.md src/PrePAIReD/nextflow.nf -m 14` (exit 1)
  - `rg -ni 'filter|q.value|missingness|tryptic' src/PrePAIReD/docs/Method_description.tsv src/PrePAIReD/Initialization/Parameter_Overview.tsv -m 65` (exit 0)
  - `rg -ni 'filter|module_import|check|assert' src/PrePAIReD/nextflow.nf src/PrePAIReD/run_pipeline.sh src/PrePAIReD/example/README.md -m 18` (exit 0)
  - `rg -n -A 17 'sample_group_col|exclude_runs_not_in_metadata\(wide|filtering_peptide_specific\(' src/PrePAIReD/modules_python/module_filtering_long.py -m 12` (exit 0)
  - `rg -n -A 9 'keep_precursors = missingness|keep_samples|dropna\(how="all"' src/PrePAIReD/modules_python/module_filtering_wide.py -m 16` (exit 0)
  - `rg -n -A 11 'candidates_pg =|if axis ==|statistics=.non|columns.*missingness' src/PrePAIReD/modules_python/module_filtering_wide.py` (exit 0)
  - `rg -n -A 5 'import_DIA|tryptic_filt\(|fwrite|write.tsv' src/PrePAIReD/modules_R/module_import.R` (exit 0)
  - `rg -n -A 3 'precursor_missingness_confidence|sample_missingness_confidence|is_remove_label_regex|precursor_filter_operator' src/PrePAIReD/Initialization/Parameter_Overview.tsv -m 8` (exit 0)
  - `rg -n 'assert|unittest|pytest|testthat' src/PrePAIReD -g '*.py' -g '*.R' -g '*.nf' -g '*.ipynb' -o -m 5` (exit 1)
  - `git --version` (exit 0)
  - `cat src/PrePAIReD/example/README.md` (exit 0)
  - `rg -n -A 11 'preccharge_min|input_origin.*custom|precursor_labels, precursor_codes' src/PrePAIReD/modules_python/module_filtering_long.py -m 12` (exit 0)
  - `rg -n -A 6 'filtered_df =|precursors_to_exclude|precursors_to_keep|check the output|.below|missingness <' src/PrePAIReD/modules_python/module_filtering_wide.py -m 27` (exit 0)
  - `rg -n -A 5 '.' src/PrePAIReD/example/README.md` (exit 0)
  - `rg -n -A 5 'tryptic <-|Remove non-tryptic|--tryptic_file|saveRDS|read\.diann' src/PrePAIReD/modules_R/module_import.R` (exit 0)
  - `rg -n -A 3 'filtering_operation_dict.update\(\{"filter_by_"|statistics ==|quantile\(alpha\)|calculate_optimum_threshold\(data_df,' src/PrePAIReD/modules_python/module_filtering_long.py src/PrePAIReD/modules_python/module_filtering_wide.py -m 10` (exit 0)
  - `git -C src/PrePAIReD status --short` (exit 0)
  - `rg -n -A 10 'if parameters_dict\["input_origin"\]|if parameters_dict\["ms_filter_columns"\]|if sum\(mask_arr==1\)|filtering_operation_dict = select|filtering_operation_dict,.*select' src/PrePAIReD/modules_python/module_filtering_long.py` (exit 0)
  - `rg -n -A 10 'isin\(exclusion_id_list\)|str.contains\(remove_label|operators\[filter_operator\]|save_data\(data_processed_df|save_mask_description\(mask_description_df' src/PrePAIReD/modules_python/module_filtering_wide.py src/PrePAIReD/modules_python/module_helper.py -m 6` (exit 0)
  - `rg -n -A 8 'module_\$|modules_python/|modules_R/|byte comparison' src/PrePAIReD/nextflow.nf -m 9` (exit 0)
  - `rg -n -o 'module_normalisation|assert|module_filtering' src/PrePAIReD/example/Example_normalisation.ipynb -m 10` (exit 0)
  - `rg -n -A 18 'intensity_by_group|qc_msdap_figures\(' src/PrePAIReD/modules_R/utils.R src/PrePAIReD/modules_R/module_import.R -m 9` (exit 0)
  - `rg -n -A 5 'module_input|module code|^#' src/PrePAIReD/modules_R/README.md src/PrePAIReD/modules_python/README.md -m 8` (exit 1)
  - `rg -n -A 6 'filter_by_MScorr_evidence_combined|filter_by_zero_values' src/PrePAIReD/modules_python/module_filtering_long.py -m 7` (exit 0)
  - `nl -ba src/PrePAIReD/modules_R/module_import.R` (exit 0)
  - `rg -n -A 10 'wide_df = wide_df\[|dropping|excluded runs|runs to be' src/PrePAIReD/modules_python/module_filtering_long.py -m 12` (exit 1)
  - `head -80 report.md` (exit 0)
  - `rg -n -A 44 'if filters_dict\["filter_by_qvalue"\]' src/PrePAIReD/modules_python/module_filtering_long.py` (exit 0)
  - `rg -n -A 13 'elif method == "filter_proteins_by_(peptide|precursor)_count"' src/PrePAIReD/modules_python/module_filtering_wide.py` (exit 0)
  - `rg -n -A 7 'excludes precursors.*greater|^Python\s+module_filtering_wide\s+FILTERING_WIDE\s+__main__' src/PrePAIReD/Initialization/Parameter_Overview.tsv -m 1` (exit 0)
- Nothing of the tool was installed or executed. The tracked example and workflow checks were inspected as text. All evidence is source-traced.
- No files in the cloned repository were modified.

# Headline

PrePAIReD filters long-format measurements by identification quality and filters wide-format matrices by completeness, protein support, metadata and identifiers. The documented design falls short of all four criteria because the automatic threshold terminology is ambiguous, metadata predicates can use experimental labels, removed quantities are absent from the filtering outputs, and the checkout has no identified filtering correctness tests. [filtering methods](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L12-L20)

# Verdicts

| Criterion | Verdict | Reason |
| --- | --- | --- |
| FLT-STD-DOC | ✗ | The parameter reference documents the main rules and cites DIA-NN, but describes the automated missingness percentile as a significance level. See 1. |
| FLT-UNB-LABELS | ✗ | Detection thresholds pool samples, but metadata predicates can select experimental conditions without guidance on downstream tests. See 2. |
| FLT-PRV-RECORD | ✗ | Output masks and flags identify many removals, but the filtered outputs do not retain the removed quantities. See 3. |
| FLT-STD-TEST | ✗ | The checkout contains a normalisation example, but no filtering assertions for known results, empty input or all-missing rows were found. See 4. |

# Features

| Feature | Status | Implementation |
| --- | --- | --- |
| filter by q-value or score | found | [FILTERING_LONG: DIA-NN q-value and score flags](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L133-L227), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L17-L35) |
| filter by number of peptides per protein | found | [FILTERING_WIDE: filter_proteins_by_peptide_count (min_peptides)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1100-L1108), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L110-L111) |
| filter by detection count across all samples | found | [FILTERING_WIDE: filter_precursors_by_detection_proportion (precursor_missingness_thresh or automatic threshold)](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L260-L322), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L99-L101) |
| filter by detection count per group | not found |  |

New features (no row yet):

| Proposed label | Implementation |
| --- | --- |
| filter samples by precursor detection proportion | [FILTERING_WIDE: filter_samples_by_detection_proportion](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L187-L210), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L13-L15) |
| filter samples by metadata | [FILTERING_WIDE: filter_samples_by_metadata](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L131-L148), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L93-L96) |
| filter proteins by number of precursors | [FILTERING_WIDE: filter_proteins_by_precursor_count](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1137-L1146), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L110-L111) |
| filter precursors by metadata | [FILTERING_WIDE: filter_precursors_by_metadata](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L626-L640), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L103-L105) |
| filter precursors by identifier exclusion list | [FILTERING_WIDE: filter_precursors_by_exclusion_list](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L362-L365), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L106-L107) |
| filter precursors by label pattern | [FILTERING_WIDE: filter_precursors_by_peptide_labels](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1248-L1255), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L108-L109) |
| filter precursor measurements by proteotypicity | [FILTERING_LONG: filter_proteotypic](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L125-L131), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L16-L17) |
| filter precursor measurements by zero quantity | [FILTERING_LONG: filter_by_zero_values](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L229-L235), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L26-L28) |
| filter measurements by custom report-column comparison | [FILTERING_LONG: ms_filter_columns, ms_filter_operators, ms_filter_values and ms_filter_dtypes](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L402-L420), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L39-L42) |
| filter precursors by detection conditional on other precursors of the same protein | [FILTERING_WIDE: proteinwise_precursor_missingness](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L288-L314), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L101-L102) |
| filter peptides by tryptic sequence list | [R import CLI: --tryptic_file](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L40-L57), [documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L101-L104) |

# Details

## 1. FLT-STD-DOC: Filter rules and references

The method table links the primary DIA-NN paper and distinguishes parametric sample filtering from nonparametric precursor filtering. The parameter overview specifies q-value boundaries, minimum peptide support and how the fixed precursor threshold relates to the total sample count. Its automatic-threshold parameters are described as significance levels, and the helper docstring refers to a confidence interval. The code uses the configured value directly as a normal quantile probability for the sample cutoff or an empirical quantile probability for the precursor cutoff. The distinction matters when interpreting a setting such as 0.95 and leaves the rule insufficiently defined in the documentation under G1.3.

- [Method table and DIA-NN reference](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/docs/Method_description.tsv#L12-L20)
- [Q-value and score options](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L17-L35)
- [Missingness settings and terminology](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L98-L102)
- [Automatic cutoff docstring and formulas](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L783-L816)

## 2. FLT-UNB-LABELS: Use of experimental labels

The automatic and fixed precursor thresholds pool the current sample columns. Protein-wise recovery computes missingness on columns in which another precursor mapped to the same protein is detected. This grouping uses protein IDs, and the peptide-support rule likewise groups identifiers by protein. The long-format score filters compare input report fields to cutoffs. No documented detection-count rule within experimental groups was found in the filtering entry points. R import passes the `intensity` field to its optional QC report, even though the QC helper accepts a pre-existing group-normalised field.

The sample metadata filter accepts user-selected columns, comparison operators and values. Its implementation directly drops samples that fail the predicate, so a condition column can determine the analysis sample set. The filtering documentation describes these predicates without explaining their consequences for downstream inference or specifying an adjustment when experimental labels drive selection.

- [Long-format score comparisons](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L133-L227)
- [Global and protein-wise precursor detection](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L260-L322)
- [Peptide counts by protein](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L416-L431)
- [Metadata predicate options](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L93-L96)
- [Metadata predicate and sample removal](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L131-L148)
- [R import QC call](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L211-L223)

## 3. FLT-PRV-RECORD: Removal records and recovery

The long-format filter writes failure codes to a precursor-by-run mask and saves the filtered matrix with the mask and a code dictionary. A later failing comparison can replace an earlier failure code for the same measurement. Wide filtering flags newly removed measured entries and saves sample flags and an ID map. The saved matrices contain retained measurements and the masks contain codes. Recovering an excluded numerical quantity requires access to the relevant original input. The standalone tryptic filter also saves a filtered dataset and aggregate statistics.

- [Long-format failure codes](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L495-L507)
- [Long-format output call](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1258-L1269)
- [Wide-format mask updates](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L878-L888)
- [Wide-format output files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L1302-L1312)
- [Shared save routine](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_helper.py#L1501-L1507)
- [R import output files](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L211-L224)

## 4. FLT-STD-TEST: Correctness and edge cases

The tracked example describes a small dataset used in a normalisation notebook. The workflow has checks for successfully published files, and the filtering code includes an empty-result warning and explicit removal of all-missing precursors after sample removal. These source checks do not establish expected filtering results for fixed data, empty input or all-missing rows. The tracked file list and assertion search did not identify tests that cover G5.4, G5.8a or G5.8c for this part.

- [Example dataset purpose](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/example/README.md#L1-L1)
- [Published-file comparison](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/nextflow.nf#L748-L756)
- [Empty filtered result handling](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L1159-L1167)
- [All-missing row handling](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_wide.py#L202-L210)

# Defects noticed

- The combined MS1 correlation and mass evidence option documents multiplication, while filtering uses correlation plus half the mass evidence. [Implementation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L467-L473), [parameter documentation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L28-L30).
- The parameter overview exposes a precursor charge range, while the charge-specific helper is in an inactive block and the long-format dispatcher does not invoke it. [Implementation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_python/module_filtering_long.py#L673-L711), [charge parameters](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/Initialization/Parameter_Overview.tsv#L36-L38).
- The R import help describes protein IDs, while the implementation expects peptide sequences in a peptide column. [Implementation](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L40-L56), [CLI help](https://github.com/Ralser-lab/PrePAIReD/blob/5269d1639d8ce5c39d3073b47224da1f4b5d1df4/modules_R/module_import.R#L101-L104).

# Not run

- Runtime behavior, output recovery and edge-case results were not exercised because the review is source-only.
- The tracked PDF manual was not checked because the review command set permits text inspection only. The repository’s text method and parameter tables were used.
- Filtering inside the external msdap DIA-NN importer was not checked because its implementation is outside the pinned component.
- The harness version and exact model ID were not available in the supplied run metadata.
